# Features

This page describes what INKORA renders on each kind of page, and which Blogger feature powers it.
Everything that matters for reading works without JavaScript; the script adds conveniences.

## Page types

| Page | URL | What INKORA shows |
| --- | --- | --- |
| Homepage | `/` | Featured article, "Latest" grid without the featured post, sidebar, topic sections, pagination |
| Older posts | `/search?updated-max=…` | "Earlier articles" heading, grid, newer/older links |
| Label archive | `/search/label/Name` | "Topic" heading with the label name, grid, pagination |
| Search results | `/search?q=…` | Query heading, search form, results, or an empty state |
| Date archive | `/2026/12/` | "Archive" heading with the period name, grid |
| Post | `/2026/12/title.html` | Full article layout (below) |
| Static page | `/p/about.html` | Title and content in the reading column, comments if enabled |
| Not found | any other URL | 404 page with Blogger's message, a search form and a link home |

Each page type gets its own `<title>`, and the body carries classes such as `ink-home`, `ink-label`,
`ink-search`, `ink-is-post` and `ink-error` for custom CSS.

## Header

- Blog title (an `<h1>` on the homepage only) or logo from the **Header** gadget, and the blog description
  next to it on the homepage at desktop widths.
- Main menu from the **Pages** gadget, with the current page marked (`aria-current="page"`).
- Search button that opens a full-width search field; Escape closes it.
- Light/dark toggle (`aria-pressed`), remembered in `localStorage`.
- Sticky by default; optional.
- Phones and tablets: a menu button opens a side panel with the menu and a search field. Focus moves into the
  panel, stays there while it is open, and returns to the button when it closes (Escape, the close button or
  the backdrop).

## Homepage

- **Featured article** (FeaturedPost gadget): large image, first label, headline, 220-character summary,
  author and date. Without an image it becomes a centred, text-only hero.
- **Latest**: a two-column grid (or list, by option) of article cards. When the featured post is also in the
  page's posts, it is left out of the grid.
- **Topic sections**: four recent posts per label, read from the blog's label feed
  (`/feeds/posts/summary/-/Label`) when the reader scrolls near them. Placeholders show while loading; a
  section without posts hides itself; an error leaves a link to the label page.

## Article cards

Image (resized by Blogger's image server to 320–960 px with `srcset`, lazy-loaded), first label, title, the
140-character snippet, author and date. Posts without an image get a text card with a rule above it rather
than an empty box, and an image that fails to load hides its frame.

## Article page

- Breadcrumb: Home › first label.
- Title, and the post's search description as a standfirst when you wrote one.
- Byline: author photo, author name (linked to the Blogger profile when public), date, reading time.
- Share links: Facebook, X, LinkedIn, WhatsApp and email as plain links (no tracking scripts), plus "Copy link"
  and the device share sheet where the browser supports it.
- Body in a measured column with styles for headings, lists, quotes, code, tables, images and captions
  (including Blogger's `tr-caption-container` tables), embedded videos and separators. Optional drop cap.
- Labels as tags, a second share bar, and an author box with photo, "About me" and profile link.
- Newer and older post links.
- **Keep reading**: up to three related posts from the post's labels (first three labels), without the
  current post.
- Blogger's native comments (threaded or not, embedded form or pop-up, following your comment settings).
- Reading progress bar (optional).
- `BlogPosting` structured data with headline, description, dates, image, author and publisher.

## Sidebar

Profile (About), Popular Posts (numbered, with the first image), Labels (pills with counts) and Blog Archive
(drop-down). Any other gadget can be added. On articles the sidebar is hidden unless you turn it on.

## Gadgets

INKORA has twelve areas for gadgets, including three that appear on every page only when they hold a gadget (top
announcement bar, below the header, above the footer). Every standard Blogger gadget is styled in every area, and
INKORA follows the Blog Posts gadget's post options (author, date, labels, share, comments, location). See
[customization](customization.md#where-you-can-add-gadgets).

## Footer

Blog title, an editable "about" area, link columns with automatic social icons, an editable copyright line,
Blogger's attribution line and an optional theme credit.

## Accessibility

- Landmarks (`header`, `nav`, `main`, `aside`, `footer`), a skip link, and one `h1` per page.
- Keyboard support for the menu, search panel and theme toggle; visible focus outlines in the accent colour.
- Text alternatives: decorative duplicate image links are hidden from assistive technology so each card is read
  once; icon buttons have labels.
- Colour contrast meets WCAG 2.1 AA in both modes with the default colours.
- `prefers-reduced-motion` turns off transitions and the loading shimmer.
- The design preview passes axe-core's WCAG 2 A/AA and best-practice rules in light and dark mode.

## Performance

- One stylesheet (about 50 KB, 10 KB compressed, including comments and the Theme Designer declarations) and one
  inline script of about 18 KB (6 KB compressed); no jQuery,
  no external scripts besides Blogger's own and Google Fonts.
- Fonts load with `display=swap` and can be turned off.
- Images come from Blogger's image server at the size they are shown, with `srcset`, `sizes`, explicit
  `width`/`height`, lazy loading and `fetchpriority="high"` for the featured image.
- Feeds for topic sections and related posts are requested only when needed, as small `summary` feeds.
- `b:css='false'` removes Blogger's default widget stylesheet.

## SEO and sharing

- Blogger's `all-head-content` writes the canonical URL, feed links, meta description and Open Graph
  `og:url`, `og:title`, `og:description` and `og:image`.
- INKORA adds `og:site_name`, `og:type`, Twitter card tags, `WebSite` (homepage) and `BlogPosting` (posts)
  structured data, distinct page titles, and `noindex, follow` on search result and date archive pages (label
  pages stay indexable).
- A visible breadcrumb on posts and descriptive link text throughout.

## Dark mode

The page starts in the mode chosen in the Theme Designer (light, dark, or the device's preference). A small
script in `<head>` applies it before the page is drawn, so there is no flash. Without JavaScript, "Follow the
device" still works through CSS. Blogger's comment form is an iframe served by Blogger and stays light.

## Without JavaScript

Navigation becomes a plain list of links under the header, the search field in the page header and 404 page
works, posts, pagination and comments work, and topic sections show their headings with "View all" links.
The menu, search and theme buttons are hidden because they need the script.

## Known limits

These come from Blogger itself:

- Blogger only links the next and previous pages; there are no numbered page links.
- On articles, Blogger gives the URLs of the newer and older posts but not their titles, so the links read
  "Read the next article".
- Reading time is shown on articles only: list pages do not receive the full text.
- Related posts and topic sections need the blog feed, so they do not appear on private blogs or when
  **Settings › Site feed** is set to **None**.
- The featured post filter works for the featured post on the first homepage page; on later pages it can
  appear again in the list, as in Blogger's own themes.
