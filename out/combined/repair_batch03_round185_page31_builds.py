#!/usr/bin/env python3
"""Emit guarded Slides API requests for Batch 3 Round 185.

Fall structural-coverage page 31 / Keynote order 35 has six playback chunks.
Each reveals one right-branch containment arrow or coverage label. The source
static slide is retained as state 6; five cumulative clones become outputs
222–226.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p60"
REQUIRED_REVISION = "Hy3Oqeikb3_jAg"
OUTPUTS = tuple(range(222, 227))
CLONE_PREFIX = "r185o"
ELEMENT_IDS = tuple(f"p60_i{i}" for i in range(1819, 1849))

# Playback order comes from build_chunk_order in the decoded Keynote audit.
# Each source drawable was crosswalked to the matching native editable shape.
CHUNKS = {
    1: ("1714413", "p60_i1840"),  # containment arrow above Prime Path
    2: ("1714361", "p60_i1837"),  # Prime Path Coverage
    3: ("1714326", "p60_i1845"),  # containment arrow above Complete Round Trip
    4: ("1714325", "p60_i1843"),  # Complete Round Trip Coverage
    5: ("1714388", "p60_i1846"),  # containment arrow above Simple Round Trip
    6: ("1714431", "p60_i1844"),  # Simple Round Trip Coverage
}

requests = []
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p60_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

for state, output in enumerate(OUTPUTS, start=1):
    clone = f"{CLONE_PREFIX}{output}"
    hidden = [CHUNKS[chunk][1] for chunk in range(state + 1, 7)]
    requests.extend(
        {"deleteObject": {"objectId": f"{clone}_{element.removeprefix('p60_')}"}}
        for element in hidden
    )

for offset, output in enumerate(OUTPUTS):
    requests.append({
        "updateSlidesPosition": {
            "slideObjectIds": [f"{CLONE_PREFIX}{output}"],
            "insertionIndex": 221 + offset,
        }
    })

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
