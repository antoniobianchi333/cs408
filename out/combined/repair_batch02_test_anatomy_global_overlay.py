#!/usr/bin/env python3
"""Remove the unprinted Test Anatomy prompt and restore its pale background art."""
from __future__ import annotations

import argparse
import hashlib
import io
import posixpath
import tempfile
import zipfile
from pathlib import Path

from lxml import etree
from PIL import Image

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = {"p": P, "a": A, "r": R, "rel": REL}
PROMPT = "When to stop testing? How much testing is necessary?"
BACKGROUND_SHA256 = "14b880f738a61e505a908b4165f42587fbbfa53d07517159195063a4cd95fb13"


def ordered_parts(archive: zipfile.ZipFile) -> list[str]:
    root = etree.fromstring(archive.read("ppt/presentation.xml"))
    rels = etree.fromstring(archive.read("ppt/_rels/presentation.xml.rels"))
    targets = {r.get("Id"): r.get("Target") for r in rels.findall("rel:Relationship", NS)}
    return [
        posixpath.normpath(posixpath.join("ppt", targets[item.get(f"{{{R}}}id")]))
        for item in root.findall("p:sldIdLst/p:sldId", NS)
    ]


def rel_targets(archive: zipfile.ZipFile, slide_part: str) -> dict[str, str]:
    rel_part = posixpath.join(
        posixpath.dirname(slide_part), "_rels", posixpath.basename(slide_part) + ".rels"
    )
    root = etree.fromstring(archive.read(rel_part))
    return {
        item.get("Id"): posixpath.normpath(posixpath.join(posixpath.dirname(slide_part), item.get("Target")))
        for item in root.findall("rel:Relationship", NS)
    }


def repair(source: Path, destination: Path, opacity: float) -> tuple[int, int, int]:
    if not 0 < opacity < 1:
        raise ValueError("opacity must be between zero and one")
    with zipfile.ZipFile(source) as archive:
        parts = ordered_parts(archive)
        edits: dict[str, bytes] = {}
        prompt_slides = 0
        background_slides = 0
        background_assets: set[str] = set()

        for slide_part in parts:
            root = etree.fromstring(archive.read(slide_part))
            # Compare the joined runs exactly; these copied question shapes
            # are absent from every page of the available Fall PDF.
            text_shapes = [
                shape
                for shape in root.xpath(".//p:sp", namespaces=NS)
                if " ".join("".join(shape.xpath(".//a:t/text()", namespaces=NS)).split()) == PROMPT
            ]
            if len(text_shapes) > 1:
                raise ValueError(f"multiple exact stale prompt objects on {slide_part}")
            if text_shapes:
                shape = text_shapes[0]
                shape.getparent().remove(shape)
                prompt_slides += 1

            rels = rel_targets(archive, slide_part)
            tree = root.find("p:cSld/p:spTree", NS)
            if tree is None:
                raise ValueError(f"missing shape tree in {slide_part}")
            for picture in root.xpath(".//p:pic", namespaces=NS):
                ids = picture.xpath(".//a:blip/@r:embed", namespaces=NS)
                if not ids:
                    continue
                asset = rels.get(ids[0])
                if asset is None or hashlib.sha256(archive.read(asset)).hexdigest() != BACKGROUND_SHA256:
                    continue
                if tree.index(picture) > 2:
                    tree.remove(picture)
                    tree.insert(2, picture)
                background_slides += 1
                background_assets.add(asset)

            if text_shapes or any(
                hashlib.sha256(archive.read(asset)).hexdigest() == BACKGROUND_SHA256
                for asset in rels.values()
                if asset in archive.namelist()
            ):
                edits[slide_part] = etree.tostring(
                    root, xml_declaration=True, encoding="UTF-8", standalone=True
                )

        if not prompt_slides:
            raise ValueError("no exact stale prompts found; refusing to make an empty repair")
        if not background_slides or not background_assets:
            raise ValueError("no exact anatomy background assets found")

        for asset in background_assets:
            image = Image.open(io.BytesIO(archive.read(asset))).convert("RGB")
            faded = Image.blend(Image.new("RGB", image.size, "white"), image, opacity)
            buffer = io.BytesIO()
            faded.save(buffer, format="PNG")
            edits[asset] = buffer.getvalue()

        destination.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=destination.parent, suffix=".pptx", delete=False) as handle:
            temporary = Path(handle.name)
        try:
            with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED) as output:
                for item in archive.infolist():
                    output.writestr(item, edits.get(item.filename, archive.read(item.filename)))
            with zipfile.ZipFile(temporary) as check:
                if check.testzip() or len(ordered_parts(check)) != len(parts):
                    raise ValueError("repaired package failed ZIP integrity or slide-count validation")
                remaining = 0
                for slide_part in ordered_parts(check):
                    root = etree.fromstring(check.read(slide_part))
                    for shape in root.xpath(".//p:sp", namespaces=NS):
                        if " ".join("".join(shape.xpath(".//a:t/text()", namespaces=NS)).split()) == PROMPT:
                            remaining += 1
                if remaining:
                    raise ValueError(f"{remaining} stale prompt objects remain")
            temporary.replace(destination)
        finally:
            temporary.unlink(missing_ok=True)
        return len(parts), prompt_slides, background_slides


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--opacity", type=float, default=0.15)
    args = parser.parse_args()
    slides, prompts, backgrounds = repair(args.input, args.output, args.opacity)
    print(f"Validated {slides} slides; removed {prompts} stale prompts; restored {backgrounds} background placements at {args.opacity:.0%} opacity: {args.output}")


if __name__ == "__main__":
    main()
