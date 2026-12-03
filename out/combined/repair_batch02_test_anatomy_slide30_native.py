#!/usr/bin/env python3
"""Expand and visually repair Test Anatomy source slide 30 in Batch 2.

The source build order is one all-at-once callout followed by seven cumulative
paragraph reveals. Outputs 83–89 are editable clones of the final state with
the body removed or trimmed; native p31 remains the final state at output 90.
The script prints Google Slides API requests only. Run phases serially with a
fresh native revision read before each write, then read back order and content.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE_SLIDE = "p31"
SOURCE_ELEMENTS = (535, 537, 538, 539, 540, 541, 542, 543)
OUTPUTS = tuple(range(83, 90))
CLONES = tuple(f"r260o{n}" for n in OUTPUTS)
BODY_ID = 538
BODY_END = 296
# Keep cumulative paragraph counts 1–6 on outputs 84–89; output 83 shows
# only the earlier all-at-once callout, and p31 remains the complete 8/8 state.
TRIM_STARTS = (None, 74, 130, 183, 204, 244, 276)
WASH_SUFFIX = "r260_visual_wash"


def object_map(target: str) -> dict[str, str]:
    return {
        SOURCE_SLIDE: target,
        **{f"{SOURCE_SLIDE}_i{element}": f"{target}_i{element}"
           for element in SOURCE_ELEMENTS},
    }


def duplicate_requests() -> list[dict]:
    requests = [
        {"duplicateObject": {"objectId": SOURCE_SLIDE,
                              "objectIds": object_map(clone)}}
        for clone in CLONES
    ]
    # The existing complete source slide is currently WIP position 83.
    requests.extend(
        {"updateSlidesPosition": {"slideObjectIds": [clone],
                                  "insertionIndex": 82 + offset}}
        for offset, clone in enumerate(CLONES)
    )
    return requests


def content_requests() -> list[dict]:
    requests: list[dict] = []
    for clone, start in zip(CLONES, TRIM_STARTS):
        body = f"{clone}_i{BODY_ID}"
        if start is None:
            requests.append({"deleteObject": {"objectId": body}})
        elif start < BODY_END:
            requests.append({"deleteText": {
                "objectId": body,
                "textRange": {"type": "FIXED_RANGE",
                              "startIndex": start,
                              "endIndex": BODY_END},
            }})
    return requests


def visual_requests(offset: int = 0, limit: int | None = None) -> list[dict]:
    slides = (*CLONES, SOURCE_SLIDE)[offset:offset + limit if limit is not None else None]
    requests: list[dict] = []
    for slide in slides:
        title = f"{slide}_i535"
        image = f"{slide}_i537"
        body = f"{slide}_i538"
        blue_rule = f"{slide}_i543"
        banner = f"{slide}_i539"
        banner_text = f"{slide}_i540"
        percent_text = f"{slide}_i542"
        wash = f"{slide}_{WASH_SUFFIX}"

        requests.extend([
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": [image], "operation": "SEND_TO_BACK"}},
            {"updatePageElementTransform": {
                "objectId": title, "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 3.69996, "scaleY": 0.71964,
                              "translateX": 952560, "translateY": 254160,
                              "unit": "EMU"},
            }},
            {"updateTextStyle": {
                "objectId": title, "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro", "fontSize": {"magnitude": 60, "unit": "PT"}},
                "fields": "fontFamily,fontSize",
            }},
            {"updateParagraphStyle": {
                "objectId": title, "textRange": {"type": "ALL"},
                "style": {"alignment": "CENTER"}, "fields": "alignment",
            }},
            {"updatePageElementTransform": {
                "objectId": blue_rule, "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 2.03, "translateX": 1460500,
                              "translateY": 1181100, "unit": "EMU"},
            }},
            # Use the exact PPTX source extents. The imported custom freeform
            # already carries the angled card outline, so its transform needs
            # only the source position and uniform 14.4x scale.
            {"updatePageElementTransform": {
                "objectId": banner, "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 14.4, "scaleY": 14.4,
                              "shearX": 0, "shearY": 0,
                              "translateX": 3696840, "translateY": 6355440,
                              "unit": "EMU"},
            }},
            {"deleteText": {
                "objectId": banner_text,
                "textRange": {"type": "ALL"},
            }},
            {"insertText": {"objectId": banner_text, "insertionIndex": 0,
                             "text": "of faults are integration-related!"}},
            {"updatePageElementTransform": {
                "objectId": banner_text, "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 1.35, "scaleY": 0.38,
                              "shearX": 0.040, "shearY": -0.117,
                              "translateX": 6100000, "translateY": 7000000,
                              "unit": "EMU"},
            }},
            {"deleteText": {
                "objectId": banner_text, "textRange": {"type": "ALL"},
            }},
            {"insertText": {"objectId": banner_text, "insertionIndex": 0,
                             "text": "of faults are\nintegration-related!"}},
            {"updateTextStyle": {
                "objectId": banner_text, "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro", "fontSize": {"magnitude": 36, "unit": "PT"},
                          "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 1, "green": 1, "blue": 1}}}},
                "fields": "fontFamily,fontSize,foregroundColor",
            }},
            {"updateTextStyle": {
                "objectId": banner_text,
                "textRange": {"type": "FIXED_RANGE", "startIndex": 33, "endIndex": 34},
                "style": {"fontSize": {"magnitude": 40, "unit": "PT"}},
                "fields": "fontSize",
            }},
            {"updateParagraphStyle": {
                "objectId": banner_text, "textRange": {"type": "ALL"},
                "style": {"alignment": "START"}, "fields": "alignment",
            }},
            {"updatePageElementTransform": {
                "objectId": percent_text, "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 0.78672, "scaleY": 0.89676,
                              "translateX": 3834000, "translateY": 7490880,
                              "unit": "EMU"},
            }},
            {"updateTextStyle": {
                "objectId": percent_text, "textRange": {"type": "ALL"},
                "style": {"fontFamily": "Source Sans Pro", "fontSize": {"magnitude": 88, "unit": "PT"},
                          "foregroundColor": {"opaqueColor": {"rgbColor": {"red": 0.9411765, "green": 0.79607844, "blue": 0.3372549}}}},
                "fields": "fontFamily,fontSize,foregroundColor",
            }},
            {"updateParagraphStyle": {
                "objectId": percent_text, "textRange": {"type": "ALL"},
                "style": {"alignment": "CENTER"}, "fields": "alignment",
            }},
        ])
        if slide != SOURCE_SLIDE:
            requests.extend([
                {"createShape": {
                    "objectId": wash, "shapeType": "RECTANGLE",
                    "elementProperties": {
                        "pageObjectId": slide,
                        "size": {"width": {"magnitude": 3000000, "unit": "EMU"},
                                 "height": {"magnitude": 3000000, "unit": "EMU"}},
                        "transform": {"scaleX": 4.3349, "scaleY": 3.2512,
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
            ])
        # Output 83 is the first All-at-Once callout state and has no body
        # object. Later clones progressively reveal body paragraphs.
        clone_index = CLONES.index(slide) if slide in CLONES else len(CLONES)
        if clone_index:
            requests.extend([
                {"updatePageElementTransform": {
                    "objectId": body, "applyMode": "ABSOLUTE",
                    "transform": {"scaleX": 3.88404, "scaleY": 2.53236,
                                  "translateX": 676440, "translateY": 1809000,
                                  "unit": "EMU"},
                }},
                {"updateTextStyle": {
                    "objectId": body, "textRange": {"type": "ALL"},
                    "style": {"fontFamily": "Source Sans Pro", "fontSize": {"magnitude": 36, "unit": "PT"}},
                    "fields": "fontFamily,fontSize",
                }},
            ])
            visible_end = BODY_END if slide == SOURCE_SLIDE else TRIM_STARTS[clone_index]
            for start, end in ((75, 93), (131, 146), (205, 214), (245, 276), (277, 296)):
                if end <= visible_end:
                    requests.append({"updateTextStyle": {
                        "objectId": body,
                        "textRange": {"type": "FIXED_RANGE", "startIndex": start, "endIndex": end},
                        "style": {"bold": True}, "fields": "bold",
                    }})
        requests.extend([
            {"updatePageElementTransform": {
                "objectId": blue_rule, "applyMode": "ABSOLUTE",
                "transform": {"scaleX": 2.93904,
                              "translateX": 2093760, "translateY": 1710360,
                              "unit": "EMU"},
            }},
            {"updatePageElementsZOrder": {
                "pageElementObjectIds": [title, blue_rule, banner, banner_text, percent_text]
                    + ([body] if clone_index else []),
                "operation": "BRING_TO_FRONT",
            }},
        ])
        if slide != SOURCE_SLIDE:
            requests.append({"deleteObject": {"objectId": f"{slide}_i541"}})
    return requests


def cleanup_requests() -> list[dict]:
    """Remove empty terminal paragraphs left by text trims, if native readback shows any."""
    return []


def fit_requests() -> list[dict]:
    """Give the contract-mismatch paragraph enough width on states 3–8."""
    return [{"updateParagraphStyle": {
        "objectId": f"{slide}_i{BODY_ID}",
        "textRange": {"type": "FIXED_RANGE", "startIndex": 75, "endIndex": 130},
        "style": {"indentEnd": {"magnitude": -75, "unit": "PT"}},
        "fields": "indentEnd",
    }} for slide in (*CLONES[2:], SOURCE_SLIDE)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("duplicate", "content", "visual", "cleanup", "fit"))
    parser.add_argument("--offset", type=int, default=0,
                        help="visual phase only: first slide in the clone/source sequence")
    parser.add_argument("--limit", type=int,
                        help="visual phase only: maximum slides to include")
    args = parser.parse_args()
    requests = {"duplicate": duplicate_requests,
                "content": content_requests,
                "visual": lambda: visual_requests(args.offset, args.limit),
                "cleanup": cleanup_requests,
                "fit": fit_requests}[args.phase]()
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "sourceSlide": SOURCE_SLIDE,
                      "phase": args.phase,
                      "outputs": list(OUTPUTS),
                      "retainedFinalOutput": 90,
                      "requests": requests}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
