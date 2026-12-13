#!/usr/bin/env python3
"""Convert one benchmark CSV to a booktabs fragment. Micky."""
import argparse
import csv
import io
from pathlib import Path
import re
import sys

LIMIT = 2 * 1024 * 1024


def parse(text):
    if len(text.encode("utf8")) > LIMIT:
        raise ValueError("Input exceeds 2 MiB")
    text = text.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n").strip("\n")
    lines = [line for line in text.split("\n") if line.strip()]
    if not lines:
        raise ValueError("Paste a header and at least one row")
    rows = []
    for row in csv.reader(io.StringIO(text), strict=True):
        if row and (len(row) > 1 or row[0].strip()):
            rows.append(row)
        if len(rows) > 2001:
            raise ValueError("Limit 2,000 rows")
    if not 2 <= len(rows) <= 2001 or not 2 <= len(rows[0]) <= 40:
        raise ValueError("Expected 1–2,000 records and 2–40 columns")
    for i, row in enumerate(rows):
        if len(row) != len(rows[0]):
            raise ValueError(f"Row {i+1} has {len(row)} fields, expected {len(rows[0])}")
        for j, v in enumerate(row):
            if len(v) > 4096 or re.search(r"[\x00-\x08\x0b-\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]", v):
                raise ValueError(f"Invalid or oversized cell in row {i+1}")
            row[j] = re.sub(r"\s+", " ", v).strip()
    head = rows.pop(0)
    if not all(head) or len(set(head)) != len(head):
        raise ValueError("Header names must be unique and nonempty")
    return head, rows


ESC = dict(zip("\\&%$#_{}~^<>", (r"\textbackslash{}", r"\&", r"\%", r"\$", r"\#", r"\_", r"\{", r"\}", r"\textasciitilde{}", r"\textasciicircum{}", r"\textless{}", r"\textgreater{}")))


def tex(s):
    return "".join(ESC.get(c, c) for c in s)


def render(text, align=None):
    head, rows = parse(text)
    if align is None:
        align = "l" + "r" * (len(head) - 1)
    if len(align) != len(head) or any(c not in "lrc" for c in align):
        raise ValueError("Use one l, c or r per column for --align")

    def line(row):
        return " & ".join(map(tex, row)) + r" \\"

    return "\n".join([
        r"% Requires \usepackage{booktabs}",
        r"\begin{tabular}{@{}" + align + r"@{}}", r"\toprule",
        line(head), r"\midrule", *map(line, rows),
        r"\bottomrule", r"\end{tabular}", "",
    ])


def run():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("csv", nargs="?", default="-", help="UTF-8 CSV path or - for stdin")
    cli.add_argument("-o", "--output", help="write a new .tex file")
    cli.add_argument("--align", help="one l, c or r per column, e.g. lrr")
    args = cli.parse_args()
    try:
        if args.csv == "-":
            data = sys.stdin.buffer.read(LIMIT + 1)
        else:
            with Path(args.csv).open("rb") as f:
                data = f.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise ValueError("Input exceeds 2 MiB")
        out = render(data.decode("utf-8-sig"), args.align)
        if args.output:
            with Path(args.output).open("x", encoding="utf-8") as f:
                f.write(out)
        else:
            sys.stdout.buffer.write(out.encode("utf-8"))
    except (OSError, ValueError, csv.Error) as exc:
        cli.error(str(exc))


if __name__ == "__main__":
    run()
