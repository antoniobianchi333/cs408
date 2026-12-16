#!/usr/bin/env python3
"""Build semantic cumulative Order 31 reveal snapshots from the live endpoint."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/combined/final-batches/batch-06-round408-order31-repair-requests.json"
REV = "Ix5uqKniV1uhgw"
PRES = "1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg"

# Endpoint elements are mapped by semantic identity, not array order. The source
# contains both code panels, their frames/line numbers, labels, and arrows.
SOURCE = {
    "original_frame": "p27_i1679",
    "original_code_ids": [f"p27_i{i}" for i in range(1691, 1702)] + [f"p27_i{i}" for i in range(1703, 1723)] + ["p27_i1733"],
    "m1_frame": "p27_i1722",
    "m1_code_ids": [f"p27_i{i}" for i in range(1723, 1733)] + [f"p27_i{i}" for i in range(1734, 1753)],
    "m2_frame": "p27_m2frame",
    "m2_label": "p27_m2label",
    "m2_code_ids": [f"b6p27m2_{kind}_{i:02d}" for i in range(1, 11) for kind in ("num", "code")],
    "m1_label_ids": ["p27_i1788", "p27_i1789", "p27_i1794"],
    "arrows": ["p27_i1790", "p27_i1791", "p27_i1792", "p27_i1793"],
    "paragraph_ids": ["b6p27-clean1", "b6p27-clean2", "b6p27-clean3", "b6p27-clean4", "b6p27-clean5", "b6p27-b1", "b6p27-b2"],
}

# Build requirements for six ordered reveal frames after the clean baseline:
# M2 arrow; M1 arrow; M2 label; M1 code/panel; M1 label; M2 code/panel.
TARGETS = [
    ("b6p27r408v2s01", {"arrows": [2, 3]}),
    ("b6p27r408v2s02", {"arrows": [0, 1, 2, 3]}),
    ("b6p27r408v2s03", {"arrows": [0, 1, 2, 3], "m2_label": True}),
    ("b6p27r408v2s04", {"arrows": [0, 1, 2, 3], "m2_label": True, "m1_frame": True, "m1_code": True}),
    ("b6p27r408v2s05", {"arrows": [0, 1, 2, 3], "m2_label": True, "m1_frame": True, "m1_code": True, "m1_label": True}),
    ("b6p27r408v2s06", {"arrows": [0, 1, 2, 3], "m2_label": True, "m1_frame": True, "m1_code": True, "m1_label": True, "m2_frame": True, "m2_code": True}),
]

def id_map(prefix: str, src_ids: list[str]) -> dict[str, str]:
    return {old: f"{prefix}_{i:03d}" for i, old in enumerate(src_ids, 1)}

def main() -> None:
    requests: list[dict] = []
    meta = {}
    for slide_id, state in TARGETS:
        prefix = "b6r408_" + slide_id.rsplit("_", 1)[-1]
        desired: list[str] = []
        if state.get("arrows"):
            desired += [SOURCE["arrows"][i] for i in state["arrows"]]
        if state.get("m2_label"):
            desired += [SOURCE["m2_label"]]
        if state.get("m1_frame"):
            desired += [SOURCE["m1_frame"]]
        if state.get("m1_code"):
            desired += SOURCE["m1_code_ids"]
        if state.get("m1_label"):
            desired += SOURCE["m1_label_ids"]
        if state.get("m2_frame"):
            desired += [SOURCE["m2_frame"]]
        if state.get("m2_code"):
            desired += SOURCE["m2_code_ids"]
        mapping = id_map(prefix, desired)
        for old, new in mapping.items():
            requests.append({"duplicateObject": {"objectId": old, "objectIds": {old: new}}})
        # Copy the duplicate into its target slide, preserving native style/geometry.
        # duplicateObject duplicates to the source slide; follow with updatePageElementTransform
        # is not suitable for moving slides. Accordingly generated objects are mapped in place
        # only after movePageElement is supported by this API adapter; do not submit yet.
        meta[slide_id] = {"state": state, "copied_ids": mapping}
    OUT.write_text(json.dumps({"presentation_id": PRES, "required_revision": REV, "requests": requests, "targets": meta, "status": "prepared; do not submit until slide-copy transfer semantics are validated"}, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
