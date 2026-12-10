"""
Check the quality of the parsed Markdown files in data/processed.

For each paper we count words, headings, heading levels, table rows,
soft hyphens and publisher watermark lines, then print warnings for
anything that looks wrong.
"""

from pathlib import Path 
from dataclasses import dataclass
from knowledge_employee.settings import WATERMARK_PHRASES, MIN_WORDS

@dataclass
class PaperQuality:
    path : str
    words : int 
    heading : int
    soft_hyphens : int
    table_rows : int
    heading_levels : set[int]
    watermarks : int

def count_headings(txt: str) -> int:
    counter = 0
    for line in txt.splitlines():
        if line.startswith("#"):
            counter += 1
    return counter

def count_words(txt : str) -> int:
    return len(txt.split())

def count_soft_hyphens(txt : str) -> int: 
    return txt.count('\u00ad') 

def count_table_rows(txt: str) -> int: 
    counter = 0
    for line in txt.splitlines():
        if line.startswith("|"):
            counter += 1

    return counter


def heading_levels(txt: str) -> set[int]:
    levels : set[int] = set()
    for line in txt.splitlines():
        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            levels.add(level)
    return levels


def count_watermark_lines(txt: str, phrases: list[str]) -> int:
    counter = 0
    for line in txt.splitlines():
        for phrase in phrases:
            if phrase in line: 
                counter += 1
                break
    return counter

def find_warnings(paper: PaperQuality) -> list[str]:
    warnings: list[str] = []

    if paper.words < MIN_WORDS:
        warnings.append(f"very short ({paper.words} words), maybe a scanned PDF")

    if len(paper.heading_levels) <= 1:
        warnings.append(f"flat headings {paper.heading_levels}")

    levels = paper.heading_levels
    if levels and max(levels) - min(levels) + 1 != len(levels):
        warnings.append(f"heading levels skipped {sorted(levels)}")

    if paper.soft_hyphens > 0:
        warnings.append(f"invisible soft hyphens ({paper.soft_hyphens})")

    if paper.watermarks > 0:
        warnings.append(f"publisher watermark in text ({paper.watermarks} lines)")

    return warnings

def main() -> None: 
    folder_path = Path("data/processed")

    md_files = sorted(folder_path.glob("*.md"))

    results : list[PaperQuality] = []
    
    for md_path in md_files: 
        txt = md_path.read_text(encoding="utf-8")
        words_num = count_words(txt)
        headings_num = count_headings(txt)
        soft_hyphens_num = count_soft_hyphens(txt)
        table_rows_num = count_table_rows(txt)
        heading_levels_num = heading_levels(txt)
        watermark_num = count_watermark_lines(txt, WATERMARK_PHRASES)


        res = PaperQuality(path =md_path.name, 
                           words=words_num, 
                           heading= headings_num, 
                            soft_hyphens= soft_hyphens_num, 
                            table_rows = table_rows_num, 
                            heading_levels=heading_levels_num,
                            watermarks= watermark_num)
        
        
        results.append(res)
    papers_with_warnings = 0
    for paper in results:
        print(
            f"{paper.path}: {paper.words} words, {paper.heading} headings, "
            f"levels {sorted(paper.heading_levels)}, {paper.table_rows} table rows, "
            f"{paper.soft_hyphens} soft hyphens, {paper.watermarks} watermark lines"
        )
        warnings = find_warnings(paper)
        for warning in warnings:
            print(f"  ⚠️ {warning}")
        if warnings:
            papers_with_warnings += 1

    print(f"\n{papers_with_warnings} of {len(results)} papers have warnings")

if __name__ == "__main__":
    main()