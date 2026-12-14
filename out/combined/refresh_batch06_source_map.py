import csv, json, subprocess
from pathlib import Path
P='1h2BhM9_G87rUAfkOZkqWbKtp5qITSzrTVnsfcYiaGpg'
URL=f'https://docs.google.com/presentation/d/{P}/edit'
outline=subprocess.run(['python3','-c','print(1)'],capture_output=True,text=True,check=True)
# Source checkpoint rows through the current deck are retained as historical mapping input.
old=list(csv.DictReader(open('out/combined/final-batches/batch-06-wip-source-map.csv',newline='')))
byid={r['native_slide_id']:r for r in old}
# Live outline was read directly from Slides API in this turn; IDs and order are encoded below from fresh readback.
ids='p1 p2 p3 p4 p5 p6 b6p7state1 b6p7state2 b6p7state3 p7 b6p8state1 b6p8state2 b6p8state3 p8 b6p9state1 p9 b6p10s1 p10 p11 p12 p13 p14 p15 p16 p17 p18 p19 p20 p21 p22 p23 b6p28state1 b6p28state2 b6p28state3 b6p28state4 b6p28state5 b6p28state6 p24 b6p25state1 b6p25state2 b6p25state3 b6p25state4 b6p25state5 p25 b6p26state1 b6p26state2 b6p26state3 b6p26state4 p26 b6p27clean_base b6p27clean_m1 p27 SLIDES_API377795233_0 SLIDES_API2140914604_0 b6p28round139_base SLIDES_API1673608130_0 SLIDES_API156206953_0 p28 b6p28round139_m2 b6p28round141_baseline p29 p30 p31 p32 p33 p34 p35 p36 p37 p38 p39 p40 p41 p42 p43 p44 p45 p46 p47 p48 b6p81state1 p49 p50 p51 p52 p53 p54 p55 p56 p57 p58 p59 p60 p61 p62 p63 p64 p65 p66 p67 p68 p69'.split()
assert len(ids)==102
rows=[]
# Accurate source PDF pages for known order. Mutation section first 42 pages, randomized pages after divider.
mutation_pdf={1:'',**{n:n-1 for n in range(2,63)}}
# For 1-based output, fill from prior map whenever native ID existed, otherwise infer from the live slide text/state.
for n,sid in enumerate(ids,1):
 r=byid.get(sid)
 if r:
  row=dict(r); row['wip_output_slide']=str(n); row['api_revision']='s4wcBfKb3vk1dw' if sid=='p56' else 'pJex4eM3MxUpnQ'
 else:
  if n<=62: src='10-408st-mutation-testing.pdf'; page='' if n==1 else str(n-1); topic='Mutation Testing'
  else: src='10-408st-randomized-testing.pdf'; page='' if n==63 else str(n-63); topic='Randomized and Property-Based Testing'
  row={'batch':'06','wip_output_slide':str(n),'native_slide_id':sid,'source_filename':src,'source_pdf_page':page,'topic':topic,'build_state':'Native intermediate state; source/build reconciliation pending.','api_revision':'pJex4eM3MxUpnQ','notes_font_pt':'9','wip_status':'WIP; latest live Slides API order confirmed, full source/build and visual review pending'}
 rows.append(row)
# Reapply known source-map identity/build records for Randomized Testing sequence (outputs 77+).
# Existing checkpoint IDs are found by source page and title continuity; authoritative live mapping adds one page-5 intermediate state.
for row in rows:
 n=int(row['wip_output_slide']); sid=row['native_slide_id']
 if 77<=n<=102:
  row['source_filename']='10-408st-randomized-testing.pdf';row['topic']='Randomized and Property-Based Testing'
  row['source_pdf_page']=str(n-76) if n!=77 else ''
  row['api_revision']='s4wcBfKb3vk1dw' if sid=='p56' else ('pJex4eM3MxUpnQ' if n in range(80,89) else 'mw7u2Hd0yGaJ-w')
  row['notes_font_pt']='9'
# Precise mapping for the randomized source tail, using the currently established divider/page mapping.
for n in range(78,103):
 rows[n-1]['source_pdf_page']=str(n-76)
