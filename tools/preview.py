#!/usr/bin/env python3
"""Generate a static design preview of INKORA in documentation/preview/.

    python3 tools/preview.py
    python3 -m http.server 8080 --directory documentation/preview
    # open http://localhost:8080/

Blogger themes only render on Blogger, so this preview reproduces the HTML the
theme produces, filled with sample articles, and uses the real stylesheet
(with the Theme Designer defaults filled in) and the real script. Use it to
work on the design, test responsiveness, dark mode and keyboard navigation,
and to take the README screenshots. Topic sections and related posts read
mock feeds written next to the pages.

It is a design tool, not a second implementation: inkora.xml is the theme.
"""
import html
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "documentation" / "preview"
THEME = (ROOT / "inkora.xml").read_text(encoding="utf-8")
CSS = (ROOT / "assets" / "css" / "inkora.css").read_text(encoding="utf-8")
HEAD_JS = (ROOT / "assets" / "js" / "inkora-head.js").read_text(encoding="utf-8")
BLOG = "INKORA"
TAGLINE = "A beautiful space for ideas."


# ------------------------------------------------------------------ stylesheet
def resolve_css(css):
    values = {}
    for attrs in re.findall(r"<Variable\b([^>]*)/>", css):
        a = dict(re.findall(r'([\w.]+)="([^"]*)"', attrs))
        values[a["name"]] = a.get("value", a["default"])

    def font_parts(value):
        m = re.match(r"(?:(normal|italic)\s+)?(?:(\d{3}|bold|normal)\s+)?(\d+(?:\.\d+)?(?:px|em))\s+(.*)", value)
        return {"size": m.group(3), "family": m.group(4)} if m else {"size": "16px", "family": value}

    def sub(m):
        ref = m.group(1)
        if ref in values:
            return values[ref]
        base, suffix = ref.rsplit(".", 1)
        return font_parts(values[base])[suffix]

    body = re.sub(r"/\*\s*<Variable.*?\*/", "", css, flags=re.S)
    body = re.sub(r"<Group.*?</Group>", "", body, flags=re.S)
    return re.sub(r"\$\(([^)]+)\)", sub, body)


# ------------------------------------------------------------------ icons
ICONS = {}
for name, markup in re.findall(r"<b:case value='([\w-]+)'/>(<(?:g|path)\b.*?)(?=\n\s*<b:case|\n\s*</b:switch>)", THEME, re.S):
    ICONS[name] = markup.strip()


def icon(name):
    return f"<svg aria-hidden='true' class='ink-icon ink-icon--{name}' focusable='false' viewBox='0 0 24 24'>{ICONS[name]}</svg>"


# ------------------------------------------------------------------ artwork
PALETTES = [
    ("#e9e4da", "#1c1c1c", "#a4261d"), ("#dfe6e2", "#24343a", "#c9a227"), ("#ece7e1", "#3b3030", "#7a8f86"),
    ("#e3e5ea", "#1f2a44", "#e07a5f"), ("#efe9df", "#5b4636", "#2f5d62"), ("#e6e1ea", "#30243d", "#d9a441"),
    ("#e2e8e4", "#203029", "#b5523b"), ("#ebe6dc", "#2b2b2b", "#6c7a89"),
]


def artwork(i):
    bg, ink, accent = PALETTES[i % len(PALETTES)]
    shapes = [
        f"<circle cx='880' cy='260' r='300' fill='{accent}' opacity='.9'/><rect x='120' y='420' width='620' height='26' fill='{ink}'/><rect x='120' y='480' width='420' height='26' fill='{ink}' opacity='.5'/>",
        f"<path d='M0 640 C 300 420 600 760 1200 420 L1200 800 L0 800Z' fill='{ink}'/><circle cx='300' cy='260' r='130' fill='{accent}'/>",
        f"<rect x='160' y='140' width='420' height='520' fill='{ink}'/><rect x='640' y='240' width='400' height='420' fill='{accent}' opacity='.85'/>",
        f"<circle cx='600' cy='400' r='280' fill='none' stroke='{ink}' stroke-width='40'/><circle cx='600' cy='400' r='120' fill='{accent}'/>",
        f"<path d='M0 520 L400 260 L700 480 L1200 180 L1200 800 L0 800Z' fill='{ink}'/><circle cx='980' cy='170' r='70' fill='{accent}'/>",
        f"<rect x='0' y='0' width='600' height='800' fill='{ink}'/><circle cx='600' cy='400' r='220' fill='{accent}'/>",
        f"<path d='M140 660 Q 600 40 1060 660' fill='none' stroke='{ink}' stroke-width='48'/><rect x='520' y='560' width='160' height='160' fill='{accent}'/>",
        f"<rect x='220' y='180' width='760' height='440' rx='8' fill='{ink}'/><rect x='300' y='260' width='600' height='40' fill='{bg}'/><rect x='300' y='340' width='380' height='24' fill='{accent}'/>",
    ]
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1200 800' width='1200' height='800'>"
            f"<rect width='1200' height='800' fill='{bg}'/>{shapes[i % len(shapes)]}</svg>")


