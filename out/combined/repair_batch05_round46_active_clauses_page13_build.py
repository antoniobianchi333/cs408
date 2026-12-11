#!/usr/bin/env python3
"""Add the pre-callout state for Batch 5 Active Clause Coverage order 14.

The source has one All-at-Once apple:bc-pop callout. Keep p80 as the final
state and insert one editable duplicate with the callout objects removed.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p80"
REQUIRED_REVISION = "edVj5XZL8srJGQ"
CLONE = "b5p80s1"
CURRENT_OUTPUT = 91
ELEMENT_IDS = tuple(f"p80_i{i}" for i in range(4741, 4861))
# The blue callout is one native transformed parallelogram and its border,
# with three editable text lines. These map to Keynote drawable 4328961.
CALLOUT = {"p80_i4855", "p80_i4856", "p80_i4858", "p80_i4859", "p80_i4860"}
assert len(ELEMENT_IDS) == 120
assert CALLOUT <= set(ELEMENT_IDS)

mapping = {SOURCE: CLONE}
mapping.update({element: f"{CLONE}_{element.removeprefix(SOURCE + '_')}" for element in ELEMENT_IDS})
requests: list[dict] = [{"duplicateObject": {"objectId": SOURCE, "objectIds": mapping}}]
requests.extend({"deleteObject": {"objectId": f"{CLONE}_{element.removeprefix(SOURCE + '_')}"}}
                for element in sorted(CALLOUT))
requests.append({"updateSlidesPosition": {"slideObjectIds": [CLONE], "insertionIndex": CURRENT_OUTPUT - 1}})
payload = {
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "source_slide": SOURCE,
    "source_output_before_edit": CURRENT_OUTPUT,
    "clone": CLONE,
    "callout_element_ids": sorted(CALLOUT),
    "state": "before All-at-Once callout pop",
    "requests": requests,
}
OUT = ROOT / "out/.build/wip-batch-05/round46-active-clauses-page13/slide-update-requests.json"
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(json.dumps({"required_revision_id": REQUIRED_REVISION, "clone": CLONE,
                  "callout_elements_removed": len(CALLOUT), "request_count": len(requests),
                  "request_file": str(OUT)}, separators=(",", ":")))
