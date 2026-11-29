#!/usr/bin/env python3
"""Repair Input Space Partitioning slide 3's imported curved-arrow graph.

The Keynote-to-PPTX conversion preserves editable state circles and labels but
exports malformed custom arrow geometry. Google Slides imports those arrows
as long, mostly straight lines. This script extracts only the arrow strokes
and arrowheads from the exact Fall PDF page 3 as a transparent, high-resolution
overlay, then places that individual graphic object between the original
initial-state objects and the destination nodes. All text, state nodes, legend,
and the expected-final-states region remain editable.

Example:
  python3 out/combined/repair_batch02_inputspace_page3_graph.py \
    --input out/.build/batch-02/source-pptx/04-408st-input-space-partitioning.pptx \
    --reference-pdf slides/f26-pdfs/04-408st-input-space-partitioning.pdf \
    --output out/.build/batch-02/repaired/input-space-page3-graph.pptx

Generated SVG/PNG assets and repaired PPTX belong under ignored out/.build/.
"""

from __future__ import annotations

import argparse
import copy
import os
import posixpath
import re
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
NS = {"p": P, "a": A, "r": R, "rel": REL, "ct": CT, "svg": SVG}
IMAGE_REL = f"{R}/image"
EMU_PER_PT = 12700
EXPECTED_AGENDA = [
    "Last Time:",
    "Dissecting Tests",
    "Unit vs. integration tests",
    "Doubles",
    "Today:",
]
LEGEND_TEXT_SHAPES = {
    "240": 1031040,
    "241": 1031040,
    "242": 1031040,
    "245": 1095480,
    "248": 977760,
    "250": 968040,
}
REPAIRED_LEGEND_WIDTH = round(120.0 * EMU_PER_PT)
EXPECTED_FINAL_LABEL_SHAPE_ID = "168"
PDF_PAGE = 3
GRAPH_TOP_PDF_PT = 485.0
EXPECTED_VISIBLE_ARROWS = 23
EXPECTED_SOURCE_ARROW_SHAPES = 23


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def run(command: list[str], *, env: dict[str, str] | None = None) -> str:
    result = subprocess.run(command, check=True, capture_output=True, text=True, env=env)
    return result.stdout.strip()


def relationship_part(part: str) -> str:
    folder, name = posixpath.split(part)
    return posixpath.join(folder, "_rels", f"{name}.rels")


def resolve_target(source_part: str, target: str) -> str:
    if target.startswith("/"):
        return posixpath.normpath(target.lstrip("/"))
    return posixpath.normpath(posixpath.join(posixpath.dirname(source_part), target))


def find_slide_part(parts: dict[str, bytes], slide_position: int) -> str:
    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    relationships = etree.fromstring(parts["ppt/_rels/presentation.xml.rels"])
    slide_ids = presentation.findall("p:sldIdLst/p:sldId", NS)
    if slide_position < 1 or slide_position > len(slide_ids):
        raise ValueError(f"slide position {slide_position} is outside the presentation")
    rel_id = slide_ids[slide_position - 1].get(f"{{{R}}}id")
    relationship = next(
        (node for node in relationships.findall("rel:Relationship", NS)
         if node.get("Id") == rel_id),
        None,
    )
    if relationship is None:
        raise ValueError(f"slide position {slide_position} has no relationship")
    return resolve_target("ppt/presentation.xml", relationship.get("Target", ""))


def _style(path: etree._Element) -> str:
    return path.get("style", "").replace(" ", "").lower()


def is_arrow_line(path: etree._Element) -> bool:
    style = _style(path)
    data = path.get("d", "")
    transform = path.get("transform", "")
    match = re.fullmatch(r"matrix\([^,]+,[^,]+,[^,]+,[^,]+,([^,]+),([^\)]+)\)", transform)
    return bool(
        "fill:none" in style
        and "stroke:rgb(0%,0%,0%)" in style
        and "z" not in data.lower()
        and ("c" in data.lower() or "l" in data.lower())
        and match
        and float(match.group(2)) >= GRAPH_TOP_PDF_PT
    )


