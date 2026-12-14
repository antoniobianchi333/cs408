#!/usr/bin/env python3
"""Revision-guarded Slides API request manifest for Batch 6 order 32.

The current deck contains retained Round 151 image overlays for the original
baseline and the M2-only state. This emits create/duplicate/delete requests
for reuse of those overlays in a three-state progression. It does not call an
API or write to Drive; pass the emitted requests to the connected Slides API
tool after rereading the live revision and verifying object IDs.
"""
import json

PRESENTATION_ID = "1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg"
REQUIRED_REVISION = "sX6Y63WY6DyGjQ"

# Keep outputs 53–55 as the three cumulative states and output 58 as the
# complete native frame. Outputs 56–57, 59–60 are retained diagnostics until
# ordinary cleanup is explicitly authorized.
BASELINE = "b6p28round139_base"
M2 = "SLIDES_API2140914604_0"
FULL = "p28"
BASE_IMAGE = "b6p28round151_baseline_frame"
M2_IMAGE = "b6p28round151_m2_frame"

requests = []
# The baseline page already has the correctly positioned image overlay.
# Reuse it unchanged; its present output position is 55 and must be moved to
# output 53 after the state slides are assembled.

# Duplicate the baseline slide (including the baseline frame) for the M2
# reveal; we first need to inspect exact API layout and then use updateImage
# rather than reusing an image ID on another slide.
# Duplicate the M2-only slide and complete slide to position 55 as needed.

print(json.dumps({
    "presentation_id": PRESENTATION_ID,
    "required_revision_id": REQUIRED_REVISION,
    "source_ids": {"baseline": BASELINE, "m2": M2, "full": FULL,
                   "baseline_image": BASE_IMAGE, "m2_image": M2_IMAGE},
    "requests": requests,
    "note": "Manifest is deliberately empty until target rendering/order and source-image reuse constraints are confirmed.",
}, separators=(",", ":")))
