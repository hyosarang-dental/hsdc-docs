"""Render fee CSVs as dotted-leader price lists.

A page opts in with `fee_categories` in its front matter and a
`{{ fee_sections }}` placeholder in its body. The hook also fills
`page.meta["chips"]` so the teal band can show each category's item count.
"""
import csv
from html import escape
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "docs" / "data"
EMPTY_NOTES = {"", "-", "—"}
PLACEHOLDER = "{{ fee_sections }}"


def load_rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        rows = list(csv.reader(f))[1:]
    return [row + [""] * (4 - len(row)) for row in rows if row]


def price_html(price):
    price = price.strip()
    if price.endswith("원"):
        return f'<span class="fee-row__num">{escape(price[:-1])}</span><span class="fee-row__unit-won"> 원</span>'
    return f'<span class="fee-row__num fee-row__num--text">{escape(price)}</span>'


def row_html(row, note_style, hide_notes):
    title, unit, price, note = (cell.strip() for cell in row[:4])
    note_html = ""
    if note not in EMPTY_NOTES and not hide_notes:
        note_html = f'<span class="fee-row__{note_style}">{escape(note)}</span>'
    return (
        '<li class="fee-row">'
        '<span class="fee-row__name">'
        f'<span class="fee-row__title">{escape(title)}</span>'
        f'<span class="fee-row__unit">{escape(unit)}</span>'
        f"{note_html}"
        "</span>"
        '<span class="fee-row__leader" aria-hidden="true"></span>'
        f'<span class="fee-row__price">{price_html(price)}</span>'
        "</li>"
    )


def section_html(category, note_style):
    side = category.get("side")
    side_html = f'<span class="fee-group__side">{escape(side)}</span>' if side else ""
    rows = "".join(row_html(r, note_style, category.get("hide_notes", False)) for r in category["rows"])
    return (
        f'<section class="sg-split fee-group" id="{escape(category["id"])}">'
        '<div class="sg-split__label">'
        f'<h2 class="fee-group__title">{escape(category["label"])}</h2>'
        f'<span class="fee-group__count">{len(category["rows"])}개 항목</span>'
        f"{side_html}"
        "</div>"
        f'<ul class="sg-split__body fee-list">{rows}</ul>'
        "</section>"
    )


def on_page_markdown(markdown, page, **kwargs):
    categories = page.meta.get("fee_categories")
    if not categories:
        return markdown
    for category in categories:
        category["rows"] = load_rows(category["csv"])
    page.meta["chips"] = [
        {"id": c["id"], "label": c["label"], "count": len(c["rows"])} for c in categories
    ]
    note_style = page.meta.get("fee_note_style", "note")
    sections = "".join(section_html(c, note_style) for c in categories)
    return markdown.replace(PLACEHOLDER, f'<div class="fee-groups">{sections}</div>')
