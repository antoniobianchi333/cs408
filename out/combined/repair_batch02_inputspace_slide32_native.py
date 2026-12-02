#!/usr/bin/env python3
"""Emit editable native Slides repairs for Input Space slide 32 / output 275.

The existing slide is p72 at WIP page 157. Source PDF page 32 uses Source Sans
Pro for title/body/list text and Menlo for its editable code. The imported title,
body, and code retained Arial, and the code contains an oversized empty row.
Apply this request set to the live WIP at the revision just read, then export
one fresh Google PDF and compare WIP page 157 with exact Fall PDF page 32.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p72"
TITLE_ID = "p72_i1386"
BODY_ID = "p72_i1387"
CODE_ID = "p72_i1389"
FRAME_ID = "b2r208_slide32_code_frame"


def requests() -> list[dict]:
    return [
        {
            "updateTextStyle": {
                "objectId": TITLE_ID,
                "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro"},
                "fields": "fontFamily",
            }
        },
        # Style the complete list paragraph first so its bullet glyph inherits
        # the source-sized 42 pt marker; then restore narrative characters to
        # 36 pt while leaving that bullet style intact.
        {
            "updateTextStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "ALL"},
                "style": {
                    "fontFamily": "Source Sans Pro",
                    "fontSize": {"magnitude": 42, "unit": "PT"},
                },
                "fields": "fontFamily,fontSize",
            }
        },
        {
            "updateTextStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 0, "endIndex": 38},
                "style": {"fontSize": {"magnitude": 36, "unit": "PT"}},
                "fields": "fontSize",
            }
        },
        # The source body text begins about 15 PDF points farther left. Keep
        # the first-line/bullet indent independent so its marker stays aligned.
        {
            "updateParagraphStyle": {
                "objectId": BODY_ID,
                "textRange": {"type": "ALL"},
                "style": {"indentStart": {"magnitude": 17.93, "unit": "PT"}},
                "fields": "indentStart",
            }
        },
        {
            "updateTextStyle": {
                "objectId": CODE_ID,
                "textRange": {"type": "ALL"},
                "style": {
                    "weightedFontFamily": {"fontFamily": "Source Code Pro", "weight": 400},
                    "fontSize": {"magnitude": 21, "unit": "PT"},
                },
                "fields": "weightedFontFamily,fontSize",
            }
        },
        # The imported function-signature paragraph sits one line too high.
        # The source has no full-height blank row before the green comment;
        # reduce only the existing space character in that paragraph to 1 pt.
        {
            "updateParagraphStyle": {
                "objectId": CODE_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 72, "endIndex": 133},
                "style": {"spaceAbove": {"magnitude": 21, "unit": "PT"}},
                "fields": "spaceAbove",
            }
        },
        {
            "updateTextStyle": {
                "objectId": CODE_ID,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 133, "endIndex": 134},
                "style": {"fontSize": {"magnitude": 0.5, "unit": "PT"}},
                "fields": "fontSize",
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": TITLE_ID,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 3.69996,
                    "scaleY": 0.71964,
                    "translateX": 952560,
                    "translateY": 82710,
                    "unit": "EMU",
                },
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": BODY_ID,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 3.69996,
                    "scaleY": 0.32292,
                    "translateX": 952560,
                    "translateY": 2244915,
                    "unit": "EMU",
                },
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": CODE_ID,
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 3.90864,
                    "scaleY": 0.66036,
                    "translateX": 639360,
                    "translateY": 5177638,
                    "unit": "EMU",
                },
            }
        },
        {
            "updatePageElementTransform": {
                "objectId": "p72_i1388",
                "applyMode": "ABSOLUTE",
                "transform": {
                    "scaleX": 14.4,
                    "scaleY": 14.4,
                    "translateX": 9655200,
                    "translateY": 2691360,
                    "unit": "EMU",
                },
            }
        },
        # The imported code text box's own outline is 27 px too wide and 53 px
        # too tall. Keep that outline hidden and recreate the source-sized,
        # editable dashed frame as a separate native rectangle so text metrics
        # and position do not change when repairing frame geometry.
        {
            "updateShapeProperties": {
                "objectId": CODE_ID,
                "shapeProperties": {"outline": {"propertyState": "NOT_RENDERED"}},
                "fields": "outline.propertyState",
            }
        },
        {
            "createShape": {
                "objectId": FRAME_ID,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": SLIDE_ID,
                    "size": {
                        "width": {"magnitude": 11612880, "unit": "EMU"},
                        "height": {"magnitude": 1719072, "unit": "EMU"},
                    },
                    "transform": {
                        "scaleX": 1,
                        "scaleY": 1,
                        "translateX": 615696,
                        "translateY": 5138928,
                        "unit": "EMU",
                    },
                },
            }
        },
        {
            "updateShapeProperties": {
                "objectId": FRAME_ID,
                "shapeProperties": {
                    "shapeBackgroundFill": {"propertyState": "NOT_RENDERED"},
                    "outline": {
                        "outlineFill": {
                            "solidFill": {
                                "color": {"rgbColor": {"red": 0.64705884, "green": 0.64705884, "blue": 0.64705884}}
                            }
                        },
                        "weight": {"magnitude": 50750, "unit": "EMU"},
                        "dashStyle": "DASH",
                    },
                },
                "fields": "shapeBackgroundFill,outline",
            }
        },
        {
            "updatePageElementsZOrder": {
                "pageElementObjectIds": [FRAME_ID],
                "operation": "SEND_TO_BACK",
            }
        },
    ]


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID, "requests": requests()}, separators=(",", ":")))
