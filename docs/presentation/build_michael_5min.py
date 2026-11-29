"""Michael's 5-minute report: algorithms and the benchmark. No delivery route."""

from __future__ import annotations

import shutil

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

OUT = r"e:\Documents\Projects\fil-foods\docs\presentation\FIL_Foods_Michael_5min.pptx"
ALSO = r"c:\Users\micha\Downloads\FIL_Foods_Michael_5min.pptx"
CASES = r"e:\Documents\Projects\fil-foods\docs\presentation\figures\bench_cases.png"

W, H = 13.333, 7.5
BLACK = RGBColor(0x00, 0x00, 0x00)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREEN = BLACK
DEEP = BLACK
CREAM = WHITE
INK = BLACK
MUTED = BLACK
GOLD = BLACK
GOLD_SOFT = BLACK
LINE = BLACK
SOFT = WHITE
SPEAKER = "Michael Angelo C. Gamet"
TOTAL = 7


def add_text(slide, text, x, y, w, h, size, color, bold=False, align=PP_ALIGN.LEFT):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = shape.text_frame
    frame.word_wrap = True
    frame.auto_size = None
    frame.margin_left = Emu(0)
    frame.margin_right = Emu(0)
    frame.margin_top = Emu(0)
    frame.margin_bottom = Emu(0)
    for index, line in enumerate(text.split("\n")):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.alignment = align
        paragraph.space_before = Pt(0)
        paragraph.space_after = Pt(0)
        run = paragraph.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
        run.font.name = "Calibri"
        rpr = run._r.get_or_add_rPr()
        latin = rpr.find(qn("a:latin"))
        if latin is None:
            latin = rpr.makeelement(qn("a:latin"), {})
            rpr.append(latin)
        latin.set("typeface", "Calibri")
    return shape


def rect(slide, x, y, w, h, fill, line=None, radius=0.0):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(1)
    return shape


def blank(prs, cream=True):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = WHITE
    return slide


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


def footer(slide, page):
    add_text(slide, f"F.I.L. FOODS   ·   {SPEAKER}", 0.48, 7.08, 9.2, 0.28, 12, GREEN, True)
    add_text(slide, f"{page}  /  {TOTAL}", 10.6, 7.08, 2.2, 0.28, 12, MUTED, False, PP_ALIGN.RIGHT)


def kicker(slide, text):
    add_text(slide, text, 0.48, 0.26, 12.3, 0.26, 13, GREEN, True)


def title_of(slide, text):
    add_text(slide, text, 0.48, 0.52, 12.3, 0.52, 28, DEEP, True)


def build():
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)
    prs.core_properties.title = "FIL Foods — Algorithms and benchmark"
    prs.core_properties.author = SPEAKER
    prs.core_properties.subject = "Five-minute report. Algorithms and benchmark."
    slide_title(prs)
    slide_checklist(prs)
    slide_search(prs)
    slide_day(prs)
    slide_cases(prs)
    slide_time(prs)
    slide_close(prs)
    prs.save(OUT)
    try:
        shutil.copyfile(OUT, ALSO)
        print(ALSO)
    except OSError as error:
        print("downloads copy skipped:", error)
    print(OUT)


def slide_title(prs):
    slide = blank(prs)
    add_text(slide, "LEAD PROGRAMMER   ·   5-MINUTE REPORT", 0.7, 1.35, 11, 0.32, 14, BLACK, True)
    add_text(slide, "Algorithms\nand the benchmark.", 0.7, 1.85, 11, 1.8, 44, BLACK, True)
    add_text(slide, "Michael Angelo C. Gamet", 0.7, 4.15, 10, 0.4, 22, BLACK, True)
    add_text(slide, "F.I.L. FOODS   ·   Group 4   ·   III-BCSAD", 0.7, 4.65, 10, 0.35, 16, BLACK)
    add_text(slide, "Search, the day of meals, and what the notebook measured.", 0.7, 5.7, 10, 0.35, 16, BLACK)
    notes(
        slide,
        "0:00 to 0:20.\n\n"
        "F.I.L. FOODS uses five algorithms in this report. Search and the day of meals each have a baseline, "
        "and a version the app keeps. I will map each feature, then read what the benchmark measured.",
    )


