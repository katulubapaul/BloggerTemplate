# Development

## Requirements

- Python 3.8 or newer (standard library only) for the build, validation and preview scripts.
- A Blogger blog for testing. Use a separate test blog, not your live one.

## Structure

```
inkora.xml                The theme: markup, widgets, includables, and the copied CSS/JS
assets/css/inkora.css     Stylesheet and Theme Designer variable declarations (the <b:skin>)
assets/js/inkora-head.js  Colour-mode bootstrap, inlined in <head>
assets/js/inkora.js       Theme script, inlined before </body>
assets/images/            Logo and README screenshots
documentation/            Guides; documentation/preview/ is generated
tools/build.py            Copies assets/ into inkora.xml
tools/validate.py         Static checks based on Blogger's save rules
tools/preview.py          Generates the static design preview
.github/workflows/        CI: build check and validation on every pull request
```

### Why the CSS and JS are copied into the XML

Blogger stores a theme as one XML file and cannot load stylesheets or scripts from the theme's own storage.
Inlining them keeps INKORA a single file with no external hosting, and the separate sources keep diffs
readable. **Edit the files in `assets/`, never the copied blocks in `inkora.xml`** — the build overwrites them.

Everything else (markup, widgets, includables, head tags) is edited directly in `inkora.xml`.

## Commands

```sh
python3 tools/build.py            # copy assets/ into inkora.xml
python3 tools/build.py --check    # fail if inkora.xml is out of date
python3 tools/validate.py         # validate inkora.xml
python3 tools/preview.py          # regenerate documentation/preview/
python3 -m http.server 8080 --directory documentation/preview
```

## What the validator checks

`tools/validate.py` encodes the rules Blogger applies when saving a theme, plus mistakes that save but fail when
a page renders:

- well-formed XML, no byte order mark, size under Blogger's 2,000,000-byte limit;
- exactly one `<b:skin>`, in `<head>`; Theme Designer `<Variable>` and `<Group>` declarations with double
  quotes, valid names, types, attributes, colour and length values, and unique names and descriptions;
- every `$(…)` in the skin refers to a declared variable, and no stray `$` (Blogger substitutes `$name` even in
  comments);
- every `data:skin.vars.…` in expressions refers to a declared variable;
- no section in `<head>`, no nested sections, unique section ids, sections containing only widgets;
- widget ids of the form *Type + number ≤ 1000*, unique, with a known type, directly inside a section, holding
  only `<b:widget-settings>` and includables; per-blog limits for single-instance types;
- includables only in widgets or default markups, unique ids;
- `<b:include>` names resolve to an includable of the widget, its type's default markup or the Common default
  markup (an error for `ink-*` names, a warning for others that must be Blogger built-ins);
- required attributes of `b:if`, `b:loop`, `b:with`, `b:include` and others; empty tags (`b:else`, `b:include`,
  `b:class`…) left empty; `b:else`/`b:elseif` inside `b:if`, `b:case` inside `b:switch`;
- function arguments and map values that use an operator are wrapped in parentheses (otherwise the widget
  fails to render);
- balanced quotes and brackets in expressions, and a warning when an expression approaches Blogger's 40-node
  limit;
- `inkora.xml` in sync with `assets/`.

It cannot render Blogger data, so it does not replace testing on a real blog.

## Design preview

`tools/preview.py` writes static pages to `documentation/preview/` that reproduce the HTML INKORA renders, with
sample posts, generated artwork and mock feeds. They use the real stylesheet (Theme Designer defaults filled in)
and the real script. Use the preview to work on the design, check responsiveness, dark mode, keyboard use and
accessibility, and to take screenshots.

When you change markup in `inkora.xml`, make the same change in `tools/preview.py` so the preview stays faithful.

## Testing on Blogger

Before a release, restore the theme on a test blog that has: posts with and without images, a post without a
title, long and short posts, posts with several labels, a post with a jump break, a YouTube embed, a static page,
comments (including replies), and at least two pages of posts.

| Area | Check |
| --- | --- |
| Upload | Theme › Restore accepts the file; Layout shows every section and gadget; Theme Designer opens and its Advanced groups list all variables |
| Homepage | Featured post, Latest grid without the featured post, sidebar, topic sections load, Older articles link |
| Older pages | `/search?updated-max=…` shows "Earlier articles", newer/older links, Home link |
| Article | Breadcrumb, byline, reading time, body styles, labels, share links, author box, newer/older, related posts, comments and reply form |
| Static page | Title, content, comments setting respected |
| Labels | `/search/label/X` heading, posts, pagination; empty label shows the empty state |
| Search | Results heading and form; a search with no results shows the empty state |
| Archive | A month URL shows the period name |
| 404 | A random URL shows the 404 page with Blogger's message |
| Navigation | Desktop menu, current page, mobile panel, focus, Escape |
| Dark mode | Toggle, persistence after reload, device preference, Theme Designer default |
| Images | Missing images, broken image URLs, very tall or wide images, YouTube thumbnails |
| Empty content | New blog with no posts, post without labels, author without photo or profile |
| Mobile | 360 px, 390 px, tablet portrait and landscape |
| Accessibility | Keyboard only; screen reader landmarks and headings; 200% zoom |
| SEO | View source: one canonical link, titles per page, Open Graph and Twitter tags, JSON-LD valid in the [Rich Results Test](https://search.google.com/test/rich-results) |
| Layout editor | Gadgets can be edited, moved and added; Image gadget in the header works as a dark logo |

## Coding conventions

- Class names use the `ink-` prefix and BEM-style elements (`ink-card__title`) and modifiers (`ink-card--text`).
- Theme includables in `<b:defaultmarkup type='Common'>` use the `ink-` prefix so they never clash with
  Blogger's built-in includables.
- Pass data to includables as maps: `<b:include data='{ name: "search" }' name='ink-icon'/>`.
- Escape text typed by visitors (`data:view.search.query.escaped`) and use `.jsonEscaped` inside JSON.
- In inline scripts, keep the `/*<![CDATA[*/ … /*]]>*/` wrapper and never write `]]>`.
- Never write `$` in the CSS except for `$(variable)` references.
- Keep widget and section ids stable: changing an id deletes that gadget's content on blogs that update.
- JavaScript: no dependencies, ES2015-level syntax, progressive enhancement only.
- CSS: mobile first; breakpoints at 640, 900 and 1100 px.

## Releasing

1. Update the version in `assets/css/inkora.css`, `assets/js/*.js`, `b:templateVersion` and
   `<b:skin version>` in `inkora.xml`, the layout banner in `<b:template-skin>`, and `CHANGELOG.md`.
2. Run the build, validator and preview; refresh screenshots if the design changed.
3. Test on a Blogger blog with the checklist above.
4. Tag the release (`v1.0.0`) and attach `inkora.xml` to the GitHub release.

INKORA follows [Semantic Versioning](https://semver.org/): a major version for changes that need users to
reconfigure their blog (renamed widget ids or sections), minor for new features, patch for fixes.
