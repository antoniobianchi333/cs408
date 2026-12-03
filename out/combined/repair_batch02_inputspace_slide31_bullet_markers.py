#!/usr/bin/env python3
"""Emit editable marker-overlays for Input Space source slide 31 (outputs 268–274).

The imported paragraphs already use native Google Slides list bullets and keep
their semantic list structure. Google renders their bullet glyph as a large,
high-set black circle, while the exact Fall PDF uses a smaller, lower Source
Sans Pro bullet. This generator keeps the native bullets underneath, covers
only their glyphs with white editable rectangles, and adds editable black
ellipses at positions/sizes measured from the 150 dpi exact-source render.
Body text, native list semantics, paragraph geometry, source order, and notes
are unchanged. The additions are transparent to the text and are not images.

Run the generated requests against a freshly read native revision, guarded by
requiredRevisionId. Export a fresh Google PDF, then inspect outputs 268–274 at
150 dpi against exact Fall PDF page 31. If the source/WIP slide dimensions,
render scale, positions, or source marker styling change, remeasure first.
"""
from __future__ import annotations

import json
import sys

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_IDS = tuple(f"r140s{i}" for i in range(1, 8))
OUTPUTS = tuple(range(268, 275))

# (left, top, right, bottom), in pixels from the same-size 150 dpi PNGs.
SOURCE_MARKERS = (
    (168, 477, 186, 496),
    (210, 581, 228, 600),
    (268, 686, 286, 705),
    (268, 790, 286, 809),
    (268, 894, 286, 913),
    (210, 998, 228, 1017),
    (210, 1196, 228, 1215),
)
WIP_MARKERS = (
    (166, 452, 197, 483),
    (207, 555, 238, 586),
    (266, 660, 297, 691),
    (266, 765, 297, 796),
    (266, 869, 297, 900),
    (207, 974, 238, 1005),
    (207, 1173, 238, 1204),
)

# The source PNGs are 2134 x 1600 pixels and the native slide is 1024 x 768 pt.
# Use the actual page scale; the former 1280 denominator shifted overlay
# coordinates and sizes by 25 percent, leaving the imported bullets visible.
PIXELS_PER_NATIVE_POINT = 2134 / 1024
EMU_PER_POINT = 12700


def emu(px: float) -> int:
    return round(px / PIXELS_PER_NATIVE_POINT * EMU_PER_POINT)


def requests() -> list[dict]:
    result: list[dict] = []
    for state_index, (slide_id, output) in enumerate(zip(SLIDE_IDS, OUTPUTS), start=1):
        for marker_index in range(state_index):
            sx0, sy0, sx1, sy1 = SOURCE_MARKERS[marker_index]
            wx0, wy0, wx1, wy1 = WIP_MARKERS[marker_index]
            prefix = f"r298bo{output}m{marker_index+1:02d}"
            # Extend the white patch slightly past the imported marker's
            # antialiased edge, while leaving a clear gap before body text.
            mask_left, mask_top = wx0 - 3, wy0 - 3
            mask_right, mask_bottom = wx1 + 3, wy1 + 3
            for suffix, shape_type, box, fill in (
                ("mask", "RECTANGLE", (mask_left, mask_top, mask_right, mask_bottom), (1, 1, 1)),
                ("dot", "ELLIPSE", (sx0, sy0, sx1, sy1), (0, 0, 0)),
            ):
                object_id = f"{prefix}_{suffix}"
                x0, y0, x1, y1 = box
                result.append({"createShape": {
                    "objectId": object_id,
                    "shapeType": shape_type,
                    "elementProperties": {
                        "pageObjectId": slide_id,
                        "size": {"width": {"magnitude": emu(x1-x0), "unit": "EMU"},
                                 "height": {"magnitude": emu(y1-y0), "unit": "EMU"}},
                        "transform": {"scaleX": 1, "scaleY": 1,
                                      "translateX": emu(x0), "translateY": emu(y0), "unit": "EMU"},
                    },
                }})
                result.append({"updateShapeProperties": {
                    "objectId": object_id,
                    "shapeProperties": {
                        "shapeBackgroundFill": {"solidFill": {"color": {"rgbColor": {
                            "red": fill[0], "green": fill[1], "blue": fill[2]}}}},
                        "outline": {"propertyState": "NOT_RENDERED"},
                    },
                    "fields": "shapeBackgroundFill.solidFill.color,outline.propertyState",
                }})
    return result


def zorder_requests() -> list[dict]:
    """Bring white masks above the imported text, then editable dots above masks."""
    result: list[dict] = []
    for state_index, slide_id in enumerate(SLIDE_IDS, start=1):
        body_id = f"r140b{state_index}"
        masks = [f"r298bo{OUTPUTS[state_index-1]}m{i:02d}_mask" for i in range(1, state_index+1)]
        dots = [f"r298bo{OUTPUTS[state_index-1]}m{i:02d}_dot" for i in range(1, state_index+1)]
        for object_id in masks:
            result.append({"updateShapeProperties": {
                "objectId": object_id,
                "shapeProperties": {
                    "shapeBackgroundFill": {
                        "propertyState": "RENDERED",
                        "solidFill": {"color": {"rgbColor": {"red": 1, "green": 1, "blue": 1}}, "alpha": 1},
                    },
                },
                "fields": "shapeBackgroundFill.propertyState,shapeBackgroundFill.solidFill.color,shapeBackgroundFill.solidFill.alpha",
            }})
        # Explicitly put the transparent narrative-text container behind its
        # white masks; returned pageElements order alone is not a reliable
        # substitute for a rendered z-order check.
        result.append({"updatePageElementsZOrder": {
            "pageElementObjectIds": [body_id],
            "operation": "SEND_TO_BACK",
        }})
        result.append({"updatePageElementsZOrder": {
            "pageElementObjectIds": masks,
            "operation": "BRING_TO_FRONT",
        }})
        result.append({"updatePageElementsZOrder": {
            "pageElementObjectIds": dots,
            "operation": "BRING_TO_FRONT",
        }})
    return result


def cleanup_requests() -> list[dict]:
    """Remove the first misplaced overlay set before creating corrected geometry."""
    return [{"deleteObject": {"objectId": f"r298o{output}m{i:02d}_{kind}"}}
            for state_index, output in enumerate(OUTPUTS, start=1)
            for i in range(1, state_index+1)
            for kind in ("mask", "dot")]


if __name__ == "__main__":
    generated = cleanup_requests() + requests() if "--rebuild" in sys.argv else zorder_requests() if "--zorder" in sys.argv else requests()
    print(json.dumps({"presentationId": PRESENTATION_ID, "requests": generated}, separators=(",", ":")))
