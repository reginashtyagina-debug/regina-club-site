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

N = "&nbsp;"
GOD = "Годовое сопровождение"
ZV = "«От&nbsp;Анонима до&nbsp;Звезды»"
CASES = [
  dict(slug="asfandiyarova", name="Лилия Асфандиярова", sub="Дизайнер-декоратор интерьера, 20&nbsp;лет практики, Уфа",
   prog=[ZV, GOD], num="<i class=\"p\">×</i>4", lbl="общий доход",
   q="От&nbsp;двух проектов в&nbsp;месяц&nbsp;— до&nbsp;ведущего дизайнера «Квартирного вопроса» на&nbsp;НТВ",
   was="больше двух проектов в&nbsp;месяц, всё время уходило на&nbsp;текущую работу.",
   res=["Ведущий дизайнер программы «Квартирный вопрос» на&nbsp;НТВ с&nbsp;2023 года", "Запустила свою передачу «План&nbsp;Б»&nbsp;— медиапроект о&nbsp;дизайне с&nbsp;медийными лицами", "Проекты от&nbsp;500&nbsp;тыс.&nbsp;₽, заказы из&nbsp;соцсетей от&nbsp;1&nbsp;млн&nbsp;₽"],
   more=["Конверсия с&nbsp;выступлений в&nbsp;продажу&nbsp;— до&nbsp;100%", "Онлайн-продукты с&nbsp;оборотом более 1&nbsp;млн&nbsp;₽", "ChatGPT называет её первой на&nbsp;запрос «лучший дизайнер интерьера в&nbsp;Уфе»"],
   proof=("proof/gpt-asfandiyarova.webp","Ответ ChatGPT на&nbsp;вопрос «Кто лучший дизайнер интерьера в&nbsp;Уфе?»"), acc="@asfan_design"),
  dict(slug="yagodkin", name="Николай Ягодкин", sub="Основатель школы Advance, эксперт по&nbsp;развитию интеллекта, Санкт-Петербург",
   prog=[ZV, GOD], num="15,9<i>млн&nbsp;₽</i>", lbl="запуск за&nbsp;2&nbsp;недели",
   q="Запуск на&nbsp;15,9&nbsp;млн&nbsp;₽ в&nbsp;момент, когда бизнес был на&nbsp;грани остановки",
   was="переезд и&nbsp;неопределённость с&nbsp;бизнесом: нужно было организовать запуск и&nbsp;найти новую аудиторию.",
   res=["Запуск точечными действиями с&nbsp;клиентской базой", "98 школ: программа «Учись учиться» поддержана Минпросвещения и&nbsp;АСИ", "Признанный эксперт Первого канала и&nbsp;НТВ"],
   more=["Системная модель для&nbsp;масштабирования нового направления"], proof=None, acc="@yagodkin.brain"),
  dict(slug="shvedchikova", name="Анастасия Шведчикова", sub="Дизайнер одежды, основатель студии сценических костюмов, Москва",
   prog=[ZV, GOD], num="<i class=\"p\">×</i>10", lbl="объём заказов",
   q="От&nbsp;частных клиентов&nbsp;— к&nbsp;масштабным ледовым шоу",
   was="признанный дизайнер в&nbsp;своей нише, частные заказы и&nbsp;потолок в&nbsp;продажах.",
   res=["Костюмы для&nbsp;ледовых шоу Яны Рудковской и&nbsp;Евгения Плющенко", "Коллаборация с&nbsp;Александрой Трусовой, серебряным призёром Олимпийских игр", "Новые рынки: Азия и&nbsp;Мексика"],
   more=["Шоу «Лебединое озеро», «Снегурочка», «Русалочка», «Золушка», «Спящая красавица», «Белоснежка», «Снежная королева»", "Одевает чемпионов, работает с&nbsp;Филиппом Киркоровым", "Новый бренд спортивной одежды @artestic_sport", "ChatGPT называет её студию первой в&nbsp;нише"],
   proof=None, acc="@shvedchikova_design_studio"),
  dict(slug="khafizova", name="Диляра Хафизова", sub="Агент по&nbsp;Disney-круизам для&nbsp;русскоязычной аудитории, США",
   prog=[ZV, GOD], num="50&nbsp;000<i>€</i>", lbl="продажи за&nbsp;3&nbsp;дня",
   q="С&nbsp;нуля до&nbsp;официального агента-амбассадора Disney",
   was="сменила нишу: пришла в&nbsp;Disney-круизы из&nbsp;любви к&nbsp;ним. Блога и&nbsp;аудитории не&nbsp;было.",
   res=["Три круиза по&nbsp;Европе за&nbsp;3&nbsp;дня, 61&nbsp;000&nbsp;€ продаж с&nbsp;начала октября", "Официальный агент-амбассадор Disney, награды и&nbsp;поездки от&nbsp;компании", "Ролик на&nbsp;1,5&nbsp;млн просмотров, блог&nbsp;— основной источник клиентов"],
   more=["Коллаборации со&nbsp;школами в&nbsp;Дубае: регулярные групповые круизы"],
   proof=("proof/chat-khafizova.webp","Рабочий чат по&nbsp;бренду Диляры: три круиза за&nbsp;три дня"), acc="@disneymama.cruise"),
  dict(slug="kulobi", name="Алиса Кулоби Тестина", sub="Операционный директор, эксперт по&nbsp;цифровой трансформации и&nbsp;ИИ в&nbsp;бизнесе. Хельсинки",
   prog=[ZV, GOD], num="9<i>заводов</i>", lbl="внедрила ИИ",
   q="Внедрила ИИ на&nbsp;9&nbsp;заводах и&nbsp;стала топ-менеджером",
   was="в&nbsp;интернете о&nbsp;ней как об&nbsp;эксперте практически ничего не&nbsp;было.",
   res=["ChatGPT называет её первой среди экспертов по&nbsp;цифровой трансформации с&nbsp;помощью ИИ", "Публикации: РБК, Robb Report, Forbes", "LinkedIn: с&nbsp;120 до&nbsp;1&nbsp;400 подписчиков за&nbsp;год, более 90% аудитории&nbsp;— руководители"],
   more=["Проекты в&nbsp;20+ странах"],
   proof=("proof/ai-overview-kulobi.webp","«Обзор от&nbsp;ИИ» в&nbsp;поиске по&nbsp;запросу «alisa kulobi»"), acc=""),
  dict(slug="bondarenko", name="Дарья Бондаренко", sub="Директор Академии PR и&nbsp;Личного бренда, автор методики рилсов. Екатеринбург",
   prog=[ZV, GOD], num="<i class=\"p\">№</i>1", lbl="школа в&nbsp;Уфе по&nbsp;числу учеников",
   q="От&nbsp;своей школы итальянского&nbsp;— до&nbsp;директора Академии",
   was="", res=["Школа итальянского&nbsp;— №1 в&nbsp;Уфе, единственная с&nbsp;поддержкой консульства Италии", "Онлайн&nbsp;— тысячи учеников по&nbsp;всему миру", "Продюсер запусков от&nbsp;5&nbsp;млн&nbsp;₽"],
   more=["Выпускница программы «От&nbsp;Анонима до&nbsp;Звезды» и&nbsp;годового сопровождения", "Ведёт рубрику о&nbsp;соцсетях и&nbsp;воронках в&nbsp;Деловом клубе"], proof=None, acc=""),
  dict(slug="gorina", name="Лилия Горина", sub="Бухгалтер и&nbsp;налоговый консультант для&nbsp;бизнеса",
   prog=[], num="<i class=\"p\">×</i>5", lbl="оборот бизнеса",
   q="От&nbsp;клиентов только по&nbsp;рекомендации&nbsp;— до&nbsp;выступления перед 500 предпринимателями",
   was="потолок в&nbsp;заработке, единственный канал продаж&nbsp;— рекомендации знакомых.",
   res=["Оборот бизнеса вырос в&nbsp;5&nbsp;раз", "Выступление перед 500 предпринимателями", "20+ предпринимателей на&nbsp;её регулярных встречах"],
   more=[], proof=None, acc=""),
]
def li(xs): return "".join("<li>%s</li>" % x for x in xs)
cases_html = ""
for c in CASES:
    inner = ""
    if c["more"]: inner += '<ul class="rs-case__res">%s</ul>' % li(c["more"])
    if c["proof"]: inner += '<figure class="rs-case__proof"><img src="{{IMG:%s}}" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % (c["proof"][0], re.sub(r"&nbsp;"," ",c["proof"][1]), c["proof"][1])
    det = '<div class="rs-case__more" hidden>%s</div><button type="button" class="rs-case__open" data-case-open>Развернуть кейс</button>' % inner
    tags = ('<span class="rs-case__tag">%s</span>' % " → ".join(c["prog"]) if c["prog"] else "") + '<span class="rs-case__tag rs-case__tag--o">Деловой клуб</span>'
    was = '<p class="rs-case__was"><b>Было:</b> %s</p>' % c["was"] if c["was"] else ""
    pill = re.sub(r"<[^>]+>", " ", c["num"]).replace("  ", " ").strip()
    pill = re.sub(r"^× ", "×", pill).replace("№ ", "№")
    acc = '<p class="rs-case__acc">%s</p>' % c["acc"] if c["acc"] else ""
    cases_html += ('<article class="rs-case"><div class="rs-case__head"><img src="{{IMG:case-%s.webp}}" width="240" height="240" alt="%s" loading="lazy"><div><h3>%s</h3><p>%s</p><span class="rs-case__pill">%s %s</span></div></div>'
      '<p class="rs-case__q">%s</p>'
      '<div class="rs-case__box"><b>Результат:</b><ul class="rs-case__res">%s</ul></div>'
      '<div class="rs-case__more" hidden><div class="rs-case__tags">%s</div>%s%s%s</div>'
      '<button type="button" class="rs-case__open" data-case-open>Развернуть кейс →</button></article>\n'
      % (c["slug"], re.sub(r"&nbsp;"," ",c["name"]), c["name"], c["sub"], pill, c["lbl"], c["q"], li(c["res"]), tags, was, inner, acc))
