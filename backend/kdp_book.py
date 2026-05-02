"""
Generatore KDP-ready per il libretto Waldorf "Il Ciclo dell'Acqua".
- Trim 8.5 x 8.5"
- Bleed 0.125"
- Margini interni rispettosi delle linee guida KDP per albo bambini
- Stampa solo fronte (retro bianco) per coloring books
"""
import io
import os
import tempfile
from datetime import datetime, timezone

from reportlab.lib.units import inch
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.lib.colors import HexColor
from reportlab.graphics import renderPDF
from svglib.svglib import svg2rlg
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from scenes_data import SCENES
from scene_outlines import get_outline_svg

# ---------- KDP geometry ----------
TRIM = 8.5 * inch
BLEED = 0.125 * inch
PAGE_W = TRIM + 2 * BLEED  # full page incl. bleed
PAGE_H = TRIM + 2 * BLEED
INK = HexColor("#3B2E25")
BG = HexColor("#FFFFFF")
SOFT = HexColor("#5C4F44")
ACCENT = HexColor("#927A68")

AUTHOR = "Elaria Cavanna"
SERIES_IT = "I Libretti Waldorf"
SERIES_EN = "The Waldorf Coloring Books"


# ---------- Editorial content ----------
DEDICATION = {
    "it": "A tutti i bambini che ascoltano\nil canto silenzioso dell'acqua\ne ai grandi che imparano da loro.",
    "en": "To all the children who listen\nto the silent song of water\nand to the grown-ups who learn from them.",
}

INTRO_TITLE = {"it": "Una piccola guida per i grandi", "en": "A small guide for grown-ups"}

INTRO_TEXT = {
    "it": (
        "Cara mamma, caro papà, cara maestra:\n\n"
        "Questo libretto è stato pensato per accompagnare il bambino "
        "tra i 4 e gli 8 anni nella scoperta del ciclo dell'acqua, "
        "secondo lo spirito della pedagogia Steineriana. \n\n"
        "L'acqua, nella visione antroposofica, non è un semplice elemento: "
        "è una forza viva che porta vita, mette in relazione le cose, "
        "guarisce e trasforma. Per questo le immagini sono morbide, "
        "i contorni gentili, e ogni scena è accompagnata da una "
        "filastrocca: la rima e l'immagine, insieme, nutrono la fantasia.\n\n"
        "Suggerimenti per accompagnare il bambino:\n"
        "• Lasciate che il bambino scelga la pagina che lo chiama.\n"
        "• Offrite matite morbide o cere d'api: la cera scivola sulla "
        "  carta come l'acqua sulla terra.\n"
        "• Leggete la filastrocca a voce alta prima di iniziare a colorare.\n"
        "• Non chiedete \"cos'è\": chiedete \"cosa senti?\".\n"
        "• Una pagina al giorno è abbastanza. Il tempo lento è ricchezza.\n\n"
        "Buon viaggio nell'acqua,\n— Elaria"
    ),
    "en": (
        "Dear mum, dear dad, dear teacher:\n\n"
        "This little book has been crafted to accompany children "
        "aged 4 to 8 in discovering the water cycle, in the spirit of "
        "Steiner's pedagogy.\n\n"
        "Water, in the anthroposophical view, is not a mere element: "
        "it is a living force that brings life, weaves relationships, "
        "heals and transforms. That is why the images are soft, "
        "the outlines gentle, and each scene comes with a poem: "
        "rhyme and image together feed the imagination.\n\n"
        "Tips for guiding your child:\n"
        "• Let the child choose the page that calls them.\n"
        "• Offer soft pencils or beeswax crayons: wax glides over paper "
        "  like water glides over earth.\n"
        "• Read the poem aloud before starting to color.\n"
        "• Don't ask \"what is it?\": ask \"what do you feel?\".\n"
        "• One page a day is enough. Slow time is wealth.\n\n"
        "A good journey through water,\n— Elaria"
    ),
}

