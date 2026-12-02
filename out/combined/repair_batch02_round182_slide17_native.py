#!/usr/bin/env python3
"""Emit revision-guarded native Slides requests for Batch 2 outputs 217–224.

Input Space Keynote slide 17 / exact Fall PDF page 17 has eight ordered
static states: portrait, signature, table columns 1–5, then Key Idea text.
Duplicate live WIP slide p57 seven times, move p57 to the eighth state, trim
unrevealed objects/table columns, and restore the Round 94 pilot's source
fonts, mixed bold emphasis, table sizing, and body width. The portrait is
already the clipped source-matched native image in the full WIP. This script
only emits JSON; it makes no Drive calls.
"""
from __future__ import annotations
import argparse
import json

PRESENTATION_ID = "1HsgXNJ7KM8oRSr-OpyC0zT-y_MYTO2dHB3e0Kx85yBs"
SOURCE = "p57"
OUTPUTS = tuple(range(217, 224))
CLONES = tuple(f"r182o{n}" for n in OUTPUTS)
INSERTION_INDEX = 105  # p57 is state 8 at WIP page 106
ELEMENT_IDS = (638, 639, 640, 641, 642, 644, 645, 646, 647)
PORTRAIT_ID = "p57_source_portrait"
TITLE = 638
BODY = 639
TABLE = 641
CODE_GROUP = 644
CODE_TEXT = 645
KEY_IDEA = 647

# Pilot-matched source text and bold runs. Colors already read correctly in
# Google; these updates change only font family and bold, preserving colors.
BODY_TEXT = (
    "A proper partitioning for an input domain must satisfy two properties:\n"
    "Blocks must be pairwise disjoint\n"
    "Together the blocks must completely cover the domain\n"
    "In other words: each value in the input domain must belong to exactly one block \n"
)
BODY_BOLD = ("disjoint", "completely", "each", "belong", "exactly one")
KEY_IDEA_TEXT = (
    "Key Idea: a partition is a hypothesis about how the SUT’s behavior changes "
    "when the inputs change based on what you can infer from its interface "
)
KEY_IDEA_BOLD = ("Key Idea", "partition", "hypothesis", "interface")

# Rows/columns are styled to match the verified R94 pilot. First column labels
# are bold; table cell values remain editable native text.
TABLE_SIZES = (
    (28, 28, 28, 28, 28),
    (28, 28, 28, 28, 28),
    (26.7, 28, 28, 28, 28),
    (28, 28, 24, 24, 22),
)


def clone_map(source: str, target: str) -> dict[str, str]:
    mapping = {source: target}
    mapping.update({f"{source}_i{i}": f"{target}_i{i}" for i in ELEMENT_IDS})
    mapping[f"{source}_source_portrait"] = f"{target}_source_portrait"
    return mapping


def duplicate_requests() -> list[dict]:
    req=[]; previous=SOURCE
    for clone in CLONES:
        req.append({"duplicateObject":{"objectId":previous,"objectIds":clone_map(previous,clone)}})
        previous=clone
    return req


def reorder_requests(insertion_index: int=INSERTION_INDEX) -> list[dict]:
    if insertion_index < 0: raise ValueError("insertion index must be nonnegative")
    return [{"updateSlidesPosition":{"slideObjectIds":[SOURCE],"insertionIndex":insertion_index}}]


def style_text(object_id: str, family: str, *, bold: bool=False, size: float | None=None) -> dict:
    style={"fontFamily":family,"bold":bold}
    fields="fontFamily,bold"
    if size is not None:
        style["fontSize"]={"magnitude":size,"unit":"PT"}
        fields += ",fontSize"
    return {"updateTextStyle":{"objectId":object_id,"textRange":{"type":"ALL"},
        "style":style,"fields":fields}}


def bold_ranges(object_id: str, text: str, phrases: tuple[str,...]) -> list[dict]:
    req=[]
    for phrase in phrases:
        start=text.index(phrase)
        req.append({"updateTextStyle":{"objectId":object_id,
            "textRange":{"type":"FIXED_RANGE","startIndex":start,"endIndex":start+len(phrase)},
            "style":{"bold":True},"fields":"bold"}})
    return req


