"""Project settings: paths and field/publisher-specific values.

Edit this file (not the code) to adapt the tool to other papers or fields.
"""

from pathlib import Path

# --- Paths ---
# The repo root, worked out from this file's location, so the scripts work
# no matter which folder you run them from.
ROOT_DIR = Path(__file__).resolve().parents[2]
PAPERS_DIR = ROOT_DIR / "data" / "papers"
PROCESSED_DIR = ROOT_DIR / "data" / "processed"

# --- Quality checks and cleaning ---
# Text that publishers stamp on pages and that leaks into the parsed text.
# Lines containing any of these are removed when cleaning.
WATERMARK_PHRASES: list[str] = [
    "Downloaded from",
    "Wiley Online Library",
]

# Papers shorter than this are suspicious (maybe a scanned PDF).
MIN_WORDS = 500

# --- Section names (lowercase) ---
# Headings that START with one of these are always top-level (##).
# "method" also matches "methods", "methodology", "methods and analysis".
TOP_LEVEL_SECTIONS: list[str] = [
    "abstract",
    "background",
    "introduction",
    "method",
    "results",
    "discussion",
    "conclusion",
    "references",
]

# Sections with no content for answering questions. Not used yet:
# we will skip them when chunking (Step 2).
BACK_MATTER_SECTIONS: list[str] = [
    "abbreviations",
    "acknowledgements",
    "acknowledgments",
    "author contributions",
    "authors' contributions",
    "author details",
    "author affiliations",
    "funding",
    "competing interests",
    "conflicts of interest",
    "declarations",
    "ethics approval and consent to participate",
    "consent for publication",
    "data availability",
    "data availability statement",
    "orcid ids",
    "publisher's note",
    "supplementary information",
    "supporting information",
]
