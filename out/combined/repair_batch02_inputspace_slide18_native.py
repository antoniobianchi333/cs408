#!/usr/bin/env python3
"""Build native Slides API repairs for Batch 2 output 225 / source slide 18.

Use on the imported full Batch 2 WIP only after reading its current revision and
the target slide/object IDs. The table remains native and editable. The portrait
is the only picture repair. `image_uris` is an absolute local PNG path; pass it
as the batch-update sidecar parameter while using the emitted requests.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

TABLE_COL_WIDTHS_PT = (260, 96, 146, 134, 113)
TABLE_VALUES = (
    ("Characteristic", "b1", "b2", "b2", "b3"),
    ("# of 2 in a", "0", "1", "1", ">1"),
    ("1st position of 2 in a", "any", "0", "0", ">0"),
    ("sorted-ness of a", "any", "ascending", "descending", "unsorted"),
)


def build_requests(
    slide_id: str,
    table_shape_id: str,
    picture_shape_id: str,
    portrait_object_id: str,
    portrait_path: str,
) -> list[dict]:
    requests: list[dict] = [
        {
            "updateTextStyle": {
                "objectId": f"{slide_id}_i648",
                "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro"},
                "fields": "fontFamily",
            }
        },
        {
            "updateTextStyle": {
                "objectId": f"{slide_id}_i649",
                "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro"},
                "fields": "fontFamily",
            }
        },
        {
            "updateTextStyle": {
                "objectId": f"{slide_id}_i655",
                "textRange": {"type": "ALL"},
                "style": {
                    "fontFamily": "Source Sans Pro",
                    "fontSize": {"magnitude": 30, "unit": "PT"},
                    "bold": True,
                    "foregroundColor": {
                        "opaqueColor": {"rgbColor": {"red": 1, "green": 1, "blue": 1}}
                    },
                },
                "fields": "fontFamily,fontSize,bold,foregroundColor",
            }
        },
        {
            "updateParagraphStyle": {
                "objectId": f"{slide_id}_i655",
                "textRange": {"type": "ALL"},
                "style": {
                    "alignment": "CENTER",
                    "spaceAbove": {"magnitude": 0, "unit": "PT"},
                    "spaceBelow": {"magnitude": 0, "unit": "PT"},
                },
                "fields": "alignment,spaceAbove,spaceBelow",
            }
        },
        {
            "updateShapeProperties": {
                "objectId": f"{slide_id}_i655",
                "shapeProperties": {"contentAlignment": "MIDDLE"},
                "fields": "contentAlignment",
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": f"{slide_id}_i655",
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 1.665,
                    "shearX": -0.0739,
                    "shearY": 0.246,
                    "scaleY": 0.5009,
                    "translateX": 7899400,
                    "translateY": 4721860,
                    "unit": "EMU",
                },
            }
        },
        {
            "updateTextStyle": {
                "objectId": f"{slide_id}_i657",
                "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Code Pro"},
                "fields": "fontFamily",
            }
        },
    ]

    for index, width_pt in enumerate(TABLE_COL_WIDTHS_PT):
        requests.append(
            {
                "updateTableColumnProperties": {
                    "objectId": table_shape_id,
                    "columnIndices": [index],
                    "tableColumnProperties": {
                        "columnWidth": {"magnitude": width_pt * 12700, "unit": "EMU"}
                    },
                    "fields": "columnWidth",
                }
            }
        )

    for row, values in enumerate(TABLE_VALUES):
        for column, _value in enumerate(values):
            cell_location = {"rowIndex": row, "columnIndex": column}
            font_size = 24 if (row, column) == (3, 3) else (
                30 if (row, column) == (3, 2) else (
                    22 if (row, column) == (3, 4) else 28
                )
            )
            requests.extend(
                [
                    {
                        "updateTextStyle": {
                            "objectId": table_shape_id,
                            "cellLocation": cell_location,
                            "textRange": {"type": "ALL"},
                            "style": {
                                "fontFamily": "Source Sans Pro",
                                "fontSize": {"magnitude": font_size, "unit": "PT"},
                                "bold": row == 0 or column == 0,
                            },
                            "fields": "fontFamily,fontSize,bold",
                        }
                    },
                    {
                        "updateParagraphStyle": {
                            "objectId": table_shape_id,
                            "cellLocation": cell_location,
                            "textRange": {"type": "ALL"},
                            "style": {"alignment": "CENTER"},
                            "fields": "alignment",
                        }
                    },
                    {
                        "updateTableCellProperties": {
                            "objectId": table_shape_id,
                            "tableRange": {
                                "location": cell_location,
                                "rowSpan": 1,
                                "columnSpan": 1,
                            },
                            "tableCellProperties": {"contentAlignment": "MIDDLE"},
                            "fields": "contentAlignment",
                        }
                    },
                ]
            )

    # Recreate after the other requests; a final image create reliably places
    # the photo above imported opaque overlays while preserving the source crop.
    requests.append({"deleteObject": {"objectId": f"{slide_id}_i{picture_shape_id}"}})
    requests.append(
        {
            "createImage": {
                "objectId": portrait_object_id,
                "url": portrait_path,
                "elementProperties": {
                    "pageObjectId": slide_id,
                    "size": {
                        "width": {"magnitude": 1714500, "unit": "EMU"},
                        "height": {"magnitude": 2667000, "unit": "EMU"},
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 0,
                        "translateY": 7086600,
                        "unit": "EMU",
                    },
                },
            }
        }
    )
    return requests


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("slide_id", help="Native Slides page objectId")
    parser.add_argument("--table-shape-id", required=True)
    parser.add_argument("--picture-shape-id", required=True)
    parser.add_argument("--portrait-object-id", required=True)
    parser.add_argument("--portrait", type=Path, required=True)
    args = parser.parse_args()
    if not args.portrait.is_file():
        raise SystemExit(f"portrait crop does not exist: {args.portrait}")
    print(
        json.dumps(
            {
                "requests": build_requests(
                    args.slide_id,
                    args.table_shape_id,
                    args.picture_shape_id,
                    args.portrait_object_id,
                    str(args.portrait),
                ),
                "image_uris": str(args.portrait),
            },
            separators=(",", ":"),
        )
    )


if __name__ == "__main__":
    main()
