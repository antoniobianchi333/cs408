#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 5 Round 12.

Active-logic source page 16 / Keynote order 17 has one all-at-once Observe
callout, followed by six By Paragraph chunks. Keep the complete native slide
as the final state and add six editable cumulative states before it.
"""
import json

PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p83"
REQUIRED_REVISION = "h1BBE5OaCG_kVg"
CLONES = tuple(f"b5p83s{i}" for i in range(1, 7))
ELEMENT_IDS = ("p83_i4912", "p83_i4913", *(f"p83_i{i}" for i in range(4914, 4943)))

# Source drawable 4418721's six By Paragraph chunks are represented by these
# imported page-element groups, in order:
# 1 Step 2; 2 Question 1 prompt; 3 its formula question; 4 t-top assignment;
# 5 t-bottom assignment; 6 Question 2. The All-at-Once Observe callout is
# already visible in every state below. The callout elements are 4932–4942.
STEP2 = ("p83_i4915", "p83_i4916", "p83_i4917")
QUESTION1 = ("p83_i4918", "p83_i4919")
QUESTION1_FORMULA = ("p83_i4920",)
TOP_ASSIGNMENT = tuple(f"p83_i{i}" for i in range(4921, 4926))
BOTTOM_ASSIGNMENT = tuple(f"p83_i{i}" for i in range(4926, 4931))
QUESTION2 = ("p83_i4931", "p83_i4934")
BODY_CHUNKS = (STEP2, QUESTION1, QUESTION1_FORMULA, TOP_ASSIGNMENT,
               BOTTOM_ASSIGNMENT, QUESTION2)

delete_by_state = {}
for visible_chunks, clone in enumerate(CLONES):
    hidden = tuple(element for chunk in BODY_CHUNKS[visible_chunks:]
                   for element in chunk)
    delete_by_state[clone] = hidden

requests = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p83_')}"
                       for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE,
                                           "objectIds": object_ids}})

for clone, hidden in delete_by_state.items():
    requests.extend({"deleteObject": {"objectId": f"{clone}_{element.removeprefix('p83_')}"}}
                    for element in hidden)

# Original p83 is currently output 98 / zero-based index 97.
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {
        "slideObjectIds": [clone], "insertionIndex": 97 + offset}})

print(json.dumps({"presentation_id": PRESENTATION_ID,
                  "required_revision_id": REQUIRED_REVISION,
                  "requests": requests}, separators=(",", ":")))
