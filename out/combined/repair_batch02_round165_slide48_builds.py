#!/usr/bin/env python3
"""Emit native Google Slides repairs for Batch 2 output 328 and its builds.

Output 328 is Keynote slide 53 / Fall PDF page 48. Its seven ordered
``By Paragraph`` chunks become seven cumulative static slides. The original
slide is retained as the complete state; six editable copies are trimmed to
their visible paragraph and moved before it.

The title/body text and source underline remain editable. Imported paragraph
bullets are replaced by separate 9 pt editable ellipse markers measured from
the exact Fall PDF. The missing inline equation object is removed from the
imported text and rebuilt as editable text shapes on the final state.

This file emits request JSON only; it does not call Google APIs. Re-read the
live WIP revision before each write. After the structural phases, compare the
fresh Google PDF pages 137–143 with exact Fall PDF page 48 and decoded Keynote
build order. Preserve 9 pt notes on every state.
"""

from __future__ import annotations

import argparse
import json


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p88"
SOURCE_ELEMENTS = {"title": "p88_i1567", "body": "p88_i1568", "line": "p88_i1569"}
OUTPUT_SLIDES = {
    output: {
        "slide": f"r165o{output}",
        "title": f"r165o{output}title",
        "body": f"r165o{output}body",
        "line": f"r165o{output}line",
    }
    for output in range(328, 334)
}

# Paragraph ends are zero-based, exclusive offsets in the imported text.
# The final endpoint includes the protected paragraph newline.
PARAGRAPH_ENDS = (28, 147, 267, 326, 353, 417, 436)
PLACEHOLDER_DELETE = (434, 435)  # remove only the U+FFFC object placeholder
TEXT_DELETE_END = 434  # leave the terminal newline after removing the placeholder
VISIBLE_INDENTS = (21.2453, 37.2453, 37.2453, 21.2453, 37.2453, 37.2453, 21.2453)

# The exact source PDF is 1024 x 768 pt. These are the centers of the seven
# bullet glyph boxes measured by pdftotext -bbox-layout at 150 dpi.
EMU_PER_PIXEL = 6_096
BULLET_DIAMETER = 114_300  # 9 pt
BULLET_CENTERS_PX = (
    (179.3127, 392.7462),
    (219.2289, 486.4962),
    (219.2289, 767.7462),
    (177.5622, 955.2462),
    (219.2289, 1_049.0),
    (219.2289, 1_142.7462),
    (177.5622, 1_345.0524),
)

# The imported body already contains the inline object placeholder. The
# formula components are generated only on the original final state after the
# six copies are made, so earlier states stay formula-free.
FORMULA_OBJECTS = {
    "left": "r165o334_formula_left",
    "sigma": "r165o334_formula_sigma",
    "upper": "r165o334_formula_upper",
    "lower_i": "r165o334_formula_lower_i",
    "lower_eq0": "r165o334_formula_lower_eq0",
    "right_bar_left": "r165o334_formula_right_bar_left",
    "right_b": "r165o334_formula_right_b",
    "right_i": "r165o334_formula_right_i",
    "right_bar_right": "r165o334_formula_right_bar_right",
    "right_tail": "r165o334_formula_right_tail",
}
PRIOR_TITLE_IDS = tuple(f"r164o{output}title" for output in range(321, 327)) + ("p87_i1563",)


def _marker_id(slide_id: str, index: int) -> str:
    return f"b2r165_{slide_id}_b{index}"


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
        {
            "updateTextStyle": {
                "objectId": SOURCE_ELEMENTS[name],
                "textRange": {"type": "ALL"},
                "style": {
                    "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
                    "fontSize": {"magnitude": 67 if name == "title" else 36, "unit": "PT"},
                },
                "fields": "weightedFontFamily,fontSize",
            }
        }
        for name in ("title", "body")
    ]
    requests.extend(
        [
            {
                "deleteParagraphBullets": {
                    "objectId": SOURCE_ELEMENTS["body"],
                    "textRange": {"type": "ALL"},
                }
            },
            {
                "deleteText": {
                    "objectId": SOURCE_ELEMENTS["body"],
                    "textRange": {
                        "type": "FIXED_RANGE",
                        "startIndex": PLACEHOLDER_DELETE[0],
                        "endIndex": PLACEHOLDER_DELETE[1],
                    },
                }
            },
        ]
    )
    for i, center in enumerate(BULLET_CENTERS_PX, 1):
        requests.extend(_create_marker(SOURCE_SLIDE, i, center))
    return requests


