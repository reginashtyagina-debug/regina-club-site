#!/usr/bin/env python3
"""Страница «Спасибо» после формы «Карта продвижения 2027–2028»: собирает karta/preview.html.
    python3 tools/build-karta.py
"""
import os, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF = "https://reginapr.getcourse.ru/pl/fileservice/user/file/download/h/173891efbbed31259ad414778582bfdd.pdf"
src = (ROOT / "karta" / "karta.src.html").read_text(encoding="utf-8")
fonts = "\n".join(
    '@font-face { font-family: "RS Futura"; font-weight: %d; font-display: swap; src: url(../home/assets/fonts/jost-%s-%d-normal.woff2) format("woff2");%s }'
    % (w, s, w, " unicode-range: U+0400-045F, U+0490-0491, U+2116;" if s == "cyrillic" else "")
    for w in (400, 500, 700) for s in ("latin", "cyrillic"))
out = src.replace("{{FONTS}}", fonts).replace("{{PDF}}", PDF)
out = re.sub(r"\{\{IMG:([^}]+)\}\}", r"../home/assets/\1", out)
assert "{{" not in out
css = os.environ.get("TILDA_FONTS_CSS")
head = '<link rel="stylesheet" href="file://%s">' % css if css else ""
(ROOT / "karta" / "preview.html").write_text('<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow"><title>Карта продвижения 2027–2028 — спасибо</title><style>body{margin:0}</style>' + head + '</head><body>' + out + '</body></html>', encoding="utf-8")
print("karta/preview.html собран")