GLOSSARY = {
    "it": [
        ("Lazura", "Tecnica pittorica Waldorf: si stendono leggeri veli "
                   "di colore acquerello sovrapposti."),
        ("Ritmo", "La ripetizione gentile delle stagioni e dei gesti che "
                  "rassicura il bambino."),
        ("Tavola della Natura", "Angolo della casa o dell'aula dove si raccolgono "
                                "tesori della stagione: foglie, sassi, conchiglie."),
        ("Festa Stagionale", "Celebrazione che onora il passaggio delle "
                             "stagioni: equinozi, solstizi, San Michele, San Martino."),
        ("Cera d'Api", "Materiale d'elezione per disegnare e modellare: "
                       "naturale, profumato, vivo."),
        ("Filastrocca", "Piccolo verso che entra nel cuore del bambino "
                        "attraverso il suono prima che attraverso il senso."),
        ("Imitazione", "Il primo modo in cui il bambino impara: "
                       "vedendo l'adulto fare con dedizione."),
        ("Forze Vitali", "L'energia che l'acqua porta nelle piante, negli "
                         "animali e in noi."),
    ],
    "en": [
        ("Lazure", "Waldorf painting technique: light veils of "
                   "watercolor are layered, one over the other."),
        ("Rhythm", "The gentle repetition of seasons and gestures that "
                   "reassures the child."),
        ("Nature Table", "A corner of the home or classroom where seasonal "
                         "treasures are gathered: leaves, stones, shells."),
        ("Seasonal Festival", "Celebration honoring the turning of the "
                              "seasons: equinoxes, solstices, Michaelmas, Martinmas."),
        ("Beeswax", "Material of choice for drawing and modelling: "
                    "natural, fragrant, alive."),
        ("Nursery Rhyme", "A small verse that enters the child's heart "
                          "through sound before it does through meaning."),
        ("Imitation", "The first way a child learns: by seeing the "
                      "grown-up do things with devotion."),
        ("Life Forces", "The energy water carries into plants, animals "
                        "and into us."),
    ],
}

RECIPES = {
    "it": [
        ("Tisana di Stagione (Inverno)",
         "Per scaldare le mani fredde dopo aver giocato con la neve. "
         "Versa acqua calda su un cucchiaino di camomilla e una fettina "
         "di mela. Aggiungi miele dei vicini. Bevi piano, raccontando "
         "una storia."),
        ("Acqua dei Fiori (Primavera)",
         "Raccogli con il bambino petali di rosa o di sambuco. "
         "Mettili in una caraffa con acqua fresca e un cucchiaio di miele. "
         "Lascia riposare al sole un'ora. Bevi nel pomeriggio."),
        ("Granita del Sole (Estate)",
         "Spremi il succo di un limone in un bicchiere d'acqua. "
         "Aggiungi sciroppo di fiori di sambuco. Metti in freezer "
         "mescolando ogni 20 minuti. Servi con una fogliolina di menta."),
        ("Sciroppo di Sambuco (Autunno)",
         "Fai bollire 1 kg di bacche di sambuco con 500 g di zucchero "
         "di canna e una stecca di cannella. Filtra, imbottiglia. "
         "Un cucchiaio in acqua calda alla sera scalda l'inverno."),
    ],
    "en": [
        ("Seasonal Tea (Winter)",
         "To warm cold hands after playing in the snow. Pour hot water "
         "over a teaspoon of chamomile and a slice of apple. Add a drop "
         "of neighbor's honey. Sip slowly while telling a story."),
        ("Flower Water (Spring)",
         "With your child, gather rose or elderflower petals. Place them "
         "in a jug with fresh water and a spoon of honey. Let rest in the "
         "sun for an hour. Drink in the afternoon."),
        ("Sun Granita (Summer)",
         "Squeeze the juice of one lemon into a glass of water. Add "
         "elderflower syrup. Place in the freezer, stirring every 20 "
         "minutes. Serve with a small mint leaf."),
        ("Elderberry Syrup (Autumn)",
         "Simmer 1 kg of elderberries with 500 g cane sugar and a "
         "cinnamon stick. Strain and bottle. A spoonful in hot water "
         "in the evening warms the whole winter."),
    ],
}

