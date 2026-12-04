#!/usr/bin/env python3
"""R345 native typography and paragraph-geometry repair for outputs 69–76.

This records the four revision-guarded Google Slides batchUpdate stages used
to restore Source Sans Pro and Source Code Pro, source-aligned paragraph
indents, bold ranges, vertical placement, and source-calibrated line spacing.
The repair is complete. Do not replay any stage against the live deck.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_IDS = {n: ("p26" if n == 76 else f"r255o{n}") for n in range(69, 77)}
LINES = (
    ("Doubles have many different forms: ", "Doubles"),
    ("Dummies: never used", "Dummies"),
    ("Stubs: fixed responses to requests", "Stubs"),
    ("Spies: stubs that track if they are called", "Spies"),
    ("Mocks: stubs that check how they are called", "Mocks"),
    ("Fakes: lightweight working implementation", "Fakes"),
    ("A double is the SUTs theory about an external piece of code", "SUTs theory"),
)
PARAGRAPH_RANGES = {
    69: ((0, 36, 21.28), (36, 37, 37.28)),
    70: ((0, 36, 21.28), (36, 56, 37.28), (56, 57, 37.28)),
    71: ((0, 36, 21.28), (36, 56, 37.28), (56, 91, 37.28), (91, 92, 37.28)),
    72: ((0, 36, 21.28), (36, 56, 37.28), (56, 91, 37.28), (91, 134, 37.28), (134, 135, 37.28)),
    73: ((0, 36, 21.28), (36, 56, 37.28), (56, 91, 37.28), (91, 134, 37.28), (134, 178, 37.28), (178, 179, 37.28)),
    74: ((0, 36, 21.28), (36, 56, 37.28), (56, 91, 37.28), (91, 134, 37.28), (134, 178, 37.28), (178, 220, 37.28), (220, 221, 21.28)),
    75: ((0, 36, 21.28), (36, 56, 37.28), (56, 91, 37.28), (91, 134, 37.28), (134, 178, 37.28), (178, 220, 37.28), (220, 280, 21.28)),
    76: ((0, 36, 21.28), (36, 56, 37.28), (56, 91, 37.28), (91, 134, 37.28), (134, 178, 37.28), (178, 220, 37.28), (220, 280, 21.28)),
}
RESULT_REVISIONS = (
    "Ag0WrZieyU1-uA",
    "mzGxcm5h3wIdgg",
    "okdeAJrNRvMwSQ",
    "H8fdHMJk9KX5ww",
)


def font_requests() -> list[dict]:
    requests = []
    for slide in SLIDE_IDS.values():
        for suffix in ("i505", "i508"):
            requests.append({"updateTextStyle": {
                "objectId": f"{slide}_{suffix}",
                "textRange": {"type": "ALL"},
                "style": {"weightedFontFamily": {"fontFamily": "Source Sans Pro"}},
                "fields": "weightedFontFamily",
            }})
    requests.append({"updateTextStyle": {
        "objectId": "p26_i510",
        "textRange": {"type": "ALL"},
        "style": {"weightedFontFamily": {"fontFamily": "Source Code Pro"}},
        "fields": "weightedFontFamily",
    }})
    return requests


def indent_requests() -> list[dict]:
    return [{"updateParagraphStyle": {
        "objectId": f"{SLIDE_IDS[n]}_i508",
        "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
        "style": {"indentStart": {"magnitude": indent, "unit": "PT"}},
        "fields": "indentStart",
    }} for n, ranges in PARAGRAPH_RANGES.items() for start, end, indent in ranges]


def bold_requests() -> list[dict]:
    requests = []
    for n in range(69, 77):
        offset = 0
        for line, bold_text in LINES[:min(n - 68, 7)]:
            start = offset + line.index(bold_text)
            requests.append({"updateTextStyle": {
                "objectId": f"{SLIDE_IDS[n]}_i508",
                "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": start + len(bold_text)},
                "style": {"bold": True, "weightedFontFamily": {"fontFamily": "Source Sans Pro", "weight": 700}},
                "fields": "bold,weightedFontFamily",
            }})
            offset += len(line) + 1
    return requests


def vertical_requests() -> list[dict]:
    requests = []
    markers = {
        69: ((0, 36), (36, 37)),
        70: ((0, 36), (36, 56), (56, 57)),
        71: ((0, 36), (36, 56), (56, 91), (91, 92)),
        72: ((0, 36), (36, 56), (56, 91), (91, 134), (134, 135)),
        73: ((0, 36), (36, 56), (56, 91), (91, 134), (134, 178), (178, 179)),
        74: ((0, 36), (36, 56), (56, 91), (91, 134), (134, 178), (178, 220), (220, 221)),
        75: ((0, 36), (36, 56), (56, 91), (91, 134), (134, 178), (178, 220), (220, 280)),
        76: ((0, 36), (36, 56), (56, 91), (91, 134), (134, 178), (178, 220), (220, 280)),
    }
    for n, slide in SLIDE_IDS.items():
        requests.extend((
            {"updatePageElementTransform": {
                "objectId": f"{slide}_i505", "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 3.7, "scaleY": 0.7196, "translateX": 952560, "translateY": 161768, "unit": "EMU"},
            }},
            {"updatePageElementTransform": {
                "objectId": f"{slide}_i508", "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 3.884, "scaleY": 1.7862, "translateX": 676440, "translateY": 1744230, "unit": "EMU"},
            }},
        ))
        requests.extend({"updateParagraphStyle": {
            "objectId": f"{slide}_i508",
            "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
            "style": {"lineSpacing": 104.1667},
            "fields": "lineSpacing",
        }} for start, end in markers[n])
    return requests


def build_stages() -> list[dict]:
    return [
        {"expectedRevision": "NNErz4ev_xrAwg", "resultRevision": RESULT_REVISIONS[0], "requests": font_requests()},
        {"expectedRevision": RESULT_REVISIONS[0], "resultRevision": RESULT_REVISIONS[1], "requests": indent_requests()},
        {"expectedRevision": RESULT_REVISIONS[1], "resultRevision": RESULT_REVISIONS[2], "requests": bold_requests()},
        {"expectedRevision": RESULT_REVISIONS[2], "resultRevision": RESULT_REVISIONS[3], "requests": vertical_requests()},
    ]


if __name__ == "__main__":
    print(json.dumps({"presentationId": PRESENTATION_ID, "doNotReplay": True, "stages": build_stages()}, indent=2))
