#!/usr/bin/env python3
"""Render the source SWOT as an offline companion to the brand guide (Pandoc)."""
from pathlib import Path
import re
import subprocess

BRAND = Path(__file__).resolve().parents[1]
SOURCE = BRAND.parent / "reports/Thumbnail extension market position.md"
OUTPUT = BRAND / "positioning.html"
subprocess.run([
    "pandoc", str(SOURCE), "--from=gfm", "--to=html5", "--standalone",
    "--metadata=pagetitle:Cuehush market position and SWOT",
    "--section-divs", "--wrap=none",
    "--template", str(BRAND / "tools/report-template.html"),
    "--output", str(OUTPUT),
], check=True)

labels = iter(("Competitive alternatives", "SWOT matrix"))
page = OUTPUT.read_text()
page = re.sub(
    r"<table>.*?</table>",
    lambda match: (
        f'<div class="table-scroll" role="region" aria-label="{next(labels, "Market research table")}" tabindex="0">\n'
        f"{match[0]}\n</div>"
    ),
    page, flags=re.DOTALL,
)
OUTPUT.write_text(page)
