#!/usr/bin/env python3
"""Copy the readable sources in assets/ into the single installable inkora.xml.

    python3 tools/build.py           # update inkora.xml in place
    python3 tools/build.py --check   # exit 1 if inkora.xml is out of date

inkora.xml stays the file people upload to Blogger. The stylesheet and the
scripts live in assets/ so they are easy to read, review and diff; this script
puts them in their place inside the theme:

    assets/css/inkora.css     -> the CDATA of <b:skin>
    assets/js/inkora-head.js  -> between //@inkora-head:begin and //@inkora-head:end
    assets/js/inkora.js       -> between //@inkora-main:begin and //@inkora-main:end
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEME = ROOT / "inkora.xml"
CSS = ROOT / "assets" / "css" / "inkora.css"
HEAD_JS = ROOT / "assets" / "js" / "inkora-head.js"
MAIN_JS = ROOT / "assets" / "js" / "inkora.js"

SKIN_RE = re.compile(r"(<b:skin version='[^']*'><!\[CDATA\[\n)(.*?)(\]\]></b:skin>)", re.S)


def read(path):
    return path.read_text(encoding="utf-8")


def check_source(name, text):
    """Reject content that would break the XML or the skin."""
    problems = []
    if "]]>" in text:
        problems.append(f"{name}: contains ']]>', which would end the CDATA section")
    if name.endswith(".css"):
        for m in re.finditer(r"\$(?!\()", text):
            line = text.count("\n", 0, m.start()) + 1
            problems.append(f"{name}:{line}: '$' outside a $(variable) reference; Blogger would replace it")
    return problems


def replace_between(theme, begin, end, content, label):
    start = theme.find(begin)
    stop = theme.find(end)
    if start < 0 or stop < 0 or stop < start:
        raise SystemExit(f"build: markers for {label} not found in inkora.xml")
    start += len(begin)
    return theme[:start] + "\n" + content.strip("\n") + "\n" + theme[stop:]


def build(theme):
    css = read(CSS)
    head_js = read(HEAD_JS)
    main_js = read(MAIN_JS)

    problems = check_source("assets/css/inkora.css", css)
    problems += check_source("assets/js/inkora-head.js", head_js)
    problems += check_source("assets/js/inkora.js", main_js)
    if problems:
        raise SystemExit("build: " + "\n".join(problems))

    if not SKIN_RE.search(theme):
        raise SystemExit("build: <b:skin version='...'><![CDATA[ ... ]]></b:skin> not found")
    theme = SKIN_RE.sub(lambda m: m.group(1) + css.strip("\n") + "\n" + m.group(3), theme, count=1)
    theme = replace_between(theme, "//@inkora-head:begin", "//@inkora-head:end", head_js, "the head script")
    theme = replace_between(theme, "//@inkora-main:begin", "//@inkora-main:end", main_js, "the main script")
    return theme


def main(argv):
    current = read(THEME)
    updated = build(current)
    if "--check" in argv:
        if updated != current:
            print("inkora.xml is out of date. Run: python3 tools/build.py")
            return 1
        print("inkora.xml is up to date with assets/.")
        return 0
    if updated != current:
        THEME.write_text(updated, encoding="utf-8")
        print(f"Updated {THEME.name} ({len(updated.encode('utf-8')):,} bytes).")
    else:
        print(f"{THEME.name} already up to date ({len(updated.encode('utf-8')):,} bytes).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
