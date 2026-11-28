#!/usr/bin/env python3
"""Plan Batch 1's final slide order from a fresh compact native readback.

This is a dry-run only. It reads current Google slide IDs plus the durable
candidate, gap, and correspondence maps, then simulates one-slide moves. It
does not call Drive or edit a presentation. Its output contains one guarded
Slides API position request per final slide ID, with actual moves first and
same-position no-ops last. Send those requests only after reviewing the output
and confirming the recorded revision is still current.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def apply_move(order: list[str], object_id: str, insertion_index: int) -> None:
    if object_id not in order:
        raise ValueError(f"planned slide ID is absent from live order: {object_id}")
    current_index = order.index(object_id)
    if current_index < insertion_index:
        raise ValueError(
            f"slide {object_id} at {current_index} precedes insertion index "
            f"{insertion_index}; the planned prefix would move"
        )
    order.pop(current_index)
    order.insert(insertion_index, object_id)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native-readback", type=Path, required=True)
    parser.add_argument("--candidate-map", type=Path, required=True)
    parser.add_argument("--gap-map", type=Path, required=True)
    parser.add_argument("--correspondence", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    native_bytes = args.native_readback.read_bytes()
    native = json.loads(native_bytes)
    candidate = read_csv(args.candidate_map)
    gaps = read_csv(args.gap_map)
    correspondence = read_csv(args.correspondence)

    if len(candidate) != 272 or [int(row["output_slide"]) for row in candidate] != list(range(1, 273)):
        raise ValueError("candidate map must contain output slides 1 through 272 in order")
    if len(gaps) != 130:
        raise ValueError(f"expected 130 build-state gap rows, found {len(gaps)}")
    gap_output = {int(row["candidate_output_slide"]) for row in gaps}
    if len(gap_output) != len(gaps):
        raise ValueError("gap map has duplicate candidate output slides")

    correspondence_by_output: dict[int, list[str]] = {}
    for row in correspondence:
        output = int(row["candidate_output_slide"])
        correspondence_by_output.setdefault(output, []).append(row["wip_slide_object_id"])

    expected: list[str] = []
    for output in range(1, 273):
        if output in gap_output:
            expected.append(f"b1o{output:03d}_slide")
        else:
            matches = correspondence_by_output.get(output, [])
            if len(matches) != 1:
                raise ValueError(
                    f"candidate output {output} needs one native correspondence, found {len(matches)}"
                )
            expected.append(matches[0])
    if len(set(expected)) != 272:
        raise ValueError("candidate maps do not produce 272 unique final slide IDs")

    live_slides = native.get("slides", [])
    live = [slide.get("objectId") for slide in live_slides]
    if len(live) != 272 or any(not item for item in live):
        raise ValueError(f"fresh WIP readback must contain 272 identified slides, found {len(live)}")
    if len(set(live)) != 272:
        raise ValueError("fresh WIP readback contains duplicate slide IDs")
    if set(live) != set(expected):
        missing = sorted(set(expected) - set(live))
        unexpected = sorted(set(live) - set(expected))
        raise ValueError(f"live and planned IDs differ; missing={missing[:8]}, unexpected={unexpected[:8]}")

    simulated = list(live)
    moves: list[dict] = []
    noops: list[dict] = []
    for target_index, object_id in enumerate(expected):
        current_index = simulated.index(object_id)
        request = {
            "updateSlidesPosition": {
                "slideObjectIds": [object_id],
                "insertionIndex": target_index,
            }
        }
        if current_index > target_index:
            moves.append(request)
            apply_move(simulated, object_id, target_index)
        elif current_index == target_index:
            noops.append(request)
        else:
            raise ValueError(f"slide {object_id} at {current_index} is before final index {target_index}")

    if simulated != expected:
        raise ValueError("move simulation did not reach candidate-map order")
    final_order = list(simulated)
    for request in noops:
        move = request["updateSlidesPosition"]
        apply_move(simulated, move["slideObjectIds"][0], move["insertionIndex"])
    if simulated != final_order:
        raise ValueError("same-position requests changed the simulated final order")

    requests = moves + noops
    requested_ids = [item["updateSlidesPosition"]["slideObjectIds"][0] for item in requests]
    if len(requests) != 272 or len(set(requested_ids)) != 272 or set(requested_ids) != set(expected):
        raise ValueError("position plan must list each of the 272 final IDs exactly once")

    plan = {
        "presentationId": native.get("presentationId"),
        "title": native.get("title"),
        "revisionId": native.get("revisionId"),
        "nativeReadbackSha256": hashlib.sha256(native_bytes).hexdigest(),
        "liveSlideCount": len(live),
        "expectedSlideCount": len(expected),
        "moveCount": len(moves),
        "samePositionNoOpCount": len(noops),
        "liveSlideIds": live,
        "expectedFinalSlideIds": expected,
        "positionRequests": requests,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({key: plan[key] for key in (
        "presentationId", "revisionId", "liveSlideCount", "expectedSlideCount",
        "moveCount", "samePositionNoOpCount", "nativeReadbackSha256",
    )}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