# ------------------------------------------------------------------ sample content
POSTS = [
    dict(title="The quiet craft of writing for the web", label="Ideas", author="Amara Okafor", date="Dec 18, 2026", iso="2026-12-18T09:00:00Z", img=0,
         excerpt="Good writing online is less about clever tricks and more about respect: for the reader's time, for the subject, and for the long life a published page can have."),
    dict(title="What a decade of remote work taught us about focus", label="Culture", author="Daniel Mensah", date="Dec 15, 2026", iso="2026-12-15T09:00:00Z", img=1,
         excerpt="Ten years after the great experiment began, the teams that thrived were the ones that protected deep work and wrote things down."),
    dict(title="Designing calm interfaces in a noisy world", label="Design", author="Lena Fischer", date="Dec 12, 2026", iso="2026-12-12T09:00:00Z", img=2,
         excerpt="Calm design is not minimalism for its own sake. It is a set of choices that put the person, not the product, at the centre."),
    dict(title="Notes on building small, durable software", label="Technology", author="Amara Okafor", date="Dec 9, 2026", iso="2026-12-09T09:00:00Z", img=3,
         excerpt="The tools that last are often the ones that do one thing, explain themselves clearly, and ask very little of the people who maintain them."),
    dict(title="Why the best cities are built for walking", label="Culture", author="Daniel Mensah", date="Dec 5, 2026", iso="2026-12-05T09:00:00Z", img=4,
         excerpt="From Kampala to Copenhagen, the streets people love share a few simple traits: shade, short blocks and a reason to stay."),
    dict(title="Color, contrast and the ethics of attention", label="Design", author="Lena Fischer", date="Dec 1, 2026", iso="2026-12-01T09:00:00Z", img=None,
         excerpt="Every bright badge and red dot competes for a little piece of someone's day. Designers can choose to ask for less, and to make that request legible."),
    dict(title="The return of the personal website", label="Technology", author="Amara Okafor", date="Nov 27, 2026", iso="2026-11-27T09:00:00Z", img=5,
         excerpt="Tired of feeds that change their rules, writers are coming home to pages they own, with addresses that will still work in twenty years."),
    dict(title="A field guide to reading more deeply", label="Ideas", author="Daniel Mensah", date="Nov 22, 2026", iso="2026-11-22T09:00:00Z", img=6,
         excerpt="Slow down, write in the margins, and return to the books that changed you. A practical guide to reading for understanding."),
    dict(title="Inside the studio: how a small newsroom ships every day", label="Culture", author="Lena Fischer", date="Nov 18, 2026", iso="2026-11-18T09:00:00Z", img=7,
         excerpt="A look at the routines, checklists and editorial habits that let a team of five publish thoughtful work every single day."),
]


def slug(title):
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def post_url(p):
    return "post.html"


def img_url(i):
    return f"images/cover-{i + 1}.svg"


def card(p, heading="h2", small=False):
    cls = "ink-card" if p["img"] is not None else "ink-card ink-card--text"
    if small:
        cls += " ink-card--small"
    media = ""
    if p["img"] is not None:
        media = (f"<a aria-hidden='true' class='ink-card__media' href='{post_url(p)}' tabindex='-1'>"
                 f"<img alt='' decoding='async' height='427' loading='lazy' src='{img_url(p['img'])}' width='640'/></a>")
    excerpt = "" if small else f"<p class='ink-card__excerpt'>{html.escape(p['excerpt'])}</p>"
    return (f"<article class='{cls}'>{media}<a class='ink-kicker' href='label.html'>{p['label']}</a>"
            f"<{heading} class='ink-card__title'><a href='{post_url(p)}'>{html.escape(p['title'])}</a></{heading}>{excerpt}"
            f"<div class='ink-meta'><span class='ink-meta__author'>{p['author']}</span><time datetime='{p['iso']}'>{p['date']}</time></div></article>")


def search_form(fid, value=""):
    return (f"<form action='search.html' class='ink-search-form' method='get' role='search'>"
            f"<label class='ink-sr-only' for='ink-q-{fid}'>Search this site</label>"
            f"<input autocomplete='off' class='ink-search-form__input' id='ink-q-{fid}' name='q' placeholder='Search articles…' required='required' type='search' value='{html.escape(value)}'/>"
            f"<button class='ink-btn ink-btn--solid' type='submit'>{icon('search')}<span class='ink-sr-only'>Search</span></button></form>")


def share():
    url = "https://inkora.blogspot.com/2026/12/quiet-craft.html"
    links = [("facebook", "Share on Facebook"), ("x", "Share on X"), ("linkedin", "Share on LinkedIn"), ("whatsapp", "Share on WhatsApp")]
    out = "<div class='ink-share'><span class='ink-share__label'>Share</span>"
    for name, label in links:
        out += f"<a aria-label='{label}' class='ink-icon-btn' href='#' rel='noopener noreferrer' target='_blank'>{icon(name)}</a>"
    out += f"<a aria-label='Share by email' class='ink-icon-btn' data-ink-mailto='' href='mailto:?subject=Hello'>{icon('mail')}</a>"
    out += f"<button aria-label='Copy link' class='ink-icon-btn ink-share__copy' data-url='{url}' hidden='hidden' type='button'>{icon('link')}</button>"
    out += f"<button aria-label='More sharing options' class='ink-icon-btn ink-share__native' data-title='Post' data-url='{url}' hidden='hidden' type='button'>{icon('share')}</button></div>"
    return out


def date_meta(p):
    return f"<div class='ink-meta'><time datetime='{p['iso']}'>{p['date']}</time></div>"


def sidebar(extra=""):
    popular = "".join(
        f"<li class='ink-popular__item'>"
        + (f"<a aria-hidden='true' class='ink-popular__thumb' href='post.html' tabindex='-1'><img alt='' src='{img_url(p['img'])}' width='640' height='427'/></a>" if i == 0 else "")
        + f"<div><h3 class='ink-popular__title'><a href='post.html'>{html.escape(p['title'])}</a></h3>{date_meta(p)}</div></li>"
        for i, p in enumerate([POSTS[2], POSTS[0], POSTS[4], POSTS[6], POSTS[1]]))
    tags = "".join(f"<li><a class='ink-tag' href='label.html'>{n}<span class='ink-tag__count'>{c}</span></a></li>"
                   for n, c in [("Culture", 14), ("Design", 11), ("Ideas", 9), ("Technology", 8), ("Travel", 5), ("Interviews", 3)])
    return f"""
<aside aria-label='Sidebar' class='ink-sidebar'><div class='ink-gadgets section' id='ink-sidebar'>
  <div class='widget Profile' id='Profile1'><h2 class='ink-widget-title'>About</h2>
    <div class='ink-profile'><div class='ink-profile__head'><span class='ink-avatar ink-avatar--lg'>{icon('user')}</span>
      <div><p class='ink-profile__name'>The INKORA Review</p></div></div>
      <p class='ink-profile__bio'>Essays, reporting and notes on technology, design and the way we live. Published every week.</p>
      <a class='ink-profile__link' href='#'>View full profile{icon('arrow-right')}</a></div></div>
  <div class='widget PopularPosts' id='PopularPosts1'><h2 class='ink-widget-title'>Most read</h2><ol class='ink-popular'>{popular}</ol></div>
  <div class='widget Label' id='Label1'><h2 class='ink-widget-title'>Topics</h2><ul class='ink-tags'>{tags}</ul></div>
  <div class='widget BlogArchive' id='BlogArchive1'><h2>Archive</h2><div class='widget-content'><select aria-label='Archive'><option>Select month</option><option>December 2026 (6)</option><option>November 2026 (9)</option></select></div></div>
{extra}
</div></aside>"""


