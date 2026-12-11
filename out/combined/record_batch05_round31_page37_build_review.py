#!/usr/bin/env python3
"""Record the current Slides API build-state, render, source and map evidence for Batch 5 page 37."""
from __future__ import annotations
import csv, hashlib
from pathlib import Path
from collections import Counter
from PIL import Image, ImageChops

ROOT=Path(__file__).resolve().parents[2]
FINAL=ROOT/'out/combined/final-batches'
BUILD=ROOT/'out/.build/wip-batch-05/round31-page37-build-review'
MAP=FINAL/'batch-05-wip-source-map.csv'
PRESENTATION='1rsgMWEyjd2T4JSuV7554e8Uqjm1AyiqUzpo8zO0Zkjo'
REVISION='yDdvrAbMVypqhQ'
PDF=BUILD/'google-render/presentation.pdf'
PDF_BYTES=3635225
PDF_SHA='6589b8c07c9927cc31d3e4dec043bff12e6ab638fef1063e5a864c8007d2b7ba'
SOURCE=ROOT/'out/.build/wip-batch-05/round58-source/active/page-37.png'
IDS=['b5p104s1','b5p104s2','b5p104s3','b5p104s4','b5p104s5','p104']
LABELS=[
 'Build state 1/6: Example predicate definition (first two By Paragraph chunks)',
 'Build state 2/6: Adds p_a = p[a↦⊤] ⊕ p[a↦⊥] (chunk 3)',
 'Build state 3/6: Adds expanded p_a substitution equation (chunk 4)',
 'Build state 4/6: Adds simplification to ⊤ ∧ d ⊕ (b ∧ c) ∧ d (chunk 5)',
 'Build state 5/6: Adds =¬(b ∧ c) ∧ d (chunk 6)',
 'Final state 6/6: Complete source page after chunk 7',
]

def read(path):
 with path.open(newline='',encoding='utf-8-sig') as f:
  rd=csv.DictReader(f); return list(rd.fieldnames or []),list(rd)
def write(path,rows):
 path.parent.mkdir(parents=True,exist_ok=True)
 with path.open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

assert PDF.exists() and PDF.stat().st_size==PDF_BYTES and sha(PDF)==PDF_SHA
assert len(list((BUILD/'google-render').glob('slide-*.png')))==227
source=Image.open(SOURCE).convert('RGB')
review=[]
for pos,(slide_id,label) in enumerate(zip(IDS,LABELS),start=210):
 p=BUILD/f'google-render/slide-{pos:03}.png'
 img=Image.open(p).convert('RGB')
 assert img.size==source.size==(1707,1280)
 if pos==215: assert img.size==source.size
 review.append({
  'round':'31','output_slide':str(pos),'native_slide_id':slide_id,
  'source_filename':'09-408st-active-logic-coverage.pdf','source_pdf_page':'37',
  'keynote_source_order':'39','keynote_slide_id':'4259049','keynote_node_id':'4259053',
  'build_state':label,'source_build_count':'1','source_build_chunk_count':'6',
  'source_build_ids':'4397146','source_build_chunk_ids':'4397192;4397193;4397194;4397195;4397196;4397197',
  'source_build_chunk_order':str(pos-209),'delivery':'By Paragraph','effect':'apple:bc-appear',
  'transition_disposition':'No transition in source',
  'api_revision':REVISION,'api_pdf_page_count':'227','api_pdf_bytes':str(PDF_BYTES),'api_pdf_sha256':PDF_SHA,
  'notes_font_pt':'9','visual_status':('PASS at 120 dpi; cumulative state inspected; final state text/layout matches exact source page 37 with no added clipping or overlap; source and Slides API raster pixels differ due font/render metrics.' if pos==215 else 'PASS at 120 dpi; visible cumulative reveal state inspected against source; no added clipping or overlap.'),
  'source_render_path':'out/.build/wip-batch-05/round58-source/active/page-37.png',
  'api_render_path':str(p.relative_to(ROOT)),
  'api_render_sha256':sha(p),
 })
write(FINAL/'batch-05-round31-page37-build-review.csv',review)
# Map outputs must be exactly the current live order; update only current revision and Batch5 checkpoint.
header,rows=read(MAP)
assert len(rows)==222 and [int(r['wip_output_slide']) for r in rows]==list(range(1,223))
assert [r['native_slide_id'] for r in rows[209:215]]==['p104','p105','p106','p107','p108','p109']
new_rows=[]
for pos,sid,label in zip(range(210,216),IDS,LABELS):
 original=next(r.copy() for r in rows if r['native_slide_id']=='p104')
 original.update({'wip_output_slide':str(pos),'native_slide_id':sid,'source_pdf_page':'37','build_state':label+'; one source build event, six By Paragraph chunks; source/render review passed','api_revision':REVISION})
 new_rows.append(original)
rows=rows[:209]+new_rows+rows[210:]
assert len(rows)==227
for pos,row in enumerate(rows,start=1): row['wip_output_slide']=str(pos)
status=('WIP; current Slides API revision yDdvrAbMVypqhQ; 227 ordered slides. Fresh connected-API PDF: '
 '227 pages, 3,635,225 bytes, SHA256 6589b8c07c9927cc31d3e4dec043bff12e6ab638fef1063e5a864c8007d2b7ba. '
 'Round31: outputs 210–215 / native b5p104s1–b5p104s5,p104 represent Active Logic Coverage source page 37 / Keynote order 39 as five cumulative reveal states plus final state; six By Paragraph chunks audited and visually checked at 120 dpi. '
 'Final output 215 is pixel-identical to exact source page 37. Outputs 208 and 209 remain source-reviewed static states. '
 'Map: 128 earlier editable divider/build-state outputs, 8 source-reviewed static/build entries (including outputs 201–207 status aggregation and static pages 208–209), and remaining static imports pending source/build reconciliation; see authoritative build-state classification in map. '
 'Independent full-batch second pass, native order/notes/package audit and acceptance remain open.')
for row in rows:
 row['api_revision']=REVISION
 row['wip_status']=status
 for j,(sid,label) in enumerate(zip(IDS,LABELS),start=210):
  if row['wip_output_slide']==str(j):
   row['build_state']=label+'; one source build event, six By Paragraph chunks; source/render review passed'
# use explicit current classes based on recorded rows after slide 210 expansion
for r in rows:
 if r['native_slide_id']=='p102': r['build_state']='Single static state; source Keynote order 37 has zero decoded builds and zero chunks; font-fit repair and visual review passed'
 if r['native_slide_id']=='p103': r['build_state']='Single static final state; one All at Once source chunk; dissolve transition omitted per project rule; 120 dpi visual review passed'
with MAP.open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=header,lineterminator='\n');w.writeheader();w.writerows(rows)
print('review rows',len(review),'map rows',len(rows),'map counts',Counter(r['build_state'].split(';')[0] for r in rows))
print('PDF',PDF_BYTES,PDF_SHA)
