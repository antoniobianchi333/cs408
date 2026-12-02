#!/usr/bin/env python3
"""Build native Slides API repairs for Batch 2 output 225 / source slide 18.

Use on the imported full Batch 2 WIP only after reading its current revision and
the target slide/object IDs. The default requests repair text, banner geometry,
and editable table styling while preserving the current portrait. Optional
picture arguments recreate the portrait only if a fresh visual comparison
shows that the existing crop needs repair. When used, `image_uris` is an
absolute local PNG path for the batch-update sidecar parameter.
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
    picture_shape_id: str | None = None,
    portrait_object_id: str | None = None,
    portrait_path: str | None = None,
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

    if picture_shape_id is not None:
        if portrait_object_id is None or portrait_path is None:
            raise ValueError("portrait object ID and image path are required with picture_shape_id")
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
    parser.add_argument("--picture-shape-id", help="Existing picture shape ID to replace")
    parser.add_argument("--portrait-object-id", help="New native picture object ID")
    parser.add_argument("--portrait", type=Path, help="Exact portrait crop PNG")
    args = parser.parse_args()
    if args.picture_shape_id and (not args.portrait_object_id or not args.portrait):
        parser.error("portrait replacement requires --portrait-object-id and --portrait")
    if args.portrait and not args.portrait.is_file():
        raise SystemExit(f"portrait crop does not exist: {args.portrait}")
    image_uris = str(args.portrait) if args.portrait else None
    print(
        json.dumps(
            {
                "requests": build_requests(
                    args.slide_id,
                    args.table_shape_id,
                    args.picture_shape_id,
                    args.portrait_object_id,
                    image_uris,
                ),
                **({"image_uris": image_uris} if image_uris else {}),
            },
            separators=(",", ":"),
        )
    )


if __name__ == "__main__":
    main()