def page(title, body_class, main, hero="", topics="", progress=False, extra_head="", tagline=TAGLINE, sidebar_extra="", top="", bottom="", announcement="", footer_extra=""):
    nav_items = [("Home", "index.html"), ("Technology", "label.html"), ("Culture", "label.html"), ("Design", "label.html"), ("Ideas", "label.html"), ("About", "post.html")]
    current = " class='is-current'"
    nav = "".join(f"<li{current if t == 'Home' and 'ink-home' in body_class else ''}><a href='{u}'>{t}</a></li>" for t, u in nav_items)
    brand_tag = "h1" if "ink-home" in body_class else "p"
    social = "".join(f"<li><a class='ink-link-external' href='#'>{icon(n)}<span>{t}</span></a></li>"
                     for n, t in [("x", "X"), ("instagram", "Instagram"), ("linkedin", "LinkedIn"), ("youtube", "YouTube")])
    social += f"<li><a href='#'>{icon('rss')}<span>RSS feed</span></a></li>"
    config = {"relatedCount": 3, "wordsPerMinute": 220, "i18n": {"minRead": "min read"}}
    return f"""<!DOCTYPE html>
<html class='no-js' data-scheme='auto' dir='ltr' lang='en'>
<head>
<meta charset='utf-8'/>
<meta content='width=device-width, initial-scale=1' name='viewport'/>
<meta content='#ffffff' name='theme-color'/>
<title>{html.escape(title)}</title>
<link href='https://fonts.googleapis.com' rel='preconnect'/>
<link crossorigin='anonymous' href='https://fonts.gstatic.com' rel='preconnect'/>
<link href='https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Newsreader:ital,opsz,wght@0,6..72,400..700;1,6..72,400..600&amp;display=swap' rel='stylesheet'/>
<script>{HEAD_JS}</script>
<link href='inkora.preview.css' rel='stylesheet'/>
{extra_head}
</head>
<body class='{body_class} ink-sticky'>
<div class='ink-shell'>
<a class='ink-skip' href='#ink-main'>Skip to main content</a>
{announcement}
{"<div aria-hidden='true' class='ink-progress'></div>" if progress else ""}
<header class='ink-header' role='banner'>
  <div class='ink-container ink-header__bar'>
    <button aria-controls='ink-nav' aria-expanded='false' aria-label='Open menu' class='ink-icon-btn ink-menu-toggle' type='button'>{icon('menu')}</button>
    <div class='ink-header__brand'><div class='ink-brand-section section' id='ink-header'><div class='widget Header' id='Header1'>
      <div class='ink-brand'><{brand_tag} class='ink-brand__title'><a href='index.html' rel='home'><span class='ink-brand__text'>{BLOG}</span></a></{brand_tag}>
      <p class='ink-brand__tagline'>{tagline}</p></div></div></div></div>
    <nav aria-label='Main' class='ink-nav' id='ink-nav'>
      <div class='ink-nav__head'><span class='ink-nav__label'>Menu</span><button aria-label='Close menu' class='ink-icon-btn ink-nav__close' type='button'>{icon('close')}</button></div>
      <div class='section' id='ink-navigation'><div class='widget PageList' id='PageList1'><ul class='ink-nav__list'>{nav}</ul></div></div>
      {search_form('nav')}
    </nav>
    <div class='ink-header__actions'>
      <button aria-controls='ink-search-panel' aria-expanded='false' aria-label='Search' class='ink-icon-btn ink-search-toggle' type='button'>{icon('search')}</button>
      <button aria-label='Switch to dark mode' aria-pressed='false' class='ink-icon-btn ink-theme-toggle' type='button'>{icon('moon')}{icon('sun')}</button>
    </div>
  </div>
  <div class='ink-search-panel' hidden='hidden' id='ink-search-panel'><div class='ink-container'>{search_form('panel')}</div></div>
</header>
<div aria-hidden='true' class='ink-backdrop'></div>
<main class='ink-main' id='ink-main' tabindex='-1'>
{top}
{hero}
  <div class='ink-container'><div class='ink-layout ink-layout--sidebar'>
    <div class='ink-primary'><div class='ink-posts-section ink-gadgets section' id='ink-main-section'><div class='widget Blog' id='Blog1'>{main}</div></div></div>
    {sidebar(sidebar_extra)}
  </div></div>
  {topics}
</main>
{bottom}
<footer class='ink-footer' role='contentinfo'><div class='ink-container'>
  <div class='ink-footer__grid'>
    <div class='ink-footer__intro'><a class='ink-footer__brand' href='index.html'>{BLOG}</a>
      <div class='ink-footer__about'><div class='ink-gadgets section' id='ink-footer-about'><div class='widget HTML'><div class='widget-content'>{TAGLINE} Essays, reporting and notes on technology, design and the way we live.</div></div></div></div></div>
    <div class='ink-footer__cols'><div class='ink-gadgets section' id='ink-footer-links'>
      <div class='widget LinkList' id='LinkList1'><h2 class='ink-widget-title'>Explore</h2><ul class='ink-links'><li><a href='index.html'><span>Home</span></a></li><li><a href='search.html'><span>All articles</span></a></li><li><a href='post.html'><span>About</span></a></li><li><a href='#'><span>Contact</span></a></li></ul></div>
      <div class='widget LinkList' id='LinkList2'><h2 class='ink-widget-title'>Follow</h2><ul class='ink-links'>{social}</ul></div>
      {footer_extra}
    </div></div>
  </div>
  <div class='ink-footer__bottom'>
    <div class='section' id='ink-footer-bottom'><div class='widget HTML' id='HTML901'><p class='ink-footer__copy'>© <span data-ink-year=''></span> {BLOG}</p></div></div>
    <div class='section'><div class='widget Attribution'><div class='widget-content'><div class='blogger'><a href='#' rel='nofollow'>Powered by Blogger</a></div></div></div></div>
    <p class='ink-footer__credit'>Theme: <a href='https://github.com/katulubapaul/BloggerTemplate'>INKORA</a></p>
  </div>
</div></footer>
</div>
<script id='ink-config' type='application/json'>{json.dumps(config)}</script>
<script src='inkora.js'></script>
</body>
</html>
"""


