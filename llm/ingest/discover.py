from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import List, Literal, Optional

from llm.config.settings import Settings
from llm.paths import PROJECT_ROOT, as_posix


DocumentType = Literal["AFU", "HISTORY", "VERSION", "RELEASE", "DECISION"]


@dataclass(frozen=True)
class DiscoveredDocument:
    path: Path
    relative_path: Path
    doc_type: DocumentType
    title: str
    afu_name: Optional[str] = None
    version_label: Optional[str] = None

    @property
    def source_file(self) -> str:
        return as_posix(self.relative_path)


class DocumentDiscovery:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def discover(self) -> List[DiscoveredDocument]:
        documents: List[DiscoveredDocument] = []

        for root in self.settings.paths.corpus_roots:
            if not root.exists() or not root.is_dir():
                continue

            if root.name == "afu":
                documents.extend(self._discover_afu_root(root))
            elif root.name == "releases":
                documents.extend(self._discover_generic_root(root, "RELEASE"))
            elif root.name == "decisions":
                documents.extend(self._discover_generic_root(root, "DECISION"))

        return sorted(documents, key=lambda item: item.source_file)

    def _discover_afu_root(self, afu_root: Path) -> List[DiscoveredDocument]:
        documents: List[DiscoveredDocument] = []

        for afu_dir in sorted(path for path in afu_root.iterdir() if path.is_dir()):
            afu_name = afu_dir.name

            afu_md = afu_dir / "AFU.md"
            if afu_md.is_file():
                documents.append(
                    self._build_document(
                        path=afu_md,
                        doc_type="AFU",
                        title=f"{afu_name} / AFU",
                        afu_name=afu_name,
                    )
                )

            history_md = afu_dir / "history.md"
            if history_md.is_file():
                documents.append(
                    self._build_document(
                        path=history_md,
                        doc_type="HISTORY",
                        title=f"{afu_name} / history",
                        afu_name=afu_name,
                    )
                )

            versions_dir = afu_dir / "versions"
            if versions_dir.is_dir():
                for version_md in sorted(versions_dir.glob("*.md")):
                    documents.append(
                        self._build_document(
                            path=version_md,
                            doc_type="VERSION",
                            title=f"{afu_name} / {version_md.stem}",
                            afu_name=afu_name,
                            version_label=version_md.stem,
                        )
                    )

        return documents

    def _discover_generic_root(
        self,
        root: Path,
        doc_type: Literal["RELEASE", "DECISION"],
    ) -> List[DiscoveredDocument]:
        documents: List[DiscoveredDocument] = []

        for markdown_file in sorted(root.rglob("*.md")):
            if not markdown_file.is_file():
                continue

            if markdown_file.name.lower().startswith("readme"):
                continue

            documents.append(
                self._build_document(
                    path=markdown_file,
                    doc_type=doc_type,
                    title=markdown_file.stem,
                )
            )

        return documents

    @staticmethod
    def _build_document(
        path: Path,
        doc_type: DocumentType,
        title: str,
        afu_name: Optional[str] = None,
        version_label: Optional[str] = None,
    ) -> DiscoveredDocument:
        resolved_path = path.resolve()
        relative_path = DocumentDiscovery._to_relative_path(resolved_path)

        return DiscoveredDocument(
            path=resolved_path,
            relative_path=relative_path,
            doc_type=doc_type,
            title=title,
            afu_name=afu_name,
            version_label=version_label,
        )

    @staticmethod
    def _to_relative_path(path: Path) -> Path:
        try:
            return path.relative_to(PROJECT_ROOT)
        except ValueError:
            return path


def discover_documents(settings: Settings) -> List[DiscoveredDocument]:
    return DocumentDiscovery(settings).discover()