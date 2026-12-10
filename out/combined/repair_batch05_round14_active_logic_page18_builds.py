#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 5 Round 14.

Active-logic source PDF page 18 / Keynote order 19 has one six-chunk
"By Paragraph" event. Preserve the complete native p85 as the sixth state
and add five cumulative static states before it. Chunk groups follow the six
source paragraphs: predicate prompt, test-set prompt, test set, and criteria
A, B, and C. Each text fragment and its bullet/underline decoration stays
together as that paragraph appears.
"""
import json

PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p85"
REQUIRED_REVISION = "u60giBn-mCcffQ"
CLONES = tuple(f"b5p85s{i}" for i in range(1, 6))
ELEMENT_IDS = tuple(f"p85_i{i}" for i in range(4963, 4983))

# Keep title/slide chrome, the hidden template shape, and the underline below
# the title in every state. Body objects are split into the six source chunks.
CHUNK_1 = ("p85_i4966", "p85_i4967")
CHUNK_2 = ("p85_i4968", "p85_i4969", "p85_i4970")
CHUNK_3 = ("p85_i4971",)
CHUNK_4 = ("p85_i4972", "p85_i4973", "p85_i4979")
CHUNK_5 = ("p85_i4974", "p85_i4975", "p85_i4976", "p85_i4980")
CHUNK_6 = ("p85_i4977", "p85_i4978", "p85_i4981", "p85_i4982")
CHUNKS = (CHUNK_1, CHUNK_2, CHUNK_3, CHUNK_4, CHUNK_5, CHUNK_6)

# Clones display the first n chunks. The original p85 remains the complete
# sixth state; only later paragraphs are removed from each preceding clone.
delete_by_state = {
    CLONES[0]: sum(CHUNKS[1:], ()),
    CLONES[1]: sum(CHUNKS[2:], ()),
    CLONES[2]: sum(CHUNKS[3:], ()),
    CLONES[3]: sum(CHUNKS[4:], ()),
    CLONES[4]: CHUNK_6,
}

requests = []
for clone in CLONES:
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p85_')}"
                       for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE,
                                           "objectIds": object_ids}})

for clone, hidden in delete_by_state.items():
    requests.extend({"deleteObject": {"objectId": f"{clone}_{element.removeprefix('p85_')}"}}
                    for element in hidden)

# p85 is currently at output 109 (zero-based insertion index 108).
for offset, clone in enumerate(CLONES):
    requests.append({"updateSlidesPosition": {
        "slideObjectIds": [clone], "insertionIndex": 108 + offset}})

print(json.dumps({"presentation_id": PRESENTATION_ID,
                  "required_revision_id": REQUIRED_REVISION,
                  "requests": requests}, separators=(",", ":")))