def pager(newer=False, home=False):
    out = "<nav aria-label='Pagination' class='ink-pager'>"
    if newer:
        out += f"<a class='ink-btn ink-pager__newer' href='index.html' rel='prev'>{icon('arrow-left')}<span>Newer articles</span></a>"
    if home:
        out += "<a class='ink-pager__home' href='index.html'>Home</a>"
    out += f"<a class='ink-btn ink-pager__older' href='label.html' rel='next'><span>Older articles</span>{icon('arrow-right')}</a></nav>"
    return out


def home():
    p = POSTS[0]
    hero = f"""<div class='ink-container ink-hero-wrap'><div class='ink-hero-section section' id='ink-hero'><div class='widget FeaturedPost' id='FeaturedPost1'>
<article class='ink-hero'><a aria-hidden='true' class='ink-hero__media' href='post.html' tabindex='-1'><img alt='' fetchpriority='high' height='750' src='{img_url(p['img'])}' width='1200'/></a>
<div class='ink-hero__body'><a class='ink-kicker' href='label.html'>{p['label']}</a><h2 class='ink-hero__title'><a href='post.html'>{p['title']}</a></h2>
<p class='ink-hero__excerpt'>{p['excerpt']}</p><div class='ink-meta'><span class='ink-meta__author'>{p['author']}</span><time datetime='{p['iso']}'>{p['date']}</time></div></div></article>
</div></div></div>"""
    grid = "".join(card(x, heading="h3") for x in POSTS[1:7])
    main = f"<div class='ink-section-title ink-latest-title'><h2 class='ink-section-title__text'>Latest</h2></div><div class='ink-posts'><div class='ink-grid'>{grid}</div></div>{pager()}"
    topics = "<div class='ink-container ink-topics-wrap'><div class='section' id='ink-home-sections'><div class='widget LinkList' id='LinkList3'><div class='ink-topics'>"
    skeleton = "<div aria-hidden='true' class='ink-card ink-skeleton'><div class='ink-card__media'></div><div class='ink-skeleton__line ink-skeleton__line--title'></div><div class='ink-skeleton__line'></div><div class='ink-skeleton__line ink-skeleton__line--short'></div></div>"
    for name in ["Technology", "Culture", "Ideas"]:
        topics += (f"<section class='ink-topic' data-ink-label='{name}' data-ink-max='4' data-ink-url='/search/label/{name}'>"
                   f"<div class='ink-section-title'><h2 class='ink-section-title__text'><a href='label.html'>{name}</a></h2>"
                   f"<a class='ink-section-title__more' href='label.html'>View all{icon('arrow-right')}</a></div>"
                   f"<div class='ink-grid ink-grid--4 ink-topic__grid'>{skeleton * 4}</div></section>")
    topics += "</div></div></div></div>"
    return page(f"{BLOG}", "ink-home ink-list", main, hero=hero, topics=topics)


ARTICLE_BODY = """
<p>There is a particular pleasure in a page that simply works. It loads quickly, it reads clearly, and it asks nothing of you except attention. For most of the web's history, that pleasure has been rarer than it should be.</p>
<p>Writing for the web is a craft, and like any craft it rewards patience. The tools change every few years, but the fundamentals do not: say one thing at a time, choose plain words, and respect the reader's time.</p>
<h2>Start with the reader</h2>
<p>Before you write a headline, ask who will read it and what they need. A good headline makes a promise that the article keeps. A good first paragraph explains why the promise matters.</p>
<blockquote>The best interface for reading is still a well-set column of text, with generous margins and nothing competing for the eye.</blockquote>
<div class="separator" style="clear: both;"><a href="#" style="display: block; padding: 1em 0; text-align: center;"><img alt="An abstract composition in warm neutral tones" border="0" src="images/cover-3.svg" width="1200" height="800"/></a></div>
<p>Structure helps too. Headings let people scan, lists make steps easy to follow, and short paragraphs give the eye a place to rest. None of this is new, but all of it is easy to forget.</p>
<h3>A short checklist</h3>
<ul><li>Lead with the most important idea.</li><li>Use headings that describe, not tease.</li><li>Prefer one strong verb over three adverbs.</li><li>Link generously, and say where each link goes.</li></ul>
<p>Technical writers have known this for decades. When you document a command, show it exactly as it should be typed, like <code>python3 tools/build.py</code>, and explain what it does in plain language.</p>
<pre><code>// A small function, explained in one sentence:
function readingTime(words, perMinute = 220) {
  return Math.max(1, Math.round(words / perMinute));
}</code></pre>
<h2>Make it last</h2>
<p>Pages outlive the platforms they are written on. Use clear addresses, keep images light, and write as if someone will find the page ten years from now. They often do.</p>
<table><thead><tr><th>Habit</th><th>Why it matters</th></tr></thead><tbody><tr><td>Short paragraphs</td><td>Easier to scan on small screens</td></tr><tr><td>Descriptive links</td><td>Clear for screen reader users</td></tr><tr><td>Image text alternatives</td><td>Useful when images fail to load</td></tr></tbody></table>
<hr/>
<p>In the end, writing for the web is writing for people. Everything else is detail.</p>
"""

