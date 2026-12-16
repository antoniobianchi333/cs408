import csv
from pathlib import Path

p = Path("out/combined/final-batches/batch-06-wip-source-map.csv")
with p.open(newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    fields = reader.fieldnames
    rows = list(reader)

assert len(rows) == 189
assert rows[49]["native_slide_id"] == "b6p27_order31_examples_only"
assert [row["native_slide_id"] for row in rows[50:54]] == [
    "SLIDES_API499878299_0", "SLIDES_API1594961449_0",
    "SLIDES_API224704780_0", "SLIDES_API1396594521_0",
]
clones = [
    ("SLIDES_API499878299_0", "Retained accidental full-slide diagnostic duplicate of output 50; not a cumulative reveal state. Preserve."),
    ("SLIDES_API1594961449_0", "Retained accidental full-slide diagnostic duplicate of output 50; not a cumulative reveal state. Preserve."),
    ("SLIDES_API224704780_0", "Retained accidental full-slide diagnostic duplicate of output 50; not a cumulative reveal state. Preserve."),
    ("SLIDES_API1396594521_0", "Retained accidental full-slide diagnostic duplicate of output 50; not a cumulative reveal state. Preserve."),
]
diagnostics = rows[50:54]
rows = rows[:50] + rows[54:]
for row in rows:
    n = int(row["wip_output_slide"])
    if n > 50:
        row["wip_output_slide"] = str(n + 5)
    row["api_revision"] = "Xb6twuG6-gTvLA"

insert = []
notes = [
    "Order 31 playback 1/12: explanatory opening sentence only.",
    "Order 31 playback 2/12: opening sentence plus absolute-value heading.",
    "Order 31 playback 3/12: add the absolute-value expression.",
    "Order 31 playback 4/12: add the negation heading.",
    "Order 31 playback 5/12: add the negation expression; paragraph endpoint.",
]
reveals = [f"b6p27_r434_s{i:02d}" for i in range(1, 6)]
for n, (slide_id, state) in enumerate(zip(reveals, notes), 51):
    values = ["06", str(n), slide_id, "10-408st-mutation-testing.pdf", "", "Mutation Testing", state, "Xb6twuG6-gTvLA", "9", "New editable cumulative Order 31 paragraph reveal; fresh PDF visually checked, notes are state-specific with preserved original below separator."]
    insert.append(dict(zip(fields, values)))
for n, row in enumerate(diagnostics, 56):
    row["wip_output_slide"] = str(n)
    row["api_revision"] = "Xb6twuG6-gTvLA"
    insert.append(row)
rows[50:50] = insert

with p.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

print("records", len(rows), "last", rows[-1]["wip_output_slide"], "revisions", set(r["api_revision"] for r in rows))
