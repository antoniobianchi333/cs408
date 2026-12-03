#!/usr/bin/env python3
"""Emit revision-guarded native repairs for Input Space slide 24 states.

Outputs 251–252 are already ordered in the Batch 2 WIP as p64/p65. This restores
Source Sans Pro title/body metrics and aligns both editable callout text boxes
with their source banners. Output 251 is the popped-callout-only build, so its
premature question text object is removed; output 252 retains the question as
editable native text. The lower goal copy stays visible in both cumulative
states. Output 252's missing lower goal card and editable text are restored as
native objects. This generator never changes slide order or creates an image.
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
    elif slide_id == "p64":
        # The lower Goal text imported at 47 pt Arial and stayed horizontal,
        # although the exact source uses 32 pt Source Sans Pro on the same
        # -13 degree slope as its blue banner. Keep the wording editable and
        # restore the source emphasis on “smallest”.
        requests.append({"updateTextStyle": {
            "objectId": "p64_i1036",
            "textRange": {"type": "ALL"},
            "style": {"fontFamily": "Source Sans Pro",
                      "fontSize": {"magnitude": 32, "unit": "PT"},
                      "bold": False},
            "fields": "fontFamily,fontSize,bold",
        }})
        requests.append({"updateTextStyle": {
            "objectId": "p64_i1036",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 23,
                          "endIndex": 31},
            "style": {"bold": True},
            "fields": "bold",
        }})
        requests.append({"updatePageElementTransform": {
            "objectId": "p64_i1036",
            "applyMode": "ABSOLUTE",
            "transform": {
                "scaleX": 1.5619931635,
                "scaleY": 0.4450142960,
                "shearX": 0.1027396455,
                "shearY": -0.3606145362,
                "translateX": 2878840,
                "translateY": 6816860,
                "unit": "EMU",
            },
        }})
    if remove_early_question and "question" in objects:
        requests.append({"deleteObject": {"objectId": objects["question"]}})
    return requests


def build_requests(remove_early_question: bool = False) -> list[dict]:
    requests = [request for slide_id, objects in SLIDES.items()
                for request in slide_requests(
                    slide_id, objects,
                    remove_early_question=(remove_early_question and slide_id == "p64"),
                )]
    # The imported final state p65 omitted the lower cumulative Goal banner
    # and its text. Recreate the simple rotated card and keep its wording
    # editable; the textbox follows the same calibrated transform as p64_i1036.
    requests.extend([
        {"createShape": {
            "objectId": "r291o252goalcard",
            "shapeType": "RECTANGLE",
            "elementProperties": {
                "pageObjectId": "p65",
                "size": {
                    "width": {"magnitude": 567.396161, "unit": "PT"},
                    "height": {"magnitude": 193.001322, "unit": "PT"},
                },
                "transform": {
                    "scaleX": 0.987635, "scaleY": 0.987635,
                    "shearX": 0.156773, "shearY": -0.156773,
                    "translateX": 2751840, "translateY": 6600960,
                    "unit": "EMU",
                },
            },
        }},
        {"updateShapeProperties": {
            "objectId": "r291o252goalcard",
            "shapeProperties": {
                "shapeBackgroundFill": {"solidFill": {
                    "color": {"rgbColor": {
                        "red": 0.1882353, "green": 0.56078434,
                        "blue": 0.8156863,
                    }},
                    "alpha": 1,
                }},
                "outline": {
                    "outlineFill": {"solidFill": {
                        "color": {"rgbColor": {
                            "red": 0, "green": 0.29803923,
                            "blue": 0.49803922,
                        }},
                        "alpha": 1,
                    }},
                    "weight": {"magnitude": 10.656, "unit": "PT"},
                    "dashStyle": "SOLID",
                },
            },
            "fields": "shapeBackgroundFill,outline",
        }},
        {"createShape": {
            "objectId": "r291o252goaltext",
            "shapeType": "TEXT_BOX",
            "elementProperties": {
                "pageObjectId": "p65",
                "size": {
                    "width": {"magnitude": 3000000, "unit": "EMU"},
                    "height": {"magnitude": 3000000, "unit": "EMU"},
                },
                "transform": {
                    "scaleX": 1.5619931635, "scaleY": 0.4450142960,
                    "shearX": 0.1027396455, "shearY": -0.3606145362,
                    "translateX": 2878840, "translateY": 6816860,
                    "unit": "EMU",
                },
            },
        }},
        {"updateShapeProperties": {
            "objectId": "r291o252goaltext",
            "shapeProperties": {
                "shapeBackgroundFill": {"propertyState": "NOT_RENDERED"},
                "outline": {"propertyState": "NOT_RENDERED"},
                "contentAlignment": "TOP",
            },
            "fields": "shapeBackgroundFill,outline,contentAlignment",
        }},
        {"insertText": {
            "objectId": "r291o252goaltext",
            "insertionIndex": 0,
            "text": "Goal: Come up with the smallest set of blocks that satisfy this assumption",
        }},
        {"updateTextStyle": {
            "objectId": "r291o252goaltext",
            "textRange": {"type": "ALL"},
            "style": {
                "fontFamily": "Source Sans Pro",
                "fontSize": {"magnitude": 32, "unit": "PT"},
                "foregroundColor": {"opaqueColor": {"rgbColor": {
                    "red": 1, "green": 1, "blue": 1,
                }}},
                "bold": False,
            },
            "fields": "fontFamily,fontSize,foregroundColor,bold",
        }},
        {"updateTextStyle": {
            "objectId": "r291o252goaltext",
            "textRange": {"type": "FIXED_RANGE", "startIndex": 23,
                          "endIndex": 31},
            "style": {"bold": True},
            "fields": "bold",
        }},
        {"updateParagraphStyle": {
            "objectId": "r291o252goaltext",
            "textRange": {"type": "ALL"},
            "style": {"lineSpacing": 90, "alignment": "START"},
            "fields": "lineSpacing,alignment",
        }},
    ])
    return requests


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
