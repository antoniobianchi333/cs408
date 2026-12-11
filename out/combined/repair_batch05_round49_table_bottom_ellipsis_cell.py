#!/usr/bin/env python3
"""Hide the not-yet-built bottom-ellipsis cell from Round 49 table clones."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/.build/wip-batch-05/round65-opening-active-builds/table-cell-repair-requests.json"
PRESENTATION_ID = "1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
REVISION = "axIzvbbJYC0DJg"
requests = [
    {"deleteObject": {"objectId": f"b5p72s{n}_i4251"}}
    for n in range(1, 11)
]
payload = {"presentation_id": PRESENTATION_ID,
           "required_revision_id": REVISION,
           "requests": requests}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
print(json.dumps({"revision": REVISION, "delete_count": len(requests), "payload": str(OUT)}))
