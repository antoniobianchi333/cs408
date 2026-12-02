#!/usr/bin/env python3
"""Generate native Google Slides requests for source slide 27 / output 255.

Source slide 27 differs from the already repaired source slide 26 by removing
one lower-left input connector path and its arrowhead. The exact Fall PDF's
page 26 SVG places that connector in clip57; page 27 has no clip57 path. The
working WIP slide was duplicated natively as ``r193o255``. This script emits
deletes for only the 11 editable line segments and one editable triangle that
represent that obsolete page-26 connector. All text, other diagram shapes,
notes, and editability remain intact.

Inspect the live WIP revision and the duplicated slide before applying the
printed request array with a revision-guarded Slides batchUpdate.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SLIDE_ID = "r193o255"
SOURCE_PDF = Path(__file__).resolve().parents[2] / "slides/f26-pdfs/04-408st-input-space-partitioning.pdf"
EXPECTED_SOURCE_SHA256 = "e910f209459127af4b79c1fe4374ec7bca7ccbf87978af48b9d8fa0e917c60c6"
OBSOLETE_OBJECT_IDS = tuple(
    [f"SLIDES_API494159493_{i}" for i in range(38, 49)]
    + ["SLIDES_API494159493_209"]
)


def build_requests() -> list[dict]:
    digest = hashlib.sha256(SOURCE_PDF.read_bytes()).hexdigest()
    if digest != EXPECTED_SOURCE_SHA256:
        raise ValueError(f"Exact Fall source PDF checksum changed: {digest}")
    return [{"deleteObject": {"objectId": object_id}}
            for object_id in OBSOLETE_OBJECT_IDS]


if __name__ == "__main__":
    print(json.dumps(build_requests(), indent=2))
