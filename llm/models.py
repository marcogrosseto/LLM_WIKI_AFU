from dataclasses import dataclass, field
from typing import Any, Dict, List, Literal, Optional


DocumentType = Literal["AFU", "HISTORY", "VERSION", "RELEASE", "DECISION"]
QueryType = Literal["lookup", "evolutiva", "comparativa", "riepilogativa", "tracciabilita"]


@dataclass
class DocumentRecord:
    doc_id: str
    doc_type: DocumentType
    afu_name: Optional[str]
    version_label: Optional[str]
    title: str
    source_file: str
    source_origin: Optional[str] = None
    language: str = "it"
    content_hash: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ChunkRecord:
    chunk_id: str
    doc_id: str
    doc_type: DocumentType
    afu_name: Optional[str]
    version_label: Optional[str]
    section_path: str
    title: str
    text: str
    source_file: str
    language: str = "it"
    content_hash: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class RetrievedChunk:
    chunk: ChunkRecord
    lexical_score: float = 0.0
    vector_score: float = 0.0
    final_score: float = 0.0


@dataclass
class EvidenceRecord:
    source_file: str
    section_path: Optional[str] = None
    title: Optional[str] = None
    snippet: Optional[str] = None


@dataclass
class QueryResult:
    query: str
    query_type: QueryType
    chunks: List[RetrievedChunk] = field(default_factory=list)


@dataclass
class AnswerResult:
    query: str
    answer: str
    details: str
    evidences: List[EvidenceRecord] = field(default_factory=list)
    limits: Optional[str] = None