ACTIVITIES = {
    "it": [
        ("La Passeggiata della Goccia",
         "Dopo la pioggia, uscite con il bambino e seguite una goccia "
         "che corre sull'asfalto fino al tombino. Raccontate dove andrà "
         "dopo: ruscello, fiume, mare, nuvola... un nuovo viaggio."),
        ("Il Mulino di Carta",
         "Costruite insieme un piccolo mulino ad acqua con cartoncino "
         "e una bacchetta di legno. Mettetelo nel ruscello e osservatelo "
         "girare. Non c'è motore: solo l'acqua che canta."),
        ("La Barchetta di Foglia",
         "Scegliete una foglia robusta (acero, castagno) e affidatela "
         "al ruscello. Salutatela. Camminate accanto a lei finché potete."),
        ("L'Acqua delle Pietre",
         "In primavera, raccogliete sassi lisci dal letto del fiume. "
         "Sciacquateli, lasciateli al sole. Riempite una ciotola con "
         "loro e acqua fresca: profumerà di estate."),
        ("Il Diario delle Pioggie",
         "Tenete un quaderno: ogni volta che piove, il bambino disegna "
         "una piccola goccia colorata e scrive (o detta) una parola: "
         "\"forte\", \"piano\", \"buona\". A fine anno avrete il libro "
         "delle piogge della vostra famiglia."),
        ("La Festa del Solstizio d'Estate",
         "La sera del 21 giugno, riempite catinelle con petali e acqua. "
         "Lasciatele al chiar di luna. Al mattino, lavate il viso del "
         "bambino con quell'acqua: si dice porti gioia per tutto l'anno."),
    ],
    "en": [
        ("The Walk of the Drop",
         "After rain, step out with your child and follow a drop racing "
         "along the pavement to the drain. Tell its story: where will it "
         "go next? Brook, river, sea, cloud... a new journey."),
        ("The Paper Mill",
         "Build a tiny water wheel together with cardstock and a stick. "
         "Place it in the brook and watch it turn. No motor: only water "
         "singing."),
        ("The Leaf Boat",
         "Choose a sturdy leaf (maple, chestnut) and entrust it to the "
         "brook. Wave goodbye. Walk beside it as long as you can."),
        ("The Water of Stones",
         "In spring, gather smooth pebbles from the riverbed. Rinse them "
         "and lay them in the sun. Fill a bowl with the stones and fresh "
         "water: it will smell of summer."),
        ("The Rain Diary",
         "Keep a notebook: every time it rains, the child draws a tiny "
         "colored drop and writes (or dictates) one word: \"loud\", "
         "\"soft\", \"kind\". By year's end you'll have your family's "
         "book of rains."),
        ("The Summer Solstice Festival",
         "On the evening of June 21st, fill bowls with petals and water. "
         "Leave them under the moon. In the morning, wash your child's "
         "face with that water: it is said to bring joy all year long."),
    ],
}

CLOSING = {
    "it": (
        "Quando avrete finito tutte le pagine,\n"
        "non chiudete il libretto:\n"
        "uscite di casa e cercate l'acqua.\n"
        "È lì che il libro continua a vivere."
    ),
    "en": (
        "When all the pages have been colored,\n"
        "do not close the book:\n"
        "step out of the house and look for water.\n"
        "That is where the book keeps on living."
    ),
}


# ---------- Helpers ----------
def _draw_bg(c):
    c.setFillColor(BG)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)


def _draw_corner_decor(c):
    """Sottile decoro Waldorf agli angoli (foglioline)."""
    c.setStrokeColor(ACCENT)
    c.setLineWidth(1.2)
    margin = BLEED + 0.3 * inch
    s = 0.45 * inch
    # Top-left
    c.line(margin, PAGE_H - margin, margin + s, PAGE_H - margin)
    c.line(margin, PAGE_H - margin, margin, PAGE_H - margin - s)
    # Top-right
    c.line(PAGE_W - margin, PAGE_H - margin, PAGE_W - margin - s, PAGE_H - margin)
    c.line(PAGE_W - margin, PAGE_H - margin, PAGE_W - margin, PAGE_H - margin - s)
    # Bottom-left
    c.line(margin, margin, margin + s, margin)
    c.line(margin, margin, margin, margin + s)
    # Bottom-right
    c.line(PAGE_W - margin, margin, PAGE_W - margin - s, margin)
    c.line(PAGE_W - margin, margin, PAGE_W - margin, margin + s)


