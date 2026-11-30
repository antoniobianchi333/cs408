#!/usr/bin/env python3
"""Restore the editable title panel and z-order on Input Space cover slide 1.

The source cover's photograph, brown translucent title panel, and title are
separate objects. Conversion placed the photograph and dark overlay over the
title and dropped the title box's panel fill. This repair restores the panel
on the editable title text box and brings that box above the background layers.

Usage:
  python3 out/combined/repair_batch02_inputspace_cover.py \
    --input out/.build/batch-02/assembled/batch-02-build-expansion-r103.pptx \
    --output out/.build/batch-02/assembled/batch-02-build-expansion-r104.pptx
"""
from __future__ import annotations

import argparse
import io
import posixpath
import subprocess
import tempfile
import zipfile
from pathlib import Path

from lxml import etree
from PIL import Image

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
NS = {"p": P, "a": A, "r": R, "rel": REL}
TITLE = "INPUT SPACE PARTITIONING"
BOTTOM = "So many inputs"
PATCH_ASSET = "ppt/media/batch02-cover-left-patch-r104.png"
PATCH_REL_ID = "rIdBatch02CoverPatchR104"
EMU_PER_INCH = 914400


def ordered_parts(archive: zipfile.ZipFile) -> list[str]:
    root = etree.fromstring(archive.read("ppt/presentation.xml"))
    rels = etree.fromstring(archive.read("ppt/_rels/presentation.xml.rels"))
    targets = {r.get("Id"): r.get("Target") for r in rels.findall("rel:Relationship", NS)}
    return [
        posixpath.normpath(posixpath.join("ppt", targets[item.get(f"{{{R}}}id")]))
        for item in root.findall("p:sldIdLst/p:sldId", NS)
    ]


