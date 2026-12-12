#!/usr/bin/env python3
"""Собирает питч-дек Orbit на двух языках: 6 слайдов 16:9, токены из design/DESIGN.md."""
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

BG = RGBColor(0xFD, 0xF2, 0xF8)
PLUM = RGBColor(0x83, 0x18, 0x43)
PINK = RGBColor(0xEC, 0x48, 0x99)
CYAN = RGBColor(0x08, 0x91, 0xB2)
LINE = RGBColor(0xF9, 0xA8, 0xD4)
SOFT = RGBColor(0x5B, 0x3A, 0x4A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BLACK = RGBColor(0x00, 0x00, 0x00)

HEAD = "Arial Black"
BODY = "Helvetica Neue"
MONO = "Menlo"

W, H = 13.333, 7.5

T = {
    "ru": {
        "eyebrow": "СТУДИЯ ЦИФРОВЫХ ПРОДУКТОВ",
        "sub": "Приложения, дизайн и материалы\nдля запуска — из одного источника правды.",
        "stats": (("6 нед", "до MVP"), ("4", "практики"), ("1", "команда")),
        "problem": "Запуск распадается на части",
        "rows": (
            ("01", "Продукт делает одна команда, дизайн — другая, материалы — третья."),
            ("02", "Цифры в бизнес-плане не совпадают с цифрами в презентации."),
            ("03", "Видео и дек живут отдельно от продукта и устаревают в день релиза."),
        ),
        "problem_footer": "ОДИН ПРОДУКТ — ТРИ ВЕРСИИ ПРАВДЫ",
        "solution": "Четыре практики — один результат",
        "cards": (
            ("01", "Приложения", "Веб и мобильные продукты: каркас, интерфейс, бэкенд, тесты, релиз."),
            ("02", "Дизайн", "Дизайн-система с токенами и компонентами, а не набор картинок."),
            ("03", "Бизнес-план", "Рынок, юнит-экономика и три сценария в одной модели."),
            ("04", "Презентации и видео", "Дек и ролик с озвучкой из одного сценария и одних цифр."),
        ),
        "process": "Четыре фазы и гейты",
        "phases": (
            ("01", "Рамка", "Гипотеза, аудитория, метрика успеха.", "гейт: критерий «нет»"),
            ("02", "Каркас", "Дизайн-система, прототип, архитектура.", "гейт: проверка на сценариях"),
            ("03", "Сборка", "Итерации, тесты, превью на каждом шаге.", "гейт: зелёный CI"),
            ("04", "Запуск", "Релиз и материалы для продаж.", "гейт: продукт живёт без нас"),
        ),
        "process_footer": "ГЕЙТ — ЭТО КРИТЕРИЙ, ПО КОТОРОМУ МЫ ГОВОРИМ «НЕТ»",
        "result": "Что остаётся у вас",
        "outs": (
            ("01", "Работающее приложение", "Код, тесты, CI и превью на каждый PR."),
            ("02", "Дизайн-система", "Токены, компоненты и правила — команда собирает экраны сама."),
            ("03", "Финмодель", "Три сценария, формулы и пересчёт под новые вводные."),
            ("04", "Дек и ролик", "PPTX, PDF и MP4 с озвучкой из одного сценария."),
        ),
        "badge": "6 недель\nдо MVP",
        "badge_note": "Срок фиксируем на старте и пересматриваем только вместе с объёмом.",
        "result_footer": "ИСХОДНИКИ, СКРИПТЫ И МОДЕЛЬ — В РЕПОЗИТОРИИ",
        "contact": "Расскажите, что запускаете",
        "contact_sub": "30 минут, чтобы понять,\nсходимся ли мы по срокам и задаче.",
        "contact_footer": "ORBIT · ДЕМО · 2026",
    },
    "en": {
        "eyebrow": "DIGITAL PRODUCT STUDIO",
        "sub": "Apps, design and launch materials\nfrom a single source of truth.",
        "stats": (("6 wks", "to MVP"), ("4", "practices"), ("1", "team")),
        "problem": "Launch falls apart",
        "rows": (
            ("01", "One team builds the product, another designs it, a third writes the deck."),
            ("02", "The business plan numbers do not match the presentation."),
            ("03", "Video and deck live apart from the product and go stale on release day."),
        ),
        "problem_footer": "ONE PRODUCT — THREE VERSIONS OF THE TRUTH",
        "solution": "Four practices — one result",
        "cards": (
            ("01", "Apps", "Web and mobile products: skeleton, UI, backend, tests, release."),
            ("02", "Design", "A design system with tokens and components, not a folder of pictures."),
            ("03", "Business plan", "Market, unit economics and three scenarios in one model."),
            ("04", "Presentations & video", "Deck and voiced video from one script and one set of numbers."),
        ),
        "process": "Four phases and gates",
        "phases": (
            ("01", "Frame", "Hypothesis, audience, success metric.", "gate: criterion for «no»"),
            ("02", "Skeleton", "Design system, prototype, architecture.", "gate: tested on scenarios"),
            ("03", "Build", "Iterations, tests, preview on every step.", "gate: green CI"),
            ("04", "Launch", "Release and sales materials.", "gate: runs without us"),
        ),
        "process_footer": "A GATE IS A CRITERION FOR SAYING «NO»",
        "result": "What you keep",
        "outs": (
            ("01", "Working app", "Code, tests, CI and a preview on every PR."),
            ("02", "Design system", "Tokens, components, rules — the team ships screens itself."),
            ("03", "Financial model", "Three scenarios, formulas, recalculated for new inputs."),
            ("04", "Deck and video", "PPTX, PDF and a voiced MP4 from one script."),
        ),
        "badge": "6 weeks\nto MVP",
        "badge_note": "We fix the date at kickoff and revise it only with scope.",
        "result_footer": "SOURCES, SCRIPTS AND THE MODEL LIVE IN THE REPO",
        "contact": "Tell us what you're launching",
        "contact_sub": "30 minutes to see\nif we fit your timeline and scope.",
        "contact_footer": "ORBIT · DEMO · 2026",
    },
}

NOTES = {
    "ru": (
        "Orbit — студия цифровых продуктов. Мы проектируем приложения, собираем дизайн-системы "
        "и готовим материалы для запуска: бизнес-план, презентацию и видео с озвучкой.",
        "Запуск обычно распадается на части: продукт делает одна команда, дизайн — другая, "
        "материалы — третья. В итоге цифры в плане не совпадают с деком, а видео устаревает "
        "в день релиза.",
        "Мы закрываем четыре практики: приложение, дизайн-систему, бизнес-план и материалы "
        "для запуска. Всё строится из одного источника правды.",
        "Работа идёт в четыре фазы: рамка, каркас, сборка и запуск. Между фазами — гейты: "
        "критерий, по которому мы честно говорим «нет».",
        "На выходе остаются работающее приложение, дизайн-система, финмодель на три сценария "
        "и материалы для запуска. Срок до MVP — около шести недель.",
        "Если у вас есть продукт, который пора запускать, — напишите. Тридцать минут, чтобы "
        "понять, сходимся ли мы по срокам.",
    ),
    "en": (
        "Orbit is a digital product studio. We design and build apps, design systems and launch "
        "materials: a business plan, a presentation and a voiced video.",
        "Launch usually falls apart: one team builds the product, another designs it, a third "
        "writes the deck. The numbers in the plan stop matching the deck, and the video goes "
        "stale on release day.",
        "We cover four practices: the app, the design system, the business plan and the launch "
        "materials. Everything is built from a single source of truth.",
        "The work runs in four phases: frame, skeleton, build, launch. Between the phases there "
        "are gates — a criterion for honestly saying no.",
        "What you keep is a working app, a design system, a three-scenario financial model and "
        "launch materials. Time to MVP is about six weeks.",
        "If you have a product that is ready to launch, write to us. Thirty minutes to see if we "
        "fit your timeline.",
    ),
}


def new_slide(prs, color=BG):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = color
    return s


def strip_style(shape):
    sp = shape._element
    for el in sp.findall(qn("p:style")):
        sp.remove(el)
    return shape


def tb(slide, x, y, w, h, text, size, color=PLUM, font=BODY, bold=False,
       align=PP_ALIGN.LEFT, spacing=1.06, after=0, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        p.space_after = Pt(after)
        r = p.add_run()
        r.text = line
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.name = font
        r.font.color.rgb = color
    return box


def rule(slide, x, y, w, color=PLUM, weight=1.5):
    ln = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Pt(weight))
    ln.fill.solid()
    ln.fill.fore_color.rgb = color
    ln.line.fill.background()
    strip_style(ln)
    return ln


def rect(slide, x, y, w, h, fill=None, line=PLUM, weight=2):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
        sh.line.width = Pt(weight)
    sh.shadow.inherit = False
    strip_style(sh)
    return sh


def label(slide, left, right):
    tb(slide, 0.8, 0.42, 6.0, 0.3, "ORBIT · 2026", 11, SOFT, MONO)
    tb(slide, 7.0, 0.42, 5.5, 0.3, right, 11, SOFT, MONO, align=PP_ALIGN.RIGHT)
    rule(slide, 0.8, 0.78, W - 1.6, PLUM, 1.5)


def page(slide, n, total=6):
    tb(slide, W - 1.2, H - 0.55, 0.8, 0.3, f"{n:02d}/{total:02d}", 10, SOFT, MONO,
       align=PP_ALIGN.RIGHT)


def scene_art(slide):
    cx, cy, r = 10.35, 3.55, 2.15
    for radius, color, width, dash in ((r, PLUM, 1.25, True), (r - 0.55, CYAN, 2.0, False),
                                       (r - 1.1, PLUM, 1.25, True)):
        ring = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - radius), Inches(cy - radius),
                                      Inches(radius * 2), Inches(radius * 2))
        ring.fill.background()
        ring.line.color.rgb = color
        ring.line.width = Pt(width)
        if dash:
            ring.line.dash_style = 4
        ring.shadow.inherit = False
        strip_style(ring)
    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - 0.16), Inches(cy - 0.16),
                                 Inches(0.32), Inches(0.32))
    dot.fill.solid()
    dot.fill.fore_color.rgb = PINK
    dot.line.color.rgb = PLUM
    dot.line.width = Pt(2)
    dot.shadow.inherit = False
    strip_style(dot)


