#!/usr/bin/env python3
"""Correct Batch 5 opening build state order using live Slides API objects.

The Round 49 copies currently contain the right table row progression except
that p72's All-at-Once callout remained on each copy and the copy count lacked
the complete-table/no-callout state. This request adds that state, removes the
unused baseline copy, removes the callout from all intermediate states, and
positions the result immediately before p72.
"""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
SNAPSHOT=ROOT/"out/.build/wip-batch-05/round63-page18/raw-output.json"
OUT=ROOT/"out/.build/wip-batch-05/round65-opening-active-builds/correct-build-order-requests.json"
PRESENTATION_ID="1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo"
REVISION="O4flpRg5-irGEg"
SOURCE="p72"
NEW="b5p72s11"
OLD_BASELINE="b5p72s1"
CLONES=[f"b5p72s{i}" for i in range(2,11)]
CALLOUT=["p72_i4263","p72_i4264",*[f"p72_i{i}" for i in range(4266,4271)]]

raw=json.loads(SNAPSHOT.read_text(encoding="utf-8"))["structuredContent"]
assert raw["presentationId"]==PRESENTATION_ID
source=next(s for s in raw["slides"] if s["objectId"]==SOURCE)
element_ids=[e["objectId"] for e in source["pageElements"]]
assert len(element_ids)==151 and set(CALLOUT)<=set(element_ids)
mapping={SOURCE:NEW}
mapping.update({old:f"{NEW}_{old.split('_',1)[1]}" for old in element_ids})

requests=[{"duplicateObject":{"objectId":SOURCE,"objectIds":mapping}}]
requests.extend({"deleteObject":{"objectId":f"{clone}_{element.split('_',1)[1]}"}}
                for clone in CLONES for element in CALLOUT)
requests.extend({"deleteObject":{"objectId":f"{NEW}_{element.split('_',1)[1]}"}}
                for element in CALLOUT)
requests.append({"deleteObject":{"objectId":OLD_BASELINE}})
# After deleting the unused baseline, p72 is at output 87; insert the
# complete-table/no-callout clone at output 87 (zero-based index 86).
requests.append({"updateSlidesPosition":{"slideObjectIds":[NEW],"insertionIndex":86}})
payload={"presentation_id":PRESENTATION_ID,"required_revision_id":REVISION,"requests":requests}
OUT.parent.mkdir(parents=True,exist_ok=True)
OUT.write_text(json.dumps(payload,separators=(",",":")),encoding="utf-8")
print(json.dumps({"required_revision_id":REVISION,"requests":len(requests),"clone":NEW,
                  "remove_slide":OLD_BASELINE,"hide_callout_from_clones":len(CLONES)+1,
                  "insert_at_output":87,"payload":str(OUT)}))
