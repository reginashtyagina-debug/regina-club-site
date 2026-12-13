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

CASES = [
  ("asfandiyarova", "Лилия Асфандиярова", "Дизайнер-декоратор интерьера, 20&nbsp;лет практики, Уфа", "×4", "общий доход",
   "От&nbsp;двух проектов в&nbsp;месяц&nbsp;— до&nbsp;ведущего дизайнера «Квартирного вопроса» на&nbsp;НТВ",
   ["Ведущий дизайнер программы «Квартирный вопрос» на&nbsp;НТВ с&nbsp;2023 года", "Проекты от&nbsp;500&nbsp;тыс.&nbsp;₽, заказы из&nbsp;соцсетей от&nbsp;1&nbsp;млн&nbsp;₽", "Конверсия с&nbsp;выступлений в&nbsp;продажу&nbsp;— до&nbsp;100%"],
   ["Онлайн-продукты с&nbsp;оборотом более 1&nbsp;млн&nbsp;₽", "По&nbsp;версии ChatGPT&nbsp;— самый высокооплачиваемый дизайнер в&nbsp;городе"], "@asfan_design"),
  ("yagodkin", "Николай Ягодкин", "Основатель школы Advance, эксперт по&nbsp;развитию интеллекта, Санкт-Петербург", "15,9&nbsp;млн&nbsp;₽", "запуск за&nbsp;2&nbsp;недели",
   "Новое направление&nbsp;— через систему, а&nbsp;не&nbsp;через рекламу",
   ["Запуск на&nbsp;15,9&nbsp;млн&nbsp;₽ точечными действиями с&nbsp;базой", "Эксперт Первого канала и&nbsp;НТВ", "Системная модель для&nbsp;масштабирования нового направления"],
   [], "@yagodkin.brain"),
  ("shvedchikova", "Анастасия Шведчикова", "Дизайнер одежды, основатель студии сценических костюмов, Москва", "×10", "объём заказов",
   "От&nbsp;частных клиентов&nbsp;— к&nbsp;масштабным ледовым шоу",
   ["Костюмы для&nbsp;ледовых шоу Яны Рудковской и&nbsp;Евгения Плющенко", "Коллаборация с&nbsp;Александрой Трусовой, серебряным призёром Олимпийских игр", "Новые рынки: Азия и&nbsp;Мексика"],
   ["Шоу «Лебединое озеро», «Снегурочка», «Русалочка», «Золушка», «Спящая красавица», «Белоснежка», «Снежная королева»", "Новый бренд спортивной одежды @artestic_sport", "ChatGPT называет её студию первой в&nbsp;нише"], "@shvedchikova_design_studio"),
  ("khafizova", "Диляра Хафизова", "Агент по&nbsp;Disney-круизам для&nbsp;русскоязычной аудитории, США", "1,5&nbsp;млн", "просмотров одного ролика",
   "С&nbsp;нуля до&nbsp;официального агента-амбассадора Disney",
   ["Блог стал основным источником клиентов", "Официальный агент-амбассадор Disney, награды и&nbsp;поездки от&nbsp;компании", "Коллаборации со&nbsp;школами в&nbsp;Дубае: регулярные групповые круизы"],
   ["Сменила нишу: пришла в&nbsp;Disney-круизы из&nbsp;любви к&nbsp;ним. Блога и&nbsp;аудитории не&nbsp;было"], "@disneymama.cruise"),
  ("kulobi", "Алиса Кулоби Тестина", "Операционный директор, эксперт по&nbsp;цифровой трансформации и&nbsp;ИИ в&nbsp;бизнесе. Хельсинки", "9&nbsp;заводов", "внедрила ИИ",
   "От&nbsp;специалиста&nbsp;— к&nbsp;топ-менеджеру международной компании",
   ["Внедрила ИИ на&nbsp;9&nbsp;заводах и&nbsp;вышла на&nbsp;позицию топ-менеджера", "Публикации в&nbsp;Forbes и&nbsp;РБК", "Нейросети называют её экспертом по&nbsp;ИИ в&nbsp;бизнесе"],
   ["LinkedIn: с&nbsp;120 до&nbsp;1&nbsp;400 подписчиков за&nbsp;год", "Проекты в&nbsp;20+ странах"], ""),
  ("bondarenko", "Дарья Бондаренко", "Директор Академии PR и&nbsp;Личного бренда, автор методики рилсов. Екатеринбург", "№1", "школа в&nbsp;Уфе по&nbsp;числу учеников",
   "Своя школа итальянского и&nbsp;продюсирование запусков",
   ["Школа итальянского&nbsp;— №1 в&nbsp;Уфе, единственная с&nbsp;поддержкой консульства Италии", "Онлайн&nbsp;— тысячи учеников по&nbsp;всему миру", "Продюсер запусков от&nbsp;5&nbsp;млн&nbsp;₽"],
   [], ""),
]
def li(xs): return "".join("<li>%s</li>" % x for x in xs)
cases_html = ""
for slug, name, sub, num, lbl, q, res, more, acc in CASES:
    det = '<details><summary>Развернуть кейс</summary><ul class="rs-case__res">%s</ul></details>' % li(more) if more else ""
    cases_html += ('<article class="rs-case"><div class="rs-case__head"><img src="{{IMG:case-%s.webp}}" width="240" height="240" alt="%s" loading="lazy"><div><h3>%s</h3><p>%s</p></div></div>'
      '<div class="rs-case__box"><div class="rs-case__num">%s</div><div class="rs-case__lbl">%s</div><p class="rs-case__q">%s</p><ul class="rs-case__res">%s</ul>%s%s</div></article>\n'
      % (slug, name.replace("&nbsp;"," "), name, sub, num, lbl, q, li(res), det, '<p class="rs-case__acc">%s</p>' % acc if acc else ""))
