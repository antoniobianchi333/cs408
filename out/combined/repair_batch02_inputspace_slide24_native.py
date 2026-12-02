#!/usr/bin/env python3
"""Emit revision-guarded native repairs for Input Space slide 24 states.

Outputs 251–252 are already ordered in the Batch 2 WIP as p64/p65. This
restores the pilot-confirmed Source Sans Pro title/body metrics. Output 251 is
the popped-callout-only build, so its premature question text object is removed;
output 252 retains the question and styles its body as an editable native text
box. The request generator never changes slide order or creates an image.
"""
from __future__ import annotations
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDES = {
    "p64": {"title": "p64_i924", "body": "p64_i925", "question": "p64_i1038"},
    "p65": {"title": "p65_i1039", "body": "p65_i1040"},
}
PARAGRAPHS = ((0, 84), (84, 191), (191, 263))
BODY_RUNS = ((0, 83, 36), (84, 190, 34), (191, 262, 34))
BOLD_RUNS = ((22, 39), (107, 117), (130, 140), (256, 261))
BLUE = {"red": 0.1882353, "green": 0.56078434, "blue": 0.8156863}
PURPLE = {"red": 0.48235294, "green": 0.21568628, "blue": 0.5019608}
BLACK = {"red": 0, "green": 0, "blue": 0}


def update_text(object_id: str, start: int, end: int, style: dict,
                fields: str) -> dict:
    return {"updateTextStyle": {
        "objectId": object_id,
        "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                      "endIndex": end},
        "style": style,
        "fields": fields,
    }}


def slide_requests(slide_id: str, objects: dict[str, str],
                   remove_early_question: bool = False) -> list[dict]:
    requests: list[dict] = [{"updateTextStyle": {
        "objectId": objects["title"],
        "textRange": {"type": "ALL"},
        "style": {"fontFamily": "Source Sans Pro",
                  "fontSize": {"magnitude": 59, "unit": "PT"}},
        "fields": "fontFamily,fontSize",
    }}, {"updateTextStyle": {
        "objectId": objects["body"],
        "textRange": {"type": "ALL"},
        "style": {"fontFamily": "Source Sans Pro"},
        "fields": "fontFamily",
    }}]
    # Set paragraphs first to retain the 16.2 pt list marker; restore only the
    # narrative character ranges and stop before each newline.
    for start, end in PARAGRAPHS:
        requests.append(update_text(objects["body"], start, end,
            {"fontSize": {"magnitude": 16.2, "unit": "PT"}}, "fontSize"))
    for start, end, size in BODY_RUNS:
        requests.append(update_text(objects["body"], start, end,
            {"fontFamily": "Source Sans Pro",
             "fontSize": {"magnitude": size, "unit": "PT"}},
            "fontFamily,fontSize"))
    for start, end in BOLD_RUNS:
        requests.append(update_text(objects["body"], start, end,
            {"bold": True}, "bold"))
    requests.append(update_text(objects["body"], 22, 39,
        {"foregroundColor": {"opaqueColor": {"rgbColor": BLUE}}},
        "foregroundColor"))
    requests.append(update_text(objects["body"], 256, 261,
        {"foregroundColor": {"opaqueColor": {"rgbColor": PURPLE}}},
        "foregroundColor"))
    requests.append(update_text(objects["body"], 241, 244,
        {"foregroundColor": {"opaqueColor": {"rgbColor": BLACK}}},
        "foregroundColor"))
    if slide_id == "p65":
        # The exact Fall source embeds Source Sans Pro. The imported 32 pt
        # question rendered horizontally in the native Google PDF. Restore its
        # source 32 pt size, then rotate the box to the callout's slope below.
        requests.append({"updateTextStyle": {
            "objectId": "p65_i1151",
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 32, "unit": "PT"}},
            "fields": "fontFamily,fontSize",
        }})
        # The source question follows the callout's -13 degree upward slope.
        # Rotate its imported horizontal text box about the upper-left anchor.
        requests.append({"updatePageElementTransform": {
            "objectId": "p65_i1151",
            "applyMode": "ABSOLUTE",
            "transform": {
                "scaleX": 1.5619931635,
                "scaleY": 0.4450142960,
                "shearX": 0.1027396455,
                "shearY": -0.3606145362,
                "translateX": 7835400,
                "translateY": 3230280,
                "unit": "EMU",
            },
        }})
    if remove_early_question and "question" in objects:
        requests.append({"deleteObject": {"objectId": objects["question"]}})
    return requests


def build_requests(remove_early_question: bool = False) -> list[dict]:
    return [request for slide_id, objects in SLIDES.items()
            for request in slide_requests(
                slide_id, objects,
                remove_early_question=(remove_early_question and slide_id == "p64"),
            )]


if __name__ == "__main__":
    parser = __import__("argparse").ArgumentParser(description=__doc__)
    parser.add_argument(
        "--remove-early-question", action="store_true",
        help="one-time state repair: delete the premature p64 question object",
    )
    args = parser.parse_args()
    print(json.dumps({"presentationId": PRESENTATION_ID,
                      "targetSlides": list(SLIDES),
                      "requests": build_requests(args.remove_early_question)}, indent=2))
