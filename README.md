<p align="center">
  <img src="assets/images/inkora-logo.svg" alt="INKORA" width="220">
</p>

<p align="center"><strong>A beautiful space for ideas.</strong></p>

<p align="center">
  An open-source, editorial theme for Google Blogger: clean typography, generous whitespace,
  light and dark mode, and nothing you don't need.
</p>

<p align="center">
  <a href="LICENSE">MIT License</a> ·
  <a href="documentation/installation.md">Install</a> ·
  <a href="documentation/customization.md">Customize</a> ·
  <a href="documentation/features.md">Features</a> ·
  <a href="CHANGELOG.md">Changelog</a>
</p>

---

![INKORA homepage in light mode](assets/images/screenshots/home-light.png)

INKORA is a genuine Blogger XML theme (layouts version 3, widgets version 2). You upload one file,
`inkora.xml`, through **Theme › Restore** and your blog gets a magazine-style homepage, a calm reading
experience for articles, and a layout you can rearrange in Blogger's own **Layout** editor. There is no
build step, no server and no external JavaScript library.

It suits personal blogs, technology and research publications, newsletters, news, lifestyle and
business sites.

## Highlights

- **Editorial design.** Newsreader headlines, Inter text, a neutral white, off-white and charcoal palette,
  and one accent colour you choose.
- **Homepage that works like a magazine.** A featured article, a grid of the latest posts, a sidebar and
  topic sections built from your labels.
- **Comfortable articles.** A readable column, a byline with reading time, share links, labels, an author
  box, newer/older navigation, related posts and Blogger's threaded comments.
- **Light and dark mode.** Follows the reader's device by default, with a toggle that remembers the choice.
- **Customizable without code.** Colours, fonts, widths, spacing and ten theme options in
  **Theme › Customize**; logo, menu, sections, social links, copyright and footer in **Layout**.
- **Works with every Blogger gadget.** Twelve gadget areas, all standard gadgets styled to match, and Blogger's own
  post options (author, date, labels, share) respected. Interface text follows your blog's language.
- **Accessible and fast.** Semantic HTML, skip link, keyboard-friendly menu and search, WCAG AA colour
  contrast, responsive images from Blogger's image server, and about 6 KB of compressed script.
- **SEO basics included.** Page titles per page type, canonical URLs (from Blogger), Open Graph and
  Twitter cards, `BlogPosting` and `WebSite` structured data, and `noindex` on search result pages.

| Article | Dark mode | Topic sections |
| --- | --- | --- |
| ![Article page](assets/images/screenshots/article.png) | ![Article in dark mode](assets/images/screenshots/article-dark.png) | ![Topic sections on the homepage](assets/images/screenshots/topics.png) |

| Mobile homepage | Mobile article | Mobile menu |
| --- | --- | --- |
| ![Mobile homepage](assets/images/screenshots/mobile-home.png) | ![Mobile article](assets/images/screenshots/mobile-article.png) | ![Mobile menu](assets/images/screenshots/mobile-menu.png) |

<sub>Screenshots are taken from the design preview (`tools/preview.py`) with sample content and artwork.</sub>

## Install in two minutes

1. Download [`inkora.xml`](inkora.xml) (on GitHub, open the file and choose **Download raw file**).
2. In Blogger, open **Theme**, click the arrow next to **Customize**, choose **Backup** to save your
   current theme, then choose **Restore** and upload `inkora.xml`.
3. Open **Layout** and set your title or logo, menu, featured post and topic sections.

The full guide, including what to do after installing, is in
[documentation/installation.md](documentation/installation.md).

## Documentation

| Guide | What it covers |
| --- | --- |
| [Installation](documentation/installation.md) | Uploading the theme, first-time setup, recommended Blogger settings, updating |
| [Customization](documentation/customization.md) | Theme Designer colours, fonts, widths and options; Layout gadgets; translations |
| [Features](documentation/features.md) | Every page type and component, and how each one uses Blogger |
| [Development](documentation/development.md) | Project structure, build, validation, design preview, testing checklist |

## Project structure

```
inkora.xml               The theme. This is the only file you upload to Blogger.
assets/css/inkora.css    Source of the stylesheet and Theme Designer variables
assets/js/inkora.js      Source of the theme script
assets/js/inkora-head.js Source of the small colour-mode script in <head>
assets/images/           Logo and screenshots
documentation/           Guides, and the generated design preview
tools/build.py           Copies assets/ into inkora.xml
tools/validate.py        Checks inkora.xml against Blogger's save rules
tools/preview.py         Generates the static design preview
```

The CSS and JavaScript are kept as separate files so they are easy to read and review; `tools/build.py`
copies them into `inkora.xml`. You never need to run it to *use* the theme.

## Browser support

The current and previous major versions of Chrome, Edge, Firefox and Safari (desktop and mobile).
The theme uses CSS custom properties, grid and `aspect-ratio`. A few touches use `:has()` and
`color-mix()`; older browsers simply skip them.

## Contributing

Bug reports, translations and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md)
first. In short: edit the files in `assets/`, run `python3 tools/build.py` and
`python3 tools/validate.py`, and test on a real Blogger blog.

## Credits

- Fonts: [Inter](https://rsms.me/inter/) and [Newsreader](https://github.com/productiontype/Newsreader),
  served by Google Fonts under the SIL Open Font License.
- Brand icons: [Simple Icons](https://simpleicons.org/) (CC0 1.0). Brand names and logos are trademarks of
  their owners. Interface icons are drawn for INKORA.

## License

[MIT](LICENSE) © 2026 INKORA contributors. You can use INKORA on any blog, personal or commercial,
modify it and redistribute it. Keeping the small "Theme: INKORA" credit in the footer is appreciated but
not required.
