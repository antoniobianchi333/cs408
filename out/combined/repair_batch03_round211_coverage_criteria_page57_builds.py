#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 211.

Fall page 57 / Keynote order 61 has one decoded By Paragraph event with four
chunks. The native import represents those paragraphs in separate editable
bullet/text groups; four clones preserve the baseline and cumulative states.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p86"
REQUIRED_REVISION = "ERnI5kcFV2EpMQ"
CLONES = tuple(f"r211o{output}" for output in range(284, 288))
ELEMENT_IDS = tuple(f"p86_i{i}" for i in range(3776, 3818))

# The decoded source has one apple:bc-appear By Paragraph event. Its cached
# node count is 3; the decoded table has one event with four chunks.
CHUNKS = {
    1: ("1717876", ("p86_i3777", "p86_i3778")),
    2: ("1718279", ("p86_i3779", "p86_i3780", "p86_i3781", "p86_i3782")),
    3: ("1719284", ("p86_i3783", "p86_i3784", "p86_i3785")),
    4: ("1718410", ("p86_i3786", "p86_i3787")),
}

requests = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p86_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

# Four clones represent baseline plus chunks 1, 1–2, and 1–3. Original p86
# remains the complete source state with chunk 4 visible.
for state, clone in enumerate(CLONES):
    for chunk_number in range(state + 1, 5):
        for old in CHUNKS[chunk_number][1]:
            requests.append({"deleteObject": {"objectId": f"{clone}_{old.removeprefix('p86_')}"}})

# Original p86 was output 284 / zero-based index 283 before expansion.
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {"slideObjectIds": [clone], "insertionIndex": 283 + offset}})

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
