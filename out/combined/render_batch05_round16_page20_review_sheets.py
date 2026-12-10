#!/usr/bin/env python3
"""Map Round16 API renders by native slide ID and make full-deck contact sheets."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[2]
ROUND = ROOT / "out/.build/wip-batch-05/round65-page20"
PRIOR = ROOT / "out/.build/wip-batch-05/round64-page19"
SHEETS = ROUND / "final-contact-sheets"
CURRENT_JSON = json.loads((ROUND / "api-order-readback-page21.json").read_text(encoding="utf-8"))
PRIOR_JSON = json.loads((PRIOR / "raw-output.json").read_text(encoding="utf-8"))["structuredContent"]
CURRENT = [{"objectId": object_id} for object_id in CURRENT_JSON["slideIds"]]
PREVIOUS = PRIOR_JSON["slides"]


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def output_path(directory: Path, position: int) -> Path:
    return directory / f"slide-{position:03d}.png"


def main() -> None:
    assert len(CURRENT) == 163 and len(PREVIOUS) == 154
    assert CURRENT_JSON["revisionId"] == "TokqlxrIEaByQg"
    SHEETS.mkdir(parents=True, exist_ok=True)

    previous_positions = {slide["objectId"]: pos for pos, slide in enumerate(PREVIOUS, 1)}
    rows = []
    unchanged = new = changed = 0
    for pos, slide in enumerate(CURRENT, 1):
        native_id = slide["objectId"]
        current_png = output_path(ROUND / "api-render-page21-final", pos)
        assert current_png.is_file(), current_png
        current_hash = sha(current_png)
        prior_pos = previous_positions.get(native_id)
        prior_png = output_path(PRIOR / "api-render", prior_pos) if prior_pos else None
        prior_hash = sha(prior_png) if prior_png else ""
        status = "NEW" if prior_pos is None else ("UNCHANGED" if current_hash == prior_hash else "CHANGED")
        unchanged += status == "UNCHANGED"
        new += status == "NEW"
        changed += status == "CHANGED"
        rows.append({
            "output_slide": str(pos), "native_slide_id": native_id,
            "prior_output_slide": str(prior_pos or ""), "status_vs_round15": status,
            "current_png_sha256": current_hash, "prior_png_sha256": prior_hash,
        })

    map_path = ROUND / "contact-sheet-map.csv"
    with map_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with (ROUND / "render-delta-by-native-slide-id.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    regular = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    font = ImageFont.truetype(regular, 14) if Path(regular).exists() else ImageFont.load_default()
    small = ImageFont.truetype(regular, 12) if Path(regular).exists() else ImageFont.load_default()
    cols, per_sheet, thumb_w = 2, 8, 480
    thumb_h, card_w, card_h, gap = 360, 500, 390, 10
    sheet_w = cols * card_w + (cols + 1) * gap
    for start in range(0, len(rows), per_sheet):
        page_rows = rows[start:start + per_sheet]
        row_count = (len(page_rows) + cols - 1) // cols
        canvas = Image.new("RGB", (sheet_w, row_count * card_h + (row_count + 1) * gap), "#eeeeee")
        draw = ImageDraw.Draw(canvas)
        for offset, row in enumerate(page_rows):
            pos = int(row["output_slide"])
            col, line = offset % cols, offset // cols
            x, y = gap + col * (card_w + gap), gap + line * (card_h + gap)
            draw.rectangle((x, y, x + card_w, y + card_h), fill="white", outline="#9a9a9a", width=1)
            native_id = row["native_slide_id"]
            state = {"NEW": "NEW", "CHANGED": "CHANGED", "UNCHANGED": "same"}[row["status_vs_round15"]]
            draw.text((x + 8, y + 5), f"output {pos:03d}   {native_id}   {state}", font=font, fill="#111111")
            with Image.open(output_path(ROUND / "api-render-page21-final", pos)) as source:
                thumb = source.convert("RGB")
            thumb.thumbnail((thumb_w, thumb_h), Image.LANCZOS)
            canvas.paste(thumb, (x + (card_w - thumb.width) // 2, y + 26))
        sheet_no = start // per_sheet + 1
        canvas.save(SHEETS / f"batch05-round16-{sheet_no:02d}.jpg", quality=90, optimize=True)

    assert unchanged == 152 and new == 9 and changed == 2, (unchanged, new, changed)
    assert len(list(SHEETS.glob("*.jpg"))) == 21
    pdf = ROUND / "api-render-page21-final/presentation.pdf"
    print(f"Round16 render map: {len(rows)} slides; {unchanged} prior renders unchanged, "
          f"{new} new IDs, {changed} changed (p87 emphasis and p88 relation repairs); 21 final contact sheets; "
          f"PDF {pdf.stat().st_size} bytes, SHA256 {sha(pdf)}.")


if __name__ == "__main__":
    main()
