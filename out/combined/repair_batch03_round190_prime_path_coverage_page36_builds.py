#!/usr/bin/env python3
"""Emit revision-guarded Slides API requests for Batch 3 Round 190.

Fall source page 36 / Keynote order 40 has two ordered callout builds: the
lower-right question, followed by the blue Key assumption panel. The original
native slide remains the complete state; two editable clones precede it.
"""
import json

PRESENTATION_ID = "1dUcF8Ewhlgr-6GmdYzGZnQqFS4yeChH1TDMrX_l8Soc"
SOURCE = "p65"
REQUIRED_REVISION = "EoD-4YYH-e46LA"
OUTPUTS = (250, 251)
CLONE_PREFIX = "r190o"
ELEMENT_IDS = tuple(f"p65_i{i}" for i in range(2041, 2091))

# Crosswalk: the first chunk targets the question callout; the second targets
# Key assumption. Preserve the body text emphasis, bullets, and graph.
CHUNKS = {
    1: ("1808974", ("p65_i2074", "p65_i2076", "p65_i2079")),
    2: ("1809183", ("p65_i2077", "p65_i2078", "p65_i2080", "p65_i2081", "p65_i2082")),
}
BODY_TEXT_IDS = ("p65_i2084", "p65_i2085", "p65_i2086", "p65_i2088", "p65_i2090")
BODY_ELEMENTS = {
    "p65_i2083": (0.1752, 0.20387999999999998, 1003320.0, 4967640.0),
    "p65_i2084": (4.58328, 0.17748, 1308240.0, 5005440.0),
    "p65_i2085": (4.5433200000000005, 0.17748, 1308240.0, 5576760.0),
    "p65_i2086": (1.82508, 0.17748, 1308240.0, 6148440.0),
    "p65_i2087": (0.1752, 0.20387999999999998, 1257480.0, 6681960.0),
    "p65_i2088": (4.2954, 0.17748, 1562040.0, 6719760.0),
    "p65_i2089": (0.5922, None, 1562040.0, 7166880.0),
    "p65_i2090": (0.5936400000000001, 0.17748, 1562040.0, 7291439.999999999),
}

requests = []
for output in OUTPUTS:
    clone = f"{CLONE_PREFIX}{output}"
    object_ids = {SOURCE: clone}
    object_ids.update({old: f"{clone}_{old.removeprefix('p65_')}" for old in ELEMENT_IDS})
    requests.append({"duplicateObject": {"objectId": SOURCE, "objectIds": object_ids}})

for output, hidden_chunks in ((250, (1, 2)), (251, (2,))):
    clone = f"{CLONE_PREFIX}{output}"
    hidden = [element for chunk in hidden_chunks for element in CHUNKS[chunk][1]]
    requests.extend(
        {"deleteObject": {"objectId": f"{clone}_{element.removeprefix('p65_')}"}}
        for element in hidden
    )

for offset, output in enumerate(OUTPUTS):
    requests.append({
        "updateSlidesPosition": {
            "slideObjectIds": [f"{CLONE_PREFIX}{output}"],
            "insertionIndex": 249 + offset,
        }
    })

# Repair the known imported-text width and baseline drift on the title slide
# and all three build states. The 33 pt native text remains clearly legible;
# paragraph emphasis is preserved because only fontSize is changed.
for slide in (*OUTPUTS, SOURCE):
    for original_id, (scale_x, scale_y, x, y) in BODY_ELEMENTS.items():
        transform = {"scaleX": scale_x, "translateX": x, "translateY": y - 152400.0, "unit": "EMU"}
        if scale_y is not None:
            transform["scaleY"] = scale_y
        requests.append({
            "updatePageElementTransform": {
                "objectId": original_id if slide == SOURCE else f"{CLONE_PREFIX}{slide}_{original_id.removeprefix('p65_')}",
                "applyMode": "ABSOLUTE",
                "transform": transform,
            }
        })
    for original_id in BODY_TEXT_IDS:
        requests.append({
            "updateTextStyle": {
                "objectId": original_id if slide == SOURCE else f"{CLONE_PREFIX}{slide}_{original_id.removeprefix('p65_')}",
                "textRange": {"type": "ALL"},
                "style": {"fontSize": {"magnitude": 33, "unit": "PT"}},
                "fields": "fontSize",
            }
        })

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "requests": requests,
}, indent=2))
