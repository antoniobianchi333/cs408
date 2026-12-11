#!/usr/bin/env python3
"""Add the pre-table state for Batch 5 Active Clause Coverage source order 12.

The Keynote slide has one All-at-Once apple:appear event for the Table 1H
truth table. Keep p78 as the final table-visible state and insert one editable
clone before it with the table elements removed. This advances the already
expanded source order 13 group by one position.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
SOURCE = "p78"
REQUIRED_REVISION = "DwgyUCYj7JpI_Q"
CLONE = "b5p78s1"
CURRENT_OUTPUT = 86
ELEMENT_IDS = tuple(f"p78_i{i}" for i in range(4516, 4623))
# Keynote drawable 4448984 is Table 1H. Its editable import has row highlights
# p78_i4531–4541 and table headers/cells/grid p78_i4543–4622. p78_i4542 is the
# separate second-condition sentence and remains visible in this pre-table frame.
TABLE = {*(f"p78_i{i}" for i in range(4531, 4542)), *(f"p78_i{i}" for i in range(4543, 4623))}
assert len(ELEMENT_IDS) == 107
assert len(TABLE) == 91
assert "p78_i4542" not in TABLE

mapping = {SOURCE: CLONE}
mapping.update({element: f"{CLONE}_{element.removeprefix(SOURCE + '_')}" for element in ELEMENT_IDS})
requests: list[dict] = [{"duplicateObject": {"objectId": SOURCE, "objectIds": mapping}}]
requests.extend({"deleteObject": {"objectId": f"{CLONE}_{element.removeprefix(SOURCE + '_')}"}}
                for element in sorted(TABLE))
requests.append({"updateSlidesPosition": {"slideObjectIds": [CLONE], "insertionIndex": CURRENT_OUTPUT - 1}})
payload = {
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "source_slide": SOURCE,
    "source_output_before_edit": CURRENT_OUTPUT,
    "clone": CLONE,
    "table_element_ids": sorted(TABLE),
    "state": "before All-at-Once truth-table appearance",
    "requests": requests,
}
OUT = ROOT / "out/.build/wip-batch-05/round45-active-clauses-page11/slide-update-requests.json"
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(json.dumps({"required_revision_id": REQUIRED_REVISION, "clone": CLONE,
                  "table_elements_removed": len(TABLE), "request_count": len(requests),
                  "request_file": str(OUT)}, separators=(",", ":")))
