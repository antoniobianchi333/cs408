#!/usr/bin/env python3
"""Record Batch 5's two-state source page 39 API review."""
from __future__ import annotations
import csv, hashlib
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
FINAL=ROOT/'out/combined/final-batches'
BUILD=ROOT/'out/.build/wip-batch-05/round33-page39-build-review'
MAP=FINAL/'batch-05-wip-source-map.csv'
SOURCE=ROOT/'out/.build/wip-batch-05/round58-source/active/page-39.png'
PDF=BUILD/'google-render/presentation.pdf'
PDF_BYTES=3657113
PDF_SHA='08ac1a9e319325d157f510d4d0094b155c0ce7d4231a47ffa975f0f9a6900518'
REV='-cKQdKcUY1ZbXg'
IDS=['b5p106s1','p106']
LABELS=['Build state 1/2: Complete CACC values table, predicate values, setup and footer (chunk 1)',
        'Final state 2/2: Adds six-tests oval callout (chunk 2)']
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
 with p.open(newline='',encoding='utf-8-sig') as f:
  r=csv.DictReader(f);return list(r.fieldnames),list(r)
def write(p,fields,rows):
 with p.open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)

assert PDF.stat().st_size==PDF_BYTES and sha(PDF)==PDF_SHA
assert len(list((BUILD/'google-render').glob('slide-*.png')))==2
source=Image.open(SOURCE).convert('RGB')
reviews=[]
for output,(sid,label) in enumerate(zip(IDS,LABELS),start=223):
 p=BUILD/f'google-render/slide-{output}.png'; im=Image.open(p).convert('RGB')
 assert im.size==source.size==(1707,1280)
 reviews.append({
  'round':'33','output_slide':str(output),'native_slide_id':sid,
  'source_filename':'09-408st-active-logic-coverage.pdf','source_pdf_page':'39',
  'keynote_source_order':'41','keynote_slide_id':'4272648','keynote_node_id':'4272657',
  'build_state':label,'source_build_count':'2','source_build_chunk_count':'2',
  'source_build_ids':'4272664;4272660','source_build_chunk_ids':'4272670;4272832',
  'source_build_chunk_order':str(output-222),'delivery':'All at Once',
  'effect':'apple:dissolve / apple:dissolve character','transition_disposition':'No transition in source',
  'api_revision':REV,'api_pdf_page_count':'234','api_pdf_bytes':str(PDF_BYTES),'api_pdf_sha256':PDF_SHA,
  'notes_font_pt':'9',
  'visual_status':('PASS at 120 dpi; initial state shows the full editable CACC values table, setup, title and footer before the separately built source oval callout. No added clipping or overlap; overall source comparison remains pending.' if output==223 else 'PASS at 120 dpi; final state shows the full editable CACC values table and source oval callout in correct build order. Content and layout match the source; minor renderer/font metrics remain. No added clipping or overlap.'),
  'source_render_path':'out/.build/wip-batch-05/round58-source/active/page-39.png',
  'api_render_path':str(p.relative_to(ROOT)),'api_render_sha256':sha(p),
 })
fields=list(reviews[0]);write(FINAL/'batch-05-round33-page39-build-review.csv',fields,reviews)

fields,rows=read(MAP)
assert len(rows)==234
assert [r['native_slide_id'] for r in rows[222:224]]==['b5p106s1','p106']
for i,r in enumerate(rows,1):r['wip_output_slide']=str(i)
status=(f'WIP; live Slides API revision {REV}; 234 ordered slides. Fresh connected-API PDF: 234 pages, '
 f'{PDF_BYTES:,} bytes, SHA256 {PDF_SHA}. Round32 outputs 216–222 are the seven reviewed states for source page 38 / order 40. '
 'Round33 outputs 223–224 map source page 39 / Keynote order 41 to two All-at-Once chunks: editable CACC values table, then oval callout. '
 'Both states were inspected at 120 dpi; final layout/content match source, with minor renderer/font metrics. '
 'Next: output 225 / p107 / source page 40. Remaining source/build reconciliation, independent full-batch second pass, and final native/order/notes/package audit remain open.')
for r in rows:r['api_revision']=REV;r['wip_status']=status
write(MAP,fields,rows)
print('review rows',len(reviews),'map rows',len(rows),'PDF',PDF_BYTES,PDF_SHA)
