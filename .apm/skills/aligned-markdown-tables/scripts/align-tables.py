#!/usr/bin/env python3
"""Align pipe-table columns in Markdown files.

Rewrites GFM pipe tables so the pipes line up across rows. Non-last columns
are always padded to the widest cell. The last column is padded only when
its cells are close in size; a last column with one cell much longer than
the others (or with a uniformly long prose column) is left unpadded so the
raw document does not bloat.
Four-space-indented lines are left untouched because they may be code blocks
or fences nested in lists.

Usage:
    align-tables.py FILE [FILE ...]

Each file is edited in place. If a file's last column exceeds the guards, the
whole table keeps its alignment for the non-last columns and the last column
is emitted trimmed.
"""

import re
import sys

WIDTH_CAP = 80
OUTLIER_FACTOR = 2.0


def cell_width(cell: str) -> int:
    """Width of a cell: the longest line, stripped."""
    return max(len(line) for line in cell.split("\n"))


def split_row(line):
    """Split a table row line into cells."""
    line = line.strip()
    if not line.startswith("|"):
        return None
    inner = line[1:]
    cells = []
    start = 0
    backslashes = 0
    for index, char in enumerate(inner):
        if char == "|" and backslashes % 2 == 0:
            cells.append(inner[start:index].strip())
            start = index + 1
        backslashes = backslashes + 1 if char == "\\" else 0

    cells.append(inner[start:].strip())
    if cells[-1] == "" and inner.endswith("|"):
        cells.pop()
    return cells


def is_divider(cells):
    return all(re.fullmatch(r":?-+:?", c) for c in cells)


def build_row(cells, widths, align_last):
    """Render a data row; widths list of per-column padded widths.

    The last column is the value of align_last; if False it stays trimmed.
    """
    parts = []
    for i, cell in enumerate(cells):
        if i == len(cells) - 1 and not align_last:
            parts.append(cell)
        else:
            parts.append(cell.ljust(widths[i]))
    return "| " + " | ".join(parts) + " |"


def align_table(lines):
    """Return aligned lines for a stand-alone table (not inside a code fence)."""
    if len(lines) < 2:
        return lines
    rows = [split_row(l) for l in lines]
    if any(r is None for r in rows):
        return lines
    if not is_divider(rows[1]):
        return lines

    ncols = max(len(r) for r in rows)
    # Normalize row widths (tolerate ragged rows).
    norm = [r + [""] * (ncols - len(r)) for r in rows]

    data_rows = [norm[0], *norm[2:]]
    col_widths = [max(map(cell_width, column)) for column in zip(*data_rows)]

    # Decide whether the last column is padded. Skip the divider row, whose
    # synthetic dashes would otherwise skew the "second widest" signal.
    widths = sorted(cell_width(row[-1]) for row in data_rows)
    w = widths[-1]
    second = widths[-2] if len(widths) >= 2 else (widths[-1] if widths else 0)
    align_last = w <= WIDTH_CAP and w <= outlier_bound(w, second)

    for i, marker in enumerate(norm[1]):
        left = ":" if marker.startswith(":") else ""
        right = ":" if marker.endswith(":") else ""
        dash_count = col_widths[i] - len(left) - len(right)
        if i == ncols - 1 and not align_last:
            dash_count = cell_width(norm[0][i])
        marker = left + "-" * max(3, dash_count) + right
        norm[1][i] = marker
        col_widths[i] = max(col_widths[i], len(marker))

    rendered = [build_row(r, col_widths, align_last) + "\n" for r in norm]
    return rendered


def outlier_bound(widest, second):
    return second * OUTLIER_FACTOR if second else widest


def opening_fence(line):
    """Return a Markdown code fence marker, if this line opens one."""
    match = re.match(r"^ {0,3}(?P<list_marker>(?:[-+*]|[0-9]{1,9}[.)]) +)?(?P<fence>`{3,}|~{3,})", line)
    if not match:
        return None
    content_indent = match.start("fence") if match.group("list_marker") else 0
    return match.group("fence"), content_indent


def closes_fence(line, opening):
    """Check the matching marker and minimum length of a closing fence."""
    line = line.rstrip("\r\n")
    stripped = line.lstrip(" ")
    opening, indent = opening
    if len(line) - len(stripped) > indent + 3:
        return False

    marker = opening[0]
    length = len(stripped) - len(stripped.lstrip(marker))
    return length >= len(opening) and stripped[length:].strip() == ""


def align_file(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    out = []
    buffer = []
    fence = None

    def flush():
        nonlocal buffer
        if len(buffer) >= 2:
            out.extend(align_table(buffer))
        else:
            out.extend(buffer)
        buffer = []

    for line in text.splitlines(keepends=True):
        if fence is not None:
            out.append(line)
            if closes_fence(line, fence):
                fence = None
            continue

        if line.startswith(("    ", "\t")):
            flush()
            out.append(line)
            continue

        fence = opening_fence(line)
        if fence is not None:
            flush()
            out.append(line)
            continue
        if line.strip() == "":
            flush()
            out.append(line)
            continue
        if line.strip().startswith("|"):
            buffer.append(line)
        else:
            flush()
            out.append(line)
    flush()

    result = "".join(out)
    if result != text:
        with open(path, "w", encoding="utf-8") as f:
            f.write(result)
        return True
    return False


def main():
    if not sys.argv[1:]:
        print("usage: align-tables.py FILE [FILE ...]", file=sys.stderr)
        return 1
    changed = 0
    for path in sys.argv[1:]:
        if align_file(path):
            changed += 1
            print(f"aligned {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
