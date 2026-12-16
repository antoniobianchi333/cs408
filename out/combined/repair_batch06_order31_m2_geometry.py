#!/usr/bin/env python3
"""Emit a revision-guarded correction for the M2 panel's displaced line 10."""
import json
import sys

PRESENTATION_ID = "1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg"
SLIDE_ID = "p27"
def reqs():
    # Lines 1–9 are at x=8,060,000 EMU. Line 10 was accidentally shifted left
    # to x=7,520,000, placing its number outside the M2 dashed panel. The
    # correction aligns it with line 10's code row and widens "10." to one line.
    return [{"updatePageElementTransform": {
        "objectId": "b6p27m2_num_10",
        "applyMode": "ABSOLUTE",
        "transform": {"scaleX": 0.0539, "scaleY": 0.0626,
                      "translateX": 8_060_000, "translateY": 9_030_000,
                      "unit": "EMU"},
    }}]


if __name__ == "__main__":
    revision = sys.argv[1] if len(sys.argv) == 2 else ""
    if not revision:
        raise SystemExit("usage: repair_batch06_order31_m2_geometry.py EXPECTED_REVISION")
    print(json.dumps({"presentation_id": PRESENTATION_ID,
                      "slide_object_id": SLIDE_ID,
                      "required_revision_id": revision,
                      "requests": reqs()}, separators=(",", ":")))
