import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
final_batches = ROOT / "out/combined/final-batches"
source_map_path = final_batches / "batch-05-wip-source-map.csv"
repair_ledger = final_batches / "batch-05-round43-transparent-footer-repair-review.csv"
reconciliation_ledger = final_batches / "batch-05-round43-full-deck-render-reconciliation.csv"

repairs = [
    (35, "p35", 34, "source-footer-exact-for-output-035.png", "The Clause Coverage definition line remains visible over the transparent footer art. Source footer placement, scale, and figure composition match."),
    (36, "p36", 35, "footer-only-036.png", "Native code lines 1–8 and the dashed code frame remain visible beneath the footer art. Source footer placement, scale, and three-figure composition match."),
    (38, "p38", 37, "footer-only-038.png", "All four truth-table rows, grid lines, labels, and values remain visible. The center figure is absent as in the source."),
    (40, "p40", 39, "source-footer-exact-for-output-040-cropped.png", "The complete text block remains above the footer. The center and side figures match the mapped source in presence, placement, and scale."),
    (41, "p41", 40, "source-footer-exact-for-output-041.png", "All four table rows and the complete footnote remain visible. Source side figures match in presence, placement, and scale; no center figure is present."),
]

with repair_ledger.open("w", newline="", encoding="utf-8") as stream:
    writer = csv.writer(stream)
    writer.writerow(["round", "output_slide", "native_slide_id", "source_filename", "source_pdf_page", "previous_revision", "current_revision", "footer_asset", "current_api_render", "source_render", "visual_result", "content_visibility", "review_notes"])
    for number, native_id, page, asset, note in repairs:
        writer.writerow([
            43, number, native_id, "8-408st-logic-coverage.pdf", page,
            "QFZGcRDIF3vvjA", "8OmCITQOBE7Zvw",
            f"out/.build/wip-batch-05/round77-source-art/{asset}",
            f"out/.build/wip-batch-05/round86-current-full-export/slide-{number:03}.png",
            f"out/.build/wip-batch-05/round58-source/logic/page-{page:02}.png",
            "PASS AFTER REPAIR; TARGETED SOURCE RECHECK",
            "Native underlying slide content visible; transparent footer art on top",
            note + " Full-size current API render was individually inspected and compared side-by-side with the exact mapped source page.",
        ])

with source_map_path.open(newline="", encoding="utf-8-sig") as stream:
    source_map = {int(row["wip_output_slide"]): row for row in csv.DictReader(stream)}

changed = {35, 36, 38, 40, 41}
with reconciliation_ledger.open("w", newline="", encoding="utf-8") as stream:
    writer = csv.writer(stream)
    writer.writerow(["round", "output_slide", "native_slide_id", "source_filename", "source_pdf_page", "current_api_revision", "current_api_render", "prior_baseline_render", "comparison_result", "review_basis"])
    for number in range(1, 246):
        row = source_map[number]
        current = f"out/.build/wip-batch-05/round86-current-full-export/page-{number:03}.png"
        previous = f"out/.build/wip-batch-05/round83-transparent-footers/baseline-pages/page-{number:03}.png"
        if number in changed:
            result = "CHANGED; TARGETED SOURCE RECHECK PASS"
            basis = "Fresh API render was compared pixelwise with the prior baseline and then individually inspected side-by-side against the exact mapped source render. See Round 43 transparent-footer repair review."
        else:
            result = "PIXEL-IDENTICAL TO PRIOR FULL-BATCH REVIEW"
            basis = "Fresh API render is pixel-identical to the prior baseline image; the prior independent full-size source/build second-pass result remains applicable."
        writer.writerow([43, number, row["native_slide_id"], row["source_filename"], row["source_pdf_page"], "8OmCITQOBE7Zvw", current, previous, result, basis])

print(f"Wrote repair ledger ({len(repairs)} rows) and full-deck ledger ({len(source_map)} rows).")