# Divider position, not a PDF page.
rows[76]['source_pdf_page']=''
# Reapply reviewed records for outputs 80–91.
updates={
80:('Exact selected Fall PDF page 4 / Keynote order 4 / source ID 2139201. Round 171 removed three decorative animated arrow callouts and duplicate arrow layers that obscured recap bullets; Round 173 reduced the long oracle bullet to 32 pt. Fresh 120 dpi output 80 render confirms all prose and diagram fit.','pJex4eM3MxUpnQ','Round 171/173 output 80 review passed; full-batch review remains open'),
81:('Keynote order 5 / source ID 1720828, first cumulative state: Last Time recap only; Today heading and prompt withheld.','mw7u2Hd0yGaJ-w','Round 168 API state and 9 pt soundtrack confirmed; fresh visual check pending'),
82:('Keynote order 5 / source ID 1720828, complete state after the automatic Today heading and prompt.','mw7u2Hd0yGaJ-w','Full-size source/build review pending'),
83:('Selected Fall PDF page 6 / static Keynote order 6 / source ID 2209768; zero builds/chunks.','mw7u2Hd0yGaJ-w','Full-size current-export review pending'),
84:('Selected Fall PDF page 7 candidate / Keynote order 7 / source ID 2143528; 12 chunks across five events. Group meaningful cumulative states before changing slide structure.','mw7u2Hd0yGaJ-w','Full-size build-state grouping pending'),
85:('Selected Fall PDF page 8; source Keynote identity/build mapping remains unestablished. WIP Hypothesis code and prose matched in lower-resolution screening; sprite positioning needs full-size comparison.','mw7u2Hd0yGaJ-w','Full-size visual and source crosswalk pending'),
86:('Exact Fall page 9 full-size comparison: question/answer cards and lower metrics overlay underlying code as in source; all content remains on-slide and card text is legible. Source Keynote identity remains open.','pJex4eM3MxUpnQ','Round 174 120 dpi visual review confirms source-matched overlaps; crosswalk open'),
87:('Exact Fall page 10 full-size comparison: test code and takeaway callout match source composition; callout overlay is source-native and text remains legible/on-slide. Source Keynote identity remains open.','pJex4eM3MxUpnQ','Round 174 120 dpi visual review; crosswalk open'),
88:('Exact Fall page 11 full-size comparison: question/answer cards overlay two property examples as in source; banner is readable and within slide bounds. Source Keynote identity remains open.','pJex4eM3MxUpnQ','Round 174 120 dpi visual review; crosswalk open'),
89:('Exact Fall page 12; candidate Keynote order 11 / source ID 2185795 has two All-at-Once question/answer events. Full-size comparison found the long second key-idea banner line clipped at the right edge in both source and WIP. Revision-guarded API edit reduced only that line 42 pt→34 pt, preserving wording and styling. Fresh render verification pending (local PDF receiver script missing).','s4wcBfKb3vk1dw','API fit edit saved; fresh 120 dpi render verification pending; source/build grouping open'),
90:('Exact Fall page 13 comparison: title, ordered list, tree example and Q&A cards align; cards do not obscure source text and all content fits. Source Keynote identity remains open.','mw7u2Hd0yGaJ-w','Round 174 120 dpi source comparison passed; source/build crosswalk open'),
91:('Exact Fall page 14 candidate Keynote order 13 / source ID 1305628: audit has three screenshot apple:appear chunks and one code-overlay apple:bc-pop chunk. Current output is final frame; meaningful cumulative grouping remains open.','mw7u2Hd0yGaJ-w','Source identity candidate mapped; build grouping and visual review open')}
for n,(state,rev,status) in updates.items():
 row=rows[n-1];row['build_state']=state;row['api_revision']=rev;row['wip_status']=status
fields=['batch','wip_output_slide','native_slide_id','source_filename','source_pdf_page','topic','build_state','api_revision','notes_font_pt','wip_status']
out=Path('out/combined/final-batches/batch-06-wip-source-map.csv')
with out.open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
print('wrote',len(rows),'rows; unique outputs',len({r['wip_output_slide'] for r in rows}))