COMMENTS = """
<section class='comments threaded' id='comments'><h3 class='title'>Comments</h3>
<div class='comments-content'><div id='comment-holder'><div class='comment-thread toplevel-thread'><ol>
<li class='comment'><div class='avatar-image-container'></div><div class='comment-block'><div class='comment-header'><cite class='user'><a href='#'>Ruth N.</a></cite><span class='datetime'><a href='#'>December 19, 2026 at 8:14 AM</a></span></div>
<p class='comment-content'>Lovely piece. The checklist is going on the wall above my desk.</p><span class='comment-actions'><a href='#'>Reply</a></span></div>
<div class='comment-replies'><div class='comment-thread inline-thread'><ol><li class='comment'><div class='avatar-image-container'></div><div class='comment-block'><div class='comment-header'><cite class='user blog-author'><a href='#'>Amara Okafor</a></cite><span class='datetime'><a href='#'>December 19, 2026 at 9:02 AM</a></span></div>
<p class='comment-content'>Thank you, Ruth. That is exactly where mine lives too.</p></div></li></ol></div></div></li>
</ol></div></div></div>
<p class='comment-footer'><div class='comment-form'><h4 id='comment-post-message'>Post a comment</h4><iframe class='blogger-comment-from-post' height='90' id='comment-editor' title='Comment form' src='about:blank'></iframe></div></p>
</section>"""


def post():
    p = POSTS[0]
    main = f"""
<article class='ink-article ink-post' id='post-1'>
  <header class='ink-article__header'>
    <nav aria-label='Breadcrumb' class='ink-breadcrumb'><ol><li><a href='index.html'>Home</a></li><li><a href='label.html'>{p['label']}</a></li></ol></nav>
    <h1 class='ink-article__title'>{p['title']}</h1>
    <p class='ink-article__deck'>Good writing online is less about clever tricks and more about respect: for the reader's time, for the subject, and for the long life of a page.</p>
    <div class='ink-byline'><div class='ink-byline__who'><span class='ink-avatar'>{icon('user')}</span><div>
      <div class='ink-meta'><span>By <a class='ink-meta__author' href='#' rel='author'>{p['author']}</a></span></div>
      <div class='ink-meta'><time datetime='{p['iso']}'>{p['date']}</time><span data-ink-readtime=''></span></div></div></div>{share()}</div>
  </header>
  <div class='ink-prose post-body entry-content' id='post-body-1'>{ARTICLE_BODY}</div>
  <footer class='ink-article__footer'>
    <ul aria-label='Topics' class='ink-article__tags'><li><a class='ink-tag' href='label.html' rel='tag'>Ideas</a></li><li><a class='ink-tag' href='label.html' rel='tag'>Writing</a></li><li><a class='ink-tag' href='label.html' rel='tag'>Web</a></li></ul>
    <div class='ink-article__share'><p class='ink-article__share-text'>Enjoyed this article? Pass it on.</p>{share()}</div>
  </footer>
  <aside aria-label='About the author' class='ink-author'><span class='ink-avatar ink-avatar--lg'>{icon('user')}</span><div>
    <p class='ink-author__eyebrow'>Written by</p><p class='ink-author__name'>{p['author']}</p>
    <p class='ink-author__bio'>Amara writes about language, technology and the craft of publishing. She edits the INKORA Review from Kampala.</p>
    <a class='ink-author__link' href='#' rel='author'>View profile{icon('arrow-right')}</a></div></aside>
  <nav aria-label='More articles' class='ink-post-nav'>
    <a class='ink-post-nav__newer' href='post.html' rel='prev'><span class='ink-post-nav__dir'>{icon('arrow-left')}Newer</span><span class='ink-post-nav__title'>Read the next article</span></a>
    <a class='ink-post-nav__older' href='post.html' rel='next'><span class='ink-post-nav__dir'>Older{icon('arrow-right')}</span><span class='ink-post-nav__title'>Read the previous article</span></a>
  </nav>
  <section aria-labelledby='ink-related-title' class='ink-related' data-ink-max='3' data-ink-post='1' hidden='hidden' id='ink-related'>
    <div class='ink-section-title'><h2 class='ink-section-title__text' id='ink-related-title'>Keep reading</h2></div>
    <div class='ink-grid ink-grid--3 ink-related__grid'></div>
    <span class='ink-related__label' data-label='Ideas' hidden='hidden'></span>
  </section>
</article>
<div class='ink-comments'>{COMMENTS}</div>"""
    return page(f"{p['title']} – {BLOG}", "ink-item ink-is-post", main, progress=True)


def label():
    grid = "".join(card(x) for x in [POSTS[1], POSTS[4], POSTS[8], POSTS[5]])
    main = (f"<header class='ink-page-header'><span class='ink-kicker'>Topic</span><h1 class='ink-page-header__title'>Culture</h1></header>"
            f"<div class='ink-posts'><div class='ink-grid'>{grid}</div></div>{pager(newer=True, home=True)}")
    return page(f"Culture – {BLOG}", "ink-list ink-search ink-label", main)


def search():
    grid = "".join(card(x) for x in [POSTS[0], POSTS[7]])
    main = (f"<header class='ink-page-header'><span class='ink-kicker'>Search results</span><h1 class='ink-page-header__title'>“reading”</h1>{search_form('results', 'reading')}</header>"
            f"<div class='ink-posts'><div class='ink-grid'>{grid}</div></div>")
    return page(f"Search: reading – {BLOG}", "ink-list ink-search", main)


def search_empty():
    main = (f"<header class='ink-page-header'><span class='ink-kicker'>Search results</span><h1 class='ink-page-header__title'>“xylophone”</h1>{search_form('results', 'xylophone')}</header>"
            "<div class='ink-empty'><h2 class='ink-empty__title'>Nothing matched your search</h2><p>Try other words, or browse the latest articles.</p>"
            "<a class='ink-btn' href='index.html'>Back to the homepage</a></div>")
    return page(f"Search: xylophone – {BLOG}", "ink-list ink-search", main)


def error():
    main = (f"<section aria-labelledby='ink-error-title' class='ink-error-page'><p aria-hidden='true' class='ink-error-page__code'>404</p>"
            f"<h1 class='ink-error-page__title' id='ink-error-title'>This page could not be found</h1>"
            f"<div class='ink-error-page__text'>Sorry, the page you were looking for in this blog does not exist.</div>{search_form('error')}"
            f"<div class='ink-error-page__actions'><a class='ink-btn ink-btn--solid' href='index.html'>Go to the homepage</a></div></section>")
    return page(f"Page not found – {BLOG}", "ink-error", main)


