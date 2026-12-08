#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 213.

Fall page 59 / Keynote order 63 has one decoded By Paragraph event with four
chunks. The native import splits paragraphs into editable bullet and text-line
objects; four clones retain the baseline and cumulative states.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p88"
REQUIRED_REVISION = "XPLnCWpkmOM6Ug"
CLONES = tuple(f"r213o{output}" for output in range(294, 298))
ELEMENT_IDS = tuple(f"p88_i{i}" for i in range(3860, 3877))

# Node cache count is 3; the decoded source table contains one
# apple:bc-appear By Paragraph event with these four chunks.
CHUNKS = {
    1: ("1719316", ("p88_i3862", "p88_i3863", "p88_i3864", "p88_i3865")),
    2: ("1830951", ("p88_i3866", "p88_i3867")),
    3: ("1830952", ("p88_i3868", "p88_i3869", "p88_i3870")),
    4: ("1830953", ("p88_i3871", "p88_i3872", "p88_i3876")),
}

requests = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p88_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

# Four clones retain the baseline and states through chunks 1, 1–2, and 1–3;
# original p88 is the complete state with chunk 4 visible.
for state, clone in enumerate(CLONES):
    for chunk_number in range(state + 1, 5):
        for old in CHUNKS[chunk_number][1]:
            requests.append({"deleteObject": {"objectId": f"{clone}_{old.removeprefix('p88_')}"}})

# Original p88 was output 294 / zero-based index 293 before expansion.
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {"slideObjectIds": [clone], "insertionIndex": 293 + offset}})

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
