#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 183.

Fall structural-coverage page 29 / Keynote order 33 has ten ordered build
chunks: four definition paragraphs alternating with subset symbols and three
boxed criterion labels. Outputs 206–214 are the first nine cumulative states;
the retained original slide is the complete tenth state at output 215.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p58"
REQUIRED_REVISION = "1koAeHep9PcNEg"
OUTPUTS = tuple(range(206, 215))
CLONE_PREFIX = "r183o"
ELEMENT_IDS = tuple(f"p58_i{i}" for i in range(1752, 1781))

# Source build chunk -> Google Slides page elements.
CHUNKS = {
    1: (1753, 1754),                         # Node Coverage definition
    2: (1776,),                              # subset symbol below Node Coverage
    3: (1766, 1767, 1771),                  # Edge Coverage box and label
    4: (1755, 1756, 1757),                  # Edge Coverage definition
    5: (1778,),                              # subset symbol below Edge Coverage
    6: (1769, 1770, 1774),                  # Edge-Pair Coverage box and label
    7: (1758, 1759, 1760),                  # Edge-Pair Coverage definition
    8: (1777,),                              # subset symbol below Edge-Pair Coverage
    9: (1772, 1773, 1775),                  # Complete Path Coverage box and label
    10: (1761, 1762, 1765),                 # Complete Path Coverage definition
}

requests = []
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p58_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

for state, output in enumerate(OUTPUTS, start=1):
    clone = f"{CLONE_PREFIX}{output}"
    hidden = [element for chunk in range(state + 1, 11) for element in CHUNKS[chunk]]
    requests.extend(
        {"deleteObject": {"objectId": f"{clone}_i{element}"}}
        for element in hidden
    )

for offset, output in enumerate(OUTPUTS):
    requests.append({
        "updateSlidesPosition": {
            "slideObjectIds": [f"{CLONE_PREFIX}{output}"],
            "insertionIndex": 205 + offset,
        }
    })

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