def cover_left_patch(source_pdf: Path) -> bytes:
    """Render/crop the text-free photo region missing at the left of the import."""
    with tempfile.TemporaryDirectory(prefix="cs408-cover-patch-") as temporary:
        prefix = Path(temporary) / "source"
        result = subprocess.run(
            ["pdftoppm", "-f", "1", "-l", "1", "-singlefile", "-png", "-r", "144", str(source_pdf), str(prefix)],
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode:
            raise RuntimeError(f"Could not render the exact Fall cover page: {result.stderr.strip()}")
        with Image.open(f"{prefix}.png") as page:
            if page.size != (2048, 1536):
                raise ValueError(f"unexpected rendered source page size {page.size}")
            # The original cover's missing photo region is between the title
            # and lower callout panels. This crop contains no source text or
            # panel artwork, so the title/callout stay native and editable.
            x0 = 0
            x1 = round(3.42 * 144)
            y0 = round(3.44 * 144)
            y1 = round((3.44 + 4.22) * 144)
            patch = page.crop((x0, y0, x1, y1)).convert("RGB")
            buffer = io.BytesIO()
            patch.save(buffer, format="PNG", optimize=True)
            return buffer.getvalue()


def picture_patch(image_rel_id: str) -> etree._Element:
    pic = etree.Element(f"{{{P}}}pic")
    nv = etree.SubElement(pic, f"{{{P}}}nvPicPr")
    etree.SubElement(nv, f"{{{P}}}cNvPr", id="162", name="Exact Fall cover left photo patch")
    cpic = etree.SubElement(nv, f"{{{P}}}cNvPicPr")
    etree.SubElement(cpic, f"{{{A}}}picLocks", noChangeAspect="1")
    etree.SubElement(nv, f"{{{P}}}nvPr")
    blip_fill = etree.SubElement(pic, f"{{{P}}}blipFill")
    etree.SubElement(blip_fill, f"{{{A}}}blip", {f"{{{R}}}embed": image_rel_id})
    stretch = etree.SubElement(blip_fill, f"{{{A}}}stretch")
    etree.SubElement(stretch, f"{{{A}}}fillRect")
    sppr = etree.SubElement(pic, f"{{{P}}}spPr")
    xfrm = etree.SubElement(sppr, f"{{{A}}}xfrm")
    etree.SubElement(xfrm, f"{{{A}}}off", x="0", y=str(round(3.44 * EMU_PER_INCH)))
    etree.SubElement(xfrm, f"{{{A}}}ext", cx=str(round(3.42 * EMU_PER_INCH)), cy=str(round(4.22 * EMU_PER_INCH)))
    geom = etree.SubElement(sppr, f"{{{A}}}prstGeom", prst="rect")
    etree.SubElement(geom, f"{{{A}}}avLst")
    return pic


def repair(source: Path, destination: Path, source_pdf: Path) -> None:
    patch_bytes = cover_left_patch(source_pdf)
    with zipfile.ZipFile(source) as archive:
        parts = ordered_parts(archive)
        if len(parts) != 356:
            raise ValueError(f"expected the 356-slide expanded candidate, found {len(parts)}")
        part = parts[108]  # output 109 is Input Space source slide 1
        root = etree.fromstring(archive.read(part))
        tree = root.find("p:cSld/p:spTree", NS)
        if tree is None:
            raise ValueError(f"missing shape tree in {part}")
        matches = [
            shape for shape in root.xpath(".//p:sp", namespaces=NS)
            if " ".join("".join(shape.xpath(".//a:t/text()", namespaces=NS)).split()).casefold()
            == TITLE.casefold()
        ]
        if len(matches) != 1:
            raise ValueError(f"expected one editable cover title, found {len(matches)}")
        title = matches[0]
        bottom_matches = [
            shape for shape in root.xpath(".//p:sp", namespaces=NS)
            if BOTTOM in " ".join("".join(shape.xpath(".//a:t/text()", namespaces=NS)).split())
        ]
        if len(bottom_matches) != 1:
            raise ValueError(f"expected one editable lower panel, found {len(bottom_matches)}")
        bottom = bottom_matches[0]
        sppr = title.find("p:spPr", NS)
        if sppr is None:
            raise ValueError("title has no shape properties")
        old_fill = sppr.find("a:noFill", NS)
        if old_fill is not None:
            sppr.remove(old_fill)
        fill = sppr.find("a:solidFill", NS)
        if fill is None:
            fill = etree.Element(f"{{{A}}}solidFill")
            geom = sppr.find("a:prstGeom", NS)
            sppr.insert(sppr.index(geom) + 1 if geom is not None else len(sppr), fill)
        else:
            fill.clear()
        color = etree.SubElement(fill, f"{{{A}}}srgbClr", val="805540")
        etree.SubElement(color, f"{{{A}}}alpha", val="76000")
        # Preserve the narrow display face from the exact source. LibreOffice
        # substitutes it locally, so its preview may differ; the Google pilot
        # is the authoritative font-fit check.
        run_properties = title.xpath(".//a:rPr", namespaces=NS)
        if len(run_properties) != 1:
            raise ValueError(f"expected one title text run, found {len(run_properties)}")
        run_properties[0].set("b", "0")
        run_properties[0].set("sz", "9700")
        run_properties[0].attrib.pop("cap", None)
        title_run = title.xpath(".//a:t", namespaces=NS)
        if len(title_run) != 1:
            raise ValueError(f"expected one cover title run, found {len(title_run)}")
        title_run[0].text = TITLE
        for tag in ("latin", "ea", "cs"):
            element = run_properties[0].find(f"a:{tag}", NS)
            if element is None:
                element = etree.SubElement(run_properties[0], f"{{{A}}}{tag}")
            element.set("typeface", "Bebas Neue")
        body = title.find("p:txBody/a:bodyPr", NS)
        if body is None:
            raise ValueError("cover title has no text body properties")
        body.set("anchor", "t")
        body.set("tIns", "350000")
        autofit = body.find("a:normAutofit", NS)
        if autofit is None:
            autofit = etree.SubElement(body, f"{{{A}}}normAutofit")
        autofit.set("fontScale", "100000")
        end_run = title.find("p:txBody/a:p/a:endParaRPr", NS)
        if end_run is not None:
            end_run.set("sz", "9700")

        # Put the filled editable title above the photo and dark overlay, while
        # keeping it below the separate lower panel as in the source artwork.
        tree.remove(title)
        tree.insert(tree.index(bottom), title)

        rel_part = posixpath.join(posixpath.dirname(part), "_rels", posixpath.basename(part) + ".rels")
        rel_root = etree.fromstring(archive.read(rel_part))
        if any(item.get("Id") == PATCH_REL_ID for item in rel_root.findall("rel:Relationship", NS)):
            raise ValueError("cover patch relationship already exists in source candidate")
        etree.SubElement(
            rel_root,
            f"{{{REL}}}Relationship",
            Id=PATCH_REL_ID,
            Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image",
            Target="../media/batch02-cover-left-patch-r104.png",
        )
        # The source PDF photo patch has no title/callout objects. Put the
        # cropped region above the editable gradient but below both text boxes.
        patch_pic = picture_patch(PATCH_REL_ID)
        tree.insert(tree.index(title), patch_pic)

        # Preserve the darkening gradient but let the cover photo show through
        # it, as on the exact source PDF. The imported stops were fully opaque
        # and produced an unnaturally flat black left half.
        overlays = [
            shape for shape in root.xpath(".//p:sp", namespaces=NS)
            if shape.find("p:spPr/a:gradFill", NS) is not None
        ]
        if len(overlays) != 1:
            raise ValueError(f"expected one editable cover gradient, found {len(overlays)}")
        stops = overlays[0].xpath("p:spPr/a:gradFill/a:gsLst/a:gs/a:srgbClr", namespaces=NS)
        if len(stops) != 2:
            raise ValueError(f"expected two cover gradient color stops, found {len(stops)}")
        for stop in stops:
            alpha = stop.find("a:alpha", NS)
            if alpha is None:
                alpha = etree.SubElement(stop, f"{{{A}}}alpha")
            alpha.set("val", "50000")
        repaired = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
        rel_bytes = etree.tostring(rel_root, xml_declaration=True, encoding="UTF-8", standalone=True)
        content_types = etree.fromstring(archive.read("[Content_Types].xml"))
        if not any(item.get("Extension", "").lower() == "png" for item in content_types.findall(f"{{{CT}}}Default")):
            etree.SubElement(content_types, f"{{{CT}}}Default", Extension="png", ContentType="image/png")
        content_type_bytes = etree.tostring(content_types, xml_declaration=True, encoding="UTF-8", standalone=True)
        destination.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=destination.parent, suffix=".pptx", delete=False) as handle:
            temporary = Path(handle.name)
        try:
            with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED) as output:
                for item in archive.infolist():
                    data = {
                        part: repaired,
                        rel_part: rel_bytes,
                        "[Content_Types].xml": content_type_bytes,
                    }.get(item.filename, archive.read(item.filename))
                    output.writestr(item, data)
                output.writestr(PATCH_ASSET, patch_bytes)
            with zipfile.ZipFile(temporary) as check:
                if check.testzip() or len(ordered_parts(check)) != 356:
                    raise ValueError("repaired package failed ZIP integrity or slide-count validation")
                checked = etree.fromstring(check.read(part))
                title_check = [
                    shape for shape in checked.xpath(".//p:sp", namespaces=NS)
                    if " ".join("".join(shape.xpath(".//a:t/text()", namespaces=NS)).split()) == TITLE
                ]
                if len(title_check) != 1 or title_check[0].find("p:spPr/a:solidFill/a:srgbClr", NS) is None:
                    raise ValueError("editable title or restored panel fill did not survive serialization")
                shape_tree = checked.find("p:cSld/p:spTree", NS)
                patches = [pic for pic in shape_tree.findall("p:pic", NS) if pic.find("p:nvPicPr/p:cNvPr", NS).get("name") == "Exact Fall cover left photo patch"]
                if len(patches) != 1 or PATCH_ASSET not in check.namelist():
                    raise ValueError("source-matched left photo patch did not survive serialization")
                if shape_tree.index(title_check[0]) <= max(
                    shape_tree.index(pic) for pic in shape_tree.findall("p:pic", NS)
                ):
                    raise ValueError("title is not layered above the cover picture")
            temporary.replace(destination)
        finally:
            temporary.unlink(missing_ok=True)
    print(f"Restored editable Input Space cover title panel/layering and source-matched photo patch on output 109: {destination}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--source-pdf",
        type=Path,
        default=Path(__file__).resolve().parents[2] / "slides/f26-pdfs/04-408st-input-space-partitioning.pdf",
    )
    args = parser.parse_args()
    repair(args.input, args.output, args.source_pdf)


if __name__ == "__main__":
    main()
