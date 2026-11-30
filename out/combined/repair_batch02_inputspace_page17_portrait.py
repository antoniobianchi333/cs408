#!/usr/bin/env python3
"""Restore the masked portrait on Input Space Partitioning source page 17.

Keynote-to-PPTX conversion turns the masked portrait into the full seminar
poster. Google Slides consequently places the poster over the editable table.
This extracts the exact masked image object from Fall PDF page 17 and replaces
only its mapped picture in the local static batch candidate. It also widens
the matched editable body text box to the 920 pt geometry verified in the
Google pilot. The table, text, build targets, and all other slide objects
remain editable.

Example:
  python3 out/combined/repair_batch02_inputspace_page17_portrait.py \
    --input out/.build/batch-02/assembled/batch-02-repaired-static-tables-r92.pptx \
    --reference-pdf slides/f26-pdfs/04-408st-input-space-partitioning.pdf \
    --output out/.build/batch-02/repaired/input-space-page17-portrait-r94-static.pptx

Generated PNGs and PPTX files belong under ignored out/.build/.
"""

from __future__ import annotations

import argparse
import os
import posixpath
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree


P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
SVG = "http://www.w3.org/2000/svg"
XLINK = "http://www.w3.org/1999/xlink"
EMU_PER_PT = 12700
NS = {"p": P, "a": A, "r": R, "rel": REL, "ct": CT,
      "svg": SVG, "xlink": XLINK}
IMAGE_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def run(command: list[str], *, env: dict[str, str] | None = None) -> str:
    result = subprocess.run(command, check=True, capture_output=True, text=True, env=env)
    return result.stdout.strip()


def relationship_part(part: str) -> str:
    folder, name = posixpath.split(part)
    return posixpath.join(folder, "_rels", f"{name}.rels")


def next_relationship_id(root: etree._Element) -> str:
    numbers = [
        int(match.group(1))
        for node in root.findall("rel:Relationship", NS)
        if (match := re.fullmatch(r"rId(\d+)", node.get("Id", "")))
    ]
    return f"rId{max(numbers, default=0) + 1}"


def extract_pdf_picture(reference_pdf: Path, work: Path, image_id: str,
                        render_width: int) -> tuple[Path, tuple[float, float, float, float]]:
    prefix = work / "source-page"
    run(["pdftocairo", "-f", "17", "-l", "17", "-svg",
         str(reference_pdf), str(prefix)])
    svg_path = prefix
    if not svg_path.exists():
        raise FileNotFoundError(f"pdftocairo did not create {svg_path}")

    tree = etree.parse(str(svg_path))
    root = tree.getroot()
    uses = tree.xpath(
        f'//svg:use[@xlink:href="#{image_id}"]',
        namespaces={"svg": SVG, "xlink": XLINK},
    )
    if len(uses) != 1:
        raise ValueError(f"expected one PDF use of #{image_id}; found {len(uses)}")
    definitions = root.find(f"{{{SVG}}}defs")
    if definitions is None:
        raise ValueError("PDF SVG has no definitions")
    surface = root.xpath('//svg:g[@id="surface1"]', namespaces=NS)
    if len(surface) != 1:
        raise ValueError("PDF SVG has no unique page surface")

    node = etree.fromstring(etree.tostring(uses[0]))
    chain = []
    for parent in uses[0].iterancestors():
        if parent is surface[0]:
            break
        chain.append(parent)
    for parent in chain:
        wrapper = etree.Element(parent.tag, attrib=parent.attrib, nsmap=parent.nsmap)
        wrapper.append(node)
        node = wrapper

    object_svg = etree.Element(root.tag, attrib=root.attrib, nsmap=root.nsmap)
    object_svg.append(etree.fromstring(etree.tostring(definitions)))
    object_svg.append(node)
    object_svg_path = work / "page17-portrait-object.svg"
    etree.ElementTree(object_svg).write(
        str(object_svg_path), xml_declaration=True, encoding="UTF-8"
    )

    full_png = work / "page17-portrait-full.png"
    profile_dir = work / "inkscape-profile"
    profile_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["INKSCAPE_PROFILE_DIR"] = str(profile_dir)
    run(["inkscape", str(object_svg_path), "--export-type=png",
         f"--export-filename={full_png}", f"--export-width={render_width}"], env=env)

    dimensions = run(["identify", "-format", "%w %h", str(full_png)])
    page_width_px, page_height_px = (int(value) for value in dimensions.split())
    geometry = run(["identify", "-format", "%@", str(full_png)])
    match = re.fullmatch(r"(\d+)x(\d+)\+(\d+)\+(\d+)", geometry)
    if not match:
        raise ValueError(f"unexpected portrait alpha bounds: {geometry}")
    crop_width, crop_height, left_px, top_px = (int(value) for value in match.groups())
    if crop_width < 100 or crop_height < 100:
        raise ValueError(f"portrait alpha bounds are implausibly small: {geometry}")

    portrait_png = work / "page17-portrait-cutout.png"
    run(["convert", str(full_png), "-trim", "+repage", str(portrait_png)])
    cropped_dimensions = run(["identify", "-format", "%w %h", str(portrait_png)])
    if tuple(int(value) for value in cropped_dimensions.split()) != (crop_width, crop_height):
        raise ValueError("trimmed PNG dimensions disagree with measured alpha bounds")

    viewbox = (root.get("viewBox") or "").split()
    if len(viewbox) != 4:
        raise ValueError("PDF SVG has no four-value viewBox")
    _, _, page_width_pt, page_height_pt = (float(value) for value in viewbox)
    bbox_pt = (
        left_px * page_width_pt / page_width_px,
        top_px * page_height_pt / page_height_px,
        crop_width * page_width_pt / page_width_px,
        crop_height * page_height_pt / page_height_px,
    )
    return portrait_png, bbox_pt


