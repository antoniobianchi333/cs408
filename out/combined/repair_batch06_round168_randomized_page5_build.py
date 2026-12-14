#!/usr/bin/env python3
"""Emit revision-guarded native Slides API requests for Batch 6 Round 168.

Randomized Testing selected PDF page 5 maps exactly to Keynote slide order 5
(source ID 1720828), whose build audit records two chunks: Last Time first,
then Today automatically. The complete original p49 remains the final frame;
one duplicate hides only the Today heading, its bullet, and its prompt.
"""
import json
PRESENTATION_ID = "1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg"
SOURCE = "p49"
CLONE = "b6p81state1"
REVISION = "xjTYbv_q1vF24A"
HIDDEN = ("p49_i3010", "p49_i3011", "p49_i3012", "p49_i3016")
ELEMENT_IDS = ("p49_i2994", "p49_i2995", "p49_i2996", "p49_i2997", "p49_i2998", "p49_i2999", "p49_i3000", "p49_i3001", "p49_i3002", "p49_i3003", "p49_i3004", "p49_i3005", "p49_i3006", "p49_i3007", "p49_i3008", "p49_i3009", "p49_i3010", "p49_i3011", "p49_i3012", "p49_i3013", "p49_i3014", "p49_i3015", "p49_i3016")
ids = {SOURCE: CLONE}
ids.update({old: f"{CLONE}_{old.split('_',1)[1]}" for old in ELEMENT_IDS})
requests = [{"duplicateObject": {"objectId": SOURCE, "objectIds": ids}}]
requests.extend({"deleteObject": {"objectId": f"{CLONE}_{obj.split('_',1)[1]}"}} for obj in HIDDEN)
requests.append({"updateSlidesPosition": {"slideObjectIds": [CLONE], "insertionIndex": 80}})
print(json.dumps({"presentation_id": PRESENTATION_ID, "required_revision_id": REVISION, "requests": requests}, separators=(",", ":")))