def feed(posts):
    entries = []
    for i, p in enumerate(posts):
        e = {"id": {"$t": f"tag:blogger.com,1999:blog-1.post-{100 + i}"}, "published": {"$t": p["iso"].replace("Z", ".000Z")},
             "title": {"$t": p["title"]}, "summary": {"$t": p["excerpt"]}, "category": [{"term": p["label"]}],
             "author": [{"name": {"$t": p["author"]}}],
             "link": [{"rel": "alternate", "type": "text/html", "href": "post.html"}]}
        if p["img"] is not None:
            e["media$thumbnail"] = {"url": img_url(p["img"]), "width": "72", "height": "72"}
        entries.append(e)
    return json.dumps({"feed": {"entry": entries}})


# Gadgets kept from a previous theme render with Blogger's default markup.
LEGACY_GADGETS = """
<div class='widget Text' id='Text1'><h2 class='title'>Hi, this is my blog / the place where I write</h2><div class='widget-content'>Notes, lessons and book reviews.</div></div>
<div class='widget ReportAbuse' id='ReportAbuse1'><h3 class='title'><a class='report_abuse' href='#'>Report Abuse</a></h3></div>
<div class='widget BlogSearch' id='BlogSearch1'><h3 class='title'>Search This Blog</h3><div class='widget-content'><div id='BlogSearch1_form'><form action='search.html'><table class='gsc-search-box'><tbody><tr><td class='gsc-input'><input autocomplete='off' class='gsc-input' name='q' size='10' title='search' type='text' value=''/></td><td class='gsc-search-button'><input class='gsc-search-button' title='search' type='submit' value='Search'/></td></tr></tbody></table></form></div></div></div>
<div class='widget Image' id='Image1'><h2>About me</h2><div class='widget-content'><img alt='' height='200' src='images/cover-6.svg' width='300'/><br/><span class='caption'>Hi there, I write about ICT, books and lessons.</span></div></div>
<div class='widget LinkList' id='LinkList9'><h2>Labels</h2><div class='widget-content'><ul><li><a href='#'>Home</a></li><li><a href='#'>Book Reviews</a></li><li><a href='#'>Lessons</a></li></ul></div></div>
<div class='widget PopularPosts' id='PopularPosts2'><h2>Popular Posts</h2><div class='widget-content popular-posts'><ul><li><div class='item-thumbnail-only'><div class='item-thumbnail'><a href='#'><img alt='Why the best cities are built for walking' src='images/cover-2.svg'/></a></div><div class='item-title'><a href='#'>Why the best cities are built for walking</a></div></div></li><li></li></ul></div></div>
<div class='widget BlogArchive' id='BlogArchive2'><h2>Archive</h2><div class='widget-content'><ul class='flat'><li class='archivedate'><a class='post-count-link' href='#'>February 2025</a><span class='post-count'>1</span></li></ul></div></div>
"""


def existing_blog():
    tagline = ("Hi there, I am Katuluba Paul and this is my personal blog where I share some of my interests, "
               "knowledge, lessons, the books I love and more others. I wish you enjoy")
    hero = f"""<div class='ink-container ink-hero-wrap'><div class='ink-hero-section section' id='ink-hero'><div class='widget FeaturedPost' id='FeaturedPost1'>
<article class='ink-hero'><a aria-hidden='true' class='ink-hero__media' href='post.html' tabindex='-1'><img alt='' height='750' src='{img_url(3)}' width='1200'/></a>
<div class='ink-hero__body'><a class='ink-kicker' href='label.html'>Personal</a><h2 class='ink-hero__title'><a href='post.html'>HOW I FELL INTO A TRAP OF CHASING PROFESSIONALISM RATHER THAN MONEY.</a></h2>
<p class='ink-hero__excerpt'>At the beginning of my ordinary level, I got a chance to interact with better minds.</p><div class='ink-meta'><span class='ink-meta__author'>Katuluba Paul</span><time>Feb 3, 2025</time></div></div></article>
</div></div></div>"""
    main = "</div>" + LEGACY_GADGETS + "<div class='widget Blog' hidden=''>"
    return page(f"{BLOG}", "ink-home ink-list", main, hero=hero, tagline=tagline)


