#!/usr/bin/env python3
"""Emit a revision-guarded image replacement request for Batch 6 output 22."""
import json
from pathlib import Path
PRESENTATION_ID = "1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg"
SLIDE_ID = "p14"
IMAGE_ID = "b6_output22_order18_static_frame"
REVISION = "iC3XTt4YZNU5W5Q"
IMAGE = Path("/home/antoniob/git/cs408/out/.build/wip-batch-06/round197-output95-verify/source-order18-three-panel.png")
request = {"replaceImage": {"imageObjectId": IMAGE_ID, "url": str(IMAGE), "imageReplaceMethod": "CENTER_CROP"}}
print(json.dumps({"presentation_id":PRESENTATION_ID,"slide_id":SLIDE_ID,"required_revision_id":REVISION,"image_uris":str(IMAGE),"requests":[request]},separators=(",",":")))
