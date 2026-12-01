#!/usr/bin/env python3
"""Emit the native Google Slides repair for Batch 2 output 303.

Output 303 is Input Space Partitioning Fall PDF page 41 / Keynote slide 43,
currently WIP page 112 / native slide ``p81``. The source PDF uses a rotated
editable rectangle for the blue callout, while the imported native page had a
compressed parallelogram. This repair replaces that background with an
editable rectangle using the exact source PDF affine transform and colors,
keeps the white banner text editable at its matching angle, and widens table
column b6 by reducing unused width in b8 so ``>50, <100`` uses two lines.
Read the live object IDs and presentation revision before applying the guarded
requests. The final background sits immediately behind its editable text and
above the original code panel, as in the source composition.
"""

from __future__ import annotations

import argparse
import json


DEFAULT_SLIDE_ID = "p81"
DEFAULT_OLD_BANNER_ID = "p81_i1465"
DEFAULT_BANNER_TEXT_ID = "p81_i1466"
DEFAULT_TABLE_ID = "p81_i1462"
NEW_BANNER_ID = "r155_banner303"

# Google Slides 2D affine transform copied from the exact Fall PDF vector.
SOURCE_RECT_WIDTH_EMU = 8_174_662
SOURCE_RECT_HEIGHT_EMU = 2_413_000
SOURCE_RECT_TRANSFORM = {
    "scaleX": 0.984363,
    "shearX": 0.176154,
    "shearY": -0.176154,
    "scaleY": 0.984363,
    "translateX": 4_344_896,
    "translateY": 2_547_035,
    "unit": "EMU",
}

# Preserve the total table width and right edge while making ``<100`` fit.
TABLE_COLUMN_WIDTHS_EMU = {
    6: 1_087_350,  # b6: 85.61 pt
    8: 1_166_875,  # b8: 91.88 pt
}

# Current editable white banner text transform, at the source's 10-degree tilt.
BANNER_TEXT_TRANSFORM = {
    "scaleX": 2.7385,
    "shearX": 0.1468,
    "shearY": -0.4829,
    "scaleY": 0.8328,
    "translateX": 4_555_557,
    "translateY": 2_631_757,
    "unit": "EMU",
}


def build_requests(
    slide_id: str = DEFAULT_SLIDE_ID,
    old_banner_id: str = DEFAULT_OLD_BANNER_ID,
    banner_text_id: str = DEFAULT_BANNER_TEXT_ID,
    table_id: str = DEFAULT_TABLE_ID,
    new_banner_id: str = NEW_BANNER_ID,
) -> list[dict]:
    requests: list[dict] = [
        {
            "updateTableColumnProperties": {
                "objectId": table_id,
                "columnIndices": [column_index],
                "tableColumnProperties": {
                    "columnWidth": {"magnitude": width, "unit": "EMU"}
                },
                "fields": "columnWidth",
            }
        }
        for column_index, width in TABLE_COLUMN_WIDTHS_EMU.items()
    ]
    requests.extend(
        [
            {
                "updatePageElementTransform": {
                    "objectId": banner_text_id,
                    "applyMode": "ABSOLUTE",
                    "transform": BANNER_TEXT_TRANSFORM,
                }
            },
            {
                "createShape": {
                    "objectId": new_banner_id,
                    "shapeType": "RECTANGLE",
                    "elementProperties": {
                        "pageObjectId": slide_id,
                        "size": {
                            "width": {
                                "magnitude": SOURCE_RECT_WIDTH_EMU,
                                "unit": "EMU",
                            },
                            "height": {
                                "magnitude": SOURCE_RECT_HEIGHT_EMU,
                                "unit": "EMU",
                            },
                        },
                        "transform": SOURCE_RECT_TRANSFORM,
                    },
                }
            },
            {
                "updateShapeProperties": {
                    "objectId": new_banner_id,
                    "shapeProperties": {
                        "shapeBackgroundFill": {
                            "solidFill": {
                                "color": {
                                    "rgbColor": {
                                        "red": 49 / 255,
                                        "green": 144 / 255,
                                        "blue": 208 / 255,
                                    }
                                },
                                "alpha": 1,
                            }
                        },
                        "outline": {
                            "outlineFill": {
                                "solidFill": {
                                    "color": {
                                        "rgbColor": {
                                            "red": 0,
                                            "green": 77 / 255,
                                            "blue": 128 / 255,
                                        }
                                    },
                                    "alpha": 1,
                                }
                            },
                            "weight": {"magnitude": 8, "unit": "PT"},
                            "dashStyle": "SOLID",
                        },
                    },
                    "fields": (
                        "shapeBackgroundFill.solidFill.color,"
                        "shapeBackgroundFill.solidFill.alpha,"
                        "outline.outlineFill.solidFill.color,"
                        "outline.outlineFill.solidFill.alpha,"
                        "outline.weight,outline.dashStyle"
                    ),
                }
            },
            {
                "updatePageElementsZOrder": {
                    "pageElementObjectIds": [new_banner_id],
                    "operation": "SEND_BACKWARD",
                }
            },
            {"deleteObject": {"objectId": old_banner_id}},
        ]
    )
    return requests


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--slide-id", default=DEFAULT_SLIDE_ID)
    parser.add_argument("--old-banner-id", default=DEFAULT_OLD_BANNER_ID)
    parser.add_argument("--banner-text-id", default=DEFAULT_BANNER_TEXT_ID)
    parser.add_argument("--table-id", default=DEFAULT_TABLE_ID)
    parser.add_argument("--new-banner-id", default=NEW_BANNER_ID)
    args = parser.parse_args()
    print(
        json.dumps(
            {
                "requests": build_requests(
                    args.slide_id,
                    args.old_banner_id,
                    args.banner_text_id,
                    args.table_id,
                    args.new_banner_id,
                )
            },
            separators=(",", ":"),
        )
    )


if __name__ == "__main__":
    main()
