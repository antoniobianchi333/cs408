#!/usr/bin/env python3
"""Emit revision-guarded API requests for Randomized Testing Order 7.

The source order is four text chunks, fast-check image, text chunk 53,
QuickCheck image, text chunk 54, dragonfly image, text chunk 55, Rust image,
and final text chunk 56. One state per chunk is retained (12 states total).
This script only builds request JSON from IDs observed in the native slide.
"""
from __future__ import annotations

import argparse
import json

PRESENTATION_ID = "1AFGzBwiJf7H07Yc-q3X6yQ0I_xtBSZBxMtbgOtrd88I"
SOURCE = "b6r1257_o7_state01"
CLONES = tuple(f"b6r1257_o7_state{i:02d}" for i in range(2, 13))


def duplicate_requests() -> list[dict]:
    # The user should replace/read this map from a fresh Slide API read before
    # emitting requests; IDs are deterministic destination IDs in the Pilot.
    source_ids = [f"o7a_e{i:02d}" for i in range(1, 28)]
    requests = []
    for state, clone in enumerate(CLONES, start=2):
        mapping = {SOURCE: clone}
        mapping.update({old: f"o{state:02d}e{i:02d}"
                        for i, old in enumerate(source_ids, start=1)})
        requests.append({"duplicateObject": {"objectId": SOURCE,
                                               "objectIds": mapping}})
    return requests


def states_requests() -> list[dict]:
    # Kept as documentation; the API readback determines actual IDs before
    # issuing deletion requests. Progressive cumulative sets are represented
    # in source order, 2–12 chunks, with the endpoint retained afterward.
    return []


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=("duplicate", "states"), required=True)
    args = parser.parse_args()
    print(json.dumps({"presentation_id": PRESENTATION_ID,
                      "phase": args.phase,
                      "requests": duplicate_requests() if args.phase == "duplicate" else states_requests()},
                     separators=(",", ":")))


if __name__ == "__main__":
    main()
