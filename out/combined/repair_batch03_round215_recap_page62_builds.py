#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 215.

Fall page 62 / Keynote order 66 has one decoded By Paragraph event with nine
chunks. The imported list is split across editable bullets and text lines;
the Today and Next Time underlines reveal with their corresponding headings.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p91"
REQUIRED_REVISION = "syRkau0IguGHFw"
CLONES = tuple(f"r215o{output}" for output in range(304, 313))
ELEMENT_IDS = tuple(f"p91_i{i}" for i in range(3920, 3946))

CHUNKS = {
    1: ("1580402", ("p91_i3921", "p91_i3922", "p91_i3941")),
    2: ("1580398", ("p91_i3923", "p91_i3924")),
    3: ("1580370", ("p91_i3925", "p91_i3926", "p91_i3927")),
    4: ("1580431", ("p91_i3928", "p91_i3929", "p91_i3930")),
    5: ("1580595", ("p91_i3931", "p91_i3932", "p91_i3933")),
    6: ("1663495", ("p91_i3934", "p91_i3935")),
    7: ("1663496", ("p91_i3936", "p91_i3937")),
    8: ("1663497", ("p91_i3938", "p91_i3939", "p91_i3942")),
    9: ("1798166", ("p91_i3940", "p91_i3943")),
}

requests = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p91_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

# Clones are the static baseline and the first eight cumulative reveal states.
# Original p91 remains the complete ninth-chunk state.
for state, clone in enumerate(CLONES):
    for chunk_number in range(state + 1, 10):
        for old in CHUNKS[chunk_number][1]:
            requests.append({"deleteObject": {"objectId": f"{clone}_{old.removeprefix('p91_')}"}})

# Original p91 was output 304 / zero-based index 303 before this expansion.
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {"slideObjectIds": [clone], "insertionIndex": 303 + offset}})

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
