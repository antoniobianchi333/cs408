#!/usr/bin/env python3
"""Set explicit editable bullet glyphs on Input Space slide 21 build states.

Keynote conversion left the paragraph bullet characters empty in DrawingML.
Set the bullet property to Arial `•` on every cumulative state while preserving
the native paragraph list, text, indents, build order, and speaker notes. The
source's 45% bullet scaling imported visibly too small in Google Slides, and
the 80% pilot remained smaller than the exact Fall PDF. Use 100% for the
editable glyph, then verify its imported rendering against the source.

Example:
  python3 out/combined/repair_batch02_inputspace_slide21_bullets.py \
    --input out/.build/batch-02/round121-slide19/batch-02-build-expansion-r121.pptx \
    --output out/.build/batch-02/round126-slide21/batch-02-build-expansion-r126.pptx
"""

from __future__ import annotations

import argparse
import posixpath
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"p": P, "a": A, "r": R, "rel": REL}

FIRST_OUTPUT = 233
STATE_COUNT = 7
TEXT_SHAPE_ID = "689"


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def slide_part_for_position(parts: dict[str, bytes], position: int) -> str:
    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    rels = etree.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    slide_ids = presentation.findall("p:sldIdLst/p:sldId", NS)
    if not 1 <= position <= len(slide_ids):
        raise ValueError(f"slide position {position} is outside {len(slide_ids)} slides")
    rel_id = slide_ids[position - 1].get(f"{{{R}}}id")
    relation = next((n for n in rels.findall("rel:Relationship", NS)
                     if n.get("Id") == rel_id), None)
    if relation is None:
        raise ValueError(f"slide position {position} has no package relationship")
    return posixpath.normpath(posixpath.join("ppt", relation.get("Target", "")))


def repair_slide(slide: etree._Element, position: int, state: int) -> int:
    texts = slide.xpath(
        f'.//p:sp[p:nvSpPr/p:cNvPr[@id="{TEXT_SHAPE_ID}"]]', namespaces=NS
    )
    if len(texts) != 1:
        raise ValueError(f"output {position}: expected one text shape {TEXT_SHAPE_ID}; got {len(texts)}")
    paragraphs = texts[0].xpath("./p:txBody/a:p", namespaces=NS)
    if len(paragraphs) != state:
        raise ValueError(f"output {position}: expected {state} cumulative paragraphs; got {len(paragraphs)}")

    changes = 0
    for paragraph in paragraphs:
        ppr = paragraph.find("a:pPr", NS)
        if ppr is None:
            raise ValueError(f"output {position}: paragraph lacks editable paragraph properties")
        bullet = ppr.find("a:buChar", NS)
        if bullet is None or bullet.get("char", "") != "":
            raise ValueError(f"output {position}: expected an empty DrawingML bullet character")
        bullet_size = ppr.find("a:buSzPct", NS)
        if bullet_size is None or bullet_size.get("val") != "45000":
            raise ValueError(f"output {position}: expected 45% source bullet scaling")
        bullet_size.set("val", "100000")
        bullet.set("char", "•")
        font = ppr.find("a:buFont", NS)
        if font is None:
            font = etree.Element(f"{{{A}}}buFont")
            ppr.insert(ppr.index(bullet), font)
        font.set("typeface", "Arial")
        changes += 1
    return changes


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--first-output", type=int, default=FIRST_OUTPUT)
    parser.add_argument("--state-count", type=int, default=STATE_COUNT)
    args = parser.parse_args()

    with ZipFile(args.input) as src:
        parts = {name: src.read(name) for name in src.namelist()}
    seen_parts: set[str] = set()
    changed = 0
    for offset in range(args.state_count):
        position = args.first_output + offset
        part = slide_part_for_position(parts, position)
        if part in seen_parts:
            raise ValueError(f"output {position} reuses a previously patched slide part {part}")
        seen_parts.add(part)
        slide = etree.fromstring(parts[part])
        changed += repair_slide(slide, position, offset + 1)
        parts[part] = xml_bytes(slide)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.output, "w", ZIP_DEFLATED) as dst:
        for name, payload in parts.items():
            dst.writestr(name, payload)
    print(f"Repaired {changed} native bullets across outputs {args.first_output}–{args.first_output + args.state_count - 1}: {args.output}")


if __name__ == "__main__":
    main()
