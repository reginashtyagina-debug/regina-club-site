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

# Версия для GetCourse: один HTML-блок, картинки встроены, шрифт Jost из Google Fonts
import base64, io
def b64(name, width=None, q=82):
    path = ROOT / "home" / "assets" / name
    data = path.read_bytes()
    if width:
        try:
            from PIL import Image
            im = Image.open(path); im = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
            buf = io.BytesIO(); im.save(buf, "WEBP", quality=q, method=6); data = buf.getvalue()
        except ImportError:
            pass
    return "data:image/webp;base64," + base64.b64encode(data).decode()
sizes = {"tray-karta.webp": 640, "clouds-a.webp": 700, "clouds-b.webp": 800, "logo-white.webp": 400}
gc = src.replace("{{FONTS}}", "").replace("{{PDF}}", PDF)
gc = re.sub(r"\{\{IMG:([^}]+)\}\}", lambda m: b64(m.group(1), sizes.get(m.group(1))), gc)
gc = gc.replace('"FuturaPT", "tfutura", "RS Futura", Futura,', '"Jost", Futura,')
gc = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;600;700&display=swap" rel="stylesheet">\n' + gc
assert "{{" not in gc
(ROOT / "karta" / "getcourse-block.html").write_text(gc, encoding="utf-8")
print("karta/getcourse-block.html:", len(gc), "символов")
