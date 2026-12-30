# Customizing INKORA

You can change almost everything without touching code, in two places:

- **Theme › Customize › Advanced** (the Theme Designer): colours, fonts, widths, spacing and theme options.
- **Layout**: the logo, menu, featured post, sidebar, topic sections, footer and social links.

Changes in **Edit HTML** are possible too, and are described at the end.

## Theme Designer

Open **Theme**, click **Customize**, then **Advanced**. The drop-down lists the groups below. Your changes
preview on the right; click **Save** (the floppy-disk icon) to publish them.

### Accent colour

The **Background › Main colour** picker, or **Advanced › Accent colour**, sets the colour of links, labels,
the reading progress bar and buttons in light mode. Choose a colour with a contrast ratio of at least 4.5:1
against white so links stay readable; the default `#a4261d` has 6.8:1.

### Light mode colours and Dark mode colours

| Setting | Used for |
| --- | --- |
| Page background | The page |
| Soft surface | Footer, author box, code blocks, search fields, image placeholders |
| Text | Headlines and body text |
| Secondary text | Excerpts, dates, captions |
| Lines and borders | Rules between sections, card and button borders |
| Text on accent buttons | Text on solid buttons (search, 404 page) |
| Accent colour (dark mode only) | Links and labels in dark mode; keep it light, such as `#f08a7e` |

The defaults meet WCAG AA contrast for body and secondary text in both modes.

### Typography

| Setting | Default | Used for |
| --- | --- | --- |
| Headlines | Newsreader | Post titles, headings, the blog title, quotes |
| Interface text | Inter, 17 px | Menus, cards, sidebars, footer. The size sets the base text size |
| Article text | Inter, 19 px | The body of posts and pages. The size is the largest size; phones use a little less |

Only the font **family** and **size** are used; the weight comes from the theme. Blogger loads fonts you pick
from its list automatically. If you choose other fonts than Inter and Newsreader, set **Theme options ›
Web fonts** to *(2)* so the theme stops loading them.

For a serif reading experience, set **Article text** to a serif font such as Lora or Merriweather.

### Layout and spacing

| Setting | Range | Default |
| --- | --- | --- |
| Page width | 960–1600 px | 1200 px |
| Article text width | 560–900 px | 700 px (about 70 characters per line) |
| Sidebar width | 240–420 px | 320 px |
| Spacing scale | 6–12 px | 8 px. Every gap in the theme is a multiple of it |
| Corner rounding | 0–24 px | 4 px. Images, buttons, panels |

### Theme options

The Theme Designer has no checkboxes, so options are sliders: move the slider to the position number shown
in the description.

| Option | Positions | Default |
| --- | --- | --- |
| Colour mode | (1) Light (2) Dark (3) Follow the device | 3 |
| Web fonts | (1) Load Inter and Newsreader (2) Use only the fonts chosen above | 1 |
| Header | (1) Sticky (2) Scrolls with the page | 1 |
| Article lists | (1) Grid (2) List (image beside the text) | 1 |
| Card images | (1) 3:2 (2) 16:9 (3) 4:3 (4) Square | 1 |
| Reading time | (1) Show (2) Hide | 1 |
| Drop cap on articles | (1) Off (2) On | 1 |
| Sidebar on articles | (1) Hide (2) Show | 1 |
| Reading progress bar | (1) Show (2) Hide | 1 |
| Theme credit in the footer | (1) Show (2) Hide | 1 |

Readers can always switch between light and dark with the moon/sun button; their choice is remembered on
their device. "Colour mode" sets what they see first.

### Custom CSS

**Advanced › Add CSS** accepts your own CSS. The theme exposes its design tokens as custom properties, for
example:

```css
:root { --ink-gap: 40px; }                    /* wider gaps in grids */
.ink-hero__title { font-style: italic; }      /* italic featured headline */
html[data-theme='dark'] .ink-footer { background: #000; }
```

Useful properties: `--ink-bg`, `--ink-surface`, `--ink-text`, `--ink-muted`, `--ink-border`, `--ink-accent`,
`--ink-serif`, `--ink-sans`, `--ink-measure`, `--ink-container`, `--ink-radius`, `--ink-u` (spacing unit).

## Layout

### Where you can add gadgets

Every area below has an **Add a Gadget** link in **Layout**. You can add any of Blogger's gadgets to any area, move
gadgets between areas by dragging them, and remove the ones you don't want.

| Layout area | Where it appears | Good for |
| --- | --- | --- |
| Top bar: announcement | A slim dark bar above the header, every page | A short notice with a link |
| Header: logo and title | The header bar | Header gadget; an Image gadget as a dark-mode logo |
| Main navigation (Pages or Link List) | The menu | One Pages or Link List gadget |
| Full width: below the header | Under the header, every page | Banners, newsletter forms, ads |
| Homepage: featured article | Top of the homepage | Featured Post, plus intro text or banners |
| Main column | Above or below the posts | Ads, notices, related links |
| Sidebar | Beside the posts | Any gadget |
| Homepage: topic sections | Below the posts on the homepage | Link Lists of labels (each row becomes a section) |
| Full width: above the footer | Above the footer, every page | Calls to action, partner lists |
| Footer: about text | Footer, left | About text, an image, a short list |
| Footer: link columns | Footer, right | Link Lists (one column each), Text, List, Subscribe |
| Footer: copyright and attribution | The bottom line | Copyright gadget, Blogger attribution, any short gadget |

