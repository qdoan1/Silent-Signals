# Report — Joint Quarto Site

The joint written report where **prediction meets explanation**. Structure:
intro → data → prediction → inference → synthesis → limitations.

## Render

Install [Quarto](https://quarto.org/docs/get-started/), then from the repo root:

```bash
quarto render report/report.qmd
```

Output HTML lands in `report/` (or `report/_site/` if configured as a project).

## Files

- `report.qmd` — the main report source.
- `references.bib` — citations (BibTeX).
- Headline figure — the "prediction meets explanation" comparison of ML feature importance
  vs. adjusted odds ratios (export to `../figures/`).

## Slide deck (Week 4)

For the 10-minute talk, add a `slides.qmd` using the reveal.js format:

```yaml
format: revealjs
```