def slide_checklist(prs):
    slide = blank(prs)
    kicker(slide, "MICHAEL ANGELO C. GAMET   ·   LEAD PROGRAMMER")
    title_of(slide, "Feature to algorithm.")
    rows = [
        ("FAQ and order search", "1  Substring match", "Kept", "Letters in order. Listed above a typo."),
        ("Tests and the notebook only", "2  Levenshtein distance", "Baseline", "Insert, delete, or replace. A swap costs 2."),
        ("Meals, Orders, FAQ, Admin orders", "3  Optimal String Alignment", "Kept", "A neighbour swap costs 1. The typo tier."),
        ("Tests and the notebook only", "4  Greedy equal-share", "Baseline", "Each slot picks alone. Can break the ceilings."),
        ("Suggest a day of meals", "5  Exhaustive search", "Kept", "Best plan inside the calorie and fat ceilings."),
    ]
    for index, (feature, algo, role, what) in enumerate(rows):
        y = 1.35 + index * 1.05
        rect(slide, 0.48, y, 12.35, 0.96, WHITE, LINE, 0.04)
        add_text(slide, feature, 0.75, y + 0.26, 3.5, 0.45, 15, DEEP, True)
        add_text(slide, algo, 4.35, y + 0.26, 3.6, 0.45, 15, INK, True)
        add_text(slide, role, 8.05, y + 0.26, 1.3, 0.45, 15, BLACK, True)
        add_text(slide, what, 9.4, y + 0.26, 3.2, 0.5, 14, INK)
    footer(slide, 2)
    notes(
        slide,
        "0:20 to 1:25.\n\n"
        "Cleaning the text is not one of them. Before any comparison, the app lowercases, strips accents, and collapses spaces. "
        "Ána and ana are the same word. That step runs first.\n\n"
        "Substring is the exact tier of FAQ search and customer order search. password is found. pasword is not. Exact hits are listed first. "
        "Meal search and Admin orders use an equal-word check inside Optimal String Alignment.\n\n"
        "Levenshtein is the baseline. A swap of two neighbours costs two. No screen calls it.\n\n"
        "Optimal String Alignment is what the search boxes keep. carols to carlos is one. "
        "That is Meals search, Orders search, Help, FAQ, and Admin orders.\n\n"
        "Greedy equal-share is the meal baseline. Each slot picks alone, and the day can break a ceiling.\n\n"
        "Exhaustive search tries every combination and keeps the best plan inside the calorie and fat ceilings. "
        "On the Menu, open Daily nutrition targets, then Suggest a day of meals. The panel starts collapsed. The benchmark still measures it. "
        "Dijkstra is on the written checklist, on the delivery brief. This five-minute report does not open that screen.",
    )


def slide_search(prs):
    slide = blank(prs)
    kicker(slide, "MICHAEL ANGELO C. GAMET   ·   SEARCH")
    title_of(slide, "A swap is one mistake. A short name shows it.")
    blocks = [
        ("Used first", "Substring", "FAQ and customer orders. Exact hits sort above typos. Meal and Admin search use an equal word, then OSA."),
        ("What the screens keep", "Optimal String Alignment", "carols to carlos is 1. jhon to john is 1. A four-letter word allows one mistake, so John is found."),
        ("Baseline only", "Levenshtein", "The same swap costs 2, so jhon misses John. On Carlos, six letters allow two mistakes, so both still pass."),
    ]
    for index, (tag, head, body) in enumerate(blocks):
        x = 0.48 + index * 4.2
        rect(slide, x, 1.4, 4.0, 3.35, WHITE, LINE, 0.04)
        add_text(slide, tag.upper(), x + 0.22, 1.62, 3.55, 0.4, 12, BLACK, True)
        add_text(slide, head, x + 0.22, 2.1, 3.55, 0.85, 20, DEEP, True)
        add_text(slide, body, x + 0.22, 3.05, 3.55, 1.4, 15, INK)
    rect(slide, 0.48, 4.95, 12.35, 1.85, WHITE, LINE, 0.04)
    add_text(slide, "TYPO BUDGET", 0.75, 5.15, 4, 0.28, 12, BLACK, True)
    add_text(
        slide,
        "0 mistakes on 1–2 letters.    1 mistake on 3–5 letters.    2 mistakes on 6 or more.\n"
        "Meal search: 1 mistake, or 2 once the word has five letters. Order numbers are never spelling-corrected. 00359 does not find 00349.",
        0.75, 5.52, 11.8, 0.95, 16, BLACK,
    )
    footer(slide, 3)
    notes(
        slide,
        "1:25 to 2:20.\n\n"
        "The typo budget is fixed. Zero mistakes on a word of one or two letters, one mistake on three to five letters, "
        "two mistakes on six or more. Meal search uses its own budget: one mistake, or two once the word has five letters.\n\n"
        "Jhon to John is a swap. The word is four letters, so only one mistake is allowed. "
        "Optimal String Alignment finds John. Levenshtein scores that swap as two and misses it. "
        "On Carlos, both still pass, because the name is six letters and two mistakes are allowed. The screens keep the one-mistake count.\n\n"
        "Order numbers and tracking numbers never enter this check. 00359 does not find 00349.",
    )


