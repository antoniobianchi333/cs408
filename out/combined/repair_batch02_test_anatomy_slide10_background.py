#!/usr/bin/env python3
"""Restore the pale source background and remove a stale prompt on slide 10."""
from __future__ import annotations

import argparse
import io
import posixpath
import tempfile
import zipfile
from pathlib import Path

from lxml import etree
from PIL import Image

P="http://schemas.openxmlformats.org/presentationml/2006/main"
A="http://schemas.openxmlformats.org/drawingml/2006/main"
R="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL="http://schemas.openxmlformats.org/package/2006/relationships"
NS={"p":P,"a":A,"r":R,"rel":REL}
POSITIONS=range(31,37)
PROMPT="When to stop testing? How much testing is necessary?"

def ordered_parts(z):
    root=etree.fromstring(z.read("ppt/presentation.xml")); rel=etree.fromstring(z.read("ppt/_rels/presentation.xml.rels"))
    rm={x.get("Id"):x.get("Target") for x in rel.findall("rel:Relationship",NS)}
    return [posixpath.normpath(posixpath.join("ppt",rm[x.get(f"{{{R}}}id")])) for x in root.findall("p:sldIdLst/p:sldId",NS)]

def patch(src:Path,dst:Path,opacity:float):
    if not 0 < opacity < 1: raise ValueError("opacity must be between 0 and 1")
    with zipfile.ZipFile(src) as zin:
        parts=ordered_parts(zin); edits={}; media=set()
        for pos in POSITIONS:
            part=parts[pos-1]; root=etree.fromstring(zin.read(part))
            shapes=root.xpath(".//p:sp[p:nvSpPr/p:cNvPr[@id='408']]",namespaces=NS)
            if len(shapes)!=1 or "".join(shapes[0].xpath(".//a:t/text()",namespaces=NS))!=PROMPT: raise ValueError(f"unexpected prompt at output {pos}")
            if "What is a test?" not in "\n".join(root.xpath(".//a:t/text()",namespaces=NS)): raise ValueError(f"source title missing at {pos}")
            shapes[0].getparent().remove(shapes[0])
            pics=root.xpath(".//p:pic[p:nvPicPr/p:cNvPr[@id='409']]",namespaces=NS)
            if len(pics)!=1: raise ValueError(f"expected source image at output {pos}")
            pic=pics[0]
            rid=pics[0].xpath(".//a:blip/@r:embed",namespaces=NS)[0]
            relpart=posixpath.join(posixpath.dirname(part),"_rels",posixpath.basename(part)+".rels")
            relroot=etree.fromstring(zin.read(relpart)); target=next(x.get("Target") for x in relroot.findall("rel:Relationship",NS) if x.get("Id")==rid)
            media.add(posixpath.normpath(posixpath.join(posixpath.dirname(part),target)))
            # PowerPoint child order defines stacking order. This full-slide
            # picture must sit behind the title, code, and definition text.
            tree=root.find("p:cSld/p:spTree",NS)
            if tree is None or len(tree)<2: raise ValueError(f"malformed shape tree at output {pos}")
            tree.remove(pic)
            tree.insert(2,pic)
            edits[part]=etree.tostring(root,xml_declaration=True,encoding="UTF-8",standalone=True)
        if len(media)!=1: raise ValueError(f"expected one shared image asset, found {media}")
        media_part=next(iter(media))
        im=Image.open(io.BytesIO(zin.read(media_part))).convert("RGB")
        white=Image.new("RGB",im.size,"white"); faded=Image.blend(white,im,opacity)
        buf=io.BytesIO();faded.save(buf,format="PNG");edits[media_part]=buf.getvalue()
        dst.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=dst.parent,suffix=".pptx",delete=False) as f: temp=Path(f.name)
        try:
            with zipfile.ZipFile(temp,"w",zipfile.ZIP_DEFLATED) as zout:
                for item in zin.infolist(): zout.writestr(item,edits.get(item.filename,zin.read(item.filename)))
            with zipfile.ZipFile(temp) as check:
                if check.testzip() or len(ordered_parts(check))!=len(parts): raise ValueError("package validation failed")
            temp.replace(dst)
        finally: temp.unlink(missing_ok=True)

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--input',type=Path,required=True);ap.add_argument('--output',type=Path,required=True);ap.add_argument('--opacity',type=float,default=.15);a=ap.parse_args();patch(a.input,a.output,a.opacity);print(f"Patched outputs 31–36 at opacity {a.opacity}: {a.output}")
if __name__=='__main__': main()
