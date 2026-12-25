"""Build the Swahili pages (sw.html, tailoring/sw.html) from their English pages and _tools/sw.json.

Run from the repository root:  python3 _tools/build_sw.py

Only visible text and a few attributes (alt, placeholder, aria-label,
meta content, data-msg, optgroup label) are translated; layout, styles
and scripts are copied as they are. Any English text with no translation
is listed at the end, so new wording on index.html is not missed.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "index.html").read_text(encoding="utf-8")
tr = json.loads((ROOT / "_tools" / "sw.json").read_text(encoding="utf-8"))
TEXT, ATTR, RAW = tr["text"], tr["attr"], tr["raw"]

# Text that is the same in both languages (names, numbers, symbols).
SAME = re.compile(
    r"^(GWAM|\.|&times;|&copy;|&#8249;|&#8250;|WhatsApp|@[\w.]+|[+\d][\d\s/]*|"
    r"JUKE [\w ]+|Kingafire 81 overlock|gwamtanzania@gmail\.com|Dar es Salaam, Tanzania|Kiswahili|SW)$"
)

missing = []


def translate_text(chunk):
    key = chunk.strip()
    if not key:
        return chunk
    if key in TEXT:
        lead = chunk[: len(chunk) - len(chunk.lstrip())]
        trail = chunk[len(chunk.rstrip()):]
        return lead + TEXT[key] + trail
    if not SAME.match(key):
        missing.append(key)
    return chunk


ATTR_RE = re.compile(r'\b(alt|placeholder|aria-label|content|data-msg|label)="([^"]*)"')


def translate_tag(tag):
    def sub(m):
        name, value = m.group(1), m.group(2)
        plain = html.unescape(value)
        if plain in ATTR:
            return f'{name}="{html.escape(ATTR[plain], quote=True)}"'
        return m.group(0)
    return ATTR_RE.sub(sub, tag)


def build(src_name, dst_name, raw):
    src = (ROOT / src_name).read_text(encoding="utf-8")
    parts = re.split(r"(<[^>]+>)", src)
    out, skip = [], False
    for part in parts:
        if part.startswith("<"):
            low = part.lower()
            if re.match(r"<(script|style)\b", low):
                skip = True
            elif re.match(r"</(script|style)>", low):
                skip = False
            out.append(translate_tag(part))
        else:
            out.append(part if skip else translate_text(part))
    result = "".join(out)
    for old, new in raw:
        if old not in result:
            sys.exit(f"build_sw: could not find {old!r} in {src_name}; update _tools/sw.json")
        result = result.replace(old, new)
    (ROOT / dst_name).write_text(result, encoding="utf-8")
    print("Wrote", dst_name)


build("index.html", "sw.html", RAW)
build("tailoring/index.html", "tailoring/sw.html", tr.get("raw_tailoring", []))
if missing:
    print(f"\n{len(set(missing))} piece(s) of text still in English (add them to _tools/sw.json):")
    for m in dict.fromkeys(missing):
        print("  -", m)
    sys.exit(1)
