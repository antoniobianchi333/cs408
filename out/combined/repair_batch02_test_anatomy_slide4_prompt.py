#!/usr/bin/env python3
"""Remove a stale prompt left behind in the Test Anatomy slide 4 export.

The exact Fall PDF page 4 contains the title “What is a program?” but not the
separate “When to stop testing?” question. The Keynote build crosswalk for
source slide 4 does not animate that question object, yet Keynote-to-PPTX
conversion keeps it visible over the title in every generated state. Remove
only that stale text shape (PPTX shape id 247) from the ten ordered candidate
states. Keep the title, editable code, state diagram, and all mapped build
objects intact.
"""

from __future__ import annotations

import argparse
import tempfile
import zipfile
from pathlib import Path

from lxml import etree

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS = {"p": P_NS, "a": A_NS, "r": R_NS}
STALE_PROMPT = "When to stop testing? How much testing is necessary?"
TITLE = "What is a program?"
STATE_POSITIONS = range(9, 19)  # 1-based positions in the expanded candidate
STALE_SHAPE_ID = "247"


def ordered_slide_targets(package: zipfile.ZipFile) -> list[str]:
    presentation = etree.fromstring(package.read("ppt/presentation.xml"))
    relationships = etree.fromstring(package.read("ppt/_rels/presentation.xml.rels"))
    relmap = {r.get("Id"): r.get("Target") for r in relationships}
    targets = []
    for slide_id in presentation.xpath(".//p:sldId", namespaces=NS):
        target = relmap[slide_id.get(f"{{{R_NS}}}id")]
        targets.append(target if target.startswith("ppt/") else f"ppt/{target}")
    return targets


def patch(input_path: Path, output_path: Path) -> None:
    with zipfile.ZipFile(input_path, "r") as source:
        targets = ordered_slide_targets(source)
        if len(targets) < max(STATE_POSITIONS):
            raise ValueError(f"candidate has only {len(targets)} slides")
        replacements: dict[str, bytes] = {}
        for position in STATE_POSITIONS:
            target = targets[position - 1]
            root = etree.fromstring(source.read(target))
            matches = root.xpath(
                f".//p:sp[p:nvSpPr/p:cNvPr[@id='{STALE_SHAPE_ID}']]",
                namespaces=NS,
            )
            if len(matches) != 1:
                raise ValueError(f"slide {position}: expected one shape {STALE_SHAPE_ID}, found {len(matches)}")
            text = "".join(matches[0].xpath(".//a:t/text()", namespaces=NS))
            if text != STALE_PROMPT:
                raise ValueError(f"slide {position}: shape text changed: {text!r}")
            title = root.xpath(
                f".//p:sp[.//a:t[normalize-space()='{TITLE}']]",
                namespaces=NS,
            )
            if len(title) != 1:
                raise ValueError(f"slide {position}: expected the editable source title")
            matches[0].getparent().remove(matches[0])
            remaining = "\n".join(root.xpath(".//a:t/text()", namespaces=NS))
            if STALE_PROMPT in remaining or TITLE not in remaining:
                raise ValueError(f"slide {position}: post-patch text verification failed")
            replacements[target] = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=output_path.parent, suffix=".pptx", delete=False) as temp:
            temp_path = Path(temp.name)
        try:
            with zipfile.ZipFile(temp_path, "w", zipfile.ZIP_DEFLATED) as result:
                for item in source.infolist():
                    payload = replacements.get(item.filename, source.read(item.filename))
                    result.writestr(item, payload)
            with zipfile.ZipFile(temp_path) as check:
                bad = check.testzip()
                if bad:
                    raise ValueError(f"ZIP CRC failure: {bad}")
                if len(ordered_slide_targets(check)) != len(targets):
                    raise ValueError("slide order/count changed")
            temp_path.replace(output_path)
        finally:
            temp_path.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    patch(args.input, args.output)
    print(f"Removed only stale shape {STALE_SHAPE_ID} from candidate outputs 9–18: {args.output}")


if __name__ == "__main__":
    main()
