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

# --- Quality checks ---
# Text that publishers stamp on pages and that leaks into the parsed text.
WATERMARK_PHRASES: list[str] = [
    "Downloaded from",
    "Wiley Online Library",
]

# Papers shorter than this are suspicious (maybe a scanned PDF).
MIN_WORDS = 500