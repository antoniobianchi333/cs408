#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 212.

Fall page 58 / Keynote order 62 has one decoded By Paragraph event with four
chunks. The imported editable slide splits the four paragraphs into bullets
and text lines; four clones retain the baseline and progressive states.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p87"
REQUIRED_REVISION = "ERnI5kcFV2EpMQ"
CLONES = tuple(f"r212o{output}" for output in range(289, 293))
ELEMENT_IDS = tuple(f"p87_i{i}" for i in range(3818, 3860))

# The node cache reports three events; the decoded source table contains one
# apple:bc-appear By Paragraph event with these four ordered chunks.
CHUNKS = {
    1: ("1719901", ("p87_i3819", "p87_i3820")),
    2: ("1719205", ("p87_i3821", "p87_i3822", "p87_i3823", "p87_i3824")),
    3: ("1719375", ("p87_i3825", "p87_i3826")),
    4: ("1718650", ("p87_i3827", "p87_i3828", "p87_i3829")),
}

requests = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p87_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

# Four clones retain baseline, then cumulative chunks 1, 1–2, and 1–3. The
# original p87 remains the completed source state with chunk 4 visible.
for state, clone in enumerate(CLONES):
    for chunk_number in range(state + 1, 5):
        for old in CHUNKS[chunk_number][1]:
            requests.append({"deleteObject": {"objectId": f"{clone}_{old.removeprefix('p87_')}"}})

# Original p87 was output 289 / zero-based index 288 before expansion.
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {"slideObjectIds": [clone], "insertionIndex": 288 + offset}})

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
