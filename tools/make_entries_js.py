#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""data/entries.json 을 읽어 data/entries.js 를 다시 만듭니다.

사용법:  python3 tools/make_entries_js.py
"""
import json, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
src = root / "data" / "entries.json"
dst = root / "data" / "entries.js"

data = json.loads(src.read_text(encoding="utf-8"))
header = (
    "/* 오늘의 화가 365 — data/entries.js\n"
    "   file:// 로컬 확인용으로 entries.json 내용을 그대로 담습니다.\n"
    "   entries.json을 고친 뒤 tools/make_entries_js.py 로 다시 만드세요. */\n"
)
dst.write_text(header + "window.ARTIST365_DATA = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n", encoding="utf-8")
print("wrote", dst, dst.stat().st_size, "bytes")