def _wrap_lines(text, max_chars):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        cand = (cur + " " + w).strip()
        if len(cand) <= max_chars:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _draw_paragraphs(c, text, x, y, width, font, size, leading, color=SOFT):
    c.setFont(font, size)
    c.setFillColor(color)
    max_chars = max(20, int(width / (size * 0.48)))
    cy = y
    for para in text.split("\n"):
        if not para.strip():
            cy -= leading
            continue
        for line in _wrap_lines(para, max_chars):
            c.drawString(x, cy, line)
            cy -= leading
    return cy


def _draw_centered(c, text, y, font, size, color=INK):
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawCentredString(PAGE_W / 2, y, text)


def _draw_outline_centered(c, svg_text, top_y, max_w, max_h):
    if not svg_text:
        return
    with tempfile.NamedTemporaryFile(mode="w", suffix=".svg", delete=False) as tf:
        tf.write(svg_text)
        path = tf.name
    try:
        drawing = svg2rlg(path)
        if drawing is None:
            return
        sx = max_w / drawing.width
        sy = max_h / drawing.height
        sc = min(sx, sy)
        drawing.scale(sc, sc)
        drawing.width *= sc
        drawing.height *= sc
        x = (PAGE_W - drawing.width) / 2
        y = top_y - drawing.height
        renderPDF.draw(drawing, c, x, y)
    finally:
        try:
            os.unlink(path)
        except Exception:
            pass


# ---------- Pages ----------
def _page_title(c, lang):
    _draw_bg(c)
    _draw_corner_decor(c)
    title = "Il Ciclo dell'Acqua" if lang == "it" else "The Water Cycle"
    sub = ("Un libretto da colorare ispirato\nalla pedagogia Waldorf"
           if lang == "it" else
           "A coloring book inspired\nby Waldorf pedagogy")
    series = SERIES_IT if lang == "it" else SERIES_EN

    c.setFillColor(ACCENT)
    c.setFont("Helvetica", 10)
    c.drawCentredString(PAGE_W / 2, PAGE_H - 1.6 * inch, series.upper())

    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 32)
    c.drawCentredString(PAGE_W / 2, PAGE_H - 3.2 * inch, title)

    c.setFillColor(SOFT)
    c.setFont("Helvetica-Oblique", 14)
    for i, line in enumerate(sub.split("\n")):
        c.drawCentredString(PAGE_W / 2, PAGE_H - 4.0 * inch - i * 20, line)

    # Decorative line
    c.setStrokeColor(ACCENT)
    c.setLineWidth(0.8)
    c.line(PAGE_W / 2 - 1.2 * inch, PAGE_H - 4.9 * inch, PAGE_W / 2 + 1.2 * inch, PAGE_H - 4.9 * inch)

    c.setFillColor(SOFT)
    c.setFont("Helvetica", 12)
    c.drawCentredString(PAGE_W / 2, PAGE_H - 5.4 * inch,
                        "32 scene · 32 filastrocche" if lang == "it" else "32 scenes · 32 poems")
    c.drawCentredString(PAGE_W / 2, PAGE_H - 5.7 * inch,
                        "per bambini 4-8 anni" if lang == "it" else "for children ages 4-8")

    c.setFont("Helvetica-Bold", 14)
    c.setFillColor(INK)
    c.drawCentredString(PAGE_W / 2, 1.5 * inch, AUTHOR)
    c.showPage()


def _page_blank(c):
    _draw_bg(c)
    c.showPage()


def _page_copyright(c, lang):
    _draw_bg(c)
    year = datetime.now(timezone.utc).year
    title = "Il Ciclo dell'Acqua" if lang == "it" else "The Water Cycle"
    series = SERIES_IT if lang == "it" else SERIES_EN
    c.setFillColor(SOFT)
    c.setFont("Helvetica", 9)
    lines = [
        title,
        f"{series} — Vol. 1",
        "",
        f"© {year} {AUTHOR}",
        ("Tutti i diritti riservati." if lang == "it" else "All rights reserved."),
        "",
        ("Nessuna parte di questo libro può essere riprodotta senza il permesso dell'autrice,"
         if lang == "it" else
         "No part of this book may be reproduced without the author's permission,"),
        ("salvo per uso personale e didattico nelle case e nelle classi."
         if lang == "it" else
         "except for personal and educational use in homes and classrooms."),
        "",
        ("Illustrazioni e testi: Elaria Cavanna" if lang == "it" else "Illustrations and texts: Elaria Cavanna"),
        ("Stampato su carta da fonti responsabili." if lang == "it" else "Printed on paper from responsible sources."),
        "",
        f"ISBN: ___________________  ({'da assegnare' if lang == 'it' else 'to be assigned'})",
        f"Prima edizione: {year}" if lang == "it" else f"First edition: {year}",
    ]
    cy = PAGE_H - 4 * inch
    for line in lines:
        c.drawCentredString(PAGE_W / 2, cy, line)
        cy -= 14
    c.showPage()


