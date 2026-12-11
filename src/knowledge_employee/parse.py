"""
Turn every PDF in data/papers into clean Markdown in data/processed.

Pipeline: PDF -> Docling -> Markdown -> clean_text -> fix_headings -> .md file
"""

from pathlib import Path

from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import HeadingHierarchyOptions, PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption

from knowledge_employee.clean import clean_text, fix_headings
from knowledge_employee.settings import (
    PAPERS_DIR,
    PROCESSED_DIR,
    TOP_LEVEL_SECTIONS,
    WATERMARK_PHRASES,
)


def build_converter() -> DocumentConverter:
    """Create the Docling converter once (loading its models is slow)."""
    # Our papers are born-digital PDFs, so OCR is not needed.
    pipeline_options = PdfPipelineOptions(do_ocr=False)
    # Guess heading levels (#, ##, ###) instead of making every heading ##.
    pipeline_options.heading_hierarchy_options = HeadingHierarchyOptions(enabled=True)

    return DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
        }
    )


def parse_pdf(pdf_path: Path, converter: DocumentConverter) -> str:
    """Convert one PDF to Markdown.

    The converter is passed in (dependency injection) so its models load once.
    """
    result = converter.convert(pdf_path)
    return result.document.export_to_markdown()


def clean_markdown(markdown: str) -> str:
    """Remove soft hyphens and watermarks, then repair heading levels."""
    markdown = clean_text(markdown, WATERMARK_PHRASES)
    return fix_headings(markdown, TOP_LEVEL_SECTIONS)


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    converter = build_converter()

    for pdf_path in sorted(PAPERS_DIR.glob("*.pdf")):
        print(f"Processing: {pdf_path.name}")
        markdown = clean_markdown(parse_pdf(pdf_path, converter))
        output_path = PROCESSED_DIR / f"{pdf_path.stem}.md"
        output_path.write_text(markdown, encoding="utf-8")


if __name__ == "__main__":
    main()