def _ids_for(slide_id: str, output: int | None = None) -> dict[str, str]:
    if slide_id == SOURCE_SLIDE:
        elements = dict(SOURCE_ELEMENTS)
    else:
        assert output is not None
        elements = {k: v for k, v in OUTPUT_SLIDES[output].items() if k != "slide"}
    for i in range(1, 8):
        elements[f"marker{i}"] = _marker_id(slide_id, i)
    return {"slide": slide_id, **elements}


def build_duplicate_requests() -> list[dict]:
    requests = []
    old_ids = _ids_for(SOURCE_SLIDE)
    for output, dest in OUTPUT_SLIDES.items():
        new_ids = _ids_for(dest["slide"], output)
        requests.append(
            {
                "duplicateObject": {
                    "objectId": SOURCE_SLIDE,
                    "objectIds": {old_ids[k]: new_ids[k] for k in old_ids},
                }
            }
        )
    return requests


def build_state_content_requests() -> list[dict]:
    requests = []
    for output, ids in OUTPUT_SLIDES.items():
        state_count = output - 327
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
        for i in range(state_count + 1, 8):
            requests.append({"deleteObject": {"objectId": _marker_id(ids["slide"], i)}})
    return requests


def build_reorder_request(insertion_index: int) -> list[dict]:
    if insertion_index < 0:
        raise ValueError("insertion index must be nonnegative")
    return [
        {
            "updateSlidesPosition": {
                "slideObjectIds": [v["slide"] for v in OUTPUT_SLIDES.values()],
                "insertionIndex": insertion_index,
            }
        }
    ]


def _paragraph_indent(body_id: str, start: int, end: int, indent: float) -> dict:
    return {
        "updateParagraphStyle": {
            "objectId": body_id,
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": {"indentStart": {"magnitude": indent, "unit": "PT"}, "indentFirstLine": {"magnitude": indent, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }
    }


def build_visual_fix_requests() -> list[dict]:
    requests = []
    bodies = {output: ids["body"] for output, ids in OUTPUT_SLIDES.items()}
    titles = {output: ids["title"] for output, ids in OUTPUT_SLIDES.items()}
    bodies[334] = SOURCE_ELEMENTS["body"]
    titles[334] = SOURCE_ELEMENTS["title"]
    for output in range(328, 335):
        body_id = bodies[output]
        state_count = 7 if output == 334 else output - 327
        requests.extend(
            [
                {
                    "updateTextStyle": {
                        "objectId": body_id,
                        "textRange": {"type": "ALL"},
                        "style": {
                            "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
                            "fontSize": {"magnitude": 36, "unit": "PT"},
                        },
                        "fields": "weightedFontFamily,fontSize",
                    }
                },
                {
                    "updateParagraphStyle": {
                        "objectId": body_id,
                        "textRange": {"type": "ALL"},
                        "style": {"lineSpacing": 104.1667},
                        "fields": "lineSpacing",
                    }
                },
            ]
        )
        visible_ends = PARAGRAPH_ENDS[:state_count]
        if output == 334:
            visible_ends = (*visible_ends[:-1], 435)
        start = 0
        for end, indent in zip(visible_ends, VISIBLE_INDENTS[:state_count]):
            requests.append(_paragraph_indent(body_id, start, end, indent))
            start = end
        for start_bold, end_bold in ((0, 27), (37, 54), (81, 90), (291, 309), (330, 340)):
            if end_bold <= visible_ends[-1]:
                requests.append(
                    {
                        "updateTextStyle": {
                            "objectId": body_id,
                            "textRange": {"type": "FIXED_RANGE", "startIndex": start_bold, "endIndex": end_bold},
                            "style": {"bold": True},
                            "fields": "bold",
                        }
                    }
                )
        requests.append(
            {
                "updateTextStyle": {
                    "objectId": titles[output],
                    "textRange": {"type": "ALL"},
                    "style": {
                        "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
                        "fontSize": {"magnitude": 67, "unit": "PT"},
                    },
                    "fields": "weightedFontFamily,fontSize",
                }
            }
        )
        requests.append(
            {
                "updatePageElementTransform": {
                    "objectId": titles[output],
                    "applyMode": "ABSOLUTE",
                    "transform": {
                        "scaleX": 3.69996,
                        "scaleY": 0.71964,
                        "translateX": 952560,
                        "translateY": 49_716,
                        "unit": "EMU",
                    },
                }
            }
        )
    return requests


def build_prior_title_fix_requests() -> list[dict]:
    """Move the seven Round 164 title boxes up to the exact Fall PDF position."""
    return [
        {
            "updatePageElementTransform": {
                "objectId": object_id,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 3.69996,
                    "scaleY": 0.71964,
                    "translateX": 952560,
                    "translateY": 49_716,
                    "unit": "EMU",
                },
            }
        }
        for object_id in PRIOR_TITLE_IDS
    ]