def is_arrowhead(path: etree._Element) -> bool:
    style = _style(path)
    data = path.get("d", "")
    return bool(
        "fill:rgb(0%,0%,0%)" in style
        and "stroke:none" in style
        and "z" in data.lower()
        and "c" not in data.lower()
        and len(re.findall(r"\bL\b", data)) >= 2
    )


def create_arrow_svg(reference_pdf: Path, work: Path) -> tuple[Path, int, int]:
    prefix = work / "source-page-03.svg"
    run([
        "pdftocairo", "-f", str(PDF_PAGE), "-l", str(PDF_PAGE), "-svg",
        str(reference_pdf), str(prefix),
    ])
    if not prefix.is_file():
        raise FileNotFoundError(f"pdftocairo did not create {prefix}")

    source = etree.parse(str(prefix)).getroot()
    view_box = (source.get("viewBox") or "").split()
    if view_box != ["0", "0", "1024", "768"]:
        raise ValueError(f"unexpected Fall PDF page 3 viewBox: {view_box!r}")
    surface_matches = source.xpath('//svg:g[@id="surface1"]', namespaces=NS)
    if len(surface_matches) != 1:
        raise ValueError("Fall PDF page 3 has no unique page surface")
    surface = surface_matches[0]

    selected: list[etree._Element] = []
    arrow_count = 0
    head_count = 0
    for child in surface:
        if child.tag == f"{{{SVG}}}path" and is_arrowhead(child):
            selected.append(copy.deepcopy(child))
            head_count += 1
            continue
        paths = child.xpath(".//svg:path", namespaces=NS) if child.tag == f"{{{SVG}}}g" else []
        matching = [path for path in paths if is_arrow_line(path)]
        if matching:
            if len(matching) != 1:
                raise ValueError("an arrow wrapper contains multiple path objects")
            selected.append(copy.deepcopy(child))
            arrow_count += 1

    if arrow_count != EXPECTED_VISIBLE_ARROWS or head_count != EXPECTED_VISIBLE_ARROWS:
        raise ValueError(
            "the exact Fall PDF page 3 vector structure changed: "
            f"found {arrow_count} arrow strokes and {head_count} arrowheads"
        )

    cropped_height = 768.0 - GRAPH_TOP_PDF_PT
    scale = 960.0 / 1024.0
    overlay = etree.Element(
        f"{{{SVG}}}svg",
        nsmap={None: SVG, "xlink": XLINK},
        width="960pt",
        height=f"{cropped_height * scale:.5f}pt",
        viewBox=f"0 {GRAPH_TOP_PDF_PT:g} 1024 {cropped_height:g}",
        version="1.2",
        preserveAspectRatio="xMidYMid meet",
    )
    definitions = source.find(f"{{{SVG}}}defs")
    if definitions is None:
        raise ValueError("Fall PDF SVG has no definitions")
    overlay.append(copy.deepcopy(definitions))
    for element in selected:
        overlay.append(element)

    svg_path = work / "input-space-page3-arrows.svg"
    etree.ElementTree(overlay).write(
        str(svg_path), xml_declaration=True, encoding="UTF-8"
    )
    return svg_path, arrow_count, head_count


def render_overlay(svg_path: Path, png_path: Path, profile: Path) -> None:
    profile.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["INKSCAPE_PROFILE_DIR"] = str(profile)
    run([
        "inkscape", str(svg_path), "--export-type=png",
        f"--export-filename={png_path}", "--export-width=2880",
    ], env=env)
    if not png_path.is_file() or png_path.stat().st_size < 1000:
        raise ValueError("rendered arrow overlay PNG is missing or implausibly small")


def next_relationship_id(root: etree._Element) -> str:
    numbers = [
        int(match.group(1))
        for node in root.findall("rel:Relationship", NS)
        if (match := re.fullmatch(r"rId(\d+)", node.get("Id", "")))
    ]
    return f"rId{max(numbers, default=0) + 1}"