The three full-width areas and the top bar take no space until you add a gadget to them.

### Supported gadgets

All of Blogger's current gadgets are styled to match INKORA in every area, in light and dark mode:

Text, HTML/JavaScript, Image, Blog Search, Popular Posts, Featured Post, Labels (list or cloud), Link List, Pages,
List, Blog Archive (hierarchy, flat list or drop-down), Profile (one author or a team), Contact Form, Subscribe
Links, Blog List, Feed, Pageviews, Translate, Wikipedia, Followers, AdSense, Report Abuse and the Blogger button.

Featured Post, Popular Posts, Labels, Profile, Link List, Text, HTML/JavaScript, Image and Search gadgets that you
add get INKORA's own markup. The others keep Blogger's markup, styled by the theme.

Some gadgets load content from Google after the page (Followers, Translate, Pageviews, AdSense, Feed). Their
inner content comes from Google and can look slightly different, but it stays within its area.

### Post options (Blog Posts gadget)

Open the **Blog Posts** gadget in **Layout**. Under *Post page options*, INKORA follows these switches everywhere
posts appear (cards, the featured article, the article page):

| Option | What it controls in INKORA |
| --- | --- |
| Author | Author names, the byline photo and the author box |
| Date / timestamp | Dates on cards and articles |
| Labels | The label above titles, the breadcrumb and the tags under articles |
| Share buttons | The share bars on articles |
| Comment count | A "N comments" link in the article byline |
| Location | The post's location in the article byline, when the post has one |

The number of posts on the homepage is set in **Settings › Posts**.

### Header and logo

Edit the **Header** gadget. With no image, the blog title is set in the headline font. To use a logo, upload it
and choose **Instead of title and description**. The image is shown at up to 40 px high and 220 px wide.

**Dark-mode logo:** if your logo is dark, click **Add a Gadget** in the *Header: logo and title* section, add an
**Image** gadget with a light version of the logo, and leave its title empty. INKORA shows it only in dark mode.

### Navigation

The **Main navigation** gadget is Blogger's Pages gadget. Tick the pages to show, add external links, and drag
them into order. The current page is highlighted. On phones and small tablets the menu opens as a side panel.

You can also delete the Pages gadget and add a **Link List** to the *Main navigation* area instead; its rows become
the menu.

### Featured article

The **Featured Post** gadget fills the large block at the top of the homepage. With **Use most recent post**, the
newest post is featured and is not repeated in the "Latest" grid. Turn off the image or the summary with the
gadget's checkboxes.

### Sidebar

The sidebar shows on the homepage, label, search and archive pages (and on articles if you turn on
*Sidebar on articles*). You can add any gadget to it: Popular Posts, Labels, Profile, Blog Archive, HTML,
Image, Follow by email services, and so on. INKORA styles Blogger's gadgets to match.

- **Most read** (Popular Posts): choose the period and number of posts. The first post shows its image when
  **Show image thumbnail** is on.
- **Topics** (Labels): choose all or selected labels, sort order, and whether to show post counts.
- **About** (Profile): shows your Blogger profile photo, name and "About me".

### Topic sections

See [installation](installation.md#topic-sections). You can also add more **Link List** gadgets to the
*Homepage: topic sections* section; every one of them is shown as topic sections.

### Footer

- **Footer: about text** — an HTML/JavaScript gadget. Plain text or simple HTML.
- **Footer: link columns** — add Link List gadgets; each becomes a column. Links to known social networks get
  their icon automatically.
- **Footer: copyright and attribution** — the **Copyright** gadget (HTML/JavaScript) writes "© year blog title"
  while its content is `[auto]`. Replace `[auto]` with your own text or HTML to change it. Blogger's "Powered by
  Blogger" gadget is here too; leave its own copyright field empty. Hide the "Theme: INKORA" credit with
  **Theme options › Theme credit in the footer**.

## Editing the theme HTML

**Theme › Customize ▾ › Edit HTML** opens `inkora.xml`. Keep a backup before editing.

### Translating the interface

Most interface text (Home, Older Posts, Newer, Share, Search this blog, Latest Posts, Keep reading, Archive, No
results found…) comes from Blogger and follows **Settings › Language and formatting** automatically. The rest is in
English; to translate it, search Edit HTML for these places:

| What | Where |
| --- | --- |
| Month names in dates | The `ink-date` includable (Jan … Dec) |
| Strings used by the script (reading time, menu labels, copy link) | `<script id='ink-config'>` near the end of the file |
| Remaining headings ("Topic", "Search results", "Written by", 404 and empty-state text) | Search for the English text |
| Accessibility labels ("Open menu", "Search", "Share on …") | Search for `aria-label` |

The page language and direction follow **Settings › Language and formatting**, so right-to-left languages are
supported.

### Other settings in `ink-config`

```json
{"relatedCount": 3, "wordsPerMinute": 220, "i18n": { ... }}
```

- `relatedCount` — how many related posts to show (the grid fits 3).
- `wordsPerMinute` — reading speed used for the reading time.

### Changing the CSS or JavaScript properly

If you maintain your own version of INKORA, edit `assets/css/inkora.css` and `assets/js/inkora.js` in a copy
of this repository and run `python3 tools/build.py`. See [development](development.md).
