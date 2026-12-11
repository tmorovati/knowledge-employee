"""
Clean the Markdown that Docling produces.

All functions here are pure (text in, text out), so they are easy to test
and can be reused later on chunks.
"""

import re

SOFT_HYPHEN = "\u00ad"

# Numbering at the start of a heading, e.g. "2 | ", "3.1 ", "2. "
NUMBERING = re.compile(r"^[\d.\s|]+")


def clean_text(txt: str, phrases: list[str]) -> str:
    """Remove soft hyphens and every line that contains a watermark phrase."""
    txt = txt.replace(SOFT_HYPHEN, "")

    kept_lines: list[str] = []
    for line in txt.splitlines():
        if not any(phrase in line for phrase in phrases):
            kept_lines.append(line)
    return "\n".join(kept_lines)


def heading_title(line: str) -> str:
    """'### 2 | Methods' -> 'methods' (no #, no numbering, lowercase)."""
    title = line.lstrip("#").strip()
    title = NUMBERING.sub("", title)
    return title.lower()


def fix_headings(txt: str, top_level_sections: list[str]) -> str:
    """Repair heading levels with two rules.

    Rule A: headings that start with a known main section name become ##.
    Rule B: no skipped levels. A heading sits exactly one level below its
    parent, and headings Docling gave the same level stay siblings.
    """
    fixed_lines: list[str] = []
    # Open parent headings, as (level Docling gave, level we assign).
    parents: list[tuple[int, int]] = []

    for line in txt.splitlines():
        if not line.startswith("#"):
            fixed_lines.append(line)
            continue

        docling_level = len(line) - len(line.lstrip("#"))
        text = line.lstrip("#").strip()

        title = heading_title(line)
        if any(title.startswith(name) for name in top_level_sections):
            # Rule A: a main section starts a fresh tree at ##.
            parents = []
            new_level = 2
        else:
            # Rule B: close every open heading at the same or a deeper level,
            # then sit one level below whatever is still open.
            while parents and parents[-1][0] >= docling_level:
                parents.pop()
            new_level = parents[-1][1] + 1 if parents else 2

        new_level = min(new_level, 6)  # Markdown has only 6 levels
        parents.append((docling_level, new_level))
        fixed_lines.append("#" * new_level + " " + text)

    return "\n".join(fixed_lines)
