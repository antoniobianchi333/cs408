#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 184.

Fall structural-coverage page 30 / Keynote order 34 has six ordered chunks:
the Key assumption callout followed by five definition paragraphs. Outputs
216–220 are the first five cumulative states; retained p59 is state six.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p59"
REQUIRED_REVISION = "RwoODzPibcnVzQ"
OUTPUTS = tuple(range(216, 221))
CLONE_PREFIX = "r184o"
ELEMENT_IDS = tuple(f"p59_i{i}" for i in range(1781, 1819))

# Playback order is build_chunk_order, not slide_build_order.
CHUNKS = {
    1: (1813, 1814, 1816, 1817, 1818),  # Key assumption callout and underline
    2: (1782, 1783),                    # Node Coverage paragraph
    3: (1784, 1785, 1786),              # Edge Coverage paragraph
    4: (1787, 1788, 1789),              # Edge-Pair Coverage paragraph
    5: (1790, 1791, 1792),              # Complete Path Coverage paragraph
    6: (1793, 1794, 1795, 1798),        # Loop limitation paragraph and underline
}

requests = []
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p59_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

for state, output in enumerate(OUTPUTS, start=1):
    clone = f"{CLONE_PREFIX}{output}"
    hidden = [element for chunk in range(state + 1, 7) for element in CHUNKS[chunk]]
    requests.extend(
        {"deleteObject": {"objectId": f"{clone}_i{element}"}}
        for element in hidden
    )

for offset, output in enumerate(OUTPUTS):
    requests.append({
        "updateSlidesPosition": {
            "slideObjectIds": [f"{CLONE_PREFIX}{output}"],
            "insertionIndex": 215 + offset,
        }
    })

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
