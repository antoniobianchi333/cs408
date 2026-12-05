#!/usr/bin/env python3
"""Move editable LibreOffice Draw PDF-import pages into an Impress ODP shell.

LibreOffice opens a PDF as an editable ODG drawing, but does not expose a
Draw-to-Impress export filter. This package adapter retains the ODP shell and
its presentation MIME type, replaces its content/styles with the source ODG
pages, and carries over the source media and manifest entries. It is a local
conversion aid; inspect the resulting ODP before using it as a batch source.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

from lxml import etree

OFFICE = "urn:oasis:names:tc:opendocument:xmlns:office:1.0"
MANIFEST = "urn:oasis:names:tc:opendocument:xmlns:manifest:1.0"
META = "urn:oasis:names:tc:opendocument:xmlns:meta:1.0"
DRAW = "urn:oasis:names:tc:opendocument:xmlns:drawing:1.0"


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8")


def adapt(base_odp: Path, source_odg: Path, output_odp: Path) -> int:
    with ZipFile(base_odp) as archive:
        output = {name: archive.read(name) for name in archive.namelist()}
    with ZipFile(source_odg) as archive:
        source = {name: archive.read(name) for name in archive.namelist()}

    source_content = etree.fromstring(source["content.xml"])
    output_content = etree.fromstring(output["content.xml"])
    source_body = source_content.find(f"{{{OFFICE}}}body")
    output_body = output_content.find(f"{{{OFFICE}}}body")
    drawing = source_body.find(f"{{{OFFICE}}}drawing")
    presentation = output_body.find(f"{{{OFFICE}}}presentation")
    if drawing is None or presentation is None:
        raise ValueError("source must be ODG and base must be ODP")

    # Keep the ODP presentation wrapper and insert the original editable pages.
    for child in list(presentation):
        presentation.remove(child)
    for child in drawing:
        presentation.append(etree.fromstring(etree.tostring(child)))

    # Shape styles and font-face declarations belong to the PDF-imported ODG.
    for local_name in ("font-face-decls", "automatic-styles"):
        source_node = source_content.find(f"{{{OFFICE}}}{local_name}")
        output_node = output_content.find(f"{{{OFFICE}}}{local_name}")
        if source_node is not None:
            if output_node is None:
                output_content.insert(0, etree.fromstring(etree.tostring(source_node)))
            else:
                output_content.replace(output_node, etree.fromstring(etree.tostring(source_node)))
    output["content.xml"] = xml_bytes(output_content)

    # Master-page and page-layout definitions are referenced by the source pages.
    output["styles.xml"] = source["styles.xml"]
    if "settings.xml" in source:
        output["settings.xml"] = source["settings.xml"]
    if "meta.xml" in source:
        output["meta.xml"] = source["meta.xml"]

    # Carry source media and related parts, preserving the ODP's own UI config.
    copied_parts = []
    excluded = {"mimetype", "content.xml", "styles.xml", "settings.xml", "meta.xml",
                "META-INF/manifest.xml"}
    for name, data in source.items():
        if name in excluded or name.startswith("Configurations2/"):
            continue
        output[name] = data
        copied_parts.append(name)

    # Merge media/object entries into the ODP manifest; retain its ODP root entry.
    manifest = etree.fromstring(output["META-INF/manifest.xml"])
    existing = {
        node.get(f"{{{MANIFEST}}}full-path"): node
        for node in manifest.findall(f"{{{MANIFEST}}}file-entry")
    }
    source_manifest = etree.fromstring(source["META-INF/manifest.xml"])
    for node in source_manifest.findall(f"{{{MANIFEST}}}file-entry"):
        path = node.get(f"{{{MANIFEST}}}full-path", "")
        if path in ("", "/", "content.xml", "styles.xml", "settings.xml", "meta.xml"):
            continue
        if path.startswith("Configurations2/"):
            continue
        clone = etree.fromstring(etree.tostring(node))
        if path in existing:
            manifest.replace(existing[path], clone)
        else:
            manifest.append(clone)
    output["META-INF/manifest.xml"] = xml_bytes(manifest)

    output_odp.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output_odp, "w") as archive:
        archive.writestr("mimetype", b"application/vnd.oasis.opendocument.presentation",
                         compress_type=ZIP_STORED)
        for name, data in output.items():
            if name == "mimetype":
                continue
            archive.writestr(name, data, compress_type=ZIP_DEFLATED)

    pages = presentation.findall(f"{{{DRAW}}}page")
    return len(pages)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-odp", type=Path, required=True)
    parser.add_argument("--source-odg", type=Path, required=True)
    parser.add_argument("--output-odp", type=Path, required=True)
    args = parser.parse_args()
    count = adapt(args.base_odp, args.source_odg, args.output_odp)
    print(f"Wrote editable ODP package with {count} source pages: {args.output_odp}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
