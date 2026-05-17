from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

import yaml

from llm.paths import ARCHITECTURE_CONFIG_FILE, DEFAULT_CORPUS_ROOTS, PROJECT_ROOT


@dataclass
class ModelsConfig:
    embedding: str = "BAAI/bge-m3"
    generation: str = "qwen2.5:7b"


@dataclass
class RuntimeConfig:
    ollama_base_url: str = "http://localhost:11434"
    request_timeout_seconds: int = 300


@dataclass
class RetrievalConfig:
    lexical_top_k: int = 8
    vector_top_k: int = 8
    final_top_k: int = 6
    lexical_weight: float = 0.6
    vector_weight: float = 0.4


@dataclass
class ChunkingConfig:
    strategy: str = "heading"
    max_chars_per_chunk: int = 2500
    overlap_chars: int = 150


@dataclass
class PathsConfig:
    corpus_roots: List[Path] = field(default_factory=list)


@dataclass
class Settings:
    project_root: Path
    config_file: Path
    models: ModelsConfig = field(default_factory=ModelsConfig)
    runtime: RuntimeConfig = field(default_factory=RuntimeConfig)
    retrieval: RetrievalConfig = field(default_factory=RetrievalConfig)
    chunking: ChunkingConfig = field(default_factory=ChunkingConfig)
    paths: PathsConfig = field(default_factory=PathsConfig)


def _read_yaml_file(path: Path) -> Dict[str, Any]:
    if not path.exists():
        return {}

    with path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle)

    if data is None:
        return {}

    if not isinstance(data, dict):
        raise ValueError(f"Configuration file must contain a YAML mapping: {path}")

    return data


def _resolve_path(value: Union[str, Path], base_dir: Path) -> Path:
    path = Path(value)
    if path.is_absolute():
        return path
    return (base_dir / path).resolve()


def _resolve_path_list(values: Optional[List[Union[str, Path]]], base_dir: Path) -> List[Path]:
    if not values:
        return []
    return [_resolve_path(value, base_dir) for value in values]


def _validate_settings(settings: Settings) -> Settings:
    if settings.retrieval.lexical_top_k <= 0:
        raise ValueError("retrieval.lexical_top_k must be > 0")

    if settings.retrieval.vector_top_k <= 0:
        raise ValueError("retrieval.vector_top_k must be > 0")

    if settings.retrieval.final_top_k <= 0:
        raise ValueError("retrieval.final_top_k must be > 0")

    if settings.retrieval.lexical_weight < 0:
        raise ValueError("retrieval.lexical_weight must be >= 0")

    if settings.retrieval.vector_weight < 0:
        raise ValueError("retrieval.vector_weight must be >= 0")

    if settings.chunking.max_chars_per_chunk <= 0:
        raise ValueError("chunking.max_chars_per_chunk must be > 0")

    if settings.chunking.overlap_chars < 0:
        raise ValueError("chunking.overlap_chars must be >= 0")

    if settings.chunking.overlap_chars >= settings.chunking.max_chars_per_chunk:
        raise ValueError("chunking.overlap_chars must be < chunking.max_chars_per_chunk")

    return settings


def load_settings(config_path: Optional[Union[str, Path]] = None) -> Settings:
    resolved_config_path = (
        _resolve_path(config_path, PROJECT_ROOT)
        if config_path is not None
        else ARCHITECTURE_CONFIG_FILE
    )

    raw = _read_yaml_file(resolved_config_path)
    base_dir = resolved_config_path.parent

    models_raw = raw.get("models", {})
    runtime_raw = raw.get("runtime", {})
    retrieval_raw = raw.get("retrieval", {})
    chunking_raw = raw.get("chunking", {})
    paths_raw = raw.get("paths", {})

    corpus_roots_raw = paths_raw.get("corpus_roots")

    corpus_roots = _resolve_path_list(
        corpus_roots_raw,
        base_dir=PROJECT_ROOT,
    )

    if not corpus_roots:
        corpus_roots = list(DEFAULT_CORPUS_ROOTS)


    if not corpus_roots:
        corpus_roots = list(DEFAULT_CORPUS_ROOTS)

    settings = Settings(
        project_root=PROJECT_ROOT,
        config_file=resolved_config_path,
        models=ModelsConfig(
            embedding=models_raw.get("embedding", ModelsConfig.embedding),
            generation=models_raw.get("generation", ModelsConfig.generation),
        ),
        runtime=RuntimeConfig(
            ollama_base_url=runtime_raw.get("ollama_base_url", RuntimeConfig.ollama_base_url),
            request_timeout_seconds=runtime_raw.get(
                "request_timeout_seconds",
                RuntimeConfig.request_timeout_seconds,
            ),
        ),
        retrieval=RetrievalConfig(
            lexical_top_k=retrieval_raw.get("lexical_top_k", RetrievalConfig.lexical_top_k),
            vector_top_k=retrieval_raw.get("vector_top_k", RetrievalConfig.vector_top_k),
            final_top_k=retrieval_raw.get("final_top_k", RetrievalConfig.final_top_k),
            lexical_weight=retrieval_raw.get("lexical_weight", RetrievalConfig.lexical_weight),
            vector_weight=retrieval_raw.get("vector_weight", RetrievalConfig.vector_weight),
        ),
        chunking=ChunkingConfig(
            strategy=chunking_raw.get("strategy", ChunkingConfig.strategy),
            max_chars_per_chunk=chunking_raw.get(
                "max_chars_per_chunk",
                ChunkingConfig.max_chars_per_chunk,
            ),
            overlap_chars=chunking_raw.get("overlap_chars", ChunkingConfig.overlap_chars),
        ),
        paths=PathsConfig(
            corpus_roots=corpus_roots,
        ),
    )

    return _validate_settings(settings)