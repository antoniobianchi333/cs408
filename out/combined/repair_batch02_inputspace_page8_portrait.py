#!/usr/bin/env python3
"""Repair the portrait and editable text on Input Space Partitioning page 8.

The Fall PDF contains the exact Keynote picture mask, while the Keynote-to-
PPTX conversion exports the whole source photograph/poster rectangle. This
extracts only that PDF image object to a transparent PNG and replaces the
single mapped picture in the editable PPTX. It also fixes the sentence split
between two overlapping text boxes and restores the exact source font, code
indentation, and line spacing. All other slide objects remain native.

Example:
  python3 out/combined/repair_batch02_inputspace_page8_portrait.py \
    --input out/.build/batch-02/source-pptx/04-408st-input-space-partitioning.pptx \
    --reference-pdf slides/f26-pdfs/04-408st-input-space-partitioning.pdf \
    --output out/.build/batch-02/repaired/input-space-page8-portrait.pptx

The local repair uses the installed Poppler, Inkscape, and ImageMagick command
line tools. Generated SVG/PNG assets belong under ignored out/.build/.
"""

from __future__ import annotations

import argparse
import copy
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
NS = {"p": P, "a": A, "r": R, "rel": REL, "ct": CT, "svg": SVG}
IMAGE_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image"


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def relationship_part(part: str) -> str:
    folder, name = posixpath.split(part)
    return posixpath.join(folder, "_rels", f"{name}.rels")


def run(command: list[str], *, env: dict[str, str] | None = None) -> str:
    result = subprocess.run(command, check=True, capture_output=True, text=True, env=env)
    return result.stdout.strip()


def extract_pdf_picture(reference_pdf: Path, work: Path, image_id: str,
                        render_width: int) -> tuple[Path, tuple[float, float, float, float]]:
    prefix = work / "source-page"
    run([
        "pdftocairo", "-f", "8", "-l", "8", "-svg",
        str(reference_pdf), str(prefix),
    ])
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

    node = copy.deepcopy(uses[0])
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
    object_svg.append(copy.deepcopy(definitions))
    object_svg.append(node)
    object_svg_path = work / "page8-portrait-object.svg"
    etree.ElementTree(object_svg).write(
        str(object_svg_path), xml_declaration=True, encoding="UTF-8"
    )

    full_png = work / "page8-portrait-full.png"
    profile_dir = work / "inkscape-profile"
    profile_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["INKSCAPE_PROFILE_DIR"] = str(profile_dir)
    run([
        "inkscape", str(object_svg_path), "--export-type=png",
        f"--export-filename={full_png}", f"--export-width={render_width}",
    ], env=env)

    dimensions = run(["identify", "-format", "%w %h", str(full_png)])
    page_width_px, page_height_px = (int(value) for value in dimensions.split())
    geometry = run(["identify", "-format", "%@", str(full_png)])
    match = re.fullmatch(r"(\d+)x(\d+)\+(\d+)\+(\d+)", geometry)
    if not match:
        raise ValueError(f"unexpected portrait alpha bounds: {geometry}")
    crop_width, crop_height, left_px, top_px = (int(value) for value in match.groups())
    if crop_width < 100 or crop_height < 100:
        raise ValueError(f"portrait alpha bounds are implausibly small: {geometry}")

    portrait_png = work / "page8-portrait-cutout.png"
    run(["convert", str(full_png), "-trim", "+repage", str(portrait_png)])
    cropped_dimensions = run(["identify", "-format", "%w %h", str(portrait_png)])
    if tuple(int(value) for value in cropped_dimensions.split()) != (crop_width, crop_height):
        raise ValueError("trimmed PNG dimensions disagree with its measured alpha bounds")

    viewbox = (root.get("viewBox") or "").split()
    if len(viewbox) != 4:
        raise ValueError("PDF SVG has no four-value viewBox")
    _, _, page_width_pt, page_height_pt = (float(value) for value in viewbox)
    scale_x = page_width_pt / page_width_px
    scale_y = page_height_pt / page_height_px
    bbox_pt = (
        left_px * scale_x,
        top_px * scale_y,
        crop_width * scale_x,
        crop_height * scale_y,
    )
    return portrait_png, bbox_pt


