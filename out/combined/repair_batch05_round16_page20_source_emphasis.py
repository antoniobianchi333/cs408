#!/usr/bin/env python3
"""Prepare exact native text-range style updates for page20 source emphasis."""
from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "out/.build/wip-batch-05/round65-page20/raw-output.json"
OUT = ROOT / "out/.build/wip-batch-05/round65-page20/text-style-requests.json"
SLIDE_ID = "p87"
EXPECTED_REVISION = "q38jJIuCd57hhg"

RANGES = {
    "p87_i5094": [("Generalized ACC (GACC):", True, True)],
    "p87_i5097": [("determine", True, False)],
    "p87_i5098": [("Correlated ACC (CACC):", True, True)],
    "p87_i5101": [("determine", True, False)],
    "p87_i5102": [("Restricted ACC (RACC):", True, True)],
    "p87_i5105": [("sole factor determining", True, False)],
}


def main() -> None:
    presentation = json.loads(RAW.read_text(encoding="utf-8"))["structuredContent"]
    assert presentation["revisionId"] == EXPECTED_REVISION
    slide = next(item for item in presentation["slides"] if item["objectId"] == SLIDE_ID)
    elements = {element["objectId"]: element for element in slide["pageElements"]}
    requests = []
    for object_id, targets in RANGES.items():
        text = "".join(run.get("textRun", {}).get("content", "") for run in
                       elements[object_id]["shape"]["text"]["textElements"])
        for phrase, bold, underline in targets:
            start = text.index(phrase)
            requests.append({"updateTextStyle": {
                "objectId": object_id,
                "textRange": {"type": "FIXED_RANGE", "startIndex": start,
                              "endIndex": start + len(phrase)},
                "style": {"bold": bold, "underline": underline},
                "fields": "bold,underline",
            }})
    payload = {"presentation_id": presentation["presentationId"],
               "required_revision_id": presentation["revisionId"],
               "requests": requests}
    OUT.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")
    print(json.dumps({"revision": payload["required_revision_id"],
                      "request_count": len(requests),
                      "ranges": [{"object_id": item["updateTextStyle"]["objectId"],
                                  "start": item["updateTextStyle"]["textRange"]["startIndex"],
                                  "end": item["updateTextStyle"]["textRange"]["endIndex"]}
                                 for item in requests]}, separators=(",", ":")))


if __name__ == "__main__":
    main()