def paragraph_text(paragraph: etree._Element) -> str:
    return "".join(paragraph.xpath(".//a:t/text()", namespaces=NS)).strip()


def set_native_bullet(paragraph: etree._Element, *, level: int,
                      margin_pt: float, indent_pt: float) -> None:
    properties = paragraph.find("a:pPr", NS)
    if properties is None:
        properties = etree.Element(f"{{{A}}}pPr")
        paragraph.insert(0, properties)
    properties.set("lvl", str(level))
    properties.set("marL", str(round(margin_pt * EMU_PER_PT)))
    properties.set("indent", str(round(indent_pt * EMU_PER_PT)))
    for node in properties.findall("a:buNone", NS):
        properties.remove(node)
    bullet_font = properties.find("a:buFont", NS)
    if bullet_font is None:
        bullet_font = etree.Element(f"{{{A}}}buFont")
        properties.append(bullet_font)
    bullet_font.set("typeface", "Source Sans Pro")
    bullet_character = properties.find("a:buChar", NS)
    if bullet_character is None:
        bullet_character = etree.Element(f"{{{A}}}buChar")
        properties.append(bullet_character)
    bullet_character.set("char", "•")


def repair_agenda_bullets(parts: dict[str, bytes], slide_part: str) -> int:
    slide = etree.fromstring(parts[slide_part])
    shapes = slide.xpath('.//p:sp[p:nvSpPr/p:cNvPr[@id="166"]]', namespaces=NS)
    if len(shapes) != 1:
        raise ValueError(f"expected unique agenda text shape 166; found {len(shapes)}")
    body = shapes[0].find("p:txBody", NS)
    if body is None:
        raise ValueError("agenda shape 166 has no text body")
    paragraphs = body.findall("a:p", NS)
    before = [paragraph_text(paragraph) for paragraph in paragraphs]
    if before != ["Last Time:", "", "", *EXPECTED_AGENDA[1:]]:
        raise ValueError(f"agenda paragraph structure changed: {before!r}")
    blanks = [paragraph for paragraph in paragraphs if not paragraph_text(paragraph)]
    if len(blanks) != 2:
        raise ValueError(f"expected two whitespace-only bullets; found {len(blanks)}")
    for paragraph in blanks:
        body.remove(paragraph)
    paragraphs = body.findall("a:p", NS)
    if [paragraph_text(paragraph) for paragraph in paragraphs] != EXPECTED_AGENDA:
        raise ValueError("removing empty paragraphs changed visible agenda content")

    # Match the source PDF's 80.4 pt heading bullet/102.6 pt text start and
    # approximately 123 pt list bullet/140 pt item text start in slide space.
    for heading in (paragraphs[0], paragraphs[4]):
        set_native_bullet(heading, level=0, margin_pt=28.0, indent_pt=-23.0)
    for item in paragraphs[1:4]:
        set_native_bullet(item, level=1, margin_pt=65.0, indent_pt=-17.0)
    parts[slide_part] = xml_bytes(slide)
    return len(blanks)


def repair_legend_text_boxes(parts: dict[str, bytes], slide_part: str) -> int:
    """Give editable legend labels enough usable width to stay on one line."""
    slide = etree.fromstring(parts[slide_part])
    shape_ids = [*LEGEND_TEXT_SHAPES, EXPECTED_FINAL_LABEL_SHAPE_ID]
    for shape_id in shape_ids:
        shapes = slide.xpath(
            f'.//p:sp[p:nvSpPr/p:cNvPr[@id="{shape_id}"]]', namespaces=NS
        )
        if len(shapes) != 1:
            raise ValueError(f"expected unique legend text shape {shape_id}; found {len(shapes)}")
        if shape_id in LEGEND_TEXT_SHAPES:
            transform = shapes[0].find("p:spPr/a:xfrm", NS)
            ext = transform.find("a:ext", NS) if transform is not None else None
            if ext is None or int(ext.get("cx", "0")) != LEGEND_TEXT_SHAPES[shape_id]:
                raise ValueError(f"legend text shape {shape_id} geometry changed")
            ext.set("cx", str(REPAIRED_LEGEND_WIDTH))
        body = shapes[0].find("p:txBody/a:bodyPr", NS)
        if body is None or body.get("lIns") != "90000" or body.get("rIns") != "90000":
            raise ValueError(f"legend text shape {shape_id} insets changed")
        # The original 7.09 pt side insets consume too much of these narrow
        # boxes after Keynote/PPTX import. Zero horizontal insets restore the
        # source PDF's single-line layout without shrinking the 14 pt text.
        body.set("lIns", "0")
        body.set("rIns", "0")
    parts[slide_part] = xml_bytes(slide)
    return len(shape_ids)