def slide_day(prs):
    slide = blank(prs)
    kicker(slide, "MICHAEL ANGELO C. GAMET   ·   DAY OF MEALS")
    title_of(slide, "Greedy picks each slot. Exhaustive keeps the day.")
    add_text(slide, "Target: 1,800 kcal, 90 g protein, 60 g fat. Three slots. Eight combinations.", 0.48, 1.2, 12, 0.32, 15, MUTED)
    headers = ["", "Breakfast", "Lunch", "Dinner", "Totals", "Fits?"]
    widths = [1.7, 2.15, 2.25, 2.2, 2.5, 1.35]
    xs = [0.48]
    for width in widths[:-1]:
        xs.append(xs[-1] + width)
    rect(slide, 0.48, 1.65, 12.35, 0.5, DEEP)
    for x, width, header in zip(xs, widths, headers):
        add_text(slide, header, x + 0.08, 1.75, width - 0.1, 0.32, 13, WHITE, True)
    data = [
        ("Greedy", "Tapsilog", "Chicken Adobo", "Pork Sinigang", "1,845 kcal · 64 g fat", "No"),
        ("Exhaustive", "Tapsilog", "Chicken Adobo", "Grilled Bangus", "1,785 kcal · 60 g fat", "Yes"),
    ]
    for row_index, row in enumerate(data):
        y = 2.15 + row_index * 1.15
        rect(slide, 0.48, y, 12.35, 1.15, SOFT if row_index == 1 else WHITE, LINE, 0.04)
        for x, width, cell in zip(xs, widths, row):
            bold = cell in ("Greedy", "Exhaustive", "No", "Yes")
            color = GREEN if cell == "Yes" else (GOLD if cell == "No" else DEEP if bold else INK)
            add_text(slide, cell, x + 0.08, y + 0.35, width - 0.12, 0.45, 15, color, bold)
    rect(slide, 0.48, 4.65, 12.35, 2.1, WHITE, LINE, 0.05)
    add_text(slide, "A plan that fits is kept", 0.75, 4.85, 11.5, 0.35, 18, DEEP, True)
    add_text(
        slide,
        "Greedy’s raw score is slightly better if you only add the differences. Its plan is over calories and over fat. "
        "Feasibility is ranked first, so a plan that fits is never worse. Protein on the kept plan is 101 g, which meets the 90 g target.\n\n"
        "On the Menu, open Daily nutrition targets, then Suggest a day of meals. The panel starts collapsed.",
        0.75, 5.3, 11.8, 1.2, 15, INK,
    )
    footer(slide, 4)
    notes(
        slide,
        "2:20 to 3:05.\n\n"
        "The day is 1,800 kilocalories, 90 grams of protein, 60 grams of fat, three slots. "
        "Greedy picks each slot alone. Its plan is Tapsilog, Chicken Adobo, and Pork Sinigang: 1,845 kilocalories and 64 grams of fat. "
        "That breaks both ceilings.\n\n"
        "Exhaustive search tries all eight combinations and keeps Tapsilog, Chicken Adobo, and Grilled Bangus: "
        "1,785 kilocalories, 101 grams of protein, 60 grams of fat. "
        "Feasibility is ranked first, so a plan that fits is never worse than a plan that does not.",
    )


def slide_cases(prs):
    slide = blank(prs)
    kicker(slide, "MICHAEL ANGELO C. GAMET   ·   BENCHMARK")
    title_of(slide, "Substring misses the typos. Both distances pass.")
    slide.shapes.add_picture(CASES, Inches(0.3), Inches(1.3), Inches(7.5), Inches(5.2))
    stats = [
        ("20 / 26", "Substring misses the typos."),
        ("26 / 26", "Levenshtein. Baseline only."),
        ("26 / 26", "OSA. This is the screen."),
        ("4 / 7 → 7 / 7", "FAQ. Substring, then both distances."),
    ]
    for index, (number, line) in enumerate(stats):
        y = 1.35 + index * 1.32
        rect(slide, 8.05, y, 4.8, 1.2, WHITE, LINE, 0.06)
        add_text(slide, number, 8.25, y + 0.12, 4.4, 0.45, 24, GREEN, True)
        add_text(slide, line, 8.25, y + 0.64, 4.4, 0.4, 14, INK)
    footer(slide, 5)
    notes(
        slide,
        "3:05 to 3:50.\n\n"
        "The notebook is a Python port of the same functions. It does not run inside the phone. "
        "The acceptance set is five sample orders and nine FAQ entries. Timing uses generated names, seed 20261112. It is not production traffic.\n\n"
        "On 26 order searches, substring passes 20. It misses the typos. Levenshtein passes 26. Optimal String Alignment passes 26. "
        "On the FAQ, substring passes 4 of 7. Both distance counts pass 7 of 7.\n\n"
        "FAQ and customer orders still run substring first. An exact hit is cheaper, and it is listed above a typo. "
        "Optimal String Alignment runs when that exact tier misses. Meal search and Admin orders use an equal-word check, then the same typo tier.",
    )


