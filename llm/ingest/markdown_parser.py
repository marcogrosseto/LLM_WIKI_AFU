from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional
import re

from llm.ingest.discover import DiscoveredDocument


_HEADING_PATTERN = re.compile(r'^(#{1,6})\s+(.*?)\s*$')


@dataclass(frozen=True)
class MarkdownSection:
    level: int
    heading: str
    section_path: str
    text: str
    line_start: int
    line_end: int


@dataclass(frozen=True)
class ParsedMarkdownDocument:
    document: DiscoveredDocument
    raw_text: str
    sections: List[MarkdownSection] = field(default_factory=list)


class MarkdownParser:
    def parse(self, document: DiscoveredDocument) -> ParsedMarkdownDocument:
        path = document.path
        if not path.exists():
            raise FileNotFoundError(f"Markdown file not found: {path}")
        if not path.is_file():
            raise ValueError(f"Markdown path is not a file: {path}")
        if path.suffix.lower() != ".md":
            raise ValueError(f"Unsupported file type for markdown parser: {path}")

        raw_text = path.read_text(encoding="utf-8")
        sections = self._parse_sections(raw_text, fallback_title=document.title)

        return ParsedMarkdownDocument(
            document=document,
            raw_text=raw_text,
            sections=sections,
        )

    def _parse_sections(self, raw_text: str, fallback_title: str) -> List[MarkdownSection]:
        normalized_text = self._normalize_newlines(raw_text)
        lines = normalized_text.split("\n")

        sections: List[MarkdownSection] = []
        heading_stack: List[tuple[int, str]] = []

        current_heading: Optional[str] = None
        current_level = 0
        current_line_start = 1
        current_content_lines: List[str] = []

        for line_number, line in enumerate(lines, start=1):
            heading_match = _HEADING_PATTERN.match(line)
            if heading_match:
                self._finalize_section(
                    sections=sections,
                    heading_stack=heading_stack,
                    current_heading=current_heading,
                    current_level=current_level,
                    current_content_lines=current_content_lines,
                    line_start=current_line_start,
                    line_end=line_number - 1,
                    fallback_title=fallback_title,
                )

                current_level = len(heading_match.group(1))
                current_heading = heading_match.group(2).strip()
                current_line_start = line_number
                current_content_lines = []

                heading_stack = [
                    item for item in heading_stack if item[0] < current_level
                ]
                heading_stack.append((current_level, current_heading))
                continue

            current_content_lines.append(line)

        self._finalize_section(
            sections=sections,
            heading_stack=heading_stack,
            current_heading=current_heading,
            current_level=current_level,
            current_content_lines=current_content_lines,
            line_start=current_line_start,
            line_end=len(lines),
            fallback_title=fallback_title,
        )

        if sections:
            return sections

        full_text = self._normalize_section_text(lines)
        return [
            MarkdownSection(
                level=0,
                heading=fallback_title,
                section_path=fallback_title,
                text=full_text,
                line_start=1,
                line_end=len(lines),
            )
        ]

    def _finalize_section(
        self,
        sections: List[MarkdownSection],
        heading_stack: List[tuple[int, str]],
        current_heading: Optional[str],
        current_level: int,
        current_content_lines: List[str],
        line_start: int,
        line_end: int,
        fallback_title: str,
    ) -> None:
        if line_end < line_start:
            return

        text = self._normalize_section_text(current_content_lines)

        if current_heading is None:
            if not text:
                return

            sections.append(
                MarkdownSection(
                    level=0,
                    heading=fallback_title,
                    section_path=fallback_title,
                    text=text,
                    line_start=line_start,
                    line_end=line_end,
                )
            )
            return

        section_path = " > ".join(item[1] for item in heading_stack)
        sections.append(
            MarkdownSection(
                level=current_level,
                heading=current_heading,
                section_path=section_path,
                text=text,
                line_start=line_start,
                line_end=line_end,
            )
        )

    @staticmethod
    def _normalize_newlines(text: str) -> str:
        return text.replace("\r\n", "\n").replace("\r", "\n")

    @staticmethod
    def _normalize_section_text(lines: List[str]) -> str:
        stripped_lines = [line.rstrip() for line in lines]
        text = "\n".join(stripped_lines).strip()
        return text


def parse_markdown_document(document: DiscoveredDocument) -> ParsedMarkdownDocument:
    return MarkdownParser().parse(document)