# Blogger's own markup for each standard gadget (what a gadget looks like when the theme does not replace it).
G = {
 "Text": "<div class='widget Text' id='Text1'><h3 class='title'>Text</h3><div class='widget-content'>Short notes on <b>writing</b>, posted every week. <a href='#'>Read the archive</a>.</div></div>",
 "HTML": "<div class='widget HTML' id='HTML5'><h3 class='title'>HTML/JavaScript</h3><div class='widget-content'><p>Any HTML the owner pastes, such as a newsletter form or an embed.</p><p><a href='#'>A plain link</a></p></div></div>",
 "Image": "<div class='widget Image' id='Image1'><h3 class='title'>Image</h3><div class='widget-content'><a class='ink-image' href='#'><img alt='An image gadget with a caption and a link.' height='800' src='images/cover-5.svg' width='1200'/></a><p class='caption'>An image gadget with a caption and a link.</p></div></div>",
 "BlogSearch": "<div class='widget BlogSearch' id='BlogSearch1'><h3 class='title'>Search This Blog</h3><div class='widget-content' role='search'><form action='search.html' target='_top'><div class='search-input'><input aria-label='Search this blog' autocomplete='off' name='q' placeholder='Search this blog' value=''/></div><input class='search-action' type='submit' value='Search'/></form></div></div>",
 "BlogSearchOld": "<div class='widget BlogSearch' id='BlogSearch2'><h2 class='title'>Search (classic)</h2><div class='widget-content'><div id='BlogSearch2_form'><form action='search.html'><table class='gsc-search-box'><tbody><tr><td class='gsc-input'><input autocomplete='off' class='gsc-input' name='q' size='10' title='search' type='text' value=''/></td><td class='gsc-search-button'><input class='gsc-search-button' title='search' type='submit' value='Search'/></td></tr></tbody></table></form></div></div></div>",
 "PopularPosts": "<div class='widget PopularPosts' id='PopularPosts3'><h3 class='title'>Popular Posts (Blogger markup)</h3><div class='widget-content popular-posts'><ul><li><div class='item-content'><div class='item-thumbnail'><a href='#'><img alt='Why the best cities are built for walking' src='images/cover-2.svg'/></a></div><div class='item-title'><a href='#'>Why the best cities are built for walking</a></div><div class='item-snippet'>From Kampala to Copenhagen, the streets people love share a few traits.</div></div></li><li><div class='item-content'><div class='item-title'><a href='#'>Notes on building small, durable software</a></div></div></li></ul></div></div>",
 "Label": "<div class='widget Label' id='Label2'><h3 class='title'>Labels (list)</h3><div class='widget-content list-label-widget-content'><ul class='ink-label-list'><li><a class='ink-label-list__link' href='#'><span>Book Reviews</span><span class='ink-tag__count'>4</span></a></li><li><a class='ink-label-list__link' href='#'><span>Lessons</span><span class='ink-tag__count'>2</span></a></li><li><a class='ink-label-list__link' aria-current='page' href='#'><span>Personal</span><span class='ink-tag__count'>1</span></a></li></ul></div></div>",
 "LabelCloud": "<div class='widget Label' id='Label3'><h3 class='title'>Labels (Blogger cloud)</h3><div class='widget-content cloud-label-widget-content'><span class='label-size label-size-5'><a class='label-name' href='#'>Ideas</a><span class='label-count'>9</span></span><span class='label-size label-size-3'><a class='label-name' href='#'>Travel</a><span class='label-count'>3</span></span></div></div>",
 "LinkList": "<div class='widget LinkList' id='LinkList5'><h2 class='ink-widget-title'>Link List</h2><ul class='ink-links'><li><a href='#'><span>Reading list</span></a></li><li><a class='ink-link-external' href='#'><span>Portfolio</span></a></li></ul></div>",
 "TextList": "<div class='widget TextList' id='TextList1'><h3 class='title'>List</h3><div class='widget-content'><ul><li>The Left Hand of Darkness</li><li>Piranesi</li><li>A Psalm for the Wild-Built</li></ul></div></div>",
 "BlogArchiveH": "<div class='widget BlogArchive' id='BlogArchive2'><h3 class='title'>Blog Archive (hierarchy)</h3><div class='widget-content'><div class='BlogArchive' id='ArchiveList'><ul class='hierarchy'><li class='archivedate expanded'><a class='toggle' href='#'><span class='zippy toggle-open'>▼&#160;</span></a><a class='post-count-link' href='#'>2026</a><span class='post-count' dir='ltr'>(14)</span><ul class='hierarchy'><li class='archivedate'><a class='post-count-link' href='#'>December</a><span class='post-count' dir='ltr'>(6)</span></li></ul></li></ul></div></div></div>",
 "Profile": "<div class='widget Profile' id='Profile2'><h3 class='title'>Contributors (team)</h3><div class='widget-content team'><ul><li><div class='team-member'><a class='profile-link g-profile' href='#'><div class='default-avatar-wrapper'></div><span class='profile-name'>Amara Okafor</span></a></div></li><li><div class='team-member'><a class='profile-link g-profile' href='#'><div class='default-avatar-wrapper'></div><span class='profile-name'>Daniel Mensah</span></a></div></li></ul></div></div>",
 "FeaturedPost": "",
 "ContactForm": "<div class='widget ContactForm' id='ContactForm1'><h3 class='title'>Contact Form</h3><div class='contact-form-widget'><div class='form'><form name='contact-form'><label>Name<input class='contact-form-name' id='ContactForm1_contact-form-name' name='name' type='text' value=''/></label><label>Email *<input class='contact-form-email' id='ContactForm1_contact-form-email' name='email' type='email' value=''/></label><label>Message *<textarea class='contact-form-email-message' cols='25' id='ContactForm1_contact-form-email-message' name='email-message' rows='5'></textarea></label><input class='contact-form-button contact-form-button-submit' id='ContactForm1_contact-form-submit' type='button' value='Send'/><p class='contact-form-error-message' id='ContactForm1_contact-form-error-message'></p><p class='contact-form-success-message' id='ContactForm1_contact-form-success-message'></p></form></div></div></div>",
 "Subscribe": "<div class='widget Subscribe' id='Subscribe1'><h3 class='title'>Subscribe To</h3><div class='widget-content'><div class='subscribe-wrapper subscribe-type-POST'><div class='subscribe expanded subscribe-type-POST'><div class='top'><span class='inner'><img class='subscribe-dropdown-arrow' src='' alt=''/><img align='absmiddle' alt='' border='0' class='feed-icon' src=''/>Posts</span><div class='feed-reader-links'><a class='feed-reader-link' href='#'>Atom</a></div></div></div></div></div></div>",
 "BlogList": "<div class='widget BlogList' id='BlogList1'><h3 class='title'>My Blog List</h3><div class='widget-content'><div class='blog-list-container' id='BlogList1_container'><ul id='BlogList1_blogs'><li><div class='blog-icon'><img alt='' height='16' src='images/cover-1.svg' width='16'/></div><div class='blog-content'><div class='blog-title'><a href='#' target='_blank'>Garden Notes</a></div><div class='item-content'><span class='item-title'><a href='#'>Late tomatoes</a></span><div class='item-time'>3 hours ago</div></div></div><div style='clear: both;'></div></li></ul></div></div></div>",
 "Feed": "<div class='widget Feed' id='Feed1'><h3 class='title'>From the newsroom</h3><div class='widget-content' id='Feed1_feedItemListDisplay'><ul><li><span class='item-title'><a href='#'>A small newsroom ships every day</a></span><div class='item-date'>Dec 18, 2026</div><div class='item-author'>Lena Fischer</div></li></ul></div></div>",
 "Stats": "<div class='widget Stats' id='Stats1'><h3 class='title'>Total Pageviews</h3><div class='widget-content'><div id='Stats1_content'><span class='counter-wrapper text-counter-wrapper' id='Stats1_totalCount'>12,480</span></div></div></div>",
 "Translate": "<div class='widget Translate' id='Translate1'><h3 class='title'>Translate</h3><div id='google_translate_element'><div class='skiptranslate goog-te-gadget'><div><select class='goog-te-combo' aria-label='Language Translate Widget'><option>Select Language</option><option>Français</option></select></div>Powered by Google Translate</div></div></div>",
 "Wikipedia": "<div class='widget Wikipedia' id='Wikipedia1'><h3 class='title'>Wikipedia</h3><div class='wikipedia-search-main-container'><form class='wikipedia-search-form' id='Wikipedia1_wikipedia-search-form' name='wikipedia'><input class='wikipedia-search-input' id='Wikipedia1_wikipedia-search-input' type='search' aria-label='Search Wikipedia'/><input class='wikipedia-search-button' type='submit' value='Search'/></form></div></div>",
 "Followers": "<div class='widget Followers' id='Followers1'><h3 class='title'>Followers</h3><div class='widget-content'><div id='Followers1-wrapper'><div style='margin-right:2px;'><div><p>Blogger draws its follower box here.</p></div></div></div></div></div>",
 "ReportAbuse": "<div class='widget ReportAbuse' id='ReportAbuse1'><h3 class='title'><a class='report_abuse' href='#'>Report Abuse</a></h3></div>",
 "AdSense": "<div class='widget AdSense' id='AdSense1'><div class='widget-content'><div style='min-height:120px;display:grid;place-items:center;border:1px dashed var(--ink-border);color:var(--ink-muted);font-size:.8rem'>Ad space (AdSense)</div></div></div>",
 "BloggerButton": "<div class='widget BloggerButton' id='BloggerButton1'><div class='widget-content'><a href='#'><img alt='Powered by Blogger' height='31' src='images/cover-8.svg' width='88'/></a></div></div>",
}


