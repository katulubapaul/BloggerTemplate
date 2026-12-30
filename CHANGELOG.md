# Changelog

All notable changes to INKORA are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.1.0] - 2026-12-30

### Added

- Every standard Blogger gadget is styled to match the theme in every section: Text, HTML/JavaScript, Image,
  Search, Popular Posts, Featured Post, Labels (list and cloud), Link List, Pages, List, Blog Archive (all three
  styles), Profile (single and team), Contact Form, Subscribe, Blog List, Feed, Pageviews, Translate, Wikipedia,
  Followers, AdSense, Report Abuse and Blogger button.
- New gadget areas: *Top bar: announcement*, *Full width: below the header* and *Full width: above the footer* on
  every page. They take no space until you add a gadget.
- Gadgets can now be added to the featured-article area, the footer about area and the footer copyright area.
- *Footer: copyright* gadget (HTML/JavaScript) for your own copyright line; `[auto]` keeps the automatic one.
- *Theme credit in the footer* option in the Theme Designer.
- A Link List can replace the Pages gadget as the main menu.
- Featured Post, Popular Posts, Labels and Profile gadgets added later in Layout get INKORA's design; a Featured
  Post outside the homepage hero area is shown as a card.
- The design preview has a gadget gallery (`documentation/preview/gadgets.html`).

### Changed

- INKORA follows the **Blog Posts** gadget's post options in Layout: author, date, labels, share buttons, comment
  count and location are shown or hidden as you set them.
- Interface text (Home, Older Posts, Share, Search, Latest Posts, Keep reading…) now comes from Blogger, in the
  language set in **Settings › Language and formatting**.
- Label gadgets respect the *List* or *Cloud* display setting.
- The validator warns when a gadget relies on includables found only in a type's default markup.

## [1.0.1] - 2026-12-30

### Fixed

- Mobile menu could not be used: the backdrop covered the menu panel, so taps closed the menu instead of opening
  links.
- A long blog description overlapped the desktop menu. It is now shortened with an ellipsis and only shown on
  wide screens.
- Long words in the featured headline (such as all-caps titles) broke in the middle. The headline now scales to
  its column and hyphenates.
- Gadgets kept from a previous theme, or added later, appeared unstyled with bullet points. Blogger's default
  gadget markup (Search, Image, Text, Popular Posts, Labels, Link List, Archive, Profile, Report Abuse) is now
  styled to match.
- Post counts in the archive ran into the month name.

### Changed

- The sidebar is now the section where Blogger places gadgets from a previous theme, instead of the main column.

## [1.0.0] - 2026-12-30

First public release.

### Added

- Blogger XML theme (layouts version 3, widgets version 2) in a single installable file, `inkora.xml`.
- Editorial design with Newsreader headlines and Inter text, light and dark colour schemes.
- Header with title or logo, optional dark-mode logo, Pages menu, search panel and colour-mode toggle; mobile
  side menu with focus management.
- Homepage with Featured Post hero, "Latest" grid that leaves out the featured post, sidebar and label-based topic
  sections.
- Article cards with responsive Blogger images, label, snippet, author and date; text-only cards for posts without
  images.
- Article page with breadcrumb, standfirst, byline, reading time, share links, labels, author box, newer/older
  navigation, related posts, native Blogger comments and reading progress bar.
- Page headers and empty states for label, search, archive and older-post pages; 404 page.
- Sidebar gadgets: Profile, Popular Posts, Labels, Blog Archive; any gadget can be added.
- Footer with about text, link columns with automatic social icons, copyright and attribution.
- Theme Designer settings: accent, light and dark colours, three fonts, five layout sizes and nine theme options.
- SEO: per-page titles, Open Graph and Twitter tags, `WebSite` and `BlogPosting` JSON-LD, `noindex` on search and
  date archive pages.
- Tools: `build.py` (inline assets), `validate.py` (Blogger save rules), `preview.py` (static design preview).
- Documentation: installation, customization, features and development guides.

[Unreleased]: https://github.com/katulubapaul/BloggerTemplate/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/katulubapaul/BloggerTemplate/compare/v1.0.1...v1.1.0
[1.0.1]: https://github.com/katulubapaul/BloggerTemplate/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/katulubapaul/BloggerTemplate/releases/tag/v1.0.0
