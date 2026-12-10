#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 5 Round 13.

Active-logic source PDF page 17 / Keynote order 18 has one By Paragraph event
with four chunks: the introductory clause-coverage statement, then its A, B,
and C criteria. Keep the complete native p84 as the fourth state and add three
editable cumulative states before it.
"""
import json

PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p84"
REQUIRED_REVISION = "ru9ScPVTYPYcGQ"
CLONES = tuple(f"b5p84s{i}" for i in range(1, 4))
ELEMENT_IDS = tuple(f"p84_i{i}" for i in range(4943, 4963))

# The four decoded Keynote By Paragraph chunks map to: (1) the introductory
# bullet and t-top/t-bottom statement, (2) criterion A, (3) criterion B, and
# (4) criterion C. Superscript underline decorations stay with the intro.
INTRO = tuple(f"p84_i{i}" for i in range(4946, 4955))
CRITERION_A = ("p84_i4955", "p84_i4956")
CRITERION_B = ("p84_i4957", "p84_i4958", "p84_i4959")
CRITERION_C = ("p84_i4960", "p84_i4961", "p84_i4962")
BODY_CHUNKS = (INTRO, CRITERION_A, CRITERION_B, CRITERION_C)

# Each clone is a cumulative state before one later Keynote paragraph appears.
delete_by_state = {
    CLONES[0]: CRITERION_A + CRITERION_B + CRITERION_C,
    CLONES[1]: CRITERION_B + CRITERION_C,
    CLONES[2]: CRITERION_C,
}

requests = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p84_')}"
                       for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE,
                                           "objectIds": object_ids}})

for clone, hidden in delete_by_state.items():
    requests.extend({"deleteObject": {"objectId": f"{clone}_{element.removeprefix('p84_')}"}}
                    for element in hidden)

# p84 is currently at position 105 (zero-based insertion index 104).
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {
        "slideObjectIds": [clone], "insertionIndex": 104 + offset}})

print(json.dumps({"presentation_id": PRESENTATION_ID,
                  "required_revision_id": REQUIRED_REVISION,
                  "requests": requests}, separators=(",", ":")))
