#!/usr/bin/env python3
"""Expand Test Anatomy Keynote source slide 36 into its three static states.

The existing complete state is native ``p37`` at WIP page 96. Outputs 96 and
97 are cumulative one- and two-paragraph reveals; retained ``p37`` becomes
output 98 / state 3 of 3. The available Fall PDF page 35 is the visual
reference. The source's anatomy picture must be sent behind an editable 0.80
white wash, then the title, body, logo pictures, and blue rule brought above
it. Native speaker notes remain 9 pt.

The script only emits Google Slides API request JSON. Run ``duplicate``, verify
slide order, run ``trim``, inspect native text and empty list paragraphs, then
run ``visual`` with a fresh revision guard. Do not use these requests against a
stale revision.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p37"
SOURCE_ELEMENTS = (578, 580, 581, 582, 583, 584, 585)
CLONES = ("r266o96", "r266o97")
INSERTION_INDEX = 95  # before output 98 / retained full-state p37
BODY_ID = 582
TRIM_STARTS = (57, 130)  # exact paragraph boundaries from p37 native readback
TRIM_END = 171  # retain the required terminal newline at 171..172
WASH_SUFFIX = "r266_visual_wash"
BASE_EMU = 3_000_000
SLIDE_WIDTH_EMU = 13_004_800
SLIDE_HEIGHT_EMU = 9_753_600
MISSING_LOGOS = (
    "out/combined/google-slides-pilot/cs408-fall-test-anatomy-round16-review/"
    "slide36-missing-logos.png"
)
CHAIN_LOGO = (
    "out/combined/google-slides-pilot/cs408-fall-test-anatomy-round16-review/"
    "slide36-chain-transparent.png"
)


def object_map(target: str) -> dict[str, str]:
    return {
        SOURCE_SLIDE: target,
        **{f"{SOURCE_SLIDE}_i{element}": f"{target}_i{element}"
           for element in SOURCE_ELEMENTS},
    }


def duplicate_requests() -> list[dict]:
    reqs = [
        {"duplicateObject": {"objectId": SOURCE_SLIDE,
                              "objectIds": object_map(clone)}}
        for clone in CLONES
    ]
    reqs.extend(
        {"updateSlidesPosition": {"slideObjectIds": [clone],
                                  "insertionIndex": INSERTION_INDEX + offset}}
        for offset, clone in enumerate(CLONES)
    )
    return reqs


def trim_requests() -> list[dict]:
    reqs: list[dict] = []
    for clone, start in zip(CLONES, TRIM_STARTS):
        reqs.append({"deleteText": {
            "objectId": f"{clone}_i{BODY_ID}",
            "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                          "endIndex": TRIM_END},
        }})
        # Removing the clipped paragraph leaves the source-mandated terminal
        # newline with inherited list formatting. Remove that empty marker.
        reqs.append({"deleteParagraphBullets": {
            "objectId": f"{clone}_i{BODY_ID}",
            "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                          "endIndex": start + 1},
        }})
    return reqs


def visual_requests() -> list[dict]:
    reqs: list[dict] = []
    foreground_ids = (578, 581, 582, 583, 584, 585)
    for slide in (*CLONES, SOURCE_SLIDE):
        background = f"{slide}_i580"
        wash = f"{slide}_{WASH_SUFFIX}"
        reqs.extend([
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": [background], "operation": "SEND_TO_BACK"}},
            {"createShape": {
                "objectId": wash,
                "shapeType": "RECTANGLE",
                "elementProperties": {
                    "pageObjectId": slide,
                    # Google Slides normalizes created rectangles to its
                    # 3,000,000-EMU base size; scale that base to the page.
                    "size": {"width": {"magnitude": BASE_EMU, "unit": "EMU"},
                             "height": {"magnitude": BASE_EMU, "unit": "EMU"}},
                    "transform": {"scaleX": SLIDE_WIDTH_EMU / BASE_EMU,
                                  "scaleY": SLIDE_HEIGHT_EMU / BASE_EMU,
                                  "translateX": 0, "translateY": 0, "unit": "EMU"},
                },
            }},
            {"updateShapeProperties": {
                "objectId": wash,
                "shapeProperties": {
                    "shapeBackgroundFill": {"solidFill": {
                        "color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}},
                        "alpha": 0.80,
                    }},
                    "outline": {"propertyState": "NOT_RENDERED"},
                },
                "fields": "shapeBackgroundFill.solidFill,outline",
            }},
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": [f"{slide}_i{n}" for n in foreground_ids],
                "operation": "BRING_TO_FRONT"}},
        ])
    return reqs


def typography_requests() -> list[dict]:
    """Restore exact-source font metrics and measured bullet geometry."""
    reqs: list[dict] = []
    paragraph_ranges = {
        "r266o96": ((0, 57, 25.0, 8.1),),
        "r266o97": ((0, 57, 25.0, 8.1), (57, 130, 41.0, 28.1)),
        SOURCE_SLIDE: ((0, 57, 25.0, 8.1), (57, 130, 41.0, 28.1),
                       (130, 172, 25.0, 8.1)),
    }
    for slide, ranges in paragraph_ranges.items():
        reqs.append({"updateTextStyle": {
            "objectId": f"{slide}_i578",
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro"},
            "fields": "fontFamily",
        }})
        reqs.append({"updateTextStyle": {
            "objectId": f"{slide}_i{BODY_ID}",
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro"},
            "fields": "fontFamily",
        }})
        reqs.append({"updatePageElementTransform": {
            "objectId": f"{slide}_i{BODY_ID}",
            "applyMode": "ABSOLUTE",
            "transform": {
                "scaleX": 3.88404, "scaleY": 2.53236,
                "translateX": 622300, "translateY": 1706880, "unit": "EMU",
            },
        }})
        for start, end, indent_start_pt, first_line_pt in ranges:
            reqs.append({"updateParagraphStyle": {
                "objectId": f"{slide}_i{BODY_ID}",
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {
                    "indentStart": {"magnitude": indent_start_pt, "unit": "PT"},
                    "indentFirstLine": {"magnitude": first_line_pt, "unit": "PT"},
                },
                "fields": "indentStart,indentFirstLine",
            }})
    return reqs


def source_details_requests() -> tuple[list[dict], list[str]]:
    """Restore the source's bold words and the two omitted bottom-left logos."""
    reqs: list[dict] = []
    image_uris: list[str] = []
    image_path = str((__import__("pathlib").Path(__file__).resolve().parents[2] / MISSING_LOGOS))
    retained_lengths = {"r266o96": 58, "r266o97": 131, SOURCE_SLIDE: 172}
    for slide in (*CLONES, SOURCE_SLIDE):
        body = f"{slide}_i{BODY_ID}"
        for start, end in ((17, 23), (103, 113)):
            if end > retained_lengths[slide]:
                continue
            reqs.append({"updateTextStyle": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": end},
                "style": {"bold": True}, "fields": "bold",
            }})
        reqs.append({"createImage": {
            "objectId": f"{slide}_r266_missing_logos",
            "url": image_path,
            "elementProperties": {
                "pageObjectId": slide,
                "size": {
                    "width": {"magnitude": 4_191_000, "unit": "EMU"},
                    "height": {"magnitude": 1_676_400, "unit": "EMU"},
                },
                "transform": {
                    "scaleX": 1, "scaleY": 1, "translateX": 0,
                    "translateY": 7_467_600, "unit": "EMU",
                },
            },
        }})
        image_uris.append(image_path)
    return reqs, image_uris


def chain_logo_requests() -> tuple[list[dict], list[str]]:
    """Replace the imported white-box chain picture with its transparent source crop."""
    image_path = str((__import__("pathlib").Path(__file__).resolve().parents[2] / CHAIN_LOGO))
    return ([{"replaceImage": {
        "imageObjectId": f"{slide}_i583",
        "url": image_path,
        "imageReplaceMethod": "CENTER_CROP",
    }} for slide in (*CLONES, SOURCE_SLIDE)], [image_path] * 3)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "trim", "visual", "typography", "source-details", "chain-logo"))
    args = parser.parse_args()
    sidecars: list[str] = []
    if args.phase == "source-details":
        requests, sidecars = source_details_requests()
    elif args.phase == "chain-logo":
        requests, sidecars = chain_logo_requests()
    else:
        requests = {"duplicate": duplicate_requests(), "trim": trim_requests(),
                    "visual": visual_requests(),
                    "typography": typography_requests()}[args.phase]
    payload = {
        "presentationId": PRESENTATION_ID,
        "sourceSlideObjectId": SOURCE_SLIDE,
        "phase": args.phase,
        "expectedOutputSlides": [96, 97, 98],
        "requests": requests,
    }
    if sidecars:
        payload["image_uris"] = sidecars
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
