# Commit guide

Use short, English commit messages that describe the change. This README/Pages repair is grouped as one documentation feature because the showcase, screenshot, and README links work together.

## Commit for this change

```text
docs: add GitHub Pages showcase and repair README assets
```

This commit adds the static showcase and its real homepage screenshot, restores the Persian README and this guide, and fixes the README instructions and links.

## Examples for later changes

| Change | Commit message |
| --- | --- |
| Update the English README | `docs: update English project README` |
| Update the Persian README | `docs: update Persian project README` |
| Change the Pages showcase | `docs: refine GitHub Pages project showcase` |
| Replace the homepage screenshot | `docs: refresh homepage preview screenshot` |
| Fix Django behavior | `fix: describe the behavior or bug briefly` |
| Add a feature | `feat: describe the feature briefly` |
| Add or update tests | `test: describe the coverage added` |

## Commit from the repository root

```bash
git add README.md README.fa.md docs/
git commit -m "docs: add GitHub Pages showcase and repair README assets"
git push origin main
```

Do not use this Pages showcase as a substitute for hosting the Django backend. GitHub Pages publishes static files only.
