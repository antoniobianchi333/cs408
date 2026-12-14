#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 6 Round 126.

Selected Mutation Testing PDF page 25 / Keynote order 30 / source slide
2860744 contains eight By Paragraph chunks plus one automatic drop-build of
the professor image. The complete native p26 remains the final frame; four
cumulative copies group the eight paragraph chunks into four readable stages.
"""
import json

PRESENTATION_ID = "1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg"
SOURCE = "p26"
REQUIRED_REVISION = "KVW2tgeh7OCYYQ"
CLONES = tuple(f"b6p26state{i}" for i in range(1, 5))
ELEMENT_IDS = tuple(f"p26_i{i}" for i in range(1654, 1679))

# Paragraph chunks 1–8 map in order to these eight native line groups. The
# split final sentence occupies p26_i1673 and p26_i1675; underline connector
# p26_i1674 remains with that sentence. Title, bullets, margins and source
# imagery remain present throughout. The automatic drop-build is not needed
# for the instructional sequence and the complete source final frame is kept.
CHUNKS = (
    ("p26_i1656", "p26_i1657"),
    ("p26_i1658", "p26_i1659", "p26_i1660", "p26_i1661"),
    ("p26_i1662", "p26_i1663"),
    ("p26_i1664", "p26_i1665", "p26_i1666", "p26_i1667",
     "p26_i1668", "p26_i1669", "p26_i1670", "p26_i1671",
     "p26_i1672", "p26_i1673", "p26_i1674", "p26_i1675"),
)
# Four cumulative reveals; all object IDs after the current stage are hidden.
visible_counts = (1, 2, 3, 4)
requests = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_i{old.rsplit('_i', 1)[1]}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})
for i, clone in enumerate(CLONES):
    hidden = [element for chunk in CHUNKS[visible_counts[i]:] for element in chunk]
    requests.extend({"deleteObject": {"objectId": f"{clone}_i{element.rsplit('_i', 1)[1]}"}}
                     for element in hidden)
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {"slideObjectIds": [clone], "insertionIndex": 44 + offset}})
print(json.dumps({"presentation_id": PRESENTATION_ID,
                  "required_revision_id": REQUIRED_REVISION,
                  "requests": requests}, separators=(",", ":")))