def find_slide_part(parts: dict[str, bytes], slide_position: int) -> str:
    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    rels = etree.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    slide_ids = presentation.findall("p:sldIdLst/p:sldId", NS)
    if not 1 <= slide_position <= len(slide_ids):
        raise ValueError(f"slide position {slide_position} outside {len(slide_ids)} slides")
    rel_id = slide_ids[slide_position - 1].get(f"{{{R}}}id")
    rel = next((node for node in rels.findall("rel:Relationship", NS)
                if node.get("Id") == rel_id), None)
    if rel is None:
        raise ValueError(f"slide position {slide_position} has no relationship")
    return posixpath.normpath(posixpath.join("ppt", rel.get("Target", "")))


def add_png_content_type(parts: dict[str, bytes]) -> None:
    root = etree.fromstring(parts["[Content_Types].xml"])
    if not any(node.get("Extension", "").lower() == "png"
               for node in root.findall("ct:Default", NS)):
        etree.SubElement(root, f"{{{CT}}}Default", Extension="png", ContentType="image/png")
    parts["[Content_Types].xml"] = xml_bytes(root)


def replace_picture(parts: dict[str, bytes], slide_part: str, shape_id: str,
                    media_part: str,
                    bbox_pt: tuple[float, float, float, float],
                    body_shape_id: str, body_width_pt: float) -> None:
    slide = etree.fromstring(parts[slide_part])
    pictures = slide.xpath(
        f'.//p:pic[p:nvPicPr/p:cNvPr[@id="{shape_id}"]]', namespaces=NS
    )
    if len(pictures) != 1:
        raise ValueError(f"expected one picture shape {shape_id}; found {len(pictures)}")
    transform = pictures[0].find("p:spPr/a:xfrm", NS)
    off = transform.find("a:off", NS) if transform is not None else None
    ext = transform.find("a:ext", NS) if transform is not None else None
    blip = pictures[0].find("p:blipFill/a:blip", NS)
    if off is None or ext is None or blip is None:
        raise ValueError(f"picture shape {shape_id} lacks transform or image fill")

    rels_part = relationship_part(slide_part)
    rels = etree.fromstring(parts[rels_part])
    rel_id = next_relationship_id(rels)
    target = posixpath.relpath(media_part, posixpath.dirname(slide_part))
    etree.SubElement(rels, f"{{{REL}}}Relationship", Id=rel_id,
                     Type=IMAGE_REL, Target=target)
    blip.set(f"{{{R}}}embed", rel_id)

    x, y, width, height = bbox_pt
    off.set("x", str(round(x * EMU_PER_PT)))
    off.set("y", str(round(y * EMU_PER_PT)))
    ext.set("cx", str(round(width * EMU_PER_PT)))
    ext.set("cy", str(round(height * EMU_PER_PT)))

    body_shapes = slide.xpath(
        f'.//p:sp[p:nvSpPr/p:cNvPr[@id="{body_shape_id}"]]', namespaces=NS
    )
    if len(body_shapes) != 1:
        raise ValueError(
            f"expected one body text shape {body_shape_id}; found {len(body_shapes)}"
        )
    body_text = "".join(body_shapes[0].xpath(".//a:t/text()", namespaces=NS))
    if "Together the blocks must completely cover the domain" not in body_text:
        raise ValueError("body shape text does not match Input Space slide 17")
    body_ext = body_shapes[0].find("p:spPr/a:xfrm/a:ext", NS)
    if body_ext is None:
        raise ValueError(f"body text shape {body_shape_id} has no explicit extent")
    body_ext.set("cx", str(round(body_width_pt * EMU_PER_PT)))

    parts[slide_part] = xml_bytes(slide)
    parts[rels_part] = xml_bytes(rels)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--reference-pdf", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--slide-position", type=int, default=57,
                        help="one-based position in the 92-slide static candidate")
    parser.add_argument("--picture-shape-id", default="643")
    parser.add_argument("--body-shape-id", default="639")
    parser.add_argument("--body-width-pt", type=float, default=920.0)
    parser.add_argument("--pdf-image-id", default="image5")
    parser.add_argument("--render-width", type=int, default=2048)
    args = parser.parse_args()
    for tool in ("pdftocairo", "inkscape", "convert", "identify"):
        if shutil.which(tool) is None:
            raise RuntimeError(f"required local conversion tool unavailable: {tool}")
    if not args.input.is_file() or not args.reference_pdf.is_file():
        raise FileNotFoundError("input PPTX and exact Fall reference PDF must exist")
    args.output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="cs408-batch02-page17-") as work_name:
        work = Path(work_name)
        portrait_png, bbox_pt = extract_pdf_picture(
            args.reference_pdf, work, args.pdf_image_id, args.render_width
        )
        with ZipFile(args.input) as source:
            bad = source.testzip()
            if bad:
                raise ValueError(f"input PPTX has corrupt member {bad}")
            parts = {entry.filename: source.read(entry.filename) for entry in source.infolist()}

        slide_part = find_slide_part(parts, args.slide_position)
        media_part = "ppt/media/cs408-batch02-page17-portrait.png"
        if media_part in parts:
            raise ValueError(f"input already contains {media_part}; use a clean static candidate")
        parts[media_part] = portrait_png.read_bytes()
        add_png_content_type(parts)
        replace_picture(
            parts, slide_part, args.picture_shape_id, media_part, bbox_pt,
            args.body_shape_id, args.body_width_pt,
        )

        with ZipFile(args.output, "w", ZIP_DEFLATED) as target:
            for name, data in parts.items():
                target.writestr(name, data)
        with ZipFile(args.output) as result:
            bad = result.testzip()
            if bad:
                raise ValueError(f"output PPTX has corrupt member {bad}")
            if media_part not in result.namelist():
                raise ValueError("exact-source portrait media was not written")

    print(f"Repaired picture shape {args.picture_shape_id} at static slide {args.slide_position}.")
    print("Exact source object: Fall PDF page 17, image5 and its clipping masks.")
    print("Picture bounds in points: " + ";".join(f"{value:.3f}" for value in bbox_pt))
    print(f"Body shape {args.body_shape_id} width: {args.body_width_pt:.3f} pt.")
    print(f"Output: {args.output} ({args.output.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
