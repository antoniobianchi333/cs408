#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 214.

Fall page 61 / Keynote order 65 has one decoded By Bullet Group event with
three chunks. The imported bullet groups span multiple editable text objects.
Three clones retain the static baseline and cumulative states 1 and 1–2.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p90"
REQUIRED_REVISION = "6bl7INNvswFT6g"
CLONES = ("r214o300", "r214o301", "r214o302")
ELEMENT_IDS = tuple(f"p90_i{i}" for i in range(3907, 3920))

CHUNKS = {
    1: ("1717985", ("p90_i3909", "p90_i3910", "p90_i3911")),
    2: ("1720839", ("p90_i3912", "p90_i3913", "p90_i3914", "p90_i3915")),
    3: ("1718992", ("p90_i3916", "p90_i3917", "p90_i3919")),
}

requests = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p90_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

# Clones are the baseline, chunk 1, and chunks 1–2. Original p90 remains
# complete and includes the static title underline (p90_i3918).
for state, clone in enumerate(CLONES):
    for chunk_number in range(state + 1, 4):
        for old in CHUNKS[chunk_number][1]:
            requests.append({"deleteObject": {"objectId": f"{clone}_{old.removeprefix('p90_')}"}})

# Original p90 was output 300 / zero-based index 299 before this expansion.
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {"slideObjectIds": [clone], "insertionIndex": 299 + offset}})

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
