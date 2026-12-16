import csv
from pathlib import Path
p=Path('out/combined/final-batches/batch-06-round338-order31-build-event-audit.csv')
rows=list(csv.DictReader(p.open(encoding='utf-8',newline='')))
positions={'2913021':3,'2913093':2,'2913236':5,'2913237':7,'2913248':6,'2913249':4,'3092007':1}
status={
 '2913021':'Playback 3. Wipes drawable 2913031; source bbox matches upper/M1 arrow in final source image. Exact position decoded from ordered build IDs; matching intermediate output not identified.',
 '2913093':'Playback 2. Wipes drawable 2913104; source bbox matches lower/M2 arrow in final source image. Exact position decoded from ordered build IDs; matching intermediate output not identified.',
 '2913236':'Playback 5. Reveals M1 code v = abs x. Output 52 contains this code candidate; its preceding states are incomplete.',
 '2913237':'Playback 7. Reveals M2 code v = -y. Output 53 contains this code candidate in the apparent final composition; preceding states are incomplete.',
 '2913248':'Playback 6. Reveals drawable label text “Mutant (m1)”; source-to-native label placement remains unresolved.',
 '2913249':'Playback 4. Reveals drawable label text “Mutant (m2)”; source-to-native label placement remains unresolved.',
 '3092007':'Playback 1. By Paragraph event with five ordered chunks (chunk indices 1–5); examples are visible on output 50, but exact progressive chunk visibility/formatting is not reconstructed.'}
for r in rows:
 if r['source_slide_order']=='31':
  bid=r['build_id'];r['playback_position']=str(positions[bid]);idx=int(r['build_chunk_index'] or '1')
  r['current_output_match_status']=status[bid] if bid!='3092007' or idx==1 else f'Playback 1, By Paragraph chunk {idx}/5. Exact incremental visibility not reconstructed; no output assignment.'
with p.open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
print('Corrected order-31 positions and output status; rows:',len(rows))
