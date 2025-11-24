#!/usr/bin/env python3
# Minimal PDF extractor to scaffold MindTools techniques.
# Dependencies: PyPDF2 (pip install PyPDF2)

import sys
from pathlib import Path
from typing import List

try:
    from PyPDF2 import PdfReader
except Exception as e:
    print("# Please install PyPDF2: pip install PyPDF2", file=sys.stderr)
    raise


def extract_text(pdf_path: Path) -> List[str]:
    reader = PdfReader(str(pdf_path))
    pages = []
    for i, page in enumerate(reader.pages):
        try:
            text = page.extract_text() or ""
        except Exception:
            text = ""
        pages.append(text)
    return pages


def guess_headings(lines: List[str]) -> List[str]:
    """Very naive heuristic: headings are short lines in Title Case."""
    headings = []
    for line in lines:
        stripped = line.strip()
        if 3 <= len(stripped) <= 80 and stripped.istitle():
            headings.append(stripped)
    return headings


def main():
    if len(sys.argv) < 2:
        print("Usage: pdf_extract_mindtools.py /path/to/MindToolsEbook.pdf", file=sys.stderr)
        sys.exit(1)

    pdf_path = Path(sys.argv[1])
    if not pdf_path.exists():
        print(f"PDF not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)

    pages = extract_text(pdf_path)
    all_lines = []
    for p in pages:
        all_lines.extend(p.splitlines())

    headings = guess_headings(all_lines)
    # Emit a simple TTL scaffold for discovered headings (technique candidates)
    print('@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .')
    print('@prefix dcterms: <http://purl.org/dc/terms/> .')
    print('@prefix mt: <https://nkllon.com/ontologies/mindtools#> .')
    print()
    for h in headings[:50]:
        fragment = h.replace(" ", "_").replace("/", "_").replace("&", "and")
        print(f"mt:{fragment} a mt:Technique ;")
        print(f'  rdfs:label "{h}"@en ;')
        print(f'  dcterms:source "file://{pdf_path.name}" .')
        print()


if __name__ == "__main__":
    main()