def build(lang):
    t = T[lang]
    n = NOTES[lang]
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)

    # 1. Титул
    s = new_slide(prs)
    label(s, "", "")
    tb(s, 0.8, 1.45, 6.2, 0.35, t["eyebrow"], 13, CYAN, MONO)
    tb(s, 0.72, 1.95, 7.0, 1.6, "Orbit", 96, PLUM, HEAD, spacing=0.95)
    rect(s, 0.8, 3.62, 3.1, 0.16, PINK, None)
    tb(s, 0.8, 4.05, 6.4, 1.4, t["sub"], 26, SOFT, BODY, spacing=1.2)
    for i, (num, cap) in enumerate(t["stats"]):
        x = 0.8 + i * 2.35
        tb(s, x, 6.05, 2.0, 0.55, num, 30, PLUM, HEAD, spacing=1.0)
        tb(s, x, 6.58, 2.0, 0.3, cap, 11, SOFT, MONO)
    scene_art(s)
    page(s, 1)
    s.notes_slide.notes_text_frame.text = n[0]

    # 2. Проблема
    s = new_slide(prs)
    label(s, "PITCH DECK" if lang == "en" else "ПИТЧ-ДЕК", f"02 / {'PROBLEM' if lang == 'en' else 'ПРОБЛЕМА'}")
    tb(s, 0.8, 1.45, 11.0, 1.2, t["problem"], 46, PLUM, HEAD, spacing=1.0)
    y = 3.15
    for num, text in t["rows"]:
        rule(s, 0.8, y, W - 1.6, LINE, 1)
        tb(s, 0.8, y + 0.28, 0.7, 0.4, num, 16, CYAN, MONO)
        tb(s, 1.75, y + 0.22, 9.9, 0.8, text, 22, SOFT, BODY, spacing=1.15)
        y += 1.18
    rule(s, 0.8, y, W - 1.6, PLUM, 2)
    tb(s, 0.8, y + 0.25, 11.0, 0.4, t["problem_footer"], 12, PINK, MONO)
    page(s, 2)
    s.notes_slide.notes_text_frame.text = n[1]

    # 3. Решение
    s = new_slide(prs)
    label(s, "PITCH DECK" if lang == "en" else "ПИТЧ-ДЕК", f"03 / {'SOLUTION' if lang == 'en' else 'РЕШЕНИЕ'}")
    tb(s, 0.8, 1.3, 12.0, 0.9, t["solution"], 36, PLUM, HEAD, spacing=1.0)
    for i, (num, title, desc) in enumerate(t["cards"]):
        col, row = i % 2, i // 2
        x = 0.8 + col * 6.0
        y = 2.5 + row * 2.2
        rect(s, x, y, 5.75, 1.9, WHITE, PLUM, 2)
        tb(s, x + 0.28, y + 0.22, 0.8, 0.3, num, 12, CYAN, MONO)
        tb(s, x + 0.28, y + 0.55, 5.2, 0.45, title, 20, PLUM, HEAD, spacing=1.0)
        tb(s, x + 0.28, y + 1.05, 5.2, 0.75, desc, 12.5, SOFT, BODY, spacing=1.2)
    page(s, 3)
    s.notes_slide.notes_text_frame.text = n[2]

    # 4. Процесс
    s = new_slide(prs)
    label(s, "PITCH DECK" if lang == "en" else "ПИТЧ-ДЕК", f"04 / {'PROCESS' if lang == 'en' else 'ПРОЦЕСС'}")
    tb(s, 0.8, 1.35, 11.5, 0.9, t["process"], 44, PLUM, HEAD, spacing=1.0)
    for i, (num, title, desc, gate) in enumerate(t["phases"]):
        x = 0.8 + i * 3.05
        tb(s, x, 2.75, 0.9, 0.5, num, 30, PINK, HEAD, spacing=1.0)
        rule(s, x, 3.35, 2.75, PLUM, 2)
        tb(s, x, 3.55, 2.75, 0.45, title, 18, PLUM, HEAD, spacing=1.0)
        tb(s, x, 4.05, 2.7, 1.0, desc, 12, SOFT, BODY, spacing=1.25)
        rect(s, x, 5.35, 2.55, 0.5, None, CYAN, 1.5)
        tb(s, x + 0.12, 5.47, 2.3, 0.3, gate.upper(), 9, CYAN, MONO)
    tb(s, 0.8, 6.35, 11.0, 0.4, t["process_footer"], 11, PINK, MONO)
    page(s, 4)
    s.notes_slide.notes_text_frame.text = n[3]

    # 5. Результат
    s = new_slide(prs)
    label(s, "PITCH DECK" if lang == "en" else "ПИТЧ-ДЕК", f"05 / {'OUTCOME' if lang == 'en' else 'РЕЗУЛЬТАТ'}")
    tb(s, 0.8, 1.35, 7.5, 0.9, t["result"], 44, PLUM, HEAD, spacing=1.0)
    y = 2.7
    for num, title, desc in t["outs"]:
        tb(s, 0.8, y, 0.7, 0.35, num, 12, CYAN, MONO)
        tb(s, 1.55, y - 0.08, 5.3, 0.4, title, 17, PLUM, BODY, bold=True, spacing=1.0)
        tb(s, 1.55, y + 0.34, 5.3, 0.5, desc, 12, SOFT, BODY, spacing=1.2)
        y += 1.02
    rect(s, 7.35, 2.55, 5.2, 3.35, PINK, PLUM, 3)
    tb(s, 7.7, 2.85, 4.5, 1.2, t["badge"], 42, BLACK, HEAD, spacing=1.0)
    tb(s, 7.7, 4.55, 4.4, 0.9, t["badge_note"], 14, BLACK, BODY, spacing=1.25)
    tb(s, 0.8, 6.55, 11.0, 0.4, t["result_footer"], 11, SOFT, MONO)
    page(s, 5)
    s.notes_slide.notes_text_frame.text = n[4]

    # 6. Контакт
    s = new_slide(prs, PINK)
    label(s, "PITCH DECK" if lang == "en" else "ПИТЧ-ДЕК", f"06 / {'CONTACT' if lang == 'en' else 'КОНТАКТ'}")
    tb(s, 0.8, 1.6, 12.0, 0.9, t["contact"], 40, BLACK, HEAD, spacing=1.0)
    tb(s, 0.8, 3.15, 6.8, 1.2, t["contact_sub"], 20, BLACK, BODY, spacing=1.25)
    rect(s, 0.8, 4.75, 6.6, 0.95, WHITE, PLUM, 3)
    tb(s, 1.1, 4.94, 6.0, 0.6, "hello@example.com", 28, PLUM, HEAD, spacing=1.0)
    tb(s, 0.8, 6.35, 11.0, 0.4, t["contact_footer"], 12, BLACK, MONO)
    page(s, 6)
    s.notes_slide.notes_text_frame.text = n[5]

    out = "artifacts/orbit-pitch.pptx" if lang == "ru" else "artifacts/orbit-pitch-en.pptx"
    prs.save(out)
    print(f"saved {out}: 6 slides")


if __name__ == "__main__":
    for lang in (sys.argv[1:] or ["ru", "en"]):
        build(lang)