def slide_time(prs):
    slide = blank(prs)
    kicker(slide, "MICHAEL ANGELO C. GAMET   ·   BENCHMARK")
    title_of(slide, "We kept the slower check.")
    add_text(slide, "One query, Santoz, against 10,000 synthetic names. Median of five trials after a warm-up.", 0.48, 1.18, 12.3, 0.3, 15, MUTED)
    times = [
        ("27.9 ms", "Substring", "Runs first."),
        ("115.2 ms", "Levenshtein", "Faster than OSA. Not the spec."),
        ("152.6 ms", "OSA", "The extra look is the neighbour swap."),
    ]
    for index, (ms, name, line) in enumerate(times):
        x = 0.48 + index * 4.2
        rect(slide, x, 1.65, 4.0, 2.15, WHITE, LINE, 0.04)
        add_text(slide, ms, x + 0.25, 1.82, 3.5, 0.6, 32, BLACK, True)
        add_text(slide, name, x + 0.25, 2.48, 3.5, 0.38, 18, BLACK, True)
        add_text(slide, line, x + 0.25, 2.95, 3.5, 0.5, 14, BLACK)
    rect(slide, 0.48, 4.05, 12.35, 2.7, WHITE, LINE, 0.05)
    add_text(slide, "What the numbers mean", 0.75, 4.25, 11.5, 0.35, 18, DEEP, True)
    add_text(
        slide,
        "Peak memory for the two distance counts is almost the same, about 139 kilobytes on that Python run. "
        "Optimal String Alignment is slower than both baselines. We kept it because the specification counts a swapped pair as one typing mistake.\n\n"
        "On the day planner, four meals per slot is about 0.2 ms exhaustive against 0.03 ms greedy. "
        "At 24 meals per slot, exhaustive search is about 57 ms and greedy stays under a fifth of a millisecond. "
        "Three slots stay small enough to keep the exact plan.",
        0.75, 4.7, 11.8, 1.8, 15, INK,
    )
    footer(slide, 6)
    notes(
        slide,
        "3:50 to 4:40.\n\n"
        "Speed is the other axis. One query, Santoz, against 10,000 synthetic names, median of five trials after a warm-up. "
        "Substring is 27.9 milliseconds. Levenshtein is 115.2. Optimal String Alignment is 152.6. "
        "Peak memory for the two distance counts is almost the same, about 139 kilobytes.\n\n"
        "We did not keep Optimal String Alignment because it is faster. It is slower than both baselines. "
        "We kept it because the specification counts a swapped pair as one typing mistake, and that is the case the short name exposes.\n\n"
        "At four meals per slot, exhaustive search takes about 0.2 milliseconds and greedy takes about 0.03. "
        "At 24 meals per slot, exhaustive search takes about 57 milliseconds and greedy stays under a fifth of a millisecond. "
        "Three slots is the day, and the exact feasible plan is the one we keep.",
    )


def slide_close(prs):
    slide = blank(prs)
    add_text(slide, "MICHAEL ANGELO C. GAMET", 0.7, 0.7, 11, 0.3, 14, BLACK, True)
    add_text(slide, "What the app keeps.", 0.7, 1.15, 11, 0.65, 36, BLACK, True)
    kept = [
        ("Substring", "Exact text on FAQ and customer orders. It runs first there."),
        ("Optimal String Alignment", "Repairs the typo, including one swapped pair."),
        ("Exhaustive search", "Keeps the day of meals inside the calorie and fat ceilings."),
    ]
    for index, (head, body) in enumerate(kept):
        y = 2.2 + index * 1.2
        add_text(slide, head, 0.7, y, 11.5, 0.35, 22, BLACK, True)
        add_text(slide, body, 0.7, y + 0.42, 11.5, 0.4, 18, BLACK)
    add_text(slide, "The baselines make the comparison honest. The screens do not call them.", 0.7, 6.15, 11.5, 0.4, 16, BLACK)
    notes(
        slide,
        "4:40 to 5:00.\n\n"
        "Substring finds the exact text on FAQ and customer order search, and it runs first there. "
        "Optimal String Alignment repairs the typo, including one swapped pair, and that is what the search boxes use. "
        "Exhaustive search is the day of meals on the Menu, and it stays inside the calorie and fat ceilings. "
        "The baselines are there so the comparison is honest. They are not what the screens call. "
        "Dijkstra is on the checklist, on the delivery brief, and it is outside this five minutes.",
    )


if __name__ == "__main__":
    build()
