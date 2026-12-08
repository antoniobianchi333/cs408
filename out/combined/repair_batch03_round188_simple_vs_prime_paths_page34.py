#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 188.

Fall source page 34 / Keynote order 38 has two ordered All-at-Once events:
the lower-left question callout, then the right-hand simple/prime path lists.
The original native slide remains the complete final state; two editable clones
precede it to represent the static baseline and the callout-only state.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p63"
REQUIRED_REVISION = "p4pZR1vfQ9MP7Q"
OUTPUTS = (244, 245)
CLONE_PREFIX = "r188o"
ELEMENT_IDS = tuple(f"p63_i{i}" for i in range(1954, 1999))

# Source playback order. The callout is event one; all path-list bullets, text,
# and underline strokes are event two. The callout frame uses two coincident
# editable rectangles plus three rotated text boxes.
CALLOUT = ("p63_i1993", "p63_i1994", "p63_i1996", "p63_i1997", "p63_i1998")
PATH_LIST = tuple(f"p63_i{i}" for i in range(1977, 1991)) + ("p63_i1995",)

requests = []
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p63_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

for output, hidden in ((244, CALLOUT + PATH_LIST), (245, PATH_LIST)):
    clone = f"{CLONE_PREFIX}{output}"
    requests.extend(
        {"deleteObject": {"objectId": f"{clone}_{element.removeprefix('p63_')}"}}
        for element in hidden
    )

for offset, output in enumerate(OUTPUTS):
    requests.append({
        "updateSlidesPosition": {
            "slideObjectIds": [f"{CLONE_PREFIX}{output}"],
            "insertionIndex": 243 + offset,
        }
    })

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
