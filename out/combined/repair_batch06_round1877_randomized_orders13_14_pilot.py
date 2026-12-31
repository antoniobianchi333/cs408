#!/usr/bin/env python3
"""Prepare guarded speaker-note update requests for the Order 13–14 Pilot.

Slide staging and order were verified through the connected Slides API. This
script replaces copied endpoint narration on intermediate frames with a
source-aligned spoken script and keeps one `=====` plus the blank source-note
suffix. Submission uses the connected Slides API tool.
"""
from __future__ import annotations

import json

PRESENTATION_ID = "1rfk9Q-tPYYmgxM5y1S3ohgAMgaKN0Nof8B242ZO2BuY"
REQUIRED_REVISION = "oXlcRZJLSTzUdA"

O14 = {
    "base": "b6r1877o14_base",
    **{f"s{i}": f"b6r1877o14_state{i:02d}" for i in range(1, 7)},
}

NOTES = {
    "b6r1877o13_base": ("SLIDES_API1074950921_0", "Most languages provide random integer values immediately, so this is a useful starting point. At this point, the slide has not yet shown the reference examples or code. Ask what random numbers alone can and cannot tell us about a program. We will now build the example in its original sequence: documentation screenshots first, followed by a property-based test that uses randomly chosen integers. The goal is to separate ordinary random-value generation from a test that checks a stated property.\n\n=====\n\n"),
    "b6r1877o13_state01": ("SLIDES_API1074950921_2", "Here is the first reference example: Python’s documentation describes its random module. It gives us a library mechanism for choosing values, but it does not tell us which values are useful for a particular program. We will compare this with the Java and C references as they appear, then ask how these mechanisms can support systematic tests. Notice that the example is still only about generating values; no correctness property has been stated yet.\n\n=====\n\n"),
    "b6r1877o13_state02": ("SLIDES_API1074950921_4", "The Python and Java references now show that several languages offer random-number facilities. The C reference has not appeared yet. These APIs make it easy to get integers, but random integers can miss the cases that expose a bug. A testing strategy needs both an input source and a way to judge behavior. In the next state, the third reference appears; after that, we will add a property-based test that lets the framework supply integer pairs.\n\n=====\n\n"),
    "b6r1877o13c1": ("SLIDES_API1357980070_0", "Now the slide adds a small Hypothesis test. The given decorator asks the framework to generate pairs of integers for x and y. Each generated pair is passed to compute. The test does not assert a specific answer; it checks the weaker property that compute does not crash for any generated pair. This is an implicit oracle because an exception counts as failure while any normal return passes. Ask students what bugs could still escape this test: a wrong value can be returned without crashing.\n\n=====\n\n"),
    "b6r1877o14_base": ("SLIDES_API1074950921_6", "We have moved from individual random integers to the input types programs actually consume. This is the opening state of the structured-input slide: the title and tree example establish the setting, and the list of types has not appeared yet. A list, tuple, string, or tree has rules about how its parts fit together. Random bits rarely satisfy those rules by accident. Ask the class to predict why generating a valid tree is harder than choosing one integer.\n\n=====\n\n"),
    "b6r1877o14_state01": ("SLIDES_API1074950921_8", "The first build adds the contrast: our programs care about more than integers. Lists have elements, tuples have positions and fields, strings often follow a format, and trees have recursive structure. Each kind of input has constraints that a useful generator should respect. For example, an arbitrary sequence of bits is unlikely to encode a valid tree with connected child nodes. This is why structured test data needs a generator that knows how values are constructed.\n\n=====\n\n"),
    "b6r1877o14_state02": ("SLIDES_API1074950921_10", "Lists are the first concrete structured-input example. A list is not just an integer: it has a length and an ordered sequence of elements, and each element may itself have a type. A generator can choose a length, then generate each element using an appropriate strategy. That produces valid lists directly instead of repeatedly generating arbitrary bit strings and discarding nearly all of them. Next, the slide adds tuples, where position and field type can matter.\n\n=====\n\n"),
    "b6r1877o14_state03": ("SLIDES_API1074950921_12", "Tuples add another useful case. A tuple commonly has a fixed number of positions, with each position carrying a different kind of value. A generator should therefore compose the strategies for those fields in the right order. This illustrates a general recipe: describe how to build a value from smaller values, and let the generator apply that recipe repeatedly. The next examples extend the same idea to strings and then trees, whose recursive definition makes the construction especially clear.\n\n=====\n\n"),
    "b6r1877o14_state04": ("SLIDES_API1074950921_14", "Strings are structured too. A string may need to contain a prefix, a separator, a valid date, or a particular arrangement of characters. Generating arbitrary characters is easy; generating strings that meet the program’s intended input rules takes a strategy. We can construct each piece and combine them into a valid string. The final item in the list, trees, will make the recursive form of this construction explicit.\n\n=====\n\n"),
    "b6r1877o14_state05": ("SLIDES_API1074950921_16", "Trees are the most interesting item in this list because they are recursive. A binary tree can be a leaf, or it can be an internal node that contains two smaller trees and a payload. This definition immediately suggests a generator: choose the leaf case, or recursively generate two subtrees and a value for the node. We have not added the explicit question yet; for now, pause on the examples and ask what construction rule would produce valid trees.\n\n=====\n\n"),
    "b6r1877o14_state06": ("SLIDES_API1074950921_18", "At this point, the question card asks how to randomly generate structured data. Pause and let students propose ways to construct lists, tuples, strings, and trees while preserving each type’s rules. The tree sketch gives us a useful case: a valid tree must follow its recursive structure, with leaves or internal nodes that contain subtrees and a payload. Ask what choices a generator would need to make. Hold back the worked recipe for the next slide; this frame presents the problem and invites a prediction.\n\n=====\n\n"),
}

requests: list[dict] = []
for slide_id, (notes_id, text) in NOTES.items():
    requests.extend([
        {"deleteText": {"objectId": notes_id, "textRange": {"type": "ALL"}}},
        {"insertText": {"objectId": notes_id, "insertionIndex": 0, "text": text}},
        {"updateTextStyle": {"objectId": notes_id, "textRange": {"type": "ALL"},
                             "style": {"fontSize": {"magnitude": 9, "unit": "PT"}},
                             "fields": "fontSize"}},
    ])

print(json.dumps({"presentation_id": PRESENTATION_ID,
                  "required_revision_id": REQUIRED_REVISION,
                  "requests": requests}, separators=(",", ":")))