def ensure_png_content_type(parts: dict[str, bytes]) -> None:
    root = etree.fromstring(parts["[Content_Types].xml"])
    if not any(node.get("Extension", "").lower() == "png"
               for node in root.findall("ct:Default", NS)):
        etree.SubElement(root, f"{{{CT}}}Default", Extension="png", ContentType="image/png")
    parts["[Content_Types].xml"] = xml_bytes(root)


def build_picture(image_rel_id: str, object_id: int, slide_width: int,
                  slide_height: int) -> etree._Element:
    x = 0
    y = round(GRAPH_TOP_PDF_PT / 768.0 * slide_height)
    height = slide_height - y
    pic = etree.Element(f"{{{P}}}pic")
    nv = etree.SubElement(pic, f"{{{P}}}nvPicPr")
    etree.SubElement(
        nv, f"{{{P}}}cNvPr", id=str(object_id),
        name="Source PDF curved arrows - Input Space slide 3",
        descr="Transparent arrow-only vector-derived repair from Fall PDF page 3",
    )
    c_nv_pic = etree.SubElement(nv, f"{{{P}}}cNvPicPr")
    etree.SubElement(c_nv_pic, f"{{{A}}}picLocks", noChangeAspect="1")
    etree.SubElement(nv, f"{{{P}}}nvPr")

    fill = etree.SubElement(pic, f"{{{P}}}blipFill")
    etree.SubElement(fill, f"{{{A}}}blip", {f"{{{R}}}embed": image_rel_id})
    stretch = etree.SubElement(fill, f"{{{A}}}stretch")
    etree.SubElement(stretch, f"{{{A}}}fillRect")

    sp_pr = etree.SubElement(pic, f"{{{P}}}spPr")
    transform = etree.SubElement(sp_pr, f"{{{A}}}xfrm")
    etree.SubElement(transform, f"{{{A}}}off", x=str(x), y=str(y))
    etree.SubElement(transform, f"{{{A}}}ext", cx=str(slide_width), cy=str(height))
    geometry = etree.SubElement(sp_pr, f"{{{A}}}prstGeom", prst="rect")
    etree.SubElement(geometry, f"{{{A}}}avLst")
    return pic


