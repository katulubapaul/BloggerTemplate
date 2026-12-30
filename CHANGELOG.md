# Changelog

All notable changes to INKORA are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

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

[Unreleased]: https://github.com/katulubapaul/BloggerTemplate/compare/v1.0.1...HEAD
[1.0.1]: https://github.com/katulubapaul/BloggerTemplate/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/katulubapaul/BloggerTemplate/releases/tag/v1.0.0
