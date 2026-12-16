#!/usr/bin/env python3
"""Revision-guarded Batch 6 output 1 divider text-box geometry."""
import json
PRESENTATION_ID = "1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg"
EXPECTED_REVISION = "B9E-_KqcbqA16g"
TRANSFORMS = {
    "p1_i39": {"scaleX": 1.8, "scaleY": 0.3, "translateX": 3_800_000, "translateY": 4_000_000, "unit": "EMU"},
    "p1_i40": {"scaleX": 1.8, "scaleY": 0.34, "translateX": 3_800_000, "translateY": 4_870_000, "unit": "EMU"},
}
if __name__ == "__main__":
    print(json.dumps({"presentation_id": PRESENTATION_ID, "expected_revision_id": EXPECTED_REVISION,
                      "requests": [{"updatePageElementTransform": {"objectId": oid, "applyMode": "ABSOLUTE", "transform": t}}
                                  for oid, t in TRANSFORMS.items()]}, indent=2))
