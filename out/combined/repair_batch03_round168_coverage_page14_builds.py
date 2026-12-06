#!/usr/bin/env python3
"""Emit revision-guarded Google Slides API requests for Round 168.

Graph-Based Coverage source PDF page 14 / Keynote order 16 has four manual
paragraph chunks around one automatic All-at-Once code reveal. Outputs 182-186
are: static baseline, question, program prompt plus auto code, first test case,
and final second test case. The retained final slide is p43 at output 186.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p43"
REQUIRED_REVISION = "6UmTrdfV4Tevig"
OUTPUTS = (182, 183, 184, 185)
CLONE_PREFIX = "r168v2o"
SUPERSEDED_CLONES = tuple(f"r168o{n}" for n in OUTPUTS)
ELEMENT_IDS = tuple(f"p43_i{i}" for i in range(1065, 1107))
DELETE = {
    182: tuple(range(1079, 1088)) + (1090,) + tuple(range(1099, 1107)),
    183: tuple(range(1079, 1088)) + (1090,) + tuple(range(1101, 1107)),
    184: tuple(range(1103, 1107)),
    185: (1105, 1106),
}

requests = [{"deleteObject": {"objectId": clone}} for clone in SUPERSEDED_CLONES]
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p43_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    requests.extend({"deleteObject": {"objectId": f"{clone}_i{element}"}} for element in DELETE[output])
for offset, output in enumerate(OUTPUTS):
    requests.append({"updateSlidesPosition": {"slideObjectIds": [f"{CLONE_PREFIX}{output}"], "insertionIndex": 181 + offset}})
print(json.dumps({"presentation_id": PRESENTATION_ID, "required_revision_id": REQUIRED_REVISION, "requests": requests}, indent=2))
