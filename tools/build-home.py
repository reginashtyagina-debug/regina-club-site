#!/usr/bin/env python3
"""Главная reginashtyagina.ru: собирает просмотр home/preview.html (картинки и шрифты из home/assets).
Код для Тильды соберётся отдельно, когда страница будет утверждена.
    python3 tools/build-home.py
"""
import pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
H = ROOT / "home"
src = (H / "home.src.html").read_text(encoding="utf-8")
fonts = "\n".join(
    '@font-face { font-family: "RS Futura"; font-weight: %d; font-display: swap; src: url(assets/fonts/jost-%s-%d-normal.woff2) format("woff2");%s }'
    % (w, s, w, " unicode-range: U+0400-045F, U+0490-0491, U+2116;" if s == "cyrillic" else "")
    for w in (400, 500, 700, 900) for s in ("latin", "cyrillic"))
out = src.replace("{{FONTS}}", fonts)
import os
tilda_css = os.environ.get("TILDA_FONTS_CSS")  # шрифт FuturaPT из Тильды — только для просмотра, в проект не кладётся
head_extra = '<link rel="stylesheet" href="file://%s">' % tilda_css if tilda_css else ''
out = re.sub(r"\{\{IMG:([^}]+)\}\}", r"assets/\1", out)
assert "{{" not in out
(H / "preview.html").write_text('<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
    '<meta name="robots" content="noindex, nofollow"><title>Главная — черновик</title><style>body{margin:0}</style>' + head_extra + '</head><body>' + out + '</body></html>', encoding="utf-8")
print("home/preview.html собран")