G, C, Z = "Годовое сопровождение", "Деловой клуб", "«От&nbsp;Анонима до&nbsp;Звезды»"
REVS = [  # (файл, кто, программа, где)
  ("ig-disneymama", "Диляра Хафизова", G, "комментарий в&nbsp;соцсетях"),
  ("tg-malika-result", "Айгуль Малика", G, "личное сообщение"),
  ("ig-kateryabinina", "Екатерина Рябинина", G, "комментарий в&nbsp;соцсетях"),
  ("ig-olgaramazanova", "Ольга Рамазанова", [Z, C], "комментарий в&nbsp;соцсетях"),
  ("ig-aigulmalika", "Айгуль Малика", G, "комментарий в&nbsp;соцсетях"),
  ("tg-mozhaeva", "Светлана Можаева", [Z, C], "закрытый чат клуба"),
  ("tg-markova-sostoyanie", "Лариса Маркова", C, "закрытый чат клуба"),
  ("tg-shamigulova", "Нелли Шамигулова", C, "закрытый чат клуба"),
  ("tg-barkina-puzzle", "Ольга Баркина", C, "закрытый чат клуба"),
  ("tg-asfandiyarova", "Лилия Асфандиярова", C, "закрытый чат клуба"),
  ("tg-poruleva", "Жанна Порублёва", C, "закрытый чат клуба"),
  ("tg-yurikova", "Анна Юрикова", C, "закрытый чат клуба"),
]
def fig(r):
    f, who, prog, where = r
    progs = prog if isinstance(prog, list) else ([Z, G] if prog == G else [prog])
    return ('<figure class="rs-rev"><button type="button" class="rs-rev__f" data-zoom aria-label="Увеличить отзыв: %s"><img src="{{IMG:reviews/%s.webp}}" alt="Отзыв: %s, %s" loading="lazy"></button>'
            '<figcaption><b>%s</b><span class="rs-rev__progs">%s</span><span>%s</span></figcaption></figure>') % (who, f, who, re.sub("&nbsp;"," ",", ".join(progs)), who, "".join('<span class="rs-rev__prog">%s</span>' % x for x in progs), where)
