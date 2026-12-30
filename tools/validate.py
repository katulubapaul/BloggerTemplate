#!/usr/bin/env python3
"""Static checks for inkora.xml, based on the rules Blogger applies when a theme
is saved (Theme > Edit HTML > Save, or Theme > Restore).

    python3 tools/validate.py            # validate inkora.xml
    python3 tools/validate.py other.xml  # validate another theme file

It cannot render the theme the way Blogger does, but it catches the mistakes
that make Blogger refuse a file, and the ones that only fail when a page is
rendered: unknown includables, unbalanced expressions, undeclared skin
variables and widget ids Blogger rejects. Exit code 1 means errors were found.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

NS_B = "http://www.google.com/2005/gml/b"
NS_EXPR = "http://www.google.com/2005/gml/expr"
B = "{%s}" % NS_B
EXPR = "{%s}" % NS_EXPR

MAX_BYTES = 1_950_000  # Blogger's limit is 2,000,000; keep a margin.

WIDGET_TYPES = {
    "AdSense", "Attribution", "Blog", "BlogArchive", "BlogList", "BlogSearch", "BloggerButton",
    "ContactForm", "FeaturedPost", "Feed", "Followers", "HTML", "Header", "Image", "Label",
    "LinkList", "Navbar", "PageList", "PopularPosts", "Profile", "ReportAbuse", "Stats",
    "Subscribe", "Text", "TextList", "Translate", "Wikipedia",
}
ONE_PER_BLOG = {"Attribution", "FeaturedPost", "Header", "Profile", "ReportAbuse", "Stats", "Translate", "Wikipedia"}
TWO_PER_BLOG = {"BlogArchive", "Followers"}

# Elements that Blogger expects to be empty (self-closed).
EMPTY_TAGS = {"attr", "case", "class", "default", "else", "elseif", "eval", "include", "param"}

# Built-in includables a theme may call without defining them.
UNIVERSAL_INCLUDABLES = {"all-head-content", "google-analytics", "meta-tags", "responsiveImageStyle",
                         "skipNavigation", "openGraphMetaData"}
COMMON_BUILTINS = {"widget-title", "content", "noContentPlaceholder", "widgetNotAvailableInPreview",
                   "responsiveImage", "defaultAvatarIcon", "searchIcon", "menuIcon", "backArrowIcon"}
TYPE_BUILTINS = {
    "Blog": {"commentPicker", "threadedComments", "comments", "commentForm", "commentList", "commentItem",
             "commentsTitle", "threadedCommentJs", "threadedCommentForm", "commentFormIframeSrc",
             "postPagination", "postBody", "postTitle", "postMeta", "postMetadataJSON", "inlineAd",
             "feedLinks", "status-message", "manageComments", "addComments", "iframeComments"},
    "Profile": {"content", "teamProfile", "userProfile", "teamProfileLink", "profileImage"},
    "PageList": {"content", "pageList", "pageLink", "overflowablePageList"},
    "LinkList": {"content"},
    "Label": {"content", "list", "cloud"},
    "BlogArchive": {"content", "flat", "hierarchy", "menu", "posts", "interval", "toggle"},
    "PopularPosts": {"content", "snippetedPosts", "snippetedPostContent"},
    "FeaturedPost": {"content", "snippetedPosts", "snippetedPostContent"},
    "HTML": {"content"},
    "Header": {"title", "description", "image", "behindImageStyle"},
}

VARIABLE_TYPES = {"automatic", "background", "color", "font", "length", "string", "url"}
TYPE_EXTRA_ATTRS = {
    "color": {"red", "green", "blue", "alpha", "hideEditor"},
    "length": {"min", "max", "hideEditor"},
    "background": {"color", "hideEditor"},
    "font": {"family", "size", "hideEditor"},
    "string": {"hideEditor"},
    "url": {"hideEditor"},
    "automatic": {"hideEditor"},
}
COMMON_VAR_ATTRS = {"name", "description", "type", "default", "value"}
VAR_SUFFIXES = {"family", "size", "red", "green", "blue", "alpha", "transparent", "color", "image"}

COLOR_RE = re.compile(r"^(#[0-9a-fA-F]{3,6}|transparent|rgb\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*\)|rgba\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*,\s*(0|1|0?\.\d+)\s*\))$")
LENGTH_RE = re.compile(r"^(0|-?(\d+(\.\d+)?|\.\d+)(px|em))$")


class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def error(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def local(tag):
    return tag.split("}", 1)[1] if "}" in tag else tag


def is_b(el, name=None):
    return isinstance(el.tag, str) and el.tag.startswith(B) and (name is None or local(el.tag) == name)


def parse_with_parents(text):
    root = ET.fromstring(text.encode("utf-8"))
    parents = {child: parent for parent in root.iter() for child in parent}
    return root, parents


# --------------------------------------------------------------------- skin
def check_skin(root, report):
    skins = [el for el in root.iter() if is_b(el, "skin")]
    if len(skins) != 1:
        report.error(f"there must be exactly one <b:skin>, found {len(skins)}")
        return {}
    head = next((c for c in root if local(c.tag) == "head"), None)
    if head is None or skins[0] not in list(head.iter()):
        report.error("<b:skin> must be inside <head>")
    if len(list(skins[0])):
        report.error("<b:skin> may only contain text and CDATA")
    text = skins[0].text or ""

    declared = {}
    groups = []
    open_group = None
    for m in re.finditer(r"<(/?)(Group|Variable)\b([^>]*?)(/?)>", text):
        closing, kind, attrs, selfclose = m.group(1), m.group(2), m.group(3), m.group(4)
        line = text.count("\n", 0, m.start()) + 1
        single = re.findall(r"([\w.:-]+)\s*=\s*'", attrs)
        if single and (kind == "Variable" or "description" in single):
            report.error(f"skin line {line}: <{kind}> attributes must use double quotes")
        elif single:
            report.warn(f"skin line {line}: Blogger ignores single-quoted attributes on <{kind}>: {', '.join(single)}")
        values = dict(re.findall(r'([\w.:-]+)\s*=\s*"([^"]*)"', attrs))
        if kind == "Group":
            if closing:
                open_group = None
                continue
            if open_group is not None:
                report.error(f"skin line {line}: groups cannot be nested")
            desc = values.get("description", "").strip()
            if not desc:
                report.error(f"skin line {line}: <Group> needs a description")
            if desc in [g["description"] for g in groups]:
                report.error(f"skin line {line}: two groups share the description '{desc}'")
            open_group = {"description": desc, "vars": set()}
            groups.append(open_group)
            continue
        if not selfclose:
            report.warn(f"skin line {line}: write <Variable .../> self-closed")
        for attr in ("name", "description", "type", "default"):
            if attr not in values:
                report.error(f"skin line {line}: <Variable> is missing '{attr}'")
        name = values.get("name", "")
        vtype = values.get("type", "").lower()
        if not re.fullmatch(r"[A-Za-z0-9._]+", name or "-"):
            report.error(f"skin line {line}: invalid variable name '{name}'")
        if name in declared:
            report.error(f"skin line {line}: variable '{name}' declared twice")
        if vtype not in VARIABLE_TYPES:
            report.error(f"skin line {line}: invalid variable type '{values.get('type')}'")
        else:
            allowed = COMMON_VAR_ATTRS | TYPE_EXTRA_ATTRS[vtype]
            for attr in values:
                if attr not in allowed:
                    report.error(f"skin line {line}: attribute '{attr}' is not accepted on a {vtype} variable")
            for key in ("default", "value"):
                val = values.get(key)
                if val is None or "$" in val:
                    continue
                if vtype == "color" and not COLOR_RE.match(val):
                    report.error(f"skin line {line}: '{val}' is not a valid colour for {name}")
                if vtype == "length" and not LENGTH_RE.match(val):
                    report.error(f"skin line {line}: '{val}' is not a valid length for {name} (use 0, px or em)")
            if vtype == "length":
                for key in ("min", "max"):
                    if key in values and not LENGTH_RE.match(values[key]):
                        report.error(f"skin line {line}: {key} '{values[key]}' is not a valid length")
        if open_group is not None:
            desc = values.get("description", "")
            if desc in open_group["vars"]:
                report.error(f"skin line {line}: two variables of group '{open_group['description']}' share the description '{desc}'")
            open_group["vars"].add(desc)
        declared[name] = values

    # Every $(...) must name a declared variable; any other "$" is replaced by Blogger.
    css = text  # Blogger substitutes inside CSS comments too.
    def known(ref):
        if ref in declared:
            return True
        return "." in ref and ref.rsplit(".", 1)[1] in VAR_SUFFIXES and ref.rsplit(".", 1)[0] in declared

    for m in re.finditer(r"\$(?:\(([^)]*)\)|([A-Za-z_][\w]*))?", css):
        line = css.count("\n", 0, m.start()) + 1
        if m.group(1) is not None:
            names = re.findall(r"[A-Za-z_][\w.]*", m.group(1))
            names = [n for n in names if not re.fullmatch(r"(px|em|\d.*)", n)]
            for ref in names or [m.group(1)]:
                if not known(ref):
                    report.error(f"skin line {line}: $({m.group(1)}) refers to '{ref}', which is not declared")
        elif m.group(2) is not None:
            if not known(m.group(2)):
                report.error(f"skin line {line}: ${m.group(2)} is not a declared variable (Blogger substitutes $name)")
        else:
            report.error(f"skin line {line}: stray '$'; Blogger substitutes $name and $(name)")
    return declared


# --------------------------------------------------------------------- layout
def check_layout(root, parents, report):
    head = next((c for c in root if local(c.tag) == "head"), None)
    sections = [el for el in root.iter() if is_b(el, "section")]
    seen_sections = set()
    for sec in sections:
        sid = sec.get("id", "").strip()
        if not sid:
            report.error("a <b:section> has no id")
        if sid in seen_sections:
            report.error(f"section id '{sid}' is used twice")
        seen_sections.add(sid)
        if head is not None and sec in list(head.iter()):
            report.error(f"section '{sid}' is inside <head>")
        p = parents.get(sec)
        while p is not None:
            if is_b(p, "section"):
                report.error(f"section '{sid}' is nested in section '{p.get('id')}'")
            if is_b(p, "includable"):
                report.error(f"section '{sid}' is inside an includable")
            p = parents.get(p)
        for child in sec:
            if not is_b(child, "widget"):
                report.error(f"section '{sid}' contains <{local(child.tag)}>; only widgets are kept")
        if (sec.text or "").strip():
            report.warn(f"section '{sid}' contains text, which Blogger deletes")

    widgets = [el for el in root.iter() if is_b(el, "widget")]
    seen_ids = set()
    counts = {}
    for w in widgets:
        wid, wtype = w.get("id", ""), w.get("type", "")
        if not is_b(parents.get(w), "section"):
            report.error(f"widget '{wid}' is not directly inside a section")
        if wtype not in WIDGET_TYPES:
            report.error(f"widget '{wid}' has an unknown type '{wtype}'")
        m = re.fullmatch(r"([A-Za-z]+)(\d+)", wid)
        if not m or m.group(1) != wtype or int(m.group(2)) > 1000:
            report.error(f"widget id '{wid}' must be its type followed by a number up to 1000")
        if wid in seen_ids:
            report.error(f"widget id '{wid}' is used twice")
        seen_ids.add(wid)
        counts[wtype] = counts.get(wtype, 0) + 1
        settings = 0
        inc_ids = set()
        for child in w:
            if is_b(child, "widget-settings"):
                settings += 1
            elif is_b(child, "includable"):
                iid = child.get("id", "").strip()
                if not iid:
                    report.error(f"widget '{wid}' has an includable without id")
                if iid in inc_ids:
                    report.error(f"widget '{wid}' defines includable '{iid}' twice")
                inc_ids.add(iid)
            else:
                report.error(f"widget '{wid}' contains <{local(child.tag)}>; only includables and settings are allowed")
        if (w.text or "").strip():
            report.error(f"widget '{wid}' contains text")
        if settings > 1:
            report.error(f"widget '{wid}' has more than one <b:widget-settings>")
    for wtype, n in counts.items():
        if wtype in ONE_PER_BLOG and n > 1:
            report.error(f"a blog can have only one {wtype} widget, found {n}")
        if wtype in TWO_PER_BLOG and n > 2:
            report.error(f"a blog can have at most two {wtype} widgets, found {n}")

    blogs = counts.get("Blog", 0)
    if blogs == 0:
        report.warn("no Blog widget: posts will not be shown")

    for dm in [el for el in root.iter() if is_b(el, "defaultmarkups")]:
        p = parents.get(dm)
        while p is not None:
            if is_b(p, "section") or is_b(p, "widget"):
                report.error("<b:defaultmarkups> cannot be inside a section or widget")
            p = parents.get(p)
        for markup in dm:
            if not is_b(markup, "defaultmarkup"):
                report.error(f"<b:defaultmarkups> contains <{local(markup.tag)}>")
                continue
            types = markup.get("type", "")
            if not types:
                report.error("<b:defaultmarkup> without type")
            for t in types.split(","):
                if t not in WIDGET_TYPES and t != "Common":
                    report.error(f"<b:defaultmarkup> has an unknown type '{t}'")
            ids = set()
            for inc in markup:
                if not is_b(inc, "includable"):
                    report.error(f"defaultmarkup '{types}' contains <{local(inc.tag)}>")
                    continue
                if inc.get("id") in ids:
                    report.error(f"defaultmarkup '{types}' defines '{inc.get('id')}' twice")
                ids.add(inc.get("id"))

    for inc in [el for el in root.iter() if is_b(el, "includable")]:
        p = parents.get(inc)
        if not (is_b(p, "widget") or is_b(p, "defaultmarkup")):
            report.error(f"includable '{inc.get('id')}' must be inside a widget or a defaultmarkup")
    return widgets


# --------------------------------------------------------------------- tags
REQUIRED = {
    "if": ["cond"], "elseif": ["cond"], "loop": ["values", "var"], "with": ["value", "var"],
    "include": ["name"], "class": ["name"], "attr": ["name"], "eval": ["expr"], "switch": ["var"],
    "case": ["value"], "tag": ["name"], "message": ["name"],
}


def check_tags(root, parents, report):
    for el in root.iter():
        if not is_b(el):
            continue
        name = local(el.tag)
        if name in EMPTY_TAGS and (len(el) or (el.text or "").strip()):
            report.error(f"<b:{name}> must be empty (line content: {ET.tostring(el, encoding='unicode')[:80]!r})")
        for attr in REQUIRED.get(name, []):
            if el.get(attr) is None and el.get(EXPR + attr) is None:
                report.error(f"<b:{name}> is missing '{attr}'")
        if name in ("else", "elseif") and not is_b(parents.get(el), "if"):
            report.error(f"<b:{name}> is not directly inside <b:if>")
        if name in ("case", "default") and not is_b(parents.get(el), "switch"):
            report.error(f"<b:{name}> is not directly inside <b:switch>")


def includable_scope(el, parents):
    """Return (widget, defaultmarkup) that contain el, if any."""
    p = parents.get(el)
    widget = markup = None
    while p is not None:
        if is_b(p, "widget") and widget is None:
            widget = p
        if is_b(p, "defaultmarkup") and markup is None:
            markup = p
        p = parents.get(p)
    return widget, markup


def check_includes(root, parents, report):
    markups = {}
    for dm in [el for el in root.iter() if is_b(el, "defaultmarkup")]:
        for t in dm.get("type", "").split(","):
            markups.setdefault(t, set()).update(i.get("id") for i in dm if is_b(i, "includable"))
    common = markups.get("Common", set())

    for inc in [el for el in root.iter() if is_b(el, "include")]:
        name = inc.get("name", "")
        if name.startswith("super."):
            continue
        widget, markup = includable_scope(inc, parents)
        if widget is not None:
            wtype = widget.get("type")
            own = {i.get("id") for i in widget if is_b(i, "includable")}
            ok = own | markups.get(wtype, set()) | common | COMMON_BUILTINS | TYPE_BUILTINS.get(wtype, set())
            where = f"widget {widget.get('id')}"
            if name in markups.get(wtype, set()) and name not in own | common and name != "main":
                report.warn(f"<b:include name='{name}'> in {where} only exists in the {wtype} default markup; "
                            "existing widgets may not see it. Put it in the Common default markup")
        elif markup is not None:
            types = markup.get("type", "").split(",")
            ok = set(common) | COMMON_BUILTINS | UNIVERSAL_INCLUDABLES
            for t in types:
                ok |= markups.get(t, set()) | TYPE_BUILTINS.get(t, set())
            where = f"defaultmarkup {markup.get('type')}"
        else:
            ok = common | UNIVERSAL_INCLUDABLES
            where = "the page"
        if name not in ok:
            if name.startswith("ink-"):
                report.error(f"<b:include name='{name}'> in {where}: no such includable")
            else:
                report.warn(f"<b:include name='{name}'> in {where}: not defined in the theme; it must be a Blogger built-in")


# --------------------------------------------------------------------- expressions
EXPR_ATTRS = {("if", "cond"), ("elseif", "cond"), ("loop", "values"), ("with", "value"), ("eval", "expr"),
              ("include", "cond"), ("class", "cond"), ("attr", "cond"), ("switch", "var"),
              ("widget", "cond"), ("section", "cond"), ("include", "data")}
TOKEN_RE = re.compile(r'"(?:[^"\\]|\\.)*"|\d+(?:\.\d+)?|data:[\w.\-\[\]]+|=>|==|!=|&&|\|\||<=|>=|\?:|[A-Za-z_][\w]*|[-+*/%<>!?:(),{}\[\]]')


def check_expression(expr, where, report, skin_vars):
    depth = 0
    in_str = False
    for ch in expr:
        if ch == '"':
            in_str = not in_str
        elif not in_str:
            depth += ch in "([{"
            depth -= ch in ")]}"
            if depth < 0:
                break
    if in_str:
        report.error(f"{where}: unbalanced double quotes in {expr!r}")
    if depth != 0:
        report.error(f"{where}: unbalanced brackets in {expr!r}")
    tokens = [t for t in TOKEN_RE.findall(expr) if t not in "(),{}[]:" or t == "?:"]
    if len(tokens) > 40:
        report.warn(f"{where}: about {len(tokens)} tokens; Blogger allows at most 40 nodes per expression")
    check_arguments(expr, where, report)
    for ref in re.findall(r"data:skin\.vars\.([\w]+)", expr):
        if ref not in skin_vars:
            report.error(f"{where}: data:skin.vars.{ref} is not a declared skin variable")



FUNCTIONS = ("resizeImage", "sourceSet", "params", "appendParams", "snippet", "path", "fragment", "format", "take", "skip")
OPERATOR_RE = re.compile(r"\s[+\-*/%]\s|==|!=|\?|=>|\s(and|or|in|contains)\s|[<>]")


def strip_strings(expr):
    return re.sub(r'"(?:[^"\\]|\\.)*"', '""', expr)


def split_top(text, sep=","):
    parts, depth, cur = [], 0, ""
    for ch in text:
        depth += ch in "([{"
        depth -= ch in ")]}"
        if ch == sep and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    parts.append(cur)
    return parts


def top_level(text):
    """The text with everything inside brackets removed."""
    out, depth = "", 0
    for ch in text:
        if ch in "([{":
            depth += 1
            continue
        if ch in ")]}":
            depth -= 1
            continue
        if depth == 0:
            out += ch
    return out


def balanced_after(text, start):
    depth = 0
    for i in range(start, len(text)):
        depth += text[i] in "([{"
        depth -= text[i] in ")]}"
        if depth == 0:
            return text[start + 1:i]
    return text[start + 1:]


def check_arguments(expr, where, report):
    """Blogger requires parentheses around any argument or map value that uses an operator."""
    plain = strip_strings(expr)
    for m in re.finditer(r"\b(%s)\s*\(" % "|".join(FUNCTIONS), plain):
        inner = balanced_after(plain, m.end() - 1)
        for arg in split_top(inner):
            if OPERATOR_RE.search(" " + top_level(arg).strip() + " "):
                report.error(f"{where}: argument '{arg.strip()}' of {m.group(1)}() uses an operator; wrap it in parentheses")
    for m in re.finditer(r"\{", plain):
        inner = balanced_after(plain, m.start())
        for item in split_top(inner):
            key_value = split_top(item, ":")
            if len(key_value) >= 2 and re.fullmatch(r"\s*[\w\"]+\s*", key_value[0]):
                value = ":".join(key_value[1:])
                if OPERATOR_RE.search(" " + top_level(value).strip() + " "):
                    report.error(f"{where}: map value '{value.strip()}' uses an operator; wrap it in parentheses")


def check_expressions(root, report, declared):
    skin_vars = {name.replace(".", "_") for name in declared}
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        name = local(el.tag)
        for attr, value in el.attrib.items():
            plain = local(attr)
            if attr.startswith(EXPR) or (is_b(el) and (name, plain) in EXPR_ATTRS) or (local(el.tag) in ("widget", "section") and plain == "cond"):
                check_expression(value, f"<{name} {('expr:' if attr.startswith(EXPR) else '')}{plain}>", report, skin_vars)


# --------------------------------------------------------------------- main
def main(argv):
    path = Path(argv[0]) if argv else ROOT / "inkora.xml"
    raw = path.read_bytes()
    report = Report()

    if raw.startswith(b"\xef\xbb\xbf"):
        report.error("the file starts with a byte order mark; Blogger refuses it")
    if len(raw) > MAX_BYTES:
        report.error(f"the file is {len(raw):,} bytes; Blogger refuses themes over 2,000,000 bytes")
    text = raw.decode("utf-8")

    try:
        root, parents = parse_with_parents(text)
    except ET.ParseError as exc:
        print(f"ERROR: not well-formed XML: {exc}")
        return 1

    if root.get(B + "layoutsVersion") != "3":
        report.warn("b:layoutsVersion='3' is expected")
    if root.get(B + "defaultwidgetversion") != "2":
        report.warn("b:defaultwidgetversion='2' is expected")

    declared = check_skin(root, report)
    check_layout(root, parents, report)
    check_tags(root, parents, report)
    check_includes(root, parents, report)
    check_expressions(root, report, declared)

    if path.resolve() == (ROOT / "inkora.xml").resolve():
        import build
        if build.build(text) != text:
            report.error("inkora.xml is out of date with assets/; run python3 tools/build.py")

    for w in report.warnings:
        print(f"warning: {w}")
    for e in report.errors:
        print(f"ERROR: {e}")
    widgets = sum(1 for el in root.iter() if is_b(el, "widget"))
    sections = sum(1 for el in root.iter() if is_b(el, "section"))
    print(f"{path.name}: {len(raw):,} bytes, {sections} sections, {widgets} widgets, "
          f"{len(declared)} skin variables — {len(report.errors)} error(s), {len(report.warnings)} warning(s)")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