def _page_dedication(c, lang):
    _draw_bg(c)
    text = DEDICATION[lang]
    c.setFillColor(SOFT)
    c.setFont("Helvetica-Oblique", 14)
    cy = PAGE_H / 2 + 0.4 * inch
    for line in text.split("\n"):
        c.drawCentredString(PAGE_W / 2, cy, line)
        cy -= 22
    # tiny decoration
    c.setStrokeColor(ACCENT)
    c.setLineWidth(0.7)
    c.line(PAGE_W / 2 - 0.6 * inch, cy - 30, PAGE_W / 2 + 0.6 * inch, cy - 30)
    c.showPage()


def _page_intro(c, lang):
    _draw_bg(c)
    _draw_corner_decor(c)
    margin = BLEED + 0.7 * inch
    title = INTRO_TITLE[lang]
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(margin, PAGE_H - 1.4 * inch, title)
    c.setStrokeColor(ACCENT)
    c.setLineWidth(0.7)
    c.line(margin, PAGE_H - 1.55 * inch, margin + 1.5 * inch, PAGE_H - 1.55 * inch)

    body = INTRO_TEXT[lang]
    width = PAGE_W - 2 * margin
    _draw_paragraphs(c, body, margin, PAGE_H - 1.95 * inch, width,
                     "Helvetica", 10.5, 14)
    c.showPage()


def _page_scene(c, scene, lang):
    _draw_bg(c)
    _draw_corner_decor(c)
    margin = BLEED + 0.4 * inch

    # Top: scene number + title
    c.setFillColor(ACCENT)
    c.setFont("Helvetica", 9)
    label = f"{'Scena' if lang == 'it' else 'Scene'} {scene['order']}"
    c.drawCentredString(PAGE_W / 2, PAGE_H - 0.85 * inch, label.upper())
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 18)
    title = scene["title_it"] if lang == "it" else scene["title_en"]
    c.drawCentredString(PAGE_W / 2, PAGE_H - 1.2 * inch, title)

    # Outline (centered, big)
    svg = get_outline_svg(scene["id"])
    image_top_y = PAGE_H - 1.5 * inch
    image_max_w = PAGE_W - 2 * margin
    image_max_h = 5.0 * inch
    _draw_outline_centered(c, svg, image_top_y, image_max_w, image_max_h)

    # Bottom: poem (centered, italic)
    poem = scene["poem_it"] if lang == "it" else scene["poem_en"]
    c.setFillColor(SOFT)
    c.setFont("Helvetica-Oblique", 11)
    poem_top = 1.9 * inch
    for i, line in enumerate(poem.split("\n")):
        c.drawCentredString(PAGE_W / 2, poem_top - i * 16, line)

    # Page number
    c.setFillColor(ACCENT)
    c.setFont("Helvetica", 8)
    c.drawCentredString(PAGE_W / 2, BLEED + 0.25 * inch, f"~ {scene['order']} ~")

    c.showPage()


def _page_section_title(c, big, small, lang):
    _draw_bg(c)
    _draw_corner_decor(c)
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(PAGE_W / 2, PAGE_H / 2 + 0.3 * inch, big)
    c.setFillColor(SOFT)
    c.setFont("Helvetica-Oblique", 13)
    c.drawCentredString(PAGE_W / 2, PAGE_H / 2 - 0.1 * inch, small)
    c.setStrokeColor(ACCENT)
    c.setLineWidth(0.7)
    c.line(PAGE_W / 2 - 1 * inch, PAGE_H / 2 - 0.4 * inch, PAGE_W / 2 + 1 * inch, PAGE_H / 2 - 0.4 * inch)
    c.showPage()