def insert_overlay(parts: dict[str, bytes], slide_part: str,
                   png_path: Path) -> tuple[int, int]:
    slide = etree.fromstring(parts[slide_part])
    tree = slide.find("p:cSld/p:spTree", NS)
    if tree is None:
        raise ValueError("source slide 3 has no shape tree")
    arrow_shapes = []
    for shape in tree.xpath(".//p:sp", namespaces=NS):
        line = shape.find("p:spPr/a:ln", NS)
        if line is not None and line.find("a:tailEnd", NS) is not None:
            arrow_shapes.append(shape)
    if len(arrow_shapes) != EXPECTED_SOURCE_ARROW_SHAPES:
        raise ValueError(
            "expected 23 imported custom arrow objects on source slide 3; "
            f"found {len(arrow_shapes)}"
        )
    arrow_parent = arrow_shapes[0].getparent()
    if any(shape.getparent() is not arrow_parent for shape in arrow_shapes):
        raise ValueError("the audited arrow objects no longer share one source group")
    if arrow_parent.tag != f"{{{P}}}grpSp":
        raise ValueError("the audited arrows are no longer inside their editable graph group")
    first_index = min(arrow_parent.index(shape) for shape in arrow_shapes)
    for shape in arrow_shapes:
        arrow_parent.remove(shape)

    all_ids = [
        int(value)
        for value in slide.xpath(".//p:cNvPr/@id", namespaces=NS)
        if value.isdigit()
    ]
    object_id = max(all_ids, default=0) + 1

    presentation = etree.fromstring(parts["ppt/presentation.xml"])
    size = presentation.find("p:sldSz", NS)
    if size is None:
        raise ValueError("presentation has no slide dimensions")
    slide_width, slide_height = int(size.get("cx")), int(size.get("cy"))

    rels_part = relationship_part(slide_part)
    rels = etree.fromstring(parts[rels_part])
    rel_id = next_relationship_id(rels)
    media_part = "ppt/media/input-space-slide3-arrow-overlay.png"
    target = posixpath.relpath(media_part, posixpath.dirname(slide_part))
    etree.SubElement(
        rels, f"{{{REL}}}Relationship", Id=rel_id, Type=IMAGE_REL, Target=target
    )
    parts[rels_part] = xml_bytes(rels)
    parts[media_part] = png_path.read_bytes()
    ensure_png_content_type(parts)

    picture = build_picture(rel_id, object_id, slide_width, slide_height)
    arrow_parent.insert(first_index, picture)
    parts[slide_part] = xml_bytes(slide)
    return len(arrow_shapes), object_id


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--reference-pdf", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--slide-position", type=int, default=3)
    args = parser.parse_args()
    if not args.input.is_file() or not args.reference_pdf.is_file():
        raise FileNotFoundError("input PPTX and exact Fall reference PDF must exist")

    with ZipFile(args.input) as source:
        bad = source.testzip()
        if bad:
            raise ValueError(f"input PPTX has a corrupt ZIP member: {bad}")
        parts = {item.filename: source.read(item.filename) for item in source.infolist()}

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="batch02-slide3-", dir=args.output.parent) as temp:
        work = Path(temp)
        svg_path, arrows, heads = create_arrow_svg(args.reference_pdf, work)
        png_path = work / "input-space-page3-arrows.png"
        render_overlay(svg_path, png_path, work / "inkscape-profile")
        slide_part = find_slide_part(parts, args.slide_position)
        removed_bullets = repair_agenda_bullets(parts, slide_part)
        widened_labels = repair_legend_text_boxes(parts, slide_part)
        removed, object_id = insert_overlay(parts, slide_part, png_path)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(args.output, "w", ZIP_DEFLATED) as target:
        for name, data in parts.items():
            target.writestr(name, data)
    with ZipFile(args.output) as result:
        bad = result.testzip()
        if bad:
            raise ValueError(f"output PPTX has a corrupt ZIP member: {bad}")
        slide = etree.fromstring(result.read(slide_part))
        remaining = slide.xpath(
            ".//p:sp[p:spPr/a:ln/a:tailEnd]", namespaces=NS
        )
        if remaining:
            raise ValueError(f"{len(remaining)} broken source arrow objects remain")
        relationships = etree.fromstring(result.read(relationship_part(slide_part)))
        image_rel = next((r for r in relationships.findall("rel:Relationship", NS)
                          if r.get("Type") == IMAGE_REL
                          and r.get("Target", "").endswith("input-space-slide3-arrow-overlay.png")), None)
        if image_rel is None:
            raise ValueError("arrow overlay image relationship is missing")
        if resolve_target(slide_part, image_rel.get("Target", "")) not in result.namelist():
            raise ValueError("arrow overlay image relationship target is missing")

    print(f"Extracted {arrows} exact-PDF arrow paths and {heads} arrowheads.")
    print(f"Removed {removed} malformed imported custom-arrow objects; editable state nodes and text remain.")
    print(f"Removed {removed_bullets} empty bullet paragraphs and restored the source two-level agenda list.")
    print(f"Expanded usable width in {widened_labels} editable legend labels without shrinking the source font.")
    print(f"Inserted transparent PNG object {object_id} at the original arrow layer.")
    print(f"Output: {args.output} ({args.output.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
