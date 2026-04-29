"""
Definizione delle 12 scene del ciclo dell'acqua per il libretto Waldorf.
Ogni scena ha: id, titolo IT/EN, filastrocca IT/EN, prompt AI per acquerello,
e un'immagine SVG outline da colorare.
"""

SCENES = [
    {
        "id": "01-sun-sea",
        "order": 1,
        "title_it": "Il Sole bacia il Mare",
        "title_en": "The Sun Kisses the Sea",
        "poem_it": "Sole d'oro nel cielo blu,\nbaci il mare di laggiù.\nL'acqua ride, l'acqua sale,\ndiventa un soffio leggero d'ale.",
        "poem_en": "Golden sun in skies of blue,\nkisses the sea so warm and true.\nWater laughs and water flies,\nbecoming wings up to the skies.",
        "ai_prompt": "Soft Waldorf-style watercolor children's book illustration, lazure painting technique, of a smiling golden sun warming a calm blue sea, gentle wavy water with sparkles, very soft pastel colors, beeswax crayon texture, no harsh lines, dreamy and warm, paper texture background, no text, no characters speaking, naive and tender style for ages 4-8",
    },
    {
        "id": "02-clouds",
        "order": 2,
        "title_it": "Le Nuvole Viaggiatrici",
        "title_en": "The Travelling Clouds",
        "poem_it": "Nuvole bianche di cotone,\nportano l'acqua in processione.\nVanno lontano, vanno piano,\ncon il vento mano nella mano.",
        "poem_en": "Cotton-white clouds high above,\ncarry water with their love.\nFar they wander, slow and free,\nholding hands with wind and tree.",
        "ai_prompt": "Soft Waldorf-style watercolor illustration of fluffy round white and pale-grey clouds floating across a gentle blue sky with a small bird, lazure painting, dreamy soft edges, beeswax crayon texture, naive children's book art for ages 4-8, warm pastel tones, no text",
    },
    {
        "id": "03-rain",
        "order": 3,
        "title_it": "La Pioggia Gentile",
        "title_en": "The Gentle Rain",
        "poem_it": "Goccia goccia, plin plin plin,\ncade l'acqua sul giardin.\nFiori e foglie aprono il cuore,\nbevon piano con amore.",
        "poem_en": "Drop by drop, plip plop plop,\nrain falls down without a stop.\nFlowers, leaves, with hearts so wide,\ndrink it slowly, side by side.",
        "ai_prompt": "Soft Waldorf-style watercolor children's book illustration of gentle rain falling from a soft grey-blue cloud onto a green meadow with little flowers and a small mushroom, blue water droplets in the air, lazure painting, soft pastel tones, naive style for ages 4-8, no text",
    },
    {
        "id": "04-brook",
        "order": 4,
        "title_it": "Il Ruscello Cantante",
        "title_en": "The Singing Brook",
        "poem_it": "Tra i sassi corre allegro\nun ruscello azzurro e chiaro.\nCanta, ride, salta e va,\ndove il fiume lo aspetterà.",
        "poem_en": "Over stones it merrily flows,\na little brook where blue light glows.\nIt sings, it laughs, it leaps along,\nto find the river's quiet song.",
        "ai_prompt": "Soft Waldorf-style watercolor illustration of a small clear brook winding between mossy round stones in a forest, soft blue ribbon of water, ferns and tiny wildflowers on the banks, lazure painting, dreamy pastel colors, naive children's book art for ages 4-8, no text",
    },
    {
        "id": "05-river",
        "order": 5,
        "title_it": "Il Fiume Maestoso",
        "title_en": "The Mighty River",
        "poem_it": "Il fiume largo, il fiume forte,\napre al mare le sue porte.\nPorta barche, porta canti,\nporta sogni a tutti quanti.",
        "poem_en": "The river wide, the river strong,\nopens doors where seas belong.\nIt carries boats and songs of light,\nit carries dreams through day and night.",
        "ai_prompt": "Soft Waldorf-style watercolor children's book illustration of a wide gentle river curving through soft rolling green hills toward distant mountains, a small wooden sailboat on the water, lazure painting, soft pastel tones, dreamy and warm, naive style for ages 4-8, no text",
    },
    {
        "id": "06-pond",
        "order": 6,
        "title_it": "Lo Stagno delle Ninfee",
        "title_en": "The Pond of Water Lilies",
        "poem_it": "Sullo stagno calmo e tondo,\ndorme un fiore, dorme il mondo.\nLa ninfea bianca si schiude,\nla rugiada la include.",
        "poem_en": "On the pond, so still and round,\nsleeps a flower, sleeps the ground.\nThe lily white begins to wake,\nas dewdrops kiss the silver lake.",
        "ai_prompt": "Soft Waldorf-style watercolor illustration of a small round pond with white water lilies and round lily pads, soft reflections, surrounded by tall reeds, lazure painting, dreamy pastel colors, naive children's book art for ages 4-8, no text",
    },
    {
        "id": "07-snow",
        "order": 7,
        "title_it": "La Neve d'Inverno",
        "title_en": "The Winter Snow",
        "poem_it": "Fiocchi bianchi, lievi e lenti,\nscendon zitti tra i venti.\nL'acqua dorme nel mantello,\ndi un cristallo bianco e bello.",
        "poem_en": "Snowflakes white, so soft and slow,\nsilent down through winds they go.\nWater sleeps beneath the cloak,\nof crystals fine the winter spoke.",
        "ai_prompt": "Soft Waldorf-style watercolor children's book illustration of gentle snow falling on a small cottage with smoking chimney and a snow-covered pine tree, soft white and pale blue tones, lazure painting, dreamy and warm, naive style for ages 4-8, no text",
    },
    {
        "id": "08-dew",
        "order": 8,
        "title_it": "La Rugiada del Mattino",
        "title_en": "The Morning Dew",
        "poem_it": "Sull'erba un piccolo cristallo,\nlucida di un sole giallo.\nÈ rugiada, è un saluto,\nche la notte ci ha tessuto.",
        "poem_en": "On the grass, a crystal small,\nshining bright at sunrise call.\nIt is dew, a tender greeting,\nfrom the night, our fleeting meeting.",
        "ai_prompt": "Soft Waldorf-style watercolor illustration of close-up morning grass blades with shining round dewdrops at sunrise, golden warm light, a small spider web with dewdrops, lazure painting, soft pastel tones, naive children's book art for ages 4-8, no text",
    },
    {
        "id": "09-rainbow",
        "order": 9,
        "title_it": "L'Arcobaleno della Pace",
        "title_en": "The Rainbow of Peace",
        "poem_it": "Dopo la pioggia un ponte d'oro,\nsette colori sono il loro.\nRosso, arancio, giallo e verde,\nblu, indaco, viola... chi li perde?",
        "poem_en": "After rain a bridge of gold,\nseven colors, brave and bold.\nRed, orange, yellow, green so bright,\nblue, indigo, violet light.",
        "ai_prompt": "Soft Waldorf-style watercolor children's book illustration of a soft rainbow arching over a green meadow after rain, with two small clouds and a single tree, lazure painting, all seven colors blended gently, dreamy pastel tones, naive style for ages 4-8, no text",
    },
    {
        "id": "10-frog",
        "order": 10,
        "title_it": "La Rana e la Goccia",
        "title_en": "The Frog and the Drop",
        "poem_it": "Salta la rana sulla foglia,\nuna goccia la accoglie.\nGracida piano: 'Cra cra cra,\nl'acqua vita e gioia ci dà!'",
        "poem_en": "Hops the frog upon the leaf,\nwhere a droplet brings relief.\nSoftly croaks: \"Ribbit so dear,\nwater brings us joy and cheer!\"",
        "ai_prompt": "Soft Waldorf-style watercolor illustration of a small friendly green frog sitting on a large round lily pad with a single shiny water droplet, soft pond water around, lazure painting, dreamy pastel colors, naive children's book art for ages 4-8, no text",
    },
    {
        "id": "11-fish",
        "order": 11,
        "title_it": "Il Pesciolino del Fiume",
        "title_en": "The Little River Fish",
        "poem_it": "Pesciolino arcobaleno,\nnuota lieve nel sereno.\nL'acqua è casa, l'acqua è strada,\ndolce mondo che ti guada.",
        "poem_en": "Rainbow fish so small and bright,\nswims through waters pure and light.\nWater home and water way,\nsweetest world where children play.",
        "ai_prompt": "Soft Waldorf-style watercolor children's book illustration of a small colorful smiling fish swimming in a clear blue river with rounded pebbles below, soft water reeds, lazure painting, dreamy pastel tones, naive style for ages 4-8, no text",
    },
    {
        "id": "12-cycle",
        "order": 12,
        "title_it": "Il Cerchio dell'Acqua",
        "title_en": "The Circle of Water",
        "poem_it": "Sale il sole, scende la pioggia,\ndal ruscello al mare poggia.\nNuvola, fiume e poi rugiada,\nl'acqua canta la sua strada.",
        "poem_en": "Up the sun and down the rain,\nbrook to ocean, round again.\nCloud and river, dew so fine,\nwater dances its design.",
        "ai_prompt": "Soft Waldorf-style watercolor children's book illustration showing the complete water cycle in a circular composition: sun, sea, evaporating water, clouds, rain, mountain, river flowing back to sea, all in one harmonious round image, lazure painting, dreamy soft pastel tones, naive style for ages 4-8, no text",
    },
]


def get_scene(scene_id: str):
    for s in SCENES:
        if s["id"] == scene_id:
            return s
    return None


# Stagione predefinita (suggerimento) per ciascuna scena.
# Le stagioni valide sono: spring | summer | autumn | winter
DEFAULT_SEASON = {
    "01-sun-sea": "summer",
    "02-clouds":  "spring",
    "03-rain":    "autumn",
    "04-brook":   "spring",
    "05-river":   "summer",
    "06-pond":    "summer",
    "07-snow":    "winter",
    "08-dew":     "spring",
    "09-rainbow": "spring",
    "10-frog":    "summer",
    "11-fish":    "summer",
    "12-cycle":   "autumn",
}

VALID_SEASONS = ["spring", "summer", "autumn", "winter"]

SEASON_LABEL = {
    "spring": {"it": "Primavera", "en": "Spring"},
    "summer": {"it": "Estate",    "en": "Summer"},
    "autumn": {"it": "Autunno",   "en": "Autumn"},
    "winter": {"it": "Inverno",   "en": "Winter"},
}
