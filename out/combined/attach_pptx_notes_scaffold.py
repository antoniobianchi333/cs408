#!/usr/bin/env python3
"""Add a compatible notes-master and blank notes-slide template to a PPTX.

Some editable PDF-import pipelines create valid PPTX slides without the notes
parts that the project requires. This copies the notes scaffold from a known
PPTX, points it at the destination presentation's theme, and leaves per-slide
notes creation/styling to speaker_notes.ensure_speaker_notes().
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
NS = {"p": P, "r": R, "rel": REL, "ct": CT}
NOTES_MASTER_REL = f"{R}/notesMaster"
NOTES_SLIDE_REL = f"{R}/notesSlide"
NOTES_MASTER_CT = "application/vnd.openxmlformats-officedocument.presentationml.notesMaster+xml"
NOTES_SLIDE_CT = "application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"


def xml_bytes(root: etree._Element) -> bytes:
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def next_rel_id(rels: etree._Element) -> str:
    ids = [int(m.group(1)) for rel in rels.findall("rel:Relationship", NS)
           if (m := re.fullmatch(r"rId(\d+)", rel.get("Id", "")))]
    return f"rId{max(ids, default=0) + 1}"


def add_override(root: etree._Element, part: str, content_type: str) -> None:
    path = f"/{part}"
    if not root.xpath("./ct:Override[@PartName=$path]", namespaces=NS, path=path):
        etree.SubElement(root, f"{{{CT}}}Override", PartName=path, ContentType=content_type)


def attach(target_path: Path, template_path: Path, output_path: Path) -> None:
    with ZipFile(target_path) as z:
        target = {n: z.read(n) for n in z.namelist()}
    with ZipFile(template_path) as z:
        template = {n: z.read(n) for n in z.namelist()}

    masters = [n for n in template if re.fullmatch(r"ppt/notesMasters/notesMaster\d+\.xml", n)]
    note_pages = [n for n in template if re.fullmatch(r"ppt/notesSlides/notesSlide\d+\.xml", n)]
    if len(masters) != 1 or not note_pages:
        raise ValueError("template PPTX must have one notes master and at least one notes slide")
    target_themes = sorted(n for n in target if re.fullmatch(r"ppt/theme/theme\d+\.xml", n))
    if not target_themes:
        raise ValueError("destination PPTX must have at least one theme")

    master_source = masters[0]
    master_name = "ppt/notesMasters/notesMaster1.xml"
    master_rels_source = master_source.rsplit("/", 1)[0] + "/_rels/" + master_source.rsplit("/", 1)[1] + ".rels"
    master_rels_name = "ppt/notesMasters/_rels/notesMaster1.xml.rels"
    target[master_name] = template[master_source]
    master_rels = etree.fromstring(template[master_rels_source])
    theme_rel = next((x for x in master_rels.findall("rel:Relationship", NS)
                      if x.get("Type", "").endswith("/theme")), None)
    if theme_rel is None:
        raise ValueError("notes master template has no theme relationship")
    # Some Keynote-to-PPTX exports duplicate the same theme under multiple
    # names. The notes master can safely reference the first declared theme.
    theme_rel.set("Target", "../theme/" + Path(target_themes[0]).name)
    target[master_rels_name] = xml_bytes(master_rels)

    note_template = note_pages[0]
    note_template_name = "ppt/notesSlides/notesSlide1.xml"
    note_rels_source = note_template.rsplit("/", 1)[0] + "/_rels/" + note_template.rsplit("/", 1)[1] + ".rels"
    note_rels_name = "ppt/notesSlides/_rels/notesSlide1.xml.rels"
    target[note_template_name] = template[note_template]
    note_rels = etree.fromstring(template[note_rels_source])
    master_backref = next((x for x in note_rels.findall("rel:Relationship", NS)
                           if x.get("Type") == NOTES_MASTER_REL), None)
    if master_backref is None:
        raise ValueError("notes-slide template has no notes-master relationship")
    master_backref.set("Target", "../notesMasters/notesMaster1.xml")
    target[note_rels_name] = xml_bytes(note_rels)

    presentation = etree.fromstring(target["ppt/presentation.xml"])
    presentation_rels = etree.fromstring(target["ppt/_rels/presentation.xml.rels"])
    notes_relations = [x for x in presentation_rels.findall("rel:Relationship", NS)
                       if x.get("Type") == NOTES_MASTER_REL]
    if not notes_relations:
        rid = next_rel_id(presentation_rels)
        etree.SubElement(presentation_rels, f"{{{REL}}}Relationship", Id=rid,
                         Type=NOTES_MASTER_REL, Target="notesMasters/notesMaster1.xml")
        id_list = presentation.find("p:notesMasterIdLst", NS)
        if id_list is None:
            id_list = etree.Element(f"{{{P}}}notesMasterIdLst")
            slide_list = presentation.find("p:sldIdLst", NS)
            presentation.insert(presentation.index(slide_list), id_list)
        note_id = etree.SubElement(id_list, f"{{{P}}}notesMasterId", id="2147483648")
        note_id.set(f"{{{R}}}id", rid)
    elif len(notes_relations) != 1:
        raise ValueError("destination presentation has multiple notes-master relationships")
    target["ppt/presentation.xml"] = xml_bytes(presentation)
    target["ppt/_rels/presentation.xml.rels"] = xml_bytes(presentation_rels)

    content_types = etree.fromstring(target["[Content_Types].xml"])
    add_override(content_types, master_name, NOTES_MASTER_CT)
    add_override(content_types, note_template_name, NOTES_SLIDE_CT)
    target["[Content_Types].xml"] = xml_bytes(content_types)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output_path, "w", ZIP_DEFLATED) as z:
        for name, data in target.items():
            z.writestr(name, data)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, required=True)
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    attach(args.target, args.template, args.output)
    print(f"Added notes scaffold: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