def build_content_geometry_fix_requests() -> list[dict]:
    """Widen page-48 text, restore its final paragraph gap, and fit math runs."""
    requests = []
    body_ids = [OUTPUT_SLIDES[output]["body"] for output in OUTPUT_SLIDES]
    body_ids.append(SOURCE_ELEMENTS["body"])
    for body_id in body_ids:
        requests.append(
            {
                "updatePageElementTransform": {
                    "objectId": body_id,
                    "applyMode": "ABSOLUTE",
                    "transform": {
                        "scaleX": 3.84,
                        "scaleY": 2.3566,
                        "translateX": 952560,
                        "translateY": 2061000,
                        "unit": "EMU",
                    },
                }
            }
        )
    requests.append(
        {
            "updateParagraphStyle": {
                "objectId": SOURCE_ELEMENTS["body"],
                "textRange": {"type": "FIXED_RANGE", "startIndex": 417, "endIndex": 435},
                "style": {"spaceAbove": {"magnitude": 26, "unit": "PT"}},
                "fields": "spaceAbove",
            }
        }
    )
    # Keep the text boxes centered on the source glyph groups while giving
    # multi-character runs enough width to remain on one line. The single
    # summation glyph is enlarged to match the source STIX display symbol.
    transforms = {
        "left": (0.422275, 0.2582, 333.0, 581.13),
        "sigma": (0.2244, 0.3344, 413.75, 577.47),
        "upper": (0.0889, 0.182, 429.52, 547.7),
        "lower_i": (0.0381, 0.1863, 423.37, 645.2),
        "lower_eq0": (0.3386667, 0.1863, 410.3, 637.28),
        "right_bar_left": (0.055, 0.2582, 473.29, 581.03),
        "right_b": (0.1058, 0.2582, 490.23, 581.13),
        "right_i": (0.0381, 0.1863, 518.03, 605.87),
        "right_bar_right": (0.055, 0.2582, 526.53, 581.03),
        "right_tail": (0.422275, 0.2582, 533.2, 581.13),
    }
    for name, (scale_x, scale_y, x_pt, y_pt) in transforms.items():
        requests.append(
            {
                "updatePageElementTransform": {
                    "objectId": FORMULA_OBJECTS[name],
                    "applyMode": "ABSOLUTE",
                    "transform": {
                        "scaleX": scale_x,
                        "scaleY": scale_y,
                        "translateX": round(x_pt * 12700),
                        "translateY": round(y_pt * 12700),
                        "unit": "EMU",
                    },
                }
            }
        )
    requests.append(
        {
            "updateTextStyle": {
                "objectId": FORMULA_OBJECTS["sigma"],
                "textRange": {"type": "ALL"},
                "style": {"fontSize": {"magnitude": 56, "unit": "PT"}},
                "fields": "fontSize",
            }
        }
    )
    requests.append(
        {
            "updateTextStyle": {
                "objectId": FORMULA_OBJECTS["lower_eq0"],
                "textRange": {"type": "ALL"},
                "style": {"fontSize": {"magnitude": 28.7, "unit": "PT"}},
                "fields": "fontSize",
            }
        }
    )
    return requests


