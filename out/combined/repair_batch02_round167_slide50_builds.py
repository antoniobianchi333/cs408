#!/usr/bin/env python3
"""Emit native Google Slides requests for Batch 2 outputs 340–347.

Input Space Keynote slide 55 / exact Fall PDF page 50 has eight ordered
``All at Once`` build chunks, each targeting a separate editable object. Keep
the unanimated page elements in every state and remove later build targets
from each successive duplicate. The original slide remains the final state.

This script emits request JSON only and makes no Drive calls. Read the live
presentation revision before each write. Verify the eight-state order, source
objects, editability, speaker notes, and a fresh Google PDF against the exact
Fall page and decoded Keynote build order.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p90"
OUTPUTS = tuple(range(340, 347))
SOURCE_ELEMENTS = tuple(f"p90_i{i}" for i in range(1573, 1588))
BUILD_TARGETS = (
    "p90_i1578",  # All Combinations Coverage box
    "p90_i1577",  # Pair-Wise Coverage box
    "p90_i1579",  # upper-left connector
    "p90_i1576",  # Each Choice Coverage box
    "p90_i1581",  # lower-left connector
    "p90_i1583",  # Base Choice Coverage box
    "p90_i1584",  # upper-right connector
    "p90_i1586",  # lower-right connector
)
INSERTION_INDEX = 148  # zero-based position of p90 before duplication

SYMBOL_IMAGES = {
    # AppleSymbols encodes these four subset glyphs with individual visual
    # orientations. Google substitutes a horizontal Arial glyph on import.
    # The exact PDF glyph is therefore retained as a small transparent image;
    # all surrounding labels, boxes, and connectors stay editable.
    "1580": "symbol-1580.png",  # upper-left
    "1582": "symbol-1582.png",  # upper-right
    "1585": "symbol-1585.png",  # lower-left
    "1587": "symbol-1587.png",  # lower-right
}

SYMBOLS = {
    "1580": (380, 462, 42, 60),
    "1582": (672, 468, 70, 42),
    "1585": (382, 619, 42, 62),
    "1587": (660, 614, 42, 62),
}
CONNECTORS = {
    # The PPTX import lost these simple curved arrows. Recreate them as native
    # curved connector lines, ordered with the Keynote build that reveals them.
    "1579": (380, 440, 52, 86, 3),
    "1581": (360, 590, 60, 88, 5),
    "1584": (650, 440, 86, 86, 7),
    "1586": (650, 590, 60, 88, 8),
}


def state_ids(output: int) -> dict[str, str]:
    return {source_id: f"r167o{output}i{source_id.rsplit('i', 1)[1]}" for source_id in SOURCE_ELEMENTS}


def build_duplicate_requests() -> list[dict]:
    return [
        {
            "duplicateObject": {
                "objectId": SOURCE_SLIDE,
                "objectIds": {
                    SOURCE_SLIDE: f"r167o{output}",
                    **state_ids(output),
                },
            }
        }
        for output in OUTPUTS
    ]


def build_state_requests() -> list[dict]:
    requests: list[dict] = []
    for state_number, output in enumerate(OUTPUTS, start=1):
        mapped = state_ids(output)
        for target in BUILD_TARGETS[state_number:]:
            requests.append({"deleteObject": {"objectId": mapped[target]}})
    return requests


def build_reorder_requests(insertion_index: int = INSERTION_INDEX) -> list[dict]:
    # Repeated duplicateObject calls place later copies closer to the source.
    # Move the outputs one at a time, in target order, before the original p90.
    return [
        {
            "updateSlidesPosition": {
                "slideObjectIds": [f"r167o{output}"],
                "insertionIndex": insertion_index + offset,
            }
        }
        for offset, output in enumerate(OUTPUTS)
    ]


def emu(value: float) -> int:
    return round(value * 12_700)


def text_box_repair_requests(slide_id: str, suffix: str = "") -> list[dict]:
    requests: list[dict] = []
    for element_num, (x, y, width, height) in SYMBOLS.items():
        object_id = f"{slide_id}_i{element_num}"
        if suffix:
            object_id = f"r167o{suffix}i{element_num}"
        requests.extend(
            [
                {
                    "deleteText": {
                        "objectId": object_id,
                        "textRange": {
                            "type": "FIXED_RANGE",
                            "startIndex": 0,
                            "endIndex": 2,
                        },
                    }
                },
                {
                    "updateTextStyle": {
                        "objectId": object_id,
                        "textRange": {"type": "ALL"},
                        "style": {
                            "weightedFontFamily": {"fontFamily": "Arial", "weight": 400},
                            "fontSize": {"magnitude": 40, "unit": "PT"},
                        },
                        "fields": "weightedFontFamily,fontSize",
                    }
                },
                {
                    "updateParagraphStyle": {
                        "objectId": object_id,
                        "textRange": {"type": "ALL"},
                        "style": {
                            "alignment": "CENTER",
                            "indentStart": {"magnitude": 0, "unit": "PT"},
                            "indentFirstLine": {"magnitude": 0, "unit": "PT"},
                            "indentEnd": {"magnitude": 0, "unit": "PT"},
                            "spaceAbove": {"magnitude": 0, "unit": "PT"},
                            "spaceBelow": {"magnitude": 0, "unit": "PT"},
                        },
                        "fields": "alignment,indentStart,indentFirstLine,indentEnd,spaceAbove,spaceBelow",
                    }
                },
                {
                    "updateShapeProperties": {
                        "objectId": object_id,
                        "shapeProperties": {"contentAlignment": "MIDDLE"},
                        "fields": "contentAlignment",
                    }
                },
                {
                    "updatePageElementTransform": {
                        "objectId": object_id,
                        "transform": {
                            "scaleX": emu(width) / 3_000_000,
                            "scaleY": emu(height) / 3_000_000,
                            "translateX": emu(x),
                            "translateY": emu(y),
                            "unit": "EMU",
                        },
                        "applyMode": "ABSOLUTE",
                    }
                },
            ]
        )
    return requests


def curved_line_requests(slide_id: str, suffix: str, number: int, x: float, y: float,
                         width: float, height: float) -> list[dict]:
    suffix = suffix or "347"
    object_id = f"r167o{suffix}curve{number}"
    if slide_id == SOURCE_SLIDE and number == 1:
        # This is the one native CURVED connector test already created on p90.
        return []
    return [
        {
            "createLine": {
                "objectId": object_id,
                "category": "CURVED",
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "width": {"magnitude": emu(width), "unit": "EMU"},
                        "height": {"magnitude": emu(height), "unit": "EMU"},
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": emu(x),
                        "translateY": emu(y),
                        "unit": "EMU",
                    },
                },
            }
        },
        {
            "updateLineProperties": {
                "objectId": object_id,
                "lineProperties": {
                    "lineFill": {"solidFill": {"color": {"rgbColor": {}}}},
                    "weight": {"magnitude": emu(3), "unit": "EMU"},
                    "startArrow": "NONE",
                    "endArrow": "FILL_ARROW",
                },
                "fields": "lineFill,weight,startArrow,endArrow",
            }
        },
        {
            "updatePageElementsZOrder": {
                "pageElementObjectIds": [object_id],
                "operation": "SEND_TO_BACK",
            }
        },
    ]


def build_diagram_requests(outputs: tuple[int, ...] | None = None) -> list[dict]:
    requests: list[dict] = []
    selected = outputs if outputs is not None else (*OUTPUTS, 347)
    slides = [
        (SOURCE_SLIDE, "") if output == 347 else (f"r167o{output}", str(output))
        for output in selected
    ]
    for slide_id, suffix in slides:
        requests.extend(text_box_repair_requests(slide_id, suffix))
        state_number = int(suffix) - 339 if suffix else 8
        for element_num, (x, y, width, height, build_order) in CONNECTORS.items():
            if build_order > state_number:
                continue
            old_id = f"r167o{suffix}i{element_num}" if suffix else f"p90_i{element_num}"
            if not (slide_id == SOURCE_SLIDE and element_num == 1579):
                requests.append({"deleteObject": {"objectId": old_id}})
            line_number = ("1579", "1581", "1584", "1586").index(element_num) + 1
            requests.extend(
                curved_line_requests(slide_id, suffix, line_number, x, y, width, height)
            )
    return requests


def build_symbol_requests(
    assets_dir: Path, outputs: tuple[int, ...] | None = None
) -> tuple[list[dict], list[str]]:
    requests: list[dict] = []
    image_uris: list[str] = []
    selected = outputs if outputs is not None else (*OUTPUTS, 347)
    slides = [
        (SOURCE_SLIDE, "") if output == 347 else (f"r167o{output}", str(output))
        for output in selected
    ]
    path = (assets_dir / "symbol-group.png").resolve()
    if not path.is_file():
        raise FileNotFoundError(f"missing source glyph group image: {path}")
    bounds = {
        "1580": (384.707900, 462.782299, 418.515303, 521.470300),
        "1582": (677.352380, 472.684828, 736.040379, 507.141000),
        "1585": (386.469974, 621.820400, 419.191500, 680.508401),
        "1587": (663.734900, 617.088399, 697.542303, 675.776400),
    }
    pad = 1.5
    x0 = min(v[0] for v in bounds.values()) - pad
    y0 = min(v[1] for v in bounds.values()) - pad
    x1 = max(v[2] for v in bounds.values()) + pad
    y1 = max(v[3] for v in bounds.values()) + pad
    for slide_id, suffix in slides:
        for symbol_number, asset_name in SYMBOL_IMAGES.items():
            old_id = f"p90_i{symbol_number}" if not suffix else f"r167o{suffix}i{symbol_number}"
            requests.append({"deleteObject": {"objectId": old_id}})
        image_id = f"r167o{suffix or '347'}symbolGroup"
        requests.append(
            {
                "createImage": {
                    "objectId": image_id,
                    "url": str(path),
                    "elementProperties": {
                        "pageObjectId": slide_id,
                        "size": {
                            "width": {"magnitude": emu(x1 - x0), "unit": "EMU"},
                            "height": {"magnitude": emu(y1 - y0), "unit": "EMU"},
                        },
                        "transform": {
                            "scaleX": 1,
                            "scaleY": 1,
                            "translateX": emu(x0),
                            "translateY": emu(y0),
                            "unit": "EMU",
                        },
                    },
                }
            }
        )
        image_uris.append(str(path))
    return requests, image_uris


def build_typography_requests(outputs: tuple[int, ...] | None = None) -> list[dict]:
    """Restore source fonts and measured editable bullet markers on each state."""
    selected = outputs if outputs is not None else (*OUTPUTS, 347)
    requests: list[dict] = []
    emu_per_pt = 12_700
    bullet_diameter = emu(9)
    bullet_centers = ((85.3, 188.7582), (85.3, 323.7582))
    for output in selected:
        slide_id = SOURCE_SLIDE if output == 347 else f"r167o{output}"
        suffix = "347" if output == 347 else str(output)
        state_number = output - 339
        element_id = lambda number: f"{slide_id}_i{number}" if output == 347 else f"{slide_id}i{number}"
        title_id = element_id(1573)
        body_id = element_id(1574)
        for object_id in (title_id, body_id):
            requests.append(
                {
                    "updateTextStyle": {
                        "objectId": object_id,
                        "textRange": {"type": "ALL"},
                        "style": {
                            "weightedFontFamily": {
                                "fontFamily": "Source Sans Pro",
                                "weight": 400,
                            }
                        },
                        "fields": "weightedFontFamily",
                    }
                }
            )
        labels = [("1578", 1), ("1577", 2), ("1576", 4), ("1583", 6)]
        for element_number, first_state in labels:
            if state_number < first_state:
                continue
            requests.append(
                {
                    "updateTextStyle": {
                        "objectId": element_id(element_number),
                        "textRange": {"type": "ALL"},
                        "style": {
                            "weightedFontFamily": {
                                "fontFamily": "Bebas Neue",
                                "weight": 400,
                            }
                        },
                        "fields": "weightedFontFamily",
                    }
                }
            )
        requests.extend(
            [
                {
                    "deleteParagraphBullets": {
                        "objectId": body_id,
                        "textRange": {"type": "ALL"},
                    }
                },
                {
                    "updateParagraphStyle": {
                        "objectId": body_id,
                        "textRange": {"type": "ALL"},
                        "style": {
                            "indentStart": {"magnitude": 28, "unit": "PT"},
                            "indentFirstLine": {"magnitude": 28, "unit": "PT"},
                        },
                        "fields": "indentStart,indentFirstLine",
                    }
                },
            ]
        )
        for index, (center_x, center_y) in enumerate(bullet_centers, start=1):
            object_id = f"r167o{suffix}bullet{index}"
            requests.append(
                {
                    "createShape": {
                        "objectId": object_id,
                        "shapeType": "ELLIPSE",
                        "elementProperties": {
                            "pageObjectId": slide_id,
                            "size": {
                                "width": {"magnitude": bullet_diameter, "unit": "EMU"},
                                "height": {"magnitude": bullet_diameter, "unit": "EMU"},
                            },
                            "transform": {
                                "scaleX": 1,
                                "scaleY": 1,
                                "translateX": round(center_x * emu_per_pt - bullet_diameter / 2),
                                "translateY": round(center_y * emu_per_pt - bullet_diameter / 2),
                                "unit": "EMU",
                            },
                        },
                    }
                }
            )
            requests.append(
                {
                    "updateShapeProperties": {
                        "objectId": object_id,
                        "shapeProperties": {
                            "shapeBackgroundFill": {
                                "solidFill": {
                                    "color": {"rgbColor": {"red": 0, "green": 0, "blue": 0}}
                                }
                            },
                            "outline": {"propertyState": "NOT_RENDERED"},
                        },
                        "fields": "shapeBackgroundFill,outline",
                    }
                }
            )
    return requests


def build_emphasis_requests(outputs: tuple[int, ...] | None = None) -> list[dict]:
    """Restore the two Source Sans Pro bold spans after changing font families."""
    selected = outputs if outputs is not None else (*OUTPUTS, 347)
    requests: list[dict] = []
    for output in selected:
        body_id = f"p90_i1574" if output == 347 else f"r167o{output}i1574"
        for start, end in ((29, 37), (144, 149)):
            requests.append(
                {
                    "updateTextStyle": {
                        "objectId": body_id,
                        "textRange": {
                            "type": "FIXED_RANGE",
                            "startIndex": start,
                            "endIndex": end,
                        },
                        "style": {
                            "bold": True,
                            "weightedFontFamily": {
                                "fontFamily": "Source Sans Pro",
                                "weight": 700,
                            },
                        },
                        "fields": "bold,weightedFontFamily",
                    }
                }
            )
    return requests


def build_source_fit_requests(outputs: tuple[int, ...] | None = None) -> list[dict]:
    """Match exact source label weight and its two manual first-bullet wraps."""
    selected = outputs if outputs is not None else (*OUTPUTS, 347)
    requests: list[dict] = []
    label_events = (("1578", 1), ("1577", 2), ("1576", 4), ("1583", 6))
    for output in selected:
        slide_id = "p90" if output == 347 else f"r167o{output}"
        element_id = lambda number: f"{slide_id}_i{number}" if output == 347 else f"{slide_id}i{number}"
        state_number = output - 339
        for number, first_state in label_events:
            if state_number < first_state:
                continue
            requests.append(
                {
                    "updateTextStyle": {
                        "objectId": element_id(number),
                        "textRange": {"type": "ALL"},
                        "style": {
                            "bold": True,
                            "weightedFontFamily": {
                                "fontFamily": "Source Sans Pro",
                                "weight": 700,
                            },
                        },
                        "fields": "bold,weightedFontFamily",
                    }
                }
            )
        body_id = element_id(1574)
        # The exact Fall PDF has intentional line breaks after the last "if"
        # and after the first bullet's C1. Insert from right to left so the
        # native indices remain stable and the text stays editable.
        requests.extend(
            [
                {"insertText": {"objectId": body_id, "insertionIndex": 106, "text": "\n"}},
                {"insertText": {"objectId": body_id, "insertionIndex": 55, "text": "\n"}},
            ]
        )
    return requests


def build_newline_space_cleanup_requests(outputs: tuple[int, ...] | None = None) -> list[dict]:
    """Remove source spaces that followed the two inserted manual line breaks."""
    selected = outputs if outputs is not None else (*OUTPUTS, 347)
    requests: list[dict] = []
    for output in selected:
        body_id = "p90_i1574" if output == 347 else f"r167o{output}i1574"
        for start, end in ((108, 109), (56, 57)):
            requests.append(
                {
                    "deleteText": {
                        "objectId": body_id,
                        "textRange": {
                            "type": "FIXED_RANGE",
                            "startIndex": start,
                            "endIndex": end,
                        },
                    }
                }
            )
    return requests


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--phase", choices=("duplicate", "states", "reorder", "diagram", "symbols", "typography", "emphasis", "fit", "spaces"), required=True
    )
    parser.add_argument("--insertion-index", type=int, default=INSERTION_INDEX)
    parser.add_argument(
        "--outputs",
        help="Comma-separated output rows to repair in diagram phase (340–347)",
    )
    parser.add_argument("--assets-dir", type=Path, help="Directory with exact PDF glyph PNGs")
    args = parser.parse_args()
    selected_outputs = tuple(int(x) for x in args.outputs.split(",")) if args.outputs else None
    if args.phase == "symbols" and args.assets_dir is None:
        parser.error("--assets-dir is required for the symbols phase")
    builders = {
        "duplicate": build_duplicate_requests,
        "states": build_state_requests,
        "reorder": lambda: build_reorder_requests(args.insertion_index),
        "diagram": lambda: build_diagram_requests(selected_outputs),
        "symbols": lambda: build_symbol_requests(args.assets_dir, selected_outputs),
        "typography": lambda: build_typography_requests(selected_outputs),
        "emphasis": lambda: build_emphasis_requests(selected_outputs),
        "fit": lambda: build_source_fit_requests(selected_outputs),
        "spaces": lambda: build_newline_space_cleanup_requests(selected_outputs),
    }
    if args.phase == "symbols":
        requests, image_uris = builders[args.phase]()
        payload = {"presentationId": PRESENTATION_ID, "phase": args.phase, "requests": requests, "image_uris": image_uris}
    else:
        payload = {"presentationId": PRESENTATION_ID, "phase": args.phase, "requests": builders[args.phase]()}
    print(
        json.dumps(
            payload,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
