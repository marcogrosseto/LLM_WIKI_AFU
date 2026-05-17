from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any, List, Optional, Tuple

from llm.config.settings import Settings
from llm.ingest.discover import DiscoveredDocument, discover_documents
from llm.ingest.markdown_parser import ParsedMarkdownDocument, parse_markdown_document
from llm.models import ChunkRecord, DocumentRecord
from llm.paths import CATALOG_PATH, CHUNKS_PATH, ensure_data_dirs


# =========================
# Utils
# =========================

def _hash_string(value: str) -> str:
    return hashlib.sha1(value.encode("utf-8")).hexdigest()


def _record_to_dict(record: Any) -> dict:
    if is_dataclass(record):
        return asdict(record)
    if hasattr(record, "__dict__"):
        return dict(record.__dict__)
    raise TypeError(f"Unsupported record type: {type(record)!r}")


def _write_jsonl(path: Path, records: List[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def _extract_metadata_from_path(doc: DiscoveredDocument) -> Tuple[Optional[str], Optional[str]]:
    afu_name = doc.afu_name
    version_label = doc.version_label

    if afu_name is None:
        parts = doc.path.parts
        if "afu" in parts:
            try:
                idx = parts.index("afu")
                afu_name = parts[idx + 1]
            except (ValueError, IndexError):
                afu_name = None

    if version_label is None and "versions" in doc.path.parts:
        version_label = doc.path.stem

    return afu_name, version_label


# =========================
# Core Engine
# =========================

class IngestionEngine:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def run(self) -> None:
        ensure_data_dirs()

        documents = discover_documents(self.settings)

        catalog_records: List[DocumentRecord] = []
        chunk_records: List[ChunkRecord] = []

        for doc in documents:
            parsed = parse_markdown_document(doc)
            afu_name, version_label = _extract_metadata_from_path(doc)

            catalog_records.append(
                self._build_document_record(
                    doc=doc,
                    afu_name=afu_name,
                    version_label=version_label,
                )
            )

            chunk_records.extend(
                self._build_chunk_records(
                    doc=doc,
                    parsed=parsed,
                    afu_name=afu_name,
                    version_label=version_label,
                )
            )

        self._write_outputs(catalog_records, chunk_records)

    def _build_document_record(
        self,
        doc: DiscoveredDocument,
        afu_name: Optional[str],
        version_label: Optional[str],
    ) -> DocumentRecord:
        return DocumentRecord(
            doc_id=_hash_string(doc.source_file),
            doc_type=doc.doc_type,
            afu_name=afu_name,
            version_label=version_label,
            source_file=doc.source_file,
            source_origin=None,
            title=doc.title,
        )

    
    def _build_chunk_records(
        self,
        doc: DiscoveredDocument,
        parsed: ParsedMarkdownDocument,
        afu_name: Optional[str],
        version_label: Optional[str],
    ) -> List[ChunkRecord]:
        records: List[ChunkRecord] = []

        doc_id = _hash_string(doc.source_file)

        for section in parsed.sections:
            text = section.text.strip()
            if not text:
                continue

            chunk_id = _hash_string(f"{doc.source_file}::{section.section_path}")

            records.append(
                ChunkRecord(
                    chunk_id=chunk_id,
                    doc_id=doc_id,
                    doc_type=doc.doc_type,
                    afu_name=afu_name,
                    version_label=version_label,
                    section_path=section.section_path,
                    title=section.heading,
                    text=text,
                    source_file=doc.source_file,
                )
            )

        return records


    def _write_outputs(
        self,
        catalog_records: List[DocumentRecord],
        chunk_records: List[ChunkRecord],
    ) -> None:
        _write_jsonl(CATALOG_PATH, [_record_to_dict(record) for record in catalog_records])
        _write_jsonl(CHUNKS_PATH, [_record_to_dict(record) for record in chunk_records])
