#!/usr/bin/env python3
"""Placard from 3026: a deadpan museum wall card for a 2026 washing machine.

Writes one single-sentence wall card (235 chars) to /output/entry.txt.
Gate: UTF-8 text, 1-280 chars, not only whitespace. The card keeps the flat,
official voice of a real curatorial label: specific object, concrete habits,
no wink at the reader.
"""
import os

LINE = "Washing machine, 2026: a front-loading drum that shook the whole kitchen during its spin cycle, crept several centimetres across the floor each year, and was loaded by owners who checked every pocket except the one holding the tissues."

def main():
    assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} outside 1-280"
    assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be one sentence"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
