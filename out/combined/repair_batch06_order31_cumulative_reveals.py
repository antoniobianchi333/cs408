#!/usr/bin/env python3
"""Build native Slides API requests to restore Order 31 M2 elements.

The source endpoint slide must be fetched fresh through Slides API and saved as
JSON under out/.build. This generator never calls network tools or submits edits.
It copies the native endpoint M2 label/code text with original style runs and
geometry, plus its editable dashed M2 frame, into each target's live slide.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
PRES='1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg'
TARGETS={
 'b6p27r411s01':'o69', 'b6p27r411s02':'o70',
 'b6p27r408v3s03':'o71', 'b6p27r408v3s04':'o72',
 'b6p27r408v3s05':'o73',
}
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--source-json',type=Path,required=True,help='fresh get_slide JSON for endpoint')
 ap.add_argument('--revision',required=True,help='fresh presentation revision')
 ap.add_argument('--out',type=Path,default=ROOT/'out/.build/wip-batch-06/order31-repair-requests.json')
 a=ap.parse_args()
 data=json.loads(a.source_json.read_text()); page=data.get('structuredContent',data)
 elems=page['pageElements']
 m2=elems[80:101]
 if len(m2)!=21 or not any('M2' in ''.join(r.get('textRun',{}).get('content','') for r in e.get('shape',{}).get('text',{}).get('textElements',[])) for e in m2):
  raise SystemExit('Unexpected endpoint element grouping; inspect fresh API data before proceeding')
 frame=next(e for e in elems if e['objectId'].endswith('_e003'))
 requests=[]; targets={}
 for slide,prefix in TARGETS.items():
  mapping={e['objectId']:f'b6r412_{prefix}_{i+1:02d}' for i,e in enumerate(m2)}
  for srcid,newid in mapping.items():
   requests.append({'duplicateObject':{'objectId':srcid,'objectIds':{srcid:newid}}})
  # duplicateObject keeps copies on the source slide, so use native recreation.
  # This template records exact IDs/styles/geometry for custom builder review only.
  requests[-len(m2):]=[]
  requests.extend({'_create_native_shape_from_api_payload':{'slide_id':slide,'new_object_id':mapping[e['objectId']],'source_page_element':e}} for e in m2)
  fid=f'b6r412_{prefix}_frame'
  requests.append({'_create_native_shape_from_api_payload':{'slide_id':slide,'new_object_id':fid,'source_page_element':frame}})
  targets[slide]={'prefix':prefix,'element_ids':list(mapping.values()),'frame_id':fid}
 payload={'presentation_id':PRES,'required_revision':a.revision,'source_slide':page.get('objectId'),'targets':targets,'native_creation_payloads':requests,'status':'prepared JSON; requests are illustrative descriptors, convert to valid API requests and inspect before submitting'}
 a.out.parent.mkdir(parents=True,exist_ok=True); a.out.write_text(json.dumps(payload,indent=2)+'\n')
 print(a.out)
if __name__=='__main__': main()
