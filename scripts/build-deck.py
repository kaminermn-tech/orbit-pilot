#!/usr/bin/env python3
"""Собирает питч-дек Orbit: 6 слайдов 16:9, токены из design/DESIGN.md."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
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


def new_slide(prs, color=BG):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = color
    return s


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
    lines = text.split("\n")
    for i, line in enumerate(lines):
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


def strip_style(shape):
    sp = shape._element
    for el in sp.findall(qn("p:style")):
        sp.remove(el)
    return shape


def rule(slide, x, y, w, color=PLUM, weight=1.5):
    ln = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                                Inches(w), Pt(weight))
    ln.fill.solid()
    ln.fill.fore_color.rgb = color
    ln.line.fill.background()
    return ln


def rect(slide, x, y, w, h, fill=None, line=PLUM, weight=2):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                                Inches(w), Inches(h))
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


def label(slide, left, right, num=""):
    tb(slide, 0.8, 0.42, 6.0, 0.3, f"ORBIT · 2026", 11, SOFT, MONO)
    tb(slide, 7.0, 0.42, 5.5, 0.3, right, 11, SOFT, MONO, align=PP_ALIGN.RIGHT)
    rule(slide, 0.8, 0.78, W - 1.6, PLUM, 1.5)
    if num:
        tb(slide, 0.8, 0.95, 6.0, 0.3, num, 11, CYAN, MONO)


def page(slide, n, total=6):
    tb(slide, W - 1.2, H - 0.55, 0.8, 0.3, f"{n:02d}/{total:02d}", 10, SOFT, MONO,
       align=PP_ALIGN.RIGHT)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def scene_art(slide):
    """Кольца Orbit в правой части титула."""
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


def main():
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)

    # --- 1. Титул ---
    s = new_slide(prs)
    label(s, "", "")
    tb(s, 0.8, 1.45, 6.2, 0.35, "СТУДИЯ ЦИФРОВЫХ ПРОДУКТОВ", 13, CYAN, MONO)
    tb(s, 0.72, 1.95, 7.0, 1.6, "Orbit", 96, PLUM, HEAD, spacing=0.95)
    rect(s, 0.8, 3.62, 3.1, 0.16, PINK, None)
    tb(s, 0.8, 4.05, 6.4, 1.4,
       "Приложения, дизайн и материалы\nдля запуска — из одного источника правды.",
       26, SOFT, BODY, spacing=1.2)
    for i, (n, t) in enumerate((("6 нед", "до MVP"), ("4", "практики"), ("1", "команда"))):
        x = 0.8 + i * 2.35
        tb(s, x, 6.05, 2.0, 0.55, n, 30, PLUM, HEAD, spacing=1.0)
        tb(s, x, 6.58, 2.0, 0.3, t, 11, SOFT, MONO)
    scene_art(s)
    page(s, 1)
    notes(s, "Orbit — студия цифровых продуктов. Мы проектируем приложения, собираем дизайн-системы "
             "и готовим материалы для запуска: бизнес-план, презентацию и видео с озвучкой.")

    # --- 2. Проблема ---
    s = new_slide(prs)
    label(s, "ПИТЧ-ДЕК", "02 / ПРОБЛЕМА")
    tb(s, 0.8, 1.45, 11.0, 1.2, "Запуск распадается на части", 48, PLUM, HEAD, spacing=1.0)
    rows = [
        ("01", "Продукт делает одна команда, дизайн — другая, материалы — третья."),
        ("02", "Цифры в бизнес-плане не совпадают с цифрами в презентации."),
        ("03", "Видео и дек живут отдельно от продукта и устаревают в день релиза."),
    ]
    y = 3.15
    for n, t in rows:
        rule(s, 0.8, y, W - 1.6, LINE, 1)
        tb(s, 0.8, y + 0.28, 0.7, 0.4, n, 16, CYAN, MONO)
        tb(s, 1.75, y + 0.22, 9.9, 0.8, t, 24, SOFT, BODY, spacing=1.15)
        y += 1.18
    rule(s, 0.8, y, W - 1.6, PLUM, 2)
    tb(s, 0.8, y + 0.25, 11.0, 0.4, "ОДИН ПРОДУКТ — ТРИ ВЕРСИИ ПРАВДЫ", 13, PINK, MONO)
    page(s, 2)
    notes(s, "Запуск обычно распадается на части: продукт делает одна команда, дизайн — другая, "
             "материалы — третья. В итоге цифры в плане не совпадают с деком, а видео устаревает "
             "в день релиза.")

    # --- 3. Решение ---
    s = new_slide(prs)
    label(s, "ПИТЧ-ДЕК", "03 / РЕШЕНИЕ")
    tb(s, 0.8, 1.3, 12.0, 0.9, "Четыре практики — один результат", 36, PLUM, HEAD, spacing=1.0)
    cards = [
        ("01", "Приложения", "Веб и мобильные продукты: каркас, интерфейс, бэкенд, тесты, релиз."),
        ("02", "Дизайн", "Дизайн-система с токенами и компонентами, а не набор картинок."),
        ("03", "Бизнес-план", "Рынок, юнит-экономика и три сценария в одной модели."),
        ("04", "Презентации и видео", "Дек и ролик с озвучкой из одного сценария и одних цифр."),
    ]
    for i, (n, title, desc) in enumerate(cards):
        col, row = i % 2, i // 2
        x = 0.8 + col * 6.0
        y = 2.5 + row * 2.2
        rect(s, x, y, 5.75, 1.9, WHITE, PLUM, 2)
        tb(s, x + 0.28, y + 0.22, 0.8, 0.3, n, 12, CYAN, MONO)
        tb(s, x + 0.28, y + 0.55, 5.2, 0.45, title, 21, PLUM, HEAD, spacing=1.0)
        tb(s, x + 0.28, y + 1.05, 5.2, 0.75, desc, 13, SOFT, BODY, spacing=1.2)
    page(s, 3)
    notes(s, "Мы закрываем четыре практики: приложение, дизайн-систему, бизнес-план и материалы "
             "для запуска. Всё строится из одного источника правды, поэтому история продукта "
             "не расходится по версиям.")

    # --- 4. Процесс ---
    s = new_slide(prs)
    label(s, "ПИТЧ-ДЕК", "04 / ПРОЦЕСС")
    tb(s, 0.8, 1.35, 11.5, 0.9, "Четыре фазы и гейты", 44, PLUM, HEAD, spacing=1.0)
    phases = [
        ("01", "Рамка", "Гипотеза, аудитория, метрика успеха.", "гейт: критерий «нет»"),
        ("02", "Каркас", "Дизайн-система, прототип, архитектура.", "гейт: проверка на сценариях"),
        ("03", "Сборка", "Итерации, тесты, превью на каждом шаге.", "гейт: зелёный CI"),
        ("04", "Запуск", "Релиз и материалы для продаж.", "гейт: продукт живёт без нас"),
    ]
    for i, (n, title, desc, gate) in enumerate(phases):
        x = 0.8 + i * 3.05
        tb(s, x, 2.75, 0.9, 0.5, n, 30, PINK, HEAD, spacing=1.0)
        rule(s, x, 3.35, 2.75, PLUM, 2)
        tb(s, x, 3.55, 2.75, 0.45, title, 19, PLUM, HEAD, spacing=1.0)
        tb(s, x, 4.05, 2.7, 1.0, desc, 12.5, SOFT, BODY, spacing=1.25)
        rect(s, x, 5.35, 2.55, 0.5, None, CYAN, 1.5)
        tb(s, x + 0.12, 5.47, 2.3, 0.3, gate.upper(), 9, CYAN, MONO)
    tb(s, 0.8, 6.35, 11.0, 0.4, "ГЕЙТ — ЭТО КРИТЕРИЙ, ПО КОТОРОМУ МЫ ГОВОРИМ «НЕТ»", 12, PINK, MONO)
    page(s, 4)
    notes(s, "Работа идёт в четыре фазы: рамка, каркас, сборка и запуск. Между фазами — гейты: "
             "критерий, по которому мы честно говорим «нет» и не тащим дальше то, что не работает.")

    # --- 5. Результат ---
    s = new_slide(prs)
    label(s, "ПИТЧ-ДЕК", "05 / РЕЗУЛЬТАТ")
    tb(s, 0.8, 1.35, 7.5, 0.9, "Что остаётся у вас", 44, PLUM, HEAD, spacing=1.0)
    outs = [
        ("01", "Работающее приложение", "Код, тесты, CI и превью на каждый PR."),
        ("02", "Дизайн-система", "Токены, компоненты и правила — команда собирает экраны сама."),
        ("03", "Финмодель", "Три сценария, формулы и пересчёт под новые вводные."),
        ("04", "Дек и ролик", "PPTX, PDF и MP4 с озвучкой из одного сценария."),
    ]
    y = 2.7
    for n, title, desc in outs:
        tb(s, 0.8, y, 0.7, 0.35, n, 12, CYAN, MONO)
        tb(s, 1.55, y - 0.08, 5.3, 0.4, title, 17, PLUM, BODY, bold=True, spacing=1.0)
        tb(s, 1.55, y + 0.34, 5.3, 0.5, desc, 12, SOFT, BODY, spacing=1.2)
        y += 1.02
    rect(s, 7.35, 2.55, 5.2, 3.35, PINK, PLUM, 3)
    tb(s, 7.7, 2.85, 4.5, 1.2, "6 недель\nдо MVP", 42, BLACK, HEAD, spacing=1.0)
    tb(s, 7.7, 4.55, 4.4, 0.9,
       "Срок фиксируем на старте и пересматриваем только вместе с объёмом.",
       14, BLACK, BODY, spacing=1.25)
    tb(s, 0.8, 6.55, 11.0, 0.4, "ИСХОДНИКИ, СКРИПТЫ И МОДЕЛЬ — В РЕПОЗИТОРИИ", 12, SOFT, MONO)
    page(s, 5)
    notes(s, "На выходе остаются работающее приложение, дизайн-система, финмодель на три сценария "
             "и материалы для запуска: дек, PDF и ролик с озвучкой. Срок до MVP — около шести недель.")

    # --- 6. Контакт ---
    s = new_slide(prs, PINK)
    label(s, "ПИТЧ-ДЕК", "06 / КОНТАКТ")
    tb(s, 0.8, 1.6, 12.0, 0.9, "Расскажите, что запускаете", 40, BLACK, HEAD, spacing=1.0)
    tb(s, 0.8, 3.15, 6.8, 1.2, "30 минут, чтобы понять,\nсходимся ли мы по срокам и задаче.",
       20, BLACK, BODY, spacing=1.25)
    rect(s, 0.8, 4.75, 6.6, 0.95, WHITE, PLUM, 3)
    tb(s, 1.1, 4.94, 6.0, 0.6, "hello@orbit.studio", 28, PLUM, HEAD, spacing=1.0)
    tb(s, 0.8, 6.35, 11.0, 0.4, "ORBIT.STUDIO · 2026", 12, BLACK, MONO)
    page(s, 6)
    notes(s, "Если у вас есть продукт, который пора запускать, — напишите. Тридцать минут, чтобы "
             "понять, сходимся ли мы по срокам и задаче.")

    prs.save("artifacts/orbit-pitch.pptx")
    print("saved artifacts/orbit-pitch.pptx", len(prs.slides.__iter__.__self__._sldIdLst), "slides")


if __name__ == "__main__":
    main()