def table_cell_style(object_id: str, row: int, column: int, size: float) -> dict:
    return {"updateTextStyle":{"objectId":object_id,"cellLocation":{"rowIndex":row,"columnIndex":column},
        "textRange":{"type":"ALL"},"style":{"fontFamily":"Source Sans Pro",
        "fontSize":{"magnitude":size,"unit":"PT"},"bold":row==0 or column==0},
        "fields":"fontFamily,fontSize,bold"}}


def content_requests() -> list[dict]:
    states=(*CLONES,SOURCE); req=[]
    for state,slide_id in enumerate(states,start=1):
        table_id=f"{slide_id}_i{TABLE}"
        # i646 is a static source panel with no animation build. Keep it on
        # every state even though it overlaps body text before the text build.
        if state==1:
            req.extend({"deleteObject":{"objectId":f"{slide_id}_i{n}"}} for n in (CODE_GROUP,CODE_TEXT,TABLE,KEY_IDEA))
        elif state==2:
            req.extend({"deleteObject":{"objectId":f"{slide_id}_i{n}"}} for n in (TABLE,KEY_IDEA))
        else:
            keep_columns=min(state-2,5)
            for col in reversed(range(keep_columns,5)):
                req.append({"deleteTableColumn":{"tableObjectId":table_id,
                    "cellLocation":{"rowIndex":0,"columnIndex":col}}})
            if state<8:
                req.append({"deleteObject":{"objectId":f"{slide_id}_i{KEY_IDEA}"}})

        # Source Sans Pro and the 920 pt pilot geometry keep body wrapping clear
        # of the code and table. Preserve all original run colors.
        req.append({"updatePageElementTransform":{"objectId":f"{slide_id}_i{BODY}","applyMode":"ABSOLUTE",
            "transform":{"scaleX":3.894666666666667,"scaleY":1.64148,
            "translateX":786960,"translateY":2313000,"unit":"EMU"}}})
        req.append(style_text(f"{slide_id}_i{TITLE}","Source Sans Pro",size=59))
        req.append(style_text(f"{slide_id}_i{BODY}","Source Sans Pro",size=36))
        req.extend(bold_ranges(f"{slide_id}_i{BODY}",BODY_TEXT,BODY_BOLD))

        if state>=2:
            req.append(style_text(f"{slide_id}_i{CODE_TEXT}","Source Code Pro",size=25))
            code_id=f"{slide_id}_i{CODE_TEXT}"
            req.extend([
                {"updateTextStyle":{"objectId":code_id,"textRange":{"type":"FIXED_RANGE","startIndex":0,"endIndex":13},"style":{"bold":True},"fields":"bold"}},
                {"updateTextStyle":{"objectId":code_id,"textRange":{"type":"FIXED_RANGE","startIndex":13,"endIndex":22},"style":{"bold":False},"fields":"bold"}},
            ])
        if state>=3:
            visible_columns=min(state-2,5)
            for row in range(4):
                for col in range(visible_columns):
                    req.append(table_cell_style(table_id,row,col,TABLE_SIZES[row][col]))
        if state==8:
            key_id=f"{slide_id}_i{KEY_IDEA}"
            req.append(style_text(key_id,"Source Sans Pro",size=36))
            req.extend(bold_ranges(key_id,KEY_IDEA_TEXT,KEY_IDEA_BOLD))
    return req


def final_font_request() -> list[dict]:
    """Repair the source-imported 27 pt callout to the pilot-proven 36 pt."""
    return [{"updateTextStyle":{"objectId":"p57_i647","textRange":{"type":"ALL"},
        "style":{"fontSize":{"magnitude":36,"unit":"PT"}},"fields":"fontSize"}}]


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase",choices=("duplicate","reorder","content","final-font"))
    parser.add_argument("--insertion-index",type=int,default=INSERTION_INDEX)
    a=parser.parse_args()
    req=(duplicate_requests() if a.phase=="duplicate" else
        reorder_requests(a.insertion_index) if a.phase=="reorder" else
        final_font_request() if a.phase=="final-font" else content_requests())
    print(json.dumps({"presentationId":PRESENTATION_ID,"phase":a.phase,"requests":req},ensure_ascii=False))

if __name__=="__main__": main()