def find_slide_part(parts: dict[str, bytes], slide_position: int) -> str:
    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    rels = etree.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    slide_ids = presentation.findall("p:sldIdLst/p:sldId", NS)
    if slide_position < 1 or slide_position > len(slide_ids):
        raise ValueError(f"slide position {slide_position} is outside the presentation")
    rel_id = slide_ids[slide_position - 1].get(f"{{{R}}}id")
    relationship = next(
        (node for node in rels.findall("rel:Relationship", NS) if node.get("Id") == rel_id),
        None,
    )
    if relationship is None:
        raise ValueError(f"slide position {slide_position} has no relationship")
    return posixpath.normpath(posixpath.join("ppt", relationship.get("Target", "")))


def add_png_content_type(parts: dict[str, bytes]) -> None:
    root = etree.fromstring(parts["[Content_Types].xml"])
    if not any(node.get("Extension", "").lower() == "png"
               for node in root.findall("ct:Default", NS)):
        etree.SubElement(root, f"{{{CT}}}Default", Extension="png", ContentType="image/png")
    parts["[Content_Types].xml"] = xml_bytes(root)


def next_relationship_id(root: etree._Element) -> str:
    numbers = [
        int(match.group(1))
        for node in root.findall("rel:Relationship", NS)
        if (match := re.fullmatch(r"rId(\d+)", node.get("Id", "")))
    ]
    return f"rId{max(numbers, default=0) + 1}"


def replace_picture(parts: dict[str, bytes], slide_part: str, shape_id: str,
                    media_part: str, bbox_pt: tuple[float, float, float, float]) -> None:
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
        raise ValueError(f"picture shape {shape_id} is missing transform or image fill")

    rels_part = relationship_part(slide_part)
    rels = etree.fromstring(parts[rels_part])
    rel_id = next_relationship_id(rels)
    target = posixpath.relpath(media_part, posixpath.dirname(slide_part))
    etree.SubElement(
        rels, f"{{{REL}}}Relationship", Id=rel_id, Type=IMAGE_REL, Target=target
    )
    blip.set(f"{{{R}}}embed", rel_id)

    x, y, width, height = bbox_pt
    off.set("x", str(round(x * EMU_PER_PT)))
    off.set("y", str(round(y * EMU_PER_PT)))
    ext.set("cx", str(round(width * EMU_PER_PT)))
    ext.set("cy", str(round(height * EMU_PER_PT)))
    parts[slide_part] = xml_bytes(slide)
    parts[rels_part] = xml_bytes(rels)


