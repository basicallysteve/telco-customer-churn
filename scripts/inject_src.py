#!/usr/bin/env python3
"""
Injects src/data.py, src/models.py, and src/evaluate.py into the notebook as
inline code cells, making it fully self-contained for submission.

Idempotent: existing injected cells (marked with # --- src/<file> ---)
are removed before each fresh injection.

Usage:
    python scripts/inject_src.py
"""
import re
import nbformat as nbf
from pathlib import Path

NOTEBOOK = "Module 6 Kaggle Project.ipynb"
SRC_FILES = ["src/data.py", "src/models.py", "src/evaluate.py"]

STRIP_LINES = {
    "from models import THRESHOLD",
}

MARKER = "# --- src/{} ---"


def clean_src(path: str) -> str:
    """Read a src file and remove lines that would cause import errors inline."""
    lines = Path(path).read_text().splitlines()
    cleaned = [l for l in lines if l.strip() not in STRIP_LINES]
    return "\n".join(cleaned)


def is_injected_cell(cell) -> bool:
    return cell.cell_type == "code" and any(
        cell.source.startswith(MARKER.format(Path(f).name)) for f in SRC_FILES
    )


def find_anchor(cells):
    """Find the index of the main imports cell (contains 'import pandas as pd')."""
    for i, cell in enumerate(cells):
        if cell.cell_type == "code" and "import pandas as pd" in cell.source:
            return i
    raise ValueError("Could not find main imports cell ('import pandas as pd')")


def clean_imports_cell(source: str) -> str:
    """Remove sys.path manipulation and from-src import lines."""
    skip_prefixes = (
        "import sys",
        "sys.path",
        "from data import",
        "from models import",
        "from evaluate import",
    )
    lines = source.splitlines()
    kept = [l for l in lines if not any(l.strip().startswith(p) for p in skip_prefixes)]
    # Collapse multiple blank lines left behind
    result, prev_blank = [], False
    for l in kept:
        blank = l.strip() == ""
        if blank and prev_blank:
            continue
        result.append(l)
        prev_blank = blank
    return "\n".join(result).strip()


def main():
    nb = nbf.read(open(NOTEBOOK), as_version=4)

    nb.cells = [c for c in nb.cells if not is_injected_cell(c)]

    anchor = find_anchor(nb.cells)
    nb.cells[anchor].source = clean_imports_cell(nb.cells[anchor].source)

    injected = []
    for src_path in SRC_FILES:
        name = Path(src_path).name
        source = MARKER.format(name) + "\n" + clean_src(src_path)
        injected.append(nbf.v4.new_code_cell(source))

    for cell in reversed(injected):
        nb.cells.insert(anchor, cell)

    nbf.write(nb, open(NOTEBOOK, "w"))
    print(f"Injected {len(injected)} src cells into {NOTEBOOK}  "
          f"(total cells: {len(nb.cells)})")


if __name__ == "__main__":
    main()