def _page_glossary(c, lang):
    _draw_bg(c)
    _draw_corner_decor(c)
    margin = BLEED + 0.7 * inch
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(margin, PAGE_H - 1.3 * inch, "Glossario Waldorf" if lang == "it" else "Waldorf Glossary")
    c.setStrokeColor(ACCENT)
    c.line(margin, PAGE_H - 1.45 * inch, margin + 1.5 * inch, PAGE_H - 1.45 * inch)

    cy = PAGE_H - 1.85 * inch
    width = PAGE_W - 2 * margin
    for term, defn in GLOSSARY[lang]:
        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 11)
        c.drawString(margin, cy, term)
        cy -= 14
        cy = _draw_paragraphs(c, defn, margin, cy, width, "Helvetica", 10, 13)
        cy -= 8
        if cy < BLEED + 1 * inch:
            c.showPage()
            _draw_bg(c)
            _draw_corner_decor(c)
            cy = PAGE_H - 1.3 * inch
    c.showPage()


def _page_recipes(c, lang):
    _draw_bg(c)
    _draw_corner_decor(c)
    margin = BLEED + 0.7 * inch
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(margin, PAGE_H - 1.3 * inch,
                 "Ricette delle Stagioni" if lang == "it" else "Seasonal Recipes")
    c.setStrokeColor(ACCENT)
    c.line(margin, PAGE_H - 1.45 * inch, margin + 1.5 * inch, PAGE_H - 1.45 * inch)

    cy = PAGE_H - 1.9 * inch
    width = PAGE_W - 2 * margin
    for title, body in RECIPES[lang]:
        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(margin, cy, title)
        cy -= 15
        cy = _draw_paragraphs(c, body, margin, cy, width, "Helvetica", 10, 13)
        cy -= 12
        if cy < BLEED + 1 * inch:
            c.showPage()
            _draw_bg(c)
            _draw_corner_decor(c)
            cy = PAGE_H - 1.3 * inch
    c.showPage()


def _page_activities(c, lang):
    _draw_bg(c)
    _draw_corner_decor(c)
    margin = BLEED + 0.7 * inch
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(margin, PAGE_H - 1.3 * inch,
                 "Attività con l'Acqua" if lang == "it" else "Activities with Water")
    c.setStrokeColor(ACCENT)
    c.line(margin, PAGE_H - 1.45 * inch, margin + 1.5 * inch, PAGE_H - 1.45 * inch)

    cy = PAGE_H - 1.9 * inch
    width = PAGE_W - 2 * margin
    for title, body in ACTIVITIES[lang]:
        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 12)
        c.drawString(margin, cy, title)
        cy -= 15
        cy = _draw_paragraphs(c, body, margin, cy, width, "Helvetica", 10, 13)
        cy -= 12
        if cy < BLEED + 1 * inch:
            c.showPage()
            _draw_bg(c)
            _draw_corner_decor(c)
            cy = PAGE_H - 1.3 * inch
    c.showPage()


def _page_closing(c, lang):
    _draw_bg(c)
    _draw_corner_decor(c)
    text = CLOSING[lang]
    c.setFillColor(SOFT)
    c.setFont("Helvetica-Oblique", 14)
    cy = PAGE_H / 2 + 0.5 * inch
    for line in text.split("\n"):
        c.drawCentredString(PAGE_W / 2, cy, line)
        cy -= 22
    c.setFillColor(ACCENT)
    c.setFont("Helvetica", 11)
    c.drawCentredString(PAGE_W / 2, cy - 30, f"— {AUTHOR}")
    c.showPage()


