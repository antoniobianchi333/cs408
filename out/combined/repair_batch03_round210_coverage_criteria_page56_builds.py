#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 210.

Fall page 56 / Keynote order 60 contains one decoded By Paragraph build with
five chunks. The native import splits those paragraphs into editable bullet,
text-line, and underline objects; five clones reveal them cumulatively.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p85"
REQUIRED_REVISION = "u1sHWt-iLqmVYw"
CLONES = tuple(f"r210o{output}" for output in range(278, 283))
ELEMENT_IDS = tuple(f"p85_i{i}" for i in range(3731, 3776))

# The source build audit decodes one By Paragraph event and five chunks. The
# cached node count says four; there are no additional decoded build events.
# Chunk 1 also owns the native underline object beneath "Limitations:".
CHUNKS = {
    1: ("1719687", ("p85_i3732", "p85_i3733", "p85_i3734", "p85_i3744")),
    2: ("1720326", ("p85_i3735", "p85_i3736", "p85_i3737")),
    3: ("1719858", ("p85_i3738", "p85_i3739", "p85_i3740")),
    4: ("1718055", ("p85_i3741", "p85_i3742")),
    5: ("1720175", ("p85_i3743", "p85_i3745")),
}

requests = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p85_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

# State 1 is the baseline; each later clone retains one more source chunk.
for state, clone in enumerate(CLONES):
    for chunk_number in range(state + 1, 6):
        for old in CHUNKS[chunk_number][1]:
            requests.append({"deleteObject": {"objectId": f"{clone}_{old.removeprefix('p85_')}"}})

# Original p85 was output 278 / zero-based index 277 before expansion.
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {"slideObjectIds": [clone], "insertionIndex": 277 + offset}})

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
