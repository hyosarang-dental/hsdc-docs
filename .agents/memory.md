# Agent Memory

This repository is the patient-facing information site for 효사랑치과병원.
Use this file as the first project-specific memory for Codex, Claude, and other agents.

## Project Basics

- Static site generator: MkDocs 1.6.1 with Material for MkDocs 9.7.6.
- Production URL: `https://doc.hyosarang.org`.
- Repository: `hyosarang-dental/hsdc-docs`.
- Main branch deploys automatically through GitHub Actions Pages workflow.

## Common Workflow

1. Edit source files under `docs/`, `mkdocs.yml`, `.github/`, or root docs.
2. Run `.venv\Scripts\python.exe -m mkdocs build --strict` (Windows clinic PC; PATH python is 3.7). Preview on port 8765.
3. Commit focused changes.
4. Push `main` to `github` (deploys) and `clinic` (gitea, reachable only inside the clinic network).

Do not manually edit `site/`; it is generated output.

## Important Files

- `structure.md`: current file structure, stylesheet layers, fee-table contract, and deployment notes.
- `mkdocs.yml`: site config, navigation, theme, extensions, and asset registration.
- `.github/workflows/pages.yml`: GitHub Pages deployment workflow.
- `requirements.txt`: pinned MkDocs build dependencies.

## Content Pages

- `docs/index.md`: home with guide cards.
- `docs/certificates.md`: dental insurance document issuing guide.
- `docs/certificate-fees.md`: certificate issuing fees from CSV.
- `docs/non-covered-fees.md`: non-covered fee table from CSV.

## Design

Redesigned on 2026-12-13 to match the clinic's printed forms.

- Colors: teal `#0E5B57`, mint `#CFE3DF`, ink `#1A1A1A`, grey `#555`.
- Fonts: Nanum Myeongjo for headings and numbers, Noto Sans KR for body.
- Korean text uses `word-break: keep-all`.
- Home has a white hero; the other three pages have a teal band set by front matter (`band_title`, `band_intro`, `band_meta`), rendered by `overrides/main.html`.
- Theme overrides live in `overrides/` (`main.html`, `partials/header.html`, `partials/footer.html`). Sidebars are removed.

## Stylesheet Layers

- `tokens.css`: font import, brand tokens, Material variables.
- `base.css`: global type, header and search, teal band, footer, layout width.
- `components.css`: chips, note box (`.sg-note`), buttons, label-plus-body split (`.sg-split`).
- `home.css`, `certificates.css`: page only.
- `fees.css`: dotted-leader price lists.

## Fee Lists

Fee data lives in `docs/data/Certificated-*.csv` and `docs/data/Noninsured-*.csv` (columns: name, unit, price, note).

`hooks/fee_list.py` renders them at build time. A fee page lists categories in front matter and places `{{ fee_sections }}` in the body:

```yaml
fee_note_style: tag   # or note
fee_categories:
  - {id: implant, label: 임플란트, csv: Noninsured-Implant.csv}
  - {id: cosmetic, label: 미용, csv: Noninsured-Cosmetic-Taxable.csv, side: 부가세 10% 포함, hide_notes: true}
```

The hook also fills the band's category chips with item counts. See `structure.md` for the full contract.

## Non-Covered CSV Ordering

Current ordering intent for `*-Noninsured.csv`:

- Representative treatment first.
- Then commonly requested add-ons, material choices, or procedure complexity.
- Then repair, remaking, attachment, temporary, or maintenance items.

Do not reorder alphabetically by default. The table is patient-facing and should prioritize practical importance.

## Deployment Notes

GitHub Pages workflow:

- `main` push triggers `.github/workflows/pages.yml`.
- Workflow builds `site/` with `mkdocs build --strict`.
- Pages deployment uses GitHub Actions artifact deploy.

If `https://doc.hyosarang.org` returns 404:

- Check Actions run status first.
- Build can pass while deploy fails.
- Ensure GitHub Pages source is GitHub Actions.
- Ensure the custom-domain CNAME is present in the active DNS provider.

## Git Notes

- Keep commits focused.
- User prefers commit message footer:
  `Co-Authored-By: Claude Opus 4.7`
