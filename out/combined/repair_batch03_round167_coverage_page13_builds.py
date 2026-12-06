#!/usr/bin/env python3
"""Emit the revision-guarded Google Slides API requests for Round 167.

Coverage page 13 / Keynote order 15 has four manual By Paragraph chunks:
criteria definition, question, answer, and closing guide. Its separate
automatic footnote chunk is shown with the answer. The retained final slide
p42 is output 181; four native clones precede it as outputs 177-180.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p42"
REQUIRED_REVISION = "7m4y-GqqS9v9VQ"
OUTPUTS = (177, 178, 179, 180)
ELEMENT_IDS = tuple(f"p42_i{i}" for i in range(1014, 1065))
DELETE = {
    177: tuple(range(1016, 1033)) + (1064,),
    178: tuple(range(1026, 1033)) + (1064,),
    179: (1028, 1029, 1030, 1031, 1032, 1064),
    180: (1030, 1031, 1032),
}

requests = []
for output in OUTPUTS:
    clone = f"r167o{output}"
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p42_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})
for output in OUTPUTS:
    clone = f"r167o{output}"
    requests.extend({"deleteObject": {"objectId": f"{clone}_i{element}"}} for element in DELETE[output])
for offset, output in enumerate(OUTPUTS):
    requests.append({"updateSlidesPosition": {"slideObjectIds": [f"r167o{output}"], "insertionIndex": 176 + offset}})
print(json.dumps({"presentation_id": PRESENTATION_ID, "required_revision_id": REQUIRED_REVISION, "requests": requests}, indent=2))
