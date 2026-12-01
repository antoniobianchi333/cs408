#!/usr/bin/env python3
"""Emit native Google Slides repairs for Batch 2 output 321 and its build states.

Output 321 is Keynote slide 52 / Fall PDF page 47. Its seven ordered
``By Paragraph`` chunks become seven cumulative, animation-free slides.
First repair the full native source slide, then duplicate it six times, trim
each duplicate after its retained paragraph, remove later-state ellipse
markers, and move the original complete state after the six duplicates.

The content remains editable. Source Sans Pro is restored on title, body, and
citation. Native imported list bullets are replaced with editable 9 pt ellipse
markers measured from the exact Fall PDF page 47. Explicit paragraph indents
keep text starts at the source coordinates after ``deleteParagraphBullets``.
This file emits request JSON only; it does not call Google APIs.

Read the live WIP revision before each write, apply one phase, then read back
native order and objects. Re-export the Google PDF after the completed repair
set and compare pages 130–136 with exact Fall PDF page 47 and decoded Keynote
chunk order. Keep all 9 pt speaker-note runs.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p87"
SOURCE_ELEMENTS = {
    "title": "p87_i1563",
    "body": "p87_i1564",
    "line": "p87_i1565",
    "citation": "p87_i1566",
}

OUTPUT_SLIDES = {
    output: {
        "slide": f"r164o{output}",
        "title": f"r164o{output}title",
        "body": f"r164o{output}body",
        "line": f"r164o{output}line",
        "citation": f"r164o{output}citation",
    }
    for output in range(321, 327)
}

PARAGRAPH_ENDS = (87, 127, 180, 195, 252, 299, 348)
# Google Slides protects the final paragraph newline. The text's last valid
# deletion endpoint is one character before the source package's end index.
TEXT_DELETE_END = 347
PARAGRAPH_RANGES = (
    (0, 87, 3.0),
    (87, 127, 3.0),
    (127, 180, 19.0),
    (180, 195, 19.0),
    (195, 252, 51.0),
    (252, 299, 51.0),
    (299, 348, 51.0),
)
VISUAL_INDENTS = (21.2453, 21.2453, 37.2453, 37.2453, 69.2453, 69.2453, 69.2453)
BODY_TRANSLATE_Y = 2_512_931
# “Constraints” wraps to two lines in the exact source, so “Weights” follows
# one ordinary 45 pt line interval; there is no extra paragraph gap here.
WEIGHTS_SPACE_ABOVE = 0

# Pixel centers measured on exact Fall PDF page 47 at 150 dpi.
EMU_PER_PIXEL = 6_096
BULLET_DIAMETER = 114_300  # 9 pt
BULLET_CENTERS_PX = (
    (176.6, 486.8),
    (176.6, 695.8),
    (218.6, 809.8),
    (218.6, 924.8),
    (276.6, 1018.8),
    (276.6, 1205.8),
    (276.6, 1299.8),
)


def _marker_id(slide_id: str, index: int) -> str:
    return f"b2r164_{slide_id}_b{index}"


def _font_request(object_id: str) -> dict:
    return {
        "updateTextStyle": {
            "objectId": object_id,
            "textRange": {"type": "ALL"},
            "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400}},
            "fields": "weightedFontFamily",
        }
    }


def _paragraph_indent_request(start: int, end: int, indent: float) -> dict:
    return {
        "updateParagraphStyle": {
            "objectId": SOURCE_ELEMENTS["body"],
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": {
                "indentStart": {"magnitude": indent, "unit": "PT"},
                "indentFirstLine": {"magnitude": indent, "unit": "PT"},
            },
            "fields": "indentStart,indentFirstLine",
        }
    }


def _create_marker(slide_id: str, index: int, center: tuple[float, float]) -> list[dict]:
    x, y = center
    object_id = _marker_id(slide_id, index)
    return [
        {
            "createShape": {
                "objectId": object_id,
                "shapeType": "ELLIPSE",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "width": {"magnitude": BULLET_DIAMETER, "unit": "EMU"},
                        "height": {"magnitude": BULLET_DIAMETER, "unit": "EMU"},
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": round(x * EMU_PER_PIXEL - BULLET_DIAMETER / 2),
                        "translateY": round(y * EMU_PER_PIXEL - BULLET_DIAMETER / 2),
                        "unit": "EMU",
                    },
                },
            }
        },
        {
            "updateShapeProperties": {
                "objectId": object_id,
                "shapeProperties": {
                    "shapeBackgroundFill": {
                        "solidFill": {"color": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}}
                    },
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill,outline",
            }
        },
    ]


def build_source_repair_requests() -> list[dict]:
    requests = [
        _font_request(SOURCE_ELEMENTS[name])
        for name in ("title", "body", "citation")
    ]
    requests.append(
        {
            "deleteParagraphBullets": {
                "objectId": SOURCE_ELEMENTS["body"],
                "textRange": {"type": "ALL"},
            }
        }
    )
    requests.extend(_paragraph_indent_request(start, end, indent) for start, end, indent in PARAGRAPH_RANGES)
    for index, center in enumerate(BULLET_CENTERS_PX, start=1):
        requests.extend(_create_marker(SOURCE_SLIDE, index, center))
    return requests


def _ids_for(slide_id: str, output: int | None = None) -> dict[str, str]:
    if slide_id == SOURCE_SLIDE:
        elements = dict(SOURCE_ELEMENTS)
    else:
        assert output is not None
        elements = {k: v for k, v in OUTPUT_SLIDES[output].items() if k != "slide"}
    for index in range(1, 8):
        elements[f"marker{index}"] = _marker_id(slide_id, index)
    return {"slide": slide_id, **elements}


def build_duplicate_requests() -> list[dict]:
    requests: list[dict] = []
    source = SOURCE_SLIDE
    source_output: int | None = None
    for output in range(321, 327):
        dest = OUTPUT_SLIDES[output]
        old_ids = _ids_for(source, source_output)
        new_ids = _ids_for(dest["slide"], output)
        requests.append(
            {
                "duplicateObject": {
                    "objectId": source,
                    "objectIds": {old_ids[k]: new_ids[k] for k in old_ids},
                }
            }
        )
        source = dest["slide"]
        source_output = output
    return requests


def build_state_content_requests() -> list[dict]:
    requests: list[dict] = []
    for output in range(321, 327):
        state_count = output - 320
        ids = OUTPUT_SLIDES[output]
        requests.append(
            {
                "deleteText": {
                    "objectId": ids["body"],
                    "textRange": {
                        "type": "FIXED_RANGE",
                        "startIndex": PARAGRAPH_ENDS[state_count - 1],
                        "endIndex": TEXT_DELETE_END,
                    },
                }
            }
        )
        for marker_index in range(state_count + 1, 8):
            requests.append({"deleteObject": {"objectId": _marker_id(ids["slide"], marker_index)}})
    return requests


def build_reorder_request(insertion_index: int) -> list[dict]:
    if insertion_index < 0:
        raise ValueError("insertion index must be nonnegative")
    return [{"updateSlidesPosition": {"slideObjectIds": [SOURCE_SLIDE], "insertionIndex": insertion_index}}]


def build_visual_fix_requests() -> list[dict]:
    """Restore source text size, emphasis, measured insets, and paragraph rhythm."""
    state_counts = {output: output - 320 for output in OUTPUT_SLIDES}
    bodies = {
        output: OUTPUT_SLIDES[output]["body"]
        for output in OUTPUT_SLIDES
    }
    bodies[327] = SOURCE_ELEMENTS["body"]
    state_counts[327] = 7
    requests: list[dict] = []
    for output, body_id in bodies.items():
        state_count = state_counts[output]
        requests.append({
            "updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "ALL"},
                "style": {
                    "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
                    "fontSize": {"magnitude": 36, "unit": "PT"},
                },
                "fields": "weightedFontFamily,fontSize",
            }
        })
        requests.append({
            "updateParagraphStyle": {
                "objectId": body_id,
                "textRange": {"type": "ALL"},
                "style": {"lineSpacing": 104.1667},
                "fields": "lineSpacing",
            }
        })
        for index, (start, end, _old_indent) in enumerate(PARAGRAPH_RANGES[:state_count]):
            style = {
                "indentStart": {"magnitude": VISUAL_INDENTS[index], "unit": "PT"},
                "indentFirstLine": {"magnitude": VISUAL_INDENTS[index], "unit": "PT"},
            }
            fields = "indentStart,indentFirstLine"
            if index == 5:
                style["spaceAbove"] = {"magnitude": WEIGHTS_SPACE_ABOVE, "unit": "PT"}
                fields += ",spaceAbove"
            requests.append({
                "updateParagraphStyle": {
                    "objectId": body_id,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                    "style": style,
                    "fields": fields,
                }
            })
        requests.append({
            "updateTextStyle": {
                "objectId": body_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 52, "endIndex": 86},
                "style": {"bold": True},
                "fields": "bold",
            }
        })
        if state_count >= 2:
            requests.append({
                "updateTextStyle": {
                    "objectId": body_id,
                    "textRange": {"type": "FIXED_RANGE", "startIndex": 106, "endIndex": 116},
                    "style": {"bold": True},
                    "fields": "bold",
                }
            })
        requests.append({
            "updatePageElementTransform": {
                "objectId": body_id,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 3.69996,
                    "scaleY": 2.0955600000000003,
                    "translateX": 952560,
                    "translateY": BODY_TRANSLATE_Y,
                    "unit": "EMU",
                },
            }
        })
    return requests


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("source-repair", "duplicate", "states", "reorder", "visual-fix"), default="source-repair")
    parser.add_argument("--insertion-index", type=int)
    args = parser.parse_args()
    if args.phase == "source-repair":
        payload = build_source_repair_requests()
    elif args.phase == "duplicate":
        payload = build_duplicate_requests()
    elif args.phase == "states":
        payload = build_state_content_requests()
    elif args.phase == "reorder":
        if args.insertion_index is None:
            parser.error("--insertion-index is required for --phase reorder")
        payload = build_reorder_request(args.insertion_index)
    else:
        payload = build_visual_fix_requests()
    print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
