#!/usr/bin/env python3
"""Emit speaker-note size repairs from a saved native Slides readback.

Every Batch 2 slide must have a 9 pt speaker-note text style. Empty note
placeholders receive a single blank space so the 9 pt style can be recorded
without adding visible note content. This script reads the Google connector's
full presentation JSON; it does not call Google APIs.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def build_requests(presentation: dict) -> list[dict]:
    slides = presentation.get("structuredContent", {}).get("slides", [])
    if not slides:
        raise ValueError("native presentation readback has no slides")
    requests: list[dict] = []
    for slide in slides:
        notes = slide.get("slideProperties", {}).get("notesPage", {})
        speaker_notes_id = notes.get("notesProperties", {}).get("speakerNotesObjectId")
        if not speaker_notes_id:
            raise ValueError(f"slide {slide.get('objectId')} has no speaker-notes object")
        notes_shape = next(
            (element for element in notes.get("pageElements", []) if element.get("objectId") == speaker_notes_id),
            None,
        )
        if notes_shape is None:
            raise ValueError(f"notes object {speaker_notes_id} is missing from {slide.get('objectId')}")
        text_elements = notes_shape.get("shape", {}).get("text", {}).get("textElements", [])
        has_text = any(
            element.get("textRun", {}).get("content", "")
            for element in text_elements
            if "textRun" in element
        )
        if not has_text:
            requests.append(
                {
                    "insertText": {
                        "objectId": speaker_notes_id,
                        "insertionIndex": 0,
                        "text": " ",
                    }
                }
            )
        requests.append(
            {
                "updateTextStyle": {
                    "objectId": speaker_notes_id,
                    "textRange": {"type": "ALL"},
                    "style": {"fontSize": {"magnitude": 9, "unit": "PT"}},
                    "fields": "fontSize",
                }
            }
        )
    return requests


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("readback", type=Path, help="full native get_presentation JSON")
    args = parser.parse_args()
    print(json.dumps(build_requests(json.loads(args.readback.read_text())), ensure_ascii=False, separators=(",", ":")))
