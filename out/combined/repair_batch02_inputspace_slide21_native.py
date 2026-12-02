#!/usr/bin/env python3
"""Emit Google Slides requests for Input Space slide 21 outputs 233–239.

The existing full-WIP slide p61 has seven cumulative paragraph builds. Keep
the same native deck: duplicate p61 six times, move the retained original to
the seventh position, then trim each copy to its cumulative state. Restore the
Round 126 pilot's text style and paragraph indents, including Arial bullet
size, Source Sans Pro body text, bold runs, and 9 pt inherited speaker notes.
This generator only emits JSON; it makes no Drive calls.

Example:
  python3 out/combined/repair_batch02_inputspace_slide21_native.py duplicate
  python3 out/combined/repair_batch02_inputspace_slide21_native.py content
"""

from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE = "p61"
OUTPUTS = tuple(range(233, 239))
CLONES = tuple(f"r186o{output}" for output in OUTPUTS)
INSERTION_INDEX = 121  # move retained p61 after clone outputs 233–238
ELEMENT_IDS = tuple(range(688, 694))
TITLE_ELEMENT = 688
BODY_ELEMENT = 689

# Per paragraph: start index, text end excluding its newline, full paragraph
# end including its newline, and the exact Round 126 pilot indents in points.
PARAGRAPHS = (
    (0, 85, 86, 16.6803, 2.4520),
    (86, 147, 148, 36.5795, 22.4646),
    (148, 172, 173, 64.6709, 50.4426),
    (173, 192, 193, 64.6709, 50.4426),
    (193, 212, 213, 64.6709, 50.4426),
    (213, 314, 315, 36.5795, 22.4646),
    (315, 384, 385, 64.6709, 50.4426),
)
BODY_FONT = 33.12
TITLE_FONT = 59
BOLD_RANGES = ((3, 23), (35, 44), (46, 55), (57, 67))
FINAL_BOLD_RANGES = ((295, 314),)


def clone_map(source: str, target: str) -> dict[str, str]:
    return {
        source: target,
        **{f"{source}_i{element}": f"{target}_i{element}"
           for element in ELEMENT_IDS},
    }


def duplicate_requests() -> list[dict]:
    requests: list[dict] = []
    previous = SOURCE
    for clone in CLONES:
        requests.append({"duplicateObject": {
            "objectId": previous,
            "objectIds": clone_map(previous, clone),
        }})
        previous = clone
    requests.extend(reorder_requests())
    return requests


def reorder_requests() -> list[dict]:
    return [{"updateSlidesPosition": {
        "slideObjectIds": [SOURCE],
        "insertionIndex": INSERTION_INDEX,
    }}]


def update_text(slide_id: str, start: int, end: int, *, family: str,
                size: float) -> dict:
    return {"updateTextStyle": {
        "objectId": f"{slide_id}_i{BODY_ELEMENT}",
        "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                      "endIndex": end},
        "style": {"fontFamily": family,
                  "fontSize": {"magnitude": size, "unit": "PT"}},
        "fields": "fontFamily,fontSize",
    }}


def content_requests() -> list[dict]:
    requests: list[dict] = []
    for state, slide_id in enumerate((*CLONES, SOURCE), start=1):
        title_id = f"{slide_id}_i{TITLE_ELEMENT}"
        body_id = f"{slide_id}_i{BODY_ELEMENT}"
        requests.append({"updateTextStyle": {
            "objectId": title_id,
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": TITLE_FONT, "unit": "PT"}},
            "fields": "fontFamily,fontSize",
        }})

        # Apply Arial to each complete paragraph first so Slides updates the
        # paragraph's bullet glyph style too. Then style the body in two
        # subranges. A single range covering the full paragraph also changes
        # the bullet glyph, even if its trailing newline is excluded.
        for start, text_end, full_end, indent_start, indent_first in PARAGRAPHS[:state]:
            requests.append(update_text(slide_id, start, full_end,
                                        family="Arial", size=BODY_FONT))
            split = start + 1
            requests.append(update_text(slide_id, start, split,
                                        family="Source Sans Pro", size=BODY_FONT))
            requests.append(update_text(slide_id, split, text_end,
                                        family="Source Sans Pro", size=BODY_FONT))
            requests.append({"updateParagraphStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": full_end},
                "style": {
                    "indentStart": {"magnitude": indent_start, "unit": "PT"},
                    "indentFirstLine": {"magnitude": indent_first, "unit": "PT"},
                },
                "fields": "indentStart,indentFirstLine",
            }})

        # Reapply emphasis after font-family updates; Slides can flatten bold
        # when a family is changed over mixed-format text.
        for start, end in BOLD_RANGES:
            requests.append({"updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {"bold": True},
                "fields": "bold",
            }})
        if state >= 6:
            for start, end in FINAL_BOLD_RANGES:
                requests.append({"updateTextStyle": {
                    "objectId": body_id,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                                  "endIndex": end},
                    "style": {"bold": True},
                    "fields": "bold",
                }})

        if state < len(PARAGRAPHS):
            trim_start = PARAGRAPHS[state][0]
            # Preserve the terminal paragraph newline; Slides rejects a range
            # that removes it. The resulting empty terminal paragraph can
            # inherit a bullet, so remove that marker explicitly.
            requests.append({"deleteText": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": trim_start,
                              "endIndex": PARAGRAPHS[-1][1]},
            }})
            requests.append({"deleteParagraphBullets": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": trim_start,
                              "endIndex": trim_start + 1},
            }})
    return requests


def bullet_font_requests(states: tuple[str, ...]) -> list[dict]:
    """Set bullets to Arial while keeping all visible body characters Source Sans Pro."""
    requests: list[dict] = []
    for state, slide_id in enumerate(states, start=1):
        body_id = f"{slide_id}_i{BODY_ELEMENT}"
        for start, text_end, full_end, _indent_start, _indent_first in PARAGRAPHS[:state]:
            requests.append(update_text(slide_id, start, full_end,
                                        family="Arial", size=BODY_FONT))
            split = start + 1
            # Neither subrange covers the complete paragraph, so the API
            # changes body characters without replacing the bullet style.
            requests.append(update_text(slide_id, start, split,
                                        family="Source Sans Pro", size=BODY_FONT))
            requests.append(update_text(slide_id, split, text_end,
                                        family="Source Sans Pro", size=BODY_FONT))
        for start, end in BOLD_RANGES:
            requests.append({"updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {"bold": True},
                "fields": "bold",
            }})
        if state >= 6:
            for start, end in FINAL_BOLD_RANGES:
                requests.append({"updateTextStyle": {
                    "objectId": body_id,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                                  "endIndex": end},
                    "style": {"bold": True},
                    "fields": "bold",
                }})
    return requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "reorder", "content",
        "bullet-font-test", "bullet-font"))
    args = parser.parse_args()
    requests = (duplicate_requests() if args.phase == "duplicate" else
                reorder_requests() if args.phase == "reorder" else
                content_requests() if args.phase == "content" else
                bullet_font_requests(CLONES[:1]) if args.phase == "bullet-font-test" else
                bullet_font_requests((*CLONES, SOURCE)))
    print(json.dumps({"presentationId": PRESENTATION_ID, "phase": args.phase,
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
