#!/usr/bin/env python3
"""Emit native Slides requests for Input Space slide 10's body text.

The exact Fall PDF uses Source Sans Pro for the 59 pt title, 36 pt five-
paragraph list, 32 pt Key Idea text, and 32 pt callouts. Google import
substituted Arial in the title, body, and callouts. Both text and bullet-marker
positions were offset. Set the source fonts, sizes, emphasis, and colors, then
set indentStart and indentFirstLine separately to align text and bullet glyphs.
This generator changes no slide count, wording, notes, or unrelated object.
Read the live slide first and pass its current object IDs; apply with the
matching presentation revision.
"""

from __future__ import annotations

import argparse
import json


TEXT = (
    "Input Domain Modeling (IDM): a methodology for crafting a “good” set of "
    "test inputs using only the interface of the system under test\n"
    "Step 0: Identify the function under test and its inputs\n"
    "Step 1: Partition the FUT’s input domain into blocks\n"
    "Step 2: Choose a representative value for each block\n"
    "Step 3: Combine different values to build complete test\n"
)
BOLD_TERMS = (
    "Input Domain Modeling", "set", "only", "interface", "Step 0", "inputs",
    "Step 1", "Partition", "domain", "blocks", "Step 2", "Choose",
    "Step 3", "Combine",
)
COLORS = {
    "Input Domain Modeling": (0x31 / 255, 0x90 / 255, 0xD0 / 255),
    "Partition": (0x31 / 255, 0x90 / 255, 0xD0 / 255),
    "interface": (0x37 / 255, 0xA1 / 255, 0x1C / 255),
    "blocks": (0xA0 / 255, 0x49 / 255, 0xA6 / 255),
}


def spans(terms: tuple[str, ...]) -> list[tuple[str, int, int]]:
    result = []
    cursor = 0
    for term in terms:
        start = TEXT.index(term, cursor)
        end = start + len(term)
        result.append((term, start, end))
        cursor = end
    return result


def build(object_id: str) -> list[dict[str, object]]:
    requests: list[dict[str, object]] = [{
        "updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "ALL"},
            "style": {
                "fontFamily": "Source Sans Pro",
                "fontSize": {"magnitude": 36, "unit": "PT"},
                "bold": False,
                "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}},
            },
            "fields": "fontFamily,fontSize,bold,foregroundColor",
        }
    }]

    for target_id, size in (
        ("p50_i444", 59),  # title
        ("p50_i449", 32),  # Partition callout
        ("p50_i452", 32),  # Blocks callout
    ):
        requests.append({
            "updateTextStyle": {
                "objectId": target_id,
                "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro", "fontSize": {"magnitude": size, "unit": "PT"}},
                "fields": "fontFamily,fontSize",
            }
        })
    for target_id, text, terms in (
        ("p50_i449", "Partition: a set of subsets of the FUT’s input domain\n", ("Partition", "subsets of")),
        ("p50_i452", "Blocks: elements of the partition\n", ("Blocks",)),
    ):
      cursor = 0
      for term in terms:
        start = text.index(term, cursor)
        end = start + len(term)
        requests.append({
            "updateTextStyle": {
                "objectId": target_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"bold": True},
                "fields": "bold",
            }
        })
        cursor = end

    for term, start, end in spans(BOLD_TERMS):
        requests.append({
            "updateTextStyle": {
                "objectId": object_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"bold": True},
                "fields": "bold",
            }
        })

    for term, (red, green, blue) in COLORS.items():
        start = TEXT.index(term)
        end = start + len(term)
        requests.append({
            "updateTextStyle": {
                "objectId": object_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {"foregroundColor": {"opaqueColor": {"rgbColor": {"red": red, "green": green, "blue": blue}}}},
                "fields": "foregroundColor",
            }
        })

    start = 0
    for index, paragraph in enumerate(TEXT.splitlines(keepends=True)):
        end = start + len(paragraph)
        indent = 22.0 if index == 0 else 38.0
        first_line_indent = 18.8 if index == 0 else 38.8
        requests.append({
            "updateParagraphStyle": {
                "objectId": object_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                "style": {
                    "indentStart": {"magnitude": indent, "unit": "PT"},
                    "indentFirstLine": {"magnitude": first_line_indent, "unit": "PT"},
                },
                "fields": "indentStart,indentFirstLine",
            }
        })
        start = end
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--object-id", required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.object_id), ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