REVS = [("ig-olgaramazanova","Комментарий в социальных сетях"),("ig-disneymama","Комментарий в социальных сетях"),("tg-malika-result","Личное сообщение"),
        ("tg-asfandiyarova","Личное сообщение"),("tg-mozhaeva","Из закрытого чата клуба"),("ig-aigulmalika","Комментарий в социальных сетях"),
        ("ig-kateryabinina","Комментарий в социальных сетях"),("tg-yurikova","Из закрытого чата"),("tg-markova-sostoyanie","Из закрытого чата клуба"),
        ("tg-poruleva","Личное сообщение"),("tg-shamigulova","Личное сообщение"),("tg-barkina-puzzle","Из закрытого чата клуба")]
def fig(r): return '<figure class="rs-rev"><div class="rs-rev__f"><img src="{{IMG:reviews/%s.webp}}" alt="Отзыв участника Академии" loading="lazy"></div><figcaption>%s</figcaption></figure>' % r
revs_html = '<div class="rs-revs">%s</div><div class="rs-revs rs-revs--more">%s</div>' % ("".join(fig(r) for r in REVS[:6]), "".join(fig(r) for r in REVS[6:]))
LOGOS = [("sber","Сбербанк"),("heineken","Heineken"),("megafon","МегаФон"),("gazprom","Газпром"),("bashneft","Башнефть"),("swarovski","Swarovski"),
         ("porsche","Porsche"),("disney","Disney"),("icg","ICG"),("domo","Domo Dizains"),("qosh","QOSH"),("marhamat","Мархамат")]
logos_html = "".join('<li><img src="{{IMG:logos/%s.%s}}" alt="%s" loading="lazy"></li>' % (s, "svg" if s=="swarovski" else "webp", n) for s,n in LOGOS)
more = (H / "more.src.html").read_text(encoding="utf-8")
more = more.replace("{{CASES}}", cases_html).replace("{{REVIEWS}}", revs_html).replace("{{LOGOS}}", logos_html).replace("{{FORM_LINK}}", "#rs-form-todo")
out = out.replace("{{MORE}}", more)
out = re.sub(r"\{\{IMG:([^}]+)\}\}", r"assets/\1", out)
assert "{{" not in out
(H / "preview.html").write_text('<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
    '<meta name="robots" content="noindex, nofollow"><title>Главная — черновик</title><style>body{margin:0}</style>' + head_extra + '</head><body>' + out + '</body></html>', encoding="utf-8")
print("home/preview.html собран")
