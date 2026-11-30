#!/usr/bin/env python3
"""Restore exact photo crops and left-edge placement on Input Space slides 11, 13–15.

The PPTX conversion stretches a landscape movie still into the portrait photo
frame and shifts the frame 58 pt to the right. These are four individual image
objects; this repair replaces only their image payloads with the exact Fall PDF
photo crops and moves each editable picture to x=0. Text, tables, diagrams,
build states, and speaker notes are left intact.

First run `prepare_batch02_inputspace_partition_portraits.py` to create the
source-matched PNG crops under ignored `out/.build/`. Then repair the 92-slide
static candidate before expanding its builds:

  python3 out/combined/repair_batch02_inputspace_partition_photo_imports.py \
    --input out/.build/batch-02/repaired/input-space-page17-portrait-r94-static.pptx \
    --map out/.build/batch-02/assembled/batch-02-repaired-static-map.csv \
    --photo-dir out/.build/batch-02/assets \
    --output out/.build/batch-02/repaired/input-space-partition-photos-r95-static.pptx

"""

from __future__ import annotations

import argparse
import csv
import posixpath
from pathlib import Path
from zipfile import ZipFile

from lxml import etree
from PIL import Image


P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"p": P, "a": A, "r": R, "rel": REL}
EMU_PER_PT = 12700
INPUT_SPACE = "04-408st-input-space-partitioning.key"

# Source-slide order -> native converted picture shape ID, as resolved in the
# checked PPTX source/build crosswalks. Candidate slide positions come from
# the map, not from a hard-coded offset.
PHOTO_SHAPES = {11: "472", 13: "549", 14: "580", 15: "610"}
EXPECTED_FRAME = {"y": 6347880, "cx": 2485800, "cy": 3404880}


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def slide_part_for_position(parts: dict[str, bytes], position: int) -> str:
    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    rels = etree.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    slide_ids = presentation.findall("p:sldIdLst/p:sldId", NS)
    if not 1 <= position <= len(slide_ids):
        raise ValueError(f"slide position {position} is outside {len(slide_ids)} slides")
    rel_id = slide_ids[position - 1].get(f"{{{R}}}id")
    relationship = next(
        (node for node in rels.findall("rel:Relationship", NS)
         if node.get("Id") == rel_id),
        None,
    )
    if relationship is None:
        raise ValueError(f"slide position {position} has no package relationship")
    return posixpath.normpath(posixpath.join("ppt", relationship.get("Target", "")))


def relationship_part(slide_part: str) -> str:
    folder, name = posixpath.split(slide_part)
    return posixpath.join(folder, "_rels", f"{name}.rels")


def target_part(source_part: str, target: str) -> str:
    if target.startswith("/"):
        return target.lstrip("/")
    return posixpath.normpath(posixpath.join(posixpath.dirname(source_part), target))


def mapped_targets(map_path: Path) -> dict[int, int]:
    with map_path.open(newline="", encoding="utf-8") as source:
        rows = list(csv.DictReader(source))
    result: dict[int, int] = {}
    for row in rows:
        if (Path(row["source_filename"]).name != INPUT_SPACE
                or row.get("row_type") == "generated_divider"):
            continue
        try:
            order = int(row["source_keynote_slide_order"])
            position = int(row["output_slide"])
        except (TypeError, ValueError):
            continue
        if order in PHOTO_SHAPES:
            if order in result:
                raise ValueError(f"static map has duplicate source slide {order}")
            result[order] = position
    missing = sorted(set(PHOTO_SHAPES) - set(result))
    if missing:
        raise ValueError(f"static map lacks selected photo slides {missing}")
    return result


