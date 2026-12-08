#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 189.

Fall source page 35 / Keynote order 39 has one By Paragraph event with two
chunks. The original native slide remains the complete state; two editable
clones precede it for the title/CFG baseline and the definition-only state.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p64"
REQUIRED_REVISION = "q8pYvrNupjYAoQ"
OUTPUTS = (247, 248)
CLONE_PREFIX = "r189o"
ELEMENT_IDS = tuple(f"p64_i{i}" for i in range(1999, 2041))

CHUNKS = {
    1: ("1720752", ("p64_i2000", "p64_i2001", "p64_i2002", "p64_i2003")),
    2: ("1718277", ("p64_i2004", "p64_i2005", "p64_i2006", "p64_i2007")),
}

requests = []
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p64_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

for output, hidden_chunks in ((247, (1, 2)), (248, (2,))):
    clone = f"{CLONE_PREFIX}{output}"
    hidden = [element for chunk in hidden_chunks for element in CHUNKS[chunk][1]]
    requests.extend(
        {"deleteObject": {"objectId": f"{clone}_{element.removeprefix('p64_')}"}}
        for element in hidden
    )

for offset, output in enumerate(OUTPUTS):
    requests.append({
        "updateSlidesPosition": {
            "slideObjectIds": [f"{CLONE_PREFIX}{output}"],
            "insertionIndex": 246 + offset,
        }
    })

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