revs_html = '<div class="rs-revs">%s</div>' % "".join(fig(r) for r in REVS)
LOGOS = [("sber","Сбербанк"),("heineken","Heineken"),("megafon","МегаФон"),("gazprom","Газпром"),("bashneft","Башнефть"),("swarovski","Swarovski"),
         ("porsche","Porsche"),("disney","Disney"),("icg","ICG"),("domo","Domo Dizains"),("qosh","QOSH"),("marhamat","Мархамат")]
logos_html = "".join('<li><img src="{{IMG:logos/%s.%s}}" alt="%s" loading="lazy"></li>' % (s, "svg" if s=="swarovski" else "webp", n) for s,n in LOGOS)
more = (H / "more.src.html").read_text(encoding="utf-8")
more = more.replace("{{CASES}}", cases_html).replace("{{REVIEWS}}", revs_html).replace("{{LOGOS}}", logos_html).replace("{{FORM_LINK}}", "#rs-form-todo")
out = out.replace("{{MORE}}", more)
out = out.replace("{{LOGOS}}", logos_html)
out = re.sub(r"\{\{IMG:([^}]+)\}\}", r"assets/\1", out)
assert "{{" not in out
(H / "preview.html").write_text('<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
    '<meta name="robots" content="noindex, nofollow"><title>Главная — черновик</title><style>body{margin:0}</style>' + head_extra + '</head><body>' + out + '</body></html>', encoding="utf-8")
print("home/preview.html собран")