def gadgets():
    order_main = ["Text", "Image", "ContactForm", "BlogList", "Feed", "AdSense"]
    order_side = ["BlogSearch", "BlogSearchOld", "PopularPosts", "Label", "LabelCloud", "TextList", "BlogArchiveH", "Profile", "Subscribe", "Stats", "Translate", "Wikipedia", "Followers", "ReportAbuse", "BloggerButton"]
    p = POSTS[3]
    featured_card = ("<div class='widget FeaturedPost' id='FeaturedPost2'><h2 class='ink-widget-title'>Featured Post (in the sidebar)</h2>" + card(p, heading="h3") + "</div>")
    grid = "".join(card(x) for x in POSTS[1:3])
    main = ("<header class='ink-page-header'><span class='ink-kicker'>Preview</span><h1 class='ink-page-header__title'>Every Blogger gadget</h1>"
            "<p class='ink-page-header__desc'>Gadgets in the main column, the sidebar, the footer, the full-width bands and the top bar, with Blogger's own markup.</p></header>"
            f"<div class='ink-posts'><div class='ink-grid'>{grid}</div></div></div>" + "".join(G[k] for k in order_main) + "<div class='widget Blog' hidden=''>")
    side = featured_card + "".join(G[k] for k in order_side)
    band = lambda inner: f"<div class='ink-band'><div class='ink-container ink-gadgets'><div class='section'>{inner}</div></div></div>"
    top = band("<div class='widget HTML' id='HTML6'><div class='widget-content'><div style='padding:24px;border-radius:var(--ink-radius);background:var(--ink-surface)'><strong>Full width: below the header.</strong> A newsletter sign-up, a banner or an ad can go here on every page.</div></div></div>").replace("ink-band'", "ink-band ink-band--top'")
    bottom = band("<div class='widget Text' id='Text3'><h3 class='title'>Full width: above the footer</h3><div class='widget-content'>A closing message, a call to action or a partner list.</div></div>").replace("ink-band'", "ink-band ink-band--bottom'")
    announcement = ("<div class='ink-announcement'><div class='ink-container'><div class='section' id='ink-announcement'>"
                    "<div class='widget Text' id='Text2'><h3 class='title'>New</h3><div class='widget-content'>The spring reading list is out. <a href='#'>Read it</a></div></div></div></div></div>")
    footer_extra = "<div class='widget TextList' id='TextList2'><h3 class='title'>Footer list</h3><div class='widget-content'><ul><li>Kampala</li><li>Remote</li></ul></div></div>"
    return page(f"Gadgets – {BLOG}", "ink-list ink-search", main, sidebar_extra=side, top=top, bottom=bottom,
                announcement=announcement, footer_extra=footer_extra)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "images").mkdir(parents=True)
    for i in range(len(PALETTES)):
        (OUT / "images" / f"cover-{i + 1}.svg").write_text(artwork(i), encoding="utf-8")
    (OUT / "inkora.preview.css").write_text(resolve_css(CSS), encoding="utf-8")
    shutil.copy(ROOT / "assets" / "js" / "inkora.js", OUT / "inkora.js")
    pages = {"index.html": home(), "post.html": post(), "label.html": label(), "search.html": search(),
             "search-empty.html": search_empty(), "404.html": error(), "existing-blog.html": existing_blog(), "gadgets.html": gadgets()}
    for name, content in pages.items():
        (OUT / name).write_text(content, encoding="utf-8")
    labelled = {"Technology": [POSTS[3], POSTS[6], POSTS[0], POSTS[2]], "Culture": [POSTS[1], POSTS[4], POSTS[8], POSTS[5]],
                "Ideas": [POSTS[7], POSTS[0], POSTS[5], POSTS[2]]}
    feeds = OUT / "feeds" / "posts" / "summary" / "-"
    feeds.mkdir(parents=True)
    for name, posts in labelled.items():
        (feeds / name).write_text(feed(posts), encoding="utf-8")
    (OUT / "README.md").write_text(
        "# INKORA design preview\n\nGenerated by `python3 tools/preview.py`. Do not edit these files by hand.\n\n"
        "Serve this folder (`python3 -m http.server 8080 --directory documentation/preview`) and open "
        "http://localhost:8080/. The topic sections and related posts read the mock feeds in `feeds/`.\n\n"
        "The preview mirrors the HTML that `inkora.xml` renders on Blogger. The theme itself is `inkora.xml`.\n",
        encoding="utf-8")
    print(f"Preview written to {OUT.relative_to(ROOT)}/ ({len(pages)} pages)")


if __name__ == "__main__":
    main()