# ---------- Public: build interior PDF ----------
def build_kdp_interior(lang: str = "it") -> bytes:
    if lang not in ("it", "en"):
        lang = "it"
    buf = io.BytesIO()
    c = pdfcanvas.Canvas(buf, pagesize=(PAGE_W, PAGE_H))

    # Front matter
    _page_title(c, lang)
    _page_copyright(c, lang)
    _page_dedication(c, lang)
    _page_blank(c)
    _page_intro(c, lang)
    _page_blank(c)

    # Section: scene da colorare
    _page_section_title(
        c,
        "Le Scene da Colorare" if lang == "it" else "The Scenes to Color",
        ("Trentadue piccoli racconti del ciclo dell'acqua"
         if lang == "it" else
         "Thirty-two little stories of the water cycle"),
        lang,
    )
    _page_blank(c)

    # 32 scene pages — alternated with blank pages so the back is white
    # and crayons don't bleed through.
    for s in SCENES:
        _page_scene(c, s, lang)
        _page_blank(c)

    # Section: i grandi
    _page_section_title(
        c,
        "Per i Grandi" if lang == "it" else "For the Grown-ups",
        ("Glossario, ricette e attività" if lang == "it" else "Glossary, recipes and activities"),
        lang,
    )
    _page_glossary(c, lang)
    _page_recipes(c, lang)
    _page_activities(c, lang)

    # Closing
    _page_closing(c, lang)

    # Ensure even page count for KDP (minimum requirement)
    page_count = c.getPageNumber() - 1  # already incremented after last showPage
    if page_count % 2 != 0:
        _page_blank(c)

    c.save()
    return buf.getvalue()


def kdp_interior_page_count(lang: str = "it") -> int:
    """Returns the actual page count of the generated interior."""
    pdf_bytes = build_kdp_interior(lang)
    from pypdf import PdfReader
    return len(PdfReader(io.BytesIO(pdf_bytes)).pages)


