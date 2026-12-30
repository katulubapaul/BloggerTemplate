# Contributing to INKORA

Thank you for helping. INKORA aims to stay small, readable and genuinely compatible with Blogger, so every change
is weighed against those goals.

## Ways to help

- **Report a bug.** Open an issue with your blog URL (if public), the page type, the browser and device, what you
  expected and what happened. A screenshot helps.
- **Suggest a feature.** Describe the problem first. Features that need Blogger APIs that do not exist, or large
  scripts, are unlikely to be accepted.
- **Translate.** Share translated strings (see [customization](documentation/customization.md#translating-the-interface)).
- **Send a pull request.**

## Pull requests

1. Fork the repository and create a branch from `main`: `fix/short-description` or `feature/short-description`.
2. Make your change:
   - CSS in `assets/css/inkora.css`, scripts in `assets/js/`, everything else in `inkora.xml`.
   - If you change markup, mirror it in `tools/preview.py`.
3. Run:
   ```sh
   python3 tools/build.py
   python3 tools/validate.py
   python3 tools/preview.py
   ```
   Commit the updated `inkora.xml` together with your source changes.
4. Test on a real Blogger test blog (see the checklist in [development](documentation/development.md#testing-on-blogger)).
   Say in the pull request what you tested.
5. Add a line to the "Unreleased" section of `CHANGELOG.md`.
6. Open the pull request against `main`, with screenshots for visual changes (light and dark, desktop and mobile).

Commit messages: a short imperative summary (`Fix label pills wrapping on narrow screens`), with details in the
body if needed.

## Rules for the theme

- Use only documented Blogger tags, data and expressions. If you are unsure whether something works, test it in an
  HTML/JavaScript gadget first and say so in the pull request.
- Keep widget and section ids stable.
- No external JavaScript libraries, trackers or CDNs. Google Fonts is the only external resource, and it can be
  turned off.
- Essential features must work without JavaScript.
- Keep WCAG 2.1 AA contrast and keyboard access.
- Keep the file well under Blogger's 2 MB limit.

## Code of conduct

Be kind and constructive. Harassment or discrimination of any kind is not tolerated. Maintainers may remove
comments or contributions that break this rule.

## License

By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE).
