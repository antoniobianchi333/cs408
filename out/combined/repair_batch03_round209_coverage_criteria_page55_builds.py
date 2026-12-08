#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 209.

Fall page 55 / Keynote order 59 uses a two-chunk By Paragraph question/answer
build followed by an All at Once hierarchy-symbol build. The original p84 is
the complete state; three editable clones precede it.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p84"
REQUIRED_REVISION = "OeVVAAF4k5peOA"
CLONES = ("r209o274", "r209o275", "r209o276")
ELEMENT_IDS = tuple(f"p84_i{i}" for i in range(3684, 3731))

# Keynote drawable 1720435 is the question/answer text object. The imported
# bullets are separate objects; chunk 1 reveals the question and its bullet,
# chunk 2 reveals the answer and its bullet. Drawable 1720858 maps to the
# hierarchy symbol p84_i3728 and appears in the final All at Once event.
DELETE_BY_STATE = {
    274: ("p84_i3704", "p84_i3705", "p84_i3706", "p84_i3708", "p84_i3728"),
    275: ("p84_i3706", "p84_i3708", "p84_i3728"),
    276: ("p84_i3728",),
}

requests = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p84_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

for output, hidden in DELETE_BY_STATE.items():
    clone = CLONES[output - 274]
    requests.extend(
        {"deleteObject": {"objectId": f"{clone}_{element.removeprefix('p84_')}"}}
        for element in hidden
    )

# Original p84 is output 274 / zero-based index 273 before this expansion.
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {"slideObjectIds": [clone], "insertionIndex": 273 + offset}})

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
