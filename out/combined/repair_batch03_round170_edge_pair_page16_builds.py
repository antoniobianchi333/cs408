#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Round 170.

Fall structural-coverage page 16 / Keynote order 18 has five By Paragraph
chunks: an automatic definition, a manual Example label, an automatic paths
introduction, a manual six-path list, and a manual subsumption conclusion.
Outputs 188-191 are the four observable cumulative states; p45 remains final.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p45"
REQUIRED_REVISION = "kyQYvRA9xKObTw"
OUTPUTS = (188, 189, 190)
CLONE_PREFIX = "r170o"
ELEMENT_IDS = tuple(f"p45_i{i}" for i in range(1154, 1196))
DELETE = {
    # Opening automatic chunk 1 is visible when the slide first appears.
    188: (1160, 1161, 1162, 1163, 1164, 1165, 1166, 1167, 1168, 1169),
    # Manual chunk 2 and automatic chunk 3 appear together after one click.
    189: (1164, 1165, 1166, 1167, 1169),
    # Manual chunk 4 adds the six paths; manual chunk 5 remains for p45.
    190: (1167, 1169),
}

requests = []
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p45_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    requests.extend(
        {"deleteObject": {"objectId": f"{clone}_i{element}"}}
        for element in DELETE[output]
    )
for offset, output in enumerate(OUTPUTS):
    requests.append({"updateSlidesPosition": {"slideObjectIds": [f"{CLONE_PREFIX}{output}"], "insertionIndex": 187 + offset}})
print(json.dumps({"presentation_id": PRESENTATION_ID, "required_revision_id": REQUIRED_REVISION, "requests": requests}, indent=2))