def repair_page8_text(parts: dict[str, bytes], slide_part: str) -> None:
    """Restore the split sentence, source font, and line geometry from the PDF."""
    slide = etree.fromstring(parts[slide_part])
    shapes = {
        shape_id: slide.xpath(
            f'.//p:sp[p:nvSpPr/p:cNvPr[@id="{shape_id}"]]', namespaces=NS
        )
        for shape_id in ("431", "432")
    }
    if any(len(matches) != 1 for matches in shapes.values()):
        raise ValueError("page 8 does not contain unique text shapes 431 and 432")
    first, second = (matches[0] for matches in shapes.values())
    first_paragraphs = first.findall("p:txBody/a:p", NS)
    second_paragraphs = second.findall("p:txBody/a:p", NS)
    if len(first_paragraphs) != 1 or len(second_paragraphs) != 4:
        raise ValueError("page 8 text paragraph structure differs from the audited source")

    first_runs = first_paragraphs[0].findall("a:r", NS)
    if len(first_runs) != 2:
        raise ValueError("page 8 sentence no longer has the audited two-run structure")
    first_text = first_runs[0].find("a:t", NS)
    monday_text = first_runs[1].find("a:t", NS)
    if (first_text is None or first_text.text != "I’m going to need you to come in on "
            or monday_text is None or monday_text.text != "Monday"):
        raise ValueError("page 8 sentence text differs from the audited source")

    # Keep the original green Monday run, but place it with the rest of the
    # second visible sentence line. The source PPTX split the line between
    # two left-aligned text boxes, making the Google import overlap.
    monday_run = copy.deepcopy(first_runs[1])
    first_text.text = "I’m going to need you to come in"
    first_paragraphs[0].remove(first_runs[1])

    first_second_run = second_paragraphs[0].find("a:r", NS)
    if (first_second_run is None
            or first_second_run.findtext("a:t", namespaces=NS) != "and write some tests"):
        raise ValueError("page 8 second text box differs from the audited source")
    prefix_runs = []
    for run, value in ((first_second_run, "on "), (monday_run, "Monday"),
                       (first_second_run, " ")):
        prefix = copy.deepcopy(run)
        prefix.find("a:t", NS).text = value
        prefix_runs.append(prefix)
    insert_at = second_paragraphs[0].index(first_second_run)
    for offset, run in enumerate(prefix_runs):
        second_paragraphs[0].insert(insert_at + offset, run)

    # Use the actual Google font family name so Slides does not substitute
    # Arial for the embedded SourceSansPro-Regular typeface.
    for paragraphs in (first_paragraphs, second_paragraphs[:2]):
        for paragraph in paragraphs:
            for node in paragraph.xpath(".//a:latin | .//a:ea", namespaces=NS):
                node.set("typeface", "Source Sans Pro")

    def set_layout(paragraph: etree._Element, *, margin_pt: float | None = None,
                   space_after_pt: float | None = None) -> None:
        properties = paragraph.find("a:pPr", NS)
        if properties is None:
            properties = etree.Element(f"{{{A}}}pPr")
            paragraph.insert(0, properties)
        if margin_pt is not None:
            margin = str(round(margin_pt * EMU_PER_PT))
            properties.set("marL", margin)
            properties.set("indent", "0")
        if space_after_pt is not None:
            spacing = properties.find("a:spcAft", NS)
            if spacing is None:
                spacing = etree.SubElement(properties, f"{{{A}}}spcAft")
            for child in list(spacing):
                spacing.remove(child)
            etree.SubElement(
                spacing, f"{{{A}}}spcPts",
                val=str(round(space_after_pt * 100)),
            )

    # These values match the final Google pilot in the exact Fall PDF's
    # 960 x 720 pt coordinate space after its metric font substitution.
    off_first = first.find("p:spPr/a:xfrm/a:off", NS)
    off_second = second.find("p:spPr/a:xfrm/a:off", NS)
    if off_first is None or off_second is None:
        raise ValueError("page 8 text shapes are missing DrawingML transforms")
    off_first.set("x", str(int(off_first.get("x")) + 187960))
    off_first.set("y", str(int(off_first.get("y")) + 86360))
    off_second.set("x", str(int(off_second.get("x")) + 86360))
    off_second.set("y", str(int(off_second.get("y")) - 86360))

    set_layout(second_paragraphs[0], space_after_pt=1.8)
    set_layout(second_paragraphs[1], margin_pt=1.4, space_after_pt=10.3)
    set_layout(second_paragraphs[2], margin_pt=1.4, space_after_pt=2.0)
    set_layout(second_paragraphs[3], margin_pt=19.4, space_after_pt=2.0)

    parts[slide_part] = xml_bytes(slide)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--reference-pdf", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--slide-position", type=int, default=8)
    parser.add_argument("--picture-shape-id", default="433")
    parser.add_argument("--pdf-image-id", default="image11")
    parser.add_argument("--render-width", type=int, default=2048)
    args = parser.parse_args()
    for tool in ("pdftocairo", "inkscape", "convert", "identify"):
        if shutil.which(tool) is None:
            raise RuntimeError(f"required local conversion tool is unavailable: {tool}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="cs408-batch02-page8-") as work_name:
        work = Path(work_name)
        portrait_png, bbox_pt = extract_pdf_picture(
            args.reference_pdf, work, args.pdf_image_id, args.render_width
        )
        with ZipFile(args.input) as source:
            bad = source.testzip()
            if bad:
                raise ValueError(f"input PPTX has a corrupt member: {bad}")
            parts = {entry.filename: source.read(entry.filename) for entry in source.infolist()}

        slide_part = find_slide_part(parts, args.slide_position)
        media_part = "ppt/media/cs408-batch02-page8-portrait.png"
        if media_part in parts:
            raise ValueError(f"input already contains {media_part}; use a clean source PPTX")
        parts[media_part] = portrait_png.read_bytes()
        add_png_content_type(parts)
        replace_picture(parts, slide_part, args.picture_shape_id, media_part, bbox_pt)
        repair_page8_text(parts, slide_part)

        with ZipFile(args.output, "w", ZIP_DEFLATED) as target:
            for name, data in parts.items():
                target.writestr(name, data)
        with ZipFile(args.output) as result:
            bad = result.testzip()
            if bad:
                raise ValueError(f"output PPTX has a corrupt member: {bad}")
            if media_part not in result.namelist():
                raise ValueError("portrait media was not written to the PPTX")

    print(f"Repaired editable picture shape {args.picture_shape_id} on slide {args.slide_position}.")
    print("Exact source object: Fall PDF page 8, isolated SVG image and clip mask.")
    print("Picture bounds in points: " + ";".join(f"{value:.3f}" for value in bbox_pt))
    print("Repaired editable split sentence, restored Source Sans Pro, and aligned code indentation/spacing.")
    print(f"Output: {args.output} ({args.output.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