# ---------- Public: build KDP cover PDF ----------
def build_kdp_cover(lang: str = "it", interior_page_count: int = 76,
                    paper: str = "white") -> bytes:
    """
    Cover combinata fronte+dorso+retro per KDP, trim 8.5x8.5".
    Spessore pagina su carta bianca: 0.002252" (KDP black ink interior).
    """
    if lang not in ("it", "en"):
        lang = "it"
    page_thickness = 0.002252  # white
    spine = page_thickness * interior_page_count  # inches
    bleed_in = 0.125
    cover_w = (TRIM / inch + bleed_in) * 2 + spine + (bleed_in * 2)  # left bleed + back + spine + front + right bleed
    # Note: KDP wants 0.125" bleed on top, bottom AND outer edges (not on spine sides)
    cover_h_in = TRIM / inch + bleed_in * 2

    cover_w_pt = cover_w * inch
    cover_h_pt = cover_h_in * inch

    buf = io.BytesIO()
    c = pdfcanvas.Canvas(buf, pagesize=(cover_w_pt, cover_h_pt))

    # Background
    c.setFillColor(HexColor("#FDFBF7"))
    c.rect(0, 0, cover_w_pt, cover_h_pt, fill=1, stroke=0)

    back_w_pt = (TRIM / inch + bleed_in) * inch  # back panel width
    spine_w_pt = spine * inch
    front_w_pt = (TRIM / inch + bleed_in) * inch
    back_x = 0
    spine_x = back_w_pt
    front_x = back_w_pt + spine_w_pt

    # ---- BACK COVER (left panel) ----
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 14)
    back_center_x = back_x + back_w_pt / 2
    back_top_y = cover_h_pt - 1.2 * inch
    c.drawCentredString(back_center_x, back_top_y,
                        "Per il Bambino" if lang == "it" else "For the Child")

    c.setFillColor(SOFT)
    c.setFont("Helvetica", 10)
    blurb_it = (
        "Trentadue scene da colorare e trentadue filastrocche\n"
        "per accompagnare il bambino nel ciclo dell'acqua,\n"
        "secondo lo spirito della pedagogia Steineriana.\n\n"
        "Sole, nuvole, pioggia, ruscelli, neve, rugiada,\n"
        "e i piccoli abitanti dell'acqua: rana, anatra,\n"
        "cigno, libellula, lumachina, pesciolino...\n\n"
        "Un libro lento, da vivere a una pagina al giorno.\n\n"
        "Per i grandi: glossario Waldorf, ricette stagionali\n"
        "e attività da fare insieme."
    )
    blurb_en = (
        "Thirty-two scenes to color and thirty-two poems\n"
        "to guide the child through the water cycle,\n"
        "in the spirit of Steiner's pedagogy.\n\n"
        "Sun, clouds, rain, brooks, snow, dew, and the\n"
        "little dwellers of water: frog, duck, swan,\n"
        "dragonfly, snail, little fish...\n\n"
        "A slow book, to live one page at a time.\n\n"
        "For the grown-ups: Waldorf glossary, seasonal\n"
        "recipes and activities to do together."
    )
    blurb = blurb_it if lang == "it" else blurb_en
    cy = back_top_y - 0.4 * inch
    for line in blurb.split("\n"):
        c.drawCentredString(back_center_x, cy, line)
        cy -= 14

    # ISBN box
    c.setFillColor(INK)
    c.setFont("Helvetica", 8)
    c.drawCentredString(back_center_x, 0.7 * inch,
                        f"{AUTHOR}  ·  {SERIES_IT if lang == 'it' else SERIES_EN}  ·  Vol. 1")

    # ---- SPINE ----
    if spine_w_pt > 0.4 * inch:
        c.saveState()
        c.translate(spine_x + spine_w_pt / 2, cover_h_pt / 2)
        c.rotate(90)
        c.setFillColor(INK)
        c.setFont("Helvetica-Bold", 10)
        title = "Il Ciclo dell'Acqua" if lang == "it" else "The Water Cycle"
        c.drawCentredString(0, -3, f"{title}     ·     {AUTHOR}")
        c.restoreState()

    # ---- FRONT COVER (right panel) ----
    front_center_x = front_x + front_w_pt / 2

    # Decorative top sun
    c.setStrokeColor(INK)
    c.setLineWidth(2)
    sun_y = cover_h_pt - 1.6 * inch
    c.circle(front_center_x, sun_y, 0.45 * inch, stroke=1, fill=0)
    # Sun rays
    import math
    for i in range(8):
        a = i * math.pi / 4
        r1 = 0.55 * inch
        r2 = 0.75 * inch
        c.line(front_center_x + math.cos(a) * r1, sun_y + math.sin(a) * r1,
               front_center_x + math.cos(a) * r2, sun_y + math.sin(a) * r2)

    # Series tag
    c.setFillColor(ACCENT)
    c.setFont("Helvetica", 9)
    c.drawCentredString(front_center_x, cover_h_pt - 2.7 * inch,
                        (SERIES_IT if lang == "it" else SERIES_EN).upper())

    # Title
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 30)
    title = "Il Ciclo" if lang == "it" else "The Water"
    title2 = "dell'Acqua" if lang == "it" else "Cycle"
    c.drawCentredString(front_center_x, cover_h_pt - 3.4 * inch, title)
    c.drawCentredString(front_center_x, cover_h_pt - 4.0 * inch, title2)

    # Subtitle
    c.setFillColor(SOFT)
    c.setFont("Helvetica-Oblique", 12)
    sub1 = "Un libretto da colorare" if lang == "it" else "A coloring book"
    sub2 = "ispirato alla pedagogia Waldorf" if lang == "it" else "inspired by Waldorf pedagogy"
    c.drawCentredString(front_center_x, cover_h_pt - 4.5 * inch, sub1)
    c.drawCentredString(front_center_x, cover_h_pt - 4.75 * inch, sub2)

    # Decorative water drops
    c.setStrokeColor(INK)
    c.setLineWidth(2)
    drop_y = cover_h_pt - 5.4 * inch
    spacing = 0.55 * inch
    for i, dx in enumerate([-2, -1, 0, 1, 2]):
        cx = front_center_x + dx * spacing
        # Drop shape
        c.bezier(cx, drop_y + 0.4 * inch,
                 cx - 0.18 * inch, drop_y + 0.05 * inch,
                 cx - 0.18 * inch, drop_y - 0.18 * inch,
                 cx, drop_y - 0.18 * inch)
        c.bezier(cx, drop_y - 0.18 * inch,
                 cx + 0.18 * inch, drop_y - 0.18 * inch,
                 cx + 0.18 * inch, drop_y + 0.05 * inch,
                 cx, drop_y + 0.4 * inch)

    # Author
    c.setFillColor(INK)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(front_center_x, 1.3 * inch, AUTHOR)
    c.setFillColor(ACCENT)
    c.setFont("Helvetica", 10)
    c.drawCentredString(front_center_x, 1.0 * inch,
                        "Età 4-8 anni" if lang == "it" else "Ages 4-8")

    c.save()
    return buf.getvalue()
