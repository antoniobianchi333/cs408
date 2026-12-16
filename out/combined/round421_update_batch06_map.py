import csv
p="out/combined/final-batches/batch-06-wip-source-map.csv"
with open(p,newline="") as f: rows=list(csv.DictReader(f))
rev="fokwDjJa2uE1sQ"
notes={
56:"Fresh Round 420 API export: Original baseline + lower/M2 arrow; clear and in bounds at 120 dpi.",
57:"Fresh Round 420 API export: Original baseline + both arrows; clear and in bounds at 120 dpi.",
58:"Fresh Round 420 render: both arrows plus M2 label; label appears undersized and needs source-sized placement.",
59:"Fresh Round 420 render: M1 code/panel reveals, but copied frame/code children do not render as a complete panel; inspect source-faithful reconstruction.",
60:"Fresh Round 420 render: M1 label reveal; full-size check and upstream M1 frame defect remain open.",
61:"Round 421 M2 rebuild remains defective. New clean text box collides with M1 because its 3,000,000 EMU default size cannot be overcome by transform scales alone; frame/text geometry correction attempted but returned HTTP 429 and did not commit. Current API revision fokwDjJa2uE1sQ. Fresh render evidence: out/.build/wip-batch-06/round421-m2-rebuild/page2-061.png and Round 421 page 61 render."
}
for r in rows:
 i=int(r["wip_output_slide"])
 r["api_revision"]=rev
 if i in notes:
  r["wip_status"]="WIP; Order 31 staged copy; visual/source verification open"
  r["build_state"]=r["build_state"].split(";")[0]+"; "+notes[i]
fields=["batch","wip_output_slide","native_slide_id","source_filename","source_pdf_page","topic","build_state","api_revision","notes_font_pt","wip_status"]
with open(p,"w",newline="") as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
print(len(rows),len(set(r["native_slide_id"] for r in rows)),[(r["wip_output_slide"],r["native_slide_id"]) for r in rows[55:61]])
