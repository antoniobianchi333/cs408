#!/usr/bin/env python3
"""Final source-coordinate fit for the editable reconstruction of output 68."""
from __future__ import annotations
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "p25"
EXPECTED_REVISION = "5sxdgW7FL9vGiA"
EMU_PER_PT = 12700
BASE_SIZE_EMU = 3000000


def transform(object_id, x, y, w, h):
    return {"updatePageElementTransform": {
        "objectId": object_id, "applyMode": "ABSOLUTE",
        "transform": {"scaleX": w * EMU_PER_PT / BASE_SIZE_EMU,
                      "scaleY": h * EMU_PER_PT / BASE_SIZE_EMU,
                      "translateX": x * EMU_PER_PT,
                      "translateY": y * EMU_PER_PT, "unit": "EMU"},
    }}


def indent(object_id, amount, line_spacing=100):
    return {"updateParagraphStyle": {
        "objectId": object_id, "textRange": {"type": "ALL"},
        "style": {"indentStart": {"magnitude": amount, "unit": "PT"},
                  "indentFirstLine": {"magnitude": 0, "unit": "PT"},
                  "lineSpacing": line_spacing},
        "fields": "indentStart,indentFirstLine,lineSpacing",
    }}


def build_requests():
    r = [
        # The imported footer numbering is an automatic list marker "1.".
        # Remove that formatting and put the source citation number in text.
        {"deleteParagraphBullets": {"objectId": "p25_i502",
                                     "textRange": {"type": "ALL"}}},
        {"insertText": {"objectId": "p25_i502", "insertionIndex": 0, "text": "4. "}},
        {"updateParagraphStyle": {
            "objectId": "p25_i502", "textRange": {"type": "ALL"},
            "style": {"indentStart": {"magnitude": 0, "unit": "PT"},
                      "indentFirstLine": {"magnitude": 0, "unit": "PT"}},
            "fields": "indentStart,indentFirstLine",
        }},
        transform("p25_i502", 29.28, 690.6, 966, 58),
        # Keep the blue mixed-style suffix and raise the source family size
        # slightly to compensate for Google font metrics; align to PDF bounds.
        {"updateTextStyle": {
            "objectId": "p25_i501", "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 400},
                      "fontSize": {"magnitude": 65, "unit": "PT"}},
            "fields": "fontFamily,weightedFontFamily,fontSize",
        }},
        transform("p25_i501", 449.27, 22.76, 437, 110),
        transform("p25_i503", 216.08, 27.16, 437, 110),
        # Source title: 1024 x 768 PDF page points.
        transform("r254_s24_head", 19.45, 16.75, 405, 59),
        {"updateTextStyle": {
            "objectId": "r254_s24_head", "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 700},
                      "fontSize": {"magnitude": 52, "unit": "PT"}, "bold": True},
            "fields": "fontFamily,weightedFontFamily,fontSize,bold",
        }},
    ]
    # Native hanging bullets: glyph at the PDF marker column, text at the
    # measured source text column. Google text boxes have a 3,000,000-EMU base.
    items = [
        ("r254_s24_driver_label", 63, 181.43, 215, 62, 5.0, 100),
        ("r254_s24_driver_sub1", 111, 238.88, 700, 51, 5.0, 100),
        ("r254_s24_driver_sub2", 111, 287.47, 480, 51, 5.0, 100),
        ("r254_s24_stub_label", 63, 393.35, 195, 62, 5.0, 100),
        ("r254_s24_stub_sub1", 111, 450.80, 600, 93, 5.0, 75),
        ("r254_s24_stub_sub2", 111, 536.54, 498, 51, 5.0, 100),
        ("r254_s24_stub_sub3", 111, 585.08, 458, 51, 5.0, 100),
    ]
    for oid, x, y, w, h, ind, spacing in items:
        r.append(transform(oid, x, y, w, h))
        r.append(indent(oid, ind, spacing))
    # Diagram labels; the boxes, tabs, and dashed arrows are already editable.
    for oid, y, h in (
        ("r254_s24_label1", 212.2, 48),
        ("r254_s24_label2", 348.4, 76),
        ("r254_s24_label3", 525.95, 48),
    ):
        r.append(transform(oid, 769, y, 140, h))
    r.append(indent("r254_s24_label2", 0, 106.7))
    return r


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "slideObjectId": SLIDE_ID,
                      "expectedRevision": EXPECTED_REVISION,
                      "outputSlide": 68, "sourceSlideOrder": 24,
                      "sourcePdfPage": 23, "speakerNotesFontPt": 9,
                      "requests": build_requests()}, ensure_ascii=False))