def picture_target(parts: dict[str, bytes], slide_part: str, shape_id: str) -> str:
    slide = etree.fromstring(parts[slide_part])
    matches = slide.xpath(
        f'.//p:pic[p:nvPicPr/p:cNvPr[@id="{shape_id}"]]', namespaces=NS
    )
    if len(matches) != 1:
        raise ValueError(f"{slide_part}: expected one picture shape {shape_id}, found {len(matches)}")
    picture = matches[0]
    transform = picture.find("p:spPr/a:xfrm", NS)
    off = transform.find("a:off", NS) if transform is not None else None
    ext = transform.find("a:ext", NS) if transform is not None else None
    blip_fill = picture.find("p:blipFill", NS)
    blip = blip_fill.find("a:blip", NS) if blip_fill is not None else None
    src_rect = blip_fill.find("a:srcRect", NS) if blip_fill is not None else None
    if off is None or ext is None or blip is None:
        raise ValueError(f"{slide_part}: picture {shape_id} lacks image or transform data")
    if src_rect is not None:
        raise ValueError(f"{slide_part}: picture {shape_id} has unexpected source clipping")
    expected = {"y": str(EXPECTED_FRAME["y"]),
                "cx": str(EXPECTED_FRAME["cx"]),
                "cy": str(EXPECTED_FRAME["cy"])}
    actual = {"y": off.get("y"), "cx": ext.get("cx"), "cy": ext.get("cy")}
    if actual != expected:
        raise ValueError(f"{slide_part}: picture {shape_id} geometry drifted: {actual}")
    if int(off.get("x", "0")) != 736920:
        raise ValueError(f"{slide_part}: picture {shape_id} is not at the audited +58 pt offset")
    rel_id = blip.get(f"{{{R}}}embed")
    if not rel_id:
        raise ValueError(f"{slide_part}: picture {shape_id} has no embedded image relationship")
    rels = etree.fromstring(parts[relationship_part(slide_part)])
    relationship = next((node for node in rels.findall("rel:Relationship", NS)
                         if node.get("Id") == rel_id), None)
    if relationship is None or relationship.get("TargetMode") == "External":
        raise ValueError(f"{slide_part}: picture {shape_id} image relationship is invalid")
    off.set("x", "0")
    parts[slide_part] = xml_bytes(slide)
    return target_part(slide_part, relationship.get("Target", ""))


def all_relationship_references(parts: dict[str, bytes], target: str) -> list[str]:
    users = []
    for part, data in parts.items():
        if not part.endswith(".rels"):
            continue
        try:
            root = etree.fromstring(data)
        except etree.XMLSyntaxError:
            continue
        source_part = posixpath.join(posixpath.dirname(posixpath.dirname(part)),
                                     posixpath.basename(part[:-5]))
        for relation in root.findall("rel:Relationship", NS):
            if relation.get("TargetMode") == "External":
                continue
            if target_part(source_part, relation.get("Target", "")) == target:
                users.append(source_part)
    return users


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--map", dest="map_path", type=Path, required=True)
    parser.add_argument("--photo-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    photo_positions = mapped_targets(args.map_path)
    photo_bytes: dict[int, bytes] = {}
    for page in PHOTO_SHAPES:
        image_path = args.photo_dir / f"inputspace-partition-photo-source-page-{page}.png"
        if not image_path.is_file():
            raise FileNotFoundError(f"missing exact source photo crop: {image_path}")
        with Image.open(image_path) as image:
            if image.size != (326, 447):
                raise ValueError(f"{image_path} has size {image.size}, expected (326, 447)")
        photo_bytes[page] = image_path.read_bytes()

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.input) as source:
        bad = source.testzip()
        if bad:
            raise ValueError(f"input PPTX has corrupt member {bad}")
        infos = source.infolist()
        parts = {info.filename: source.read(info.filename) for info in infos}

    media_by_page: dict[int, str] = {}
    for page, position in photo_positions.items():
        slide_part = slide_part_for_position(parts, position)
        media_part = picture_target(parts, slide_part, PHOTO_SHAPES[page])
        if media_part not in parts:
            raise ValueError(f"{slide_part}: missing image part {media_part}")
        media_by_page[page] = media_part

    # Each imported movie-still image must be local to its slide so replacing
    # its payload cannot alter another source page.
    for page, media_part in media_by_page.items():
        refs = all_relationship_references(parts, media_part)
        expected_slide = slide_part_for_position(parts, photo_positions[page])
        if refs != [expected_slide]:
            raise ValueError(f"{media_part}: expected only {expected_slide}; found {refs}")
        parts[media_part] = photo_bytes[page]

    with ZipFile(args.output, "w") as result:
        for info in infos:
            result.writestr(info, parts[info.filename])
        if result.testzip():
            raise ValueError("repaired PPTX failed ZIP integrity check")

    print(f"Repaired {len(photo_positions)} exact Fall portrait imports in {args.output}.")
    for page in sorted(photo_positions):
        print(f"source page {page}: candidate slide {photo_positions[page]}, "
              f"picture {PHOTO_SHAPES[page]}, x 58 pt -> 0 pt")
    print("The picture shape, table, diagram, text, build sequence, and notes remain native/editable.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
