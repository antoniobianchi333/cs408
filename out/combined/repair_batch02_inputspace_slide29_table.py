#!/usr/bin/env python3
"""Populate the editable table on Input Space source slide 29 / output 260."""

from __future__ import annotations

import argparse
from pathlib import Path
from zipfile import ZipFile

from lxml import etree

from build_batch_candidate import presentation_slides
from repair_batch02_inputspace_tables import TABLES, repair_pptx

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
NS = {"p": P, "a": A}


def validate(path: Path, expected: list[list[str]]) -> None:
    with ZipFile(path) as archive:
        bad = archive.testzip()
        if bad:
            raise ValueError(f"ZIP CRC failure in {bad}")
        parts = {name: archive.read(name) for name in archive.namelist()}
    _, _, slides = presentation_slides(parts)
    if len(slides) != 356:
        raise ValueError(f"expected 356 ordered slides, found {len(slides)}")
    root = etree.fromstring(parts[slides[259][2]])
    frames = root.xpath(
        ".//p:graphicFrame[p:nvGraphicFramePr/p:cNvPr[@id='1379']]",
        namespaces=NS,
    )
    if len(frames) != 1:
        raise ValueError("output 260: expected one table object 1379")
    rows = frames[0].findall(".//a:tr", NS)
    actual = [["".join(cell.xpath(".//a:t/text()", namespaces=NS))
               for cell in row.findall("a:tc", NS)] for row in rows]
    if actual != expected:
        raise ValueError(f"output 260 table mismatch: {actual!r}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    mapped = next((item for item in TABLES if item["source_page"] == 29), None)
    if mapped is None or mapped["table_id"] != "p69_i1379":
        raise ValueError("source slide 29 table map entry changed unexpectedly")
    table = dict(mapped)
    table["output"] = 260
    TABLES[:] = [table]
    expected = [[cell["text"] for cell in row] for row in table["cells"]]
    repair_pptx(args.input, args.output)
    validate(args.output, expected)
    print("repaired and validated output 260 table: 4 rows x 5 columns; "
          "package retains 356 ordered slides")


if __name__ == "__main__":
    main()