def _text_shape_request(
    object_id: str,
    x_pt: float,
    y_pt: float,
    w_pt: float,
    h_pt: float,
    value: str,
    font_size: float,
    italic: bool = False,
    font_family: str = "STIX Two Math",
) -> list[dict]:
    page_id = SOURCE_SLIDE
    requests = [
        {
            "createShape": {
                "objectId": object_id,
                "shapeType": "TEXT_BOX",
                "elementProperties": {
                    "pageObjectId": page_id,
                    "size": {"width": {"magnitude": round(w_pt * 12700), "unit": "EMU"}, "height": {"magnitude": round(h_pt * 12700), "unit": "EMU"}},
                    "transform": {"scaleX": 1, "scaleY": 1, "translateX": round(x_pt * 12700), "translateY": round(y_pt * 12700), "unit": "EMU"},
                },
            }
        },
        {"insertText": {"objectId": object_id, "insertionIndex": 0, "text": value}},
        {
            "updateTextStyle": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "style": {"weightedFontFamily": {"fontFamily": font_family, "weight": 400}, "fontSize": {"magnitude": font_size, "unit": "PT"}, "italic": italic, "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}}},
                "fields": "weightedFontFamily,fontSize,italic,foregroundColor",
            }
        },
        {
            "updateParagraphStyle": {
                "objectId": object_id,
                "textRange": {"type": "ALL"},
                "style": {"alignment": "CENTER", "lineSpacing": 100, "indentStart": {"magnitude": 0, "unit": "PT"}, "indentFirstLine": {"magnitude": 0, "unit": "PT"}},
                "fields": "alignment,lineSpacing,indentStart,indentFirstLine",
            }
        },
    ]
    return requests


def build_equation_requests() -> list[dict]:
    # Page-48 source PDF text bboxes, converted from the 1.5x pdftohtml
    # coordinate space to slide points. Keep the equation as editable text.
    requests = []
    requests += _text_shape_request(FORMULA_OBJECTS["left"], 354.56, 595.8, 57, 61, "1 +", 40, font_family="STIX Two Text")
    requests += _text_shape_request(FORMULA_OBJECTS["sigma"], 420.5, 595.3, 53, 79, "∑", 40, font_family="STIX Two Math")
    requests += _text_shape_request(FORMULA_OBJECTS["upper"], 436.27, 560.1, 21, 43, "Q", 28.7, True, "STIX Two Text")
    requests += _text_shape_request(FORMULA_OBJECTS["lower_i"], 425.62, 657.6, 9, 44, "i", 28.7, True, "STIX Two Text")
    requests += _text_shape_request(FORMULA_OBJECTS["lower_eq0"], 433.3, 657.6, 35, 44, "=0", 40, font_family="STIX Two Text")
    requests += _text_shape_request(FORMULA_OBJECTS["right_bar_left"], 479.53, 595.7, 13, 61, "|", 40, font_family="STIX Two Math")
    requests += _text_shape_request(FORMULA_OBJECTS["right_b"], 496.98, 595.8, 25, 61, "B", 40, True, "STIX Two Text")
    requests += _text_shape_request(FORMULA_OBJECTS["right_i"], 520.28, 618.3, 9, 44, "i", 28.7, True, "STIX Two Text")
    requests += _text_shape_request(FORMULA_OBJECTS["right_bar_right"], 532.77, 595.7, 13, 61, "|", 40, font_family="STIX Two Math")
    requests += _text_shape_request(FORMULA_OBJECTS["right_tail"], 554.71, 595.8, 57, 61, "− 1", 40, font_family="STIX Two Text")
    return requests


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("source-repair", "duplicate", "states", "reorder", "visual-fix", "prior-title-fix", "equation", "content-geometry-fix"), default="source-repair")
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
    elif args.phase == "visual-fix":
        payload = build_visual_fix_requests()
    elif args.phase == "prior-title-fix":
        payload = build_prior_title_fix_requests()
    elif args.phase == "content-geometry-fix":
        payload = build_content_geometry_fix_requests()
    else:
        payload = build_equation_requests()
    print(json.dumps(payload, ensure_ascii=False, separators=(",", ":")))
