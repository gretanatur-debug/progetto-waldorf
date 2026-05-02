"""
SVG outline (line-art) per ogni scena, in stile Waldorf morbido e arrotondato.
Ogni outline è 800x600, tratti neri arrotondati, riempimento bianco.
Pensati per essere colorati a mano o sull'app.
"""

# Common SVG header / footer
def _wrap(content: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600">
  <rect width="800" height="600" fill="#FFFFFF"/>
  <g fill="#FFFFFF" stroke="#3B2E25" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
{content}
  </g>
</svg>'''


OUTLINES = {
    "01-sun-sea": _wrap('''
    <!-- Sun -->
    <circle cx="600" cy="160" r="70"/>
    <g stroke-width="3">
      <line x1="600" y1="60" x2="600" y2="20"/>
      <line x1="600" y1="260" x2="600" y2="300"/>
      <line x1="500" y1="160" x2="460" y2="160"/>
      <line x1="700" y1="160" x2="740" y2="160"/>
      <line x1="530" y1="90" x2="500" y2="60"/>
      <line x1="670" y1="90" x2="700" y2="60"/>
      <line x1="530" y1="230" x2="500" y2="260"/>
      <line x1="670" y1="230" x2="700" y2="260"/>
    </g>
    <!-- Sun smile -->
    <path d="M 575 170 Q 600 195 625 170" fill="none"/>
    <circle cx="582" cy="150" r="4" fill="#3B2E25"/>
    <circle cx="618" cy="150" r="4" fill="#3B2E25"/>
    <!-- Sea waves -->
    <path d="M 0 420 Q 80 380 160 420 T 320 420 T 480 420 T 640 420 T 800 420 L 800 600 L 0 600 Z"/>
    <path d="M 0 470 Q 80 440 160 470 T 320 470 T 480 470 T 640 470 T 800 470" fill="none"/>
    <path d="M 0 520 Q 80 490 160 520 T 320 520 T 480 520 T 640 520 T 800 520" fill="none"/>
    <!-- Rising drops -->
    <path d="M 200 380 Q 195 360 200 350 Q 205 360 200 380 Z"/>
    <path d="M 280 360 Q 275 340 280 330 Q 285 340 280 360 Z"/>
    <path d="M 360 340 Q 355 320 360 310 Q 365 320 360 340 Z"/>
    '''),

    "02-clouds": _wrap('''
    <!-- Big cloud -->
    <path d="M 150 250 Q 130 200 180 190 Q 200 150 260 170 Q 300 130 350 170 Q 410 150 430 200 Q 470 220 440 270 Q 430 300 380 290 Q 350 320 290 300 Q 240 320 200 290 Q 150 300 150 250 Z"/>
    <!-- Smaller cloud -->
    <path d="M 500 380 Q 490 350 520 345 Q 540 320 580 340 Q 610 320 640 350 Q 680 360 660 400 Q 640 420 600 410 Q 560 430 520 410 Q 490 410 500 380 Z"/>
    <!-- Sun peeking -->
    <circle cx="100" cy="100" r="50"/>
    <line x1="100" y1="30" x2="100" y2="10" stroke-width="3"/>
    <line x1="100" y1="170" x2="100" y2="190" stroke-width="3"/>
    <line x1="30" y1="100" x2="10" y2="100" stroke-width="3"/>
    <!-- Bird -->
    <path d="M 350 420 Q 365 405 380 420 Q 395 405 410 420" fill="none"/>
    <path d="M 600 250 Q 615 235 630 250 Q 645 235 660 250" fill="none"/>
    '''),

    "03-rain": _wrap('''
    <!-- Cloud -->
    <path d="M 200 150 Q 180 100 240 90 Q 260 50 330 75 Q 400 50 440 100 Q 500 90 510 150 Q 540 180 500 210 Q 480 230 430 220 Q 380 240 320 220 Q 260 240 220 220 Q 180 210 200 150 Z"/>
    <!-- Rain drops -->
    <path d="M 240 270 Q 235 290 240 305 Q 245 290 240 270 Z"/>
    <path d="M 290 260 Q 285 280 290 295 Q 295 280 290 260 Z"/>
    <path d="M 340 280 Q 335 300 340 315 Q 345 300 340 280 Z"/>
    <path d="M 390 260 Q 385 280 390 295 Q 395 280 390 260 Z"/>
    <path d="M 440 280 Q 435 300 440 315 Q 445 300 440 280 Z"/>
    <path d="M 270 340 Q 265 360 270 375 Q 275 360 270 340 Z"/>
    <path d="M 320 350 Q 315 370 320 385 Q 325 370 320 350 Z"/>
    <path d="M 370 340 Q 365 360 370 375 Q 375 360 370 340 Z"/>
    <path d="M 420 350 Q 415 370 420 385 Q 425 370 420 350 Z"/>
    <!-- Ground -->
    <path d="M 0 500 Q 200 480 400 500 T 800 500 L 800 600 L 0 600 Z"/>
    <!-- Flowers -->
    <circle cx="150" cy="490" r="14"/>
    <circle cx="138" cy="478" r="8"/>
    <circle cx="162" cy="478" r="8"/>
    <circle cx="138" cy="502" r="8"/>
    <circle cx="162" cy="502" r="8"/>
    <line x1="150" y1="500" x2="150" y2="540" stroke-width="3"/>
    <circle cx="600" cy="495" r="14"/>
    <circle cx="588" cy="483" r="8"/>
    <circle cx="612" cy="483" r="8"/>
    <circle cx="588" cy="507" r="8"/>
    <circle cx="612" cy="507" r="8"/>
    <line x1="600" y1="505" x2="600" y2="545" stroke-width="3"/>
    <!-- Mushroom -->
    <path d="M 380 510 Q 380 470 430 470 Q 480 470 480 510 Z"/>
    <rect x="415" y="510" width="30" height="40" rx="6"/>
    <circle cx="410" cy="490" r="5"/>
    <circle cx="445" cy="495" r="4"/>
    '''),

    "04-brook": _wrap('''
    <!-- Trees background -->
    <path d="M 100 350 Q 100 280 140 280 Q 180 280 180 350 Z"/>
    <line x1="140" y1="350" x2="140" y2="400" stroke-width="4"/>
    <path d="M 650 340 Q 650 260 700 260 Q 750 260 750 340 Z"/>
    <line x1="700" y1="340" x2="700" y2="400" stroke-width="4"/>
    <!-- Ground line -->
    <path d="M 0 460 Q 200 440 400 460 T 800 460" fill="none"/>
    <!-- Brook (winding path) -->
    <path d="M 50 580 Q 200 500 300 540 Q 420 580 500 500 Q 600 420 750 460 L 750 600 L 50 600 Z"/>
    <path d="M 100 570 Q 230 510 320 540" fill="none" stroke-width="2"/>
    <path d="M 350 545 Q 450 565 500 510" fill="none" stroke-width="2"/>
    <!-- Stones -->
    <ellipse cx="220" cy="540" rx="22" ry="14"/>
    <ellipse cx="380" cy="555" rx="26" ry="16"/>
    <ellipse cx="560" cy="510" rx="20" ry="13"/>
    <ellipse cx="680" cy="475" rx="24" ry="15"/>
    <!-- Ferns / grass -->
    <path d="M 60 460 Q 55 430 70 410" fill="none" stroke-width="2"/>
    <path d="M 70 460 Q 75 430 90 415" fill="none" stroke-width="2"/>
    <path d="M 50 460 Q 40 435 30 420" fill="none" stroke-width="2"/>
    <path d="M 740 460 Q 745 430 760 415" fill="none" stroke-width="2"/>
    <path d="M 750 460 Q 755 425 770 410" fill="none" stroke-width="2"/>
    '''),

    "05-river": _wrap('''
    <!-- Mountains -->
    <path d="M 0 280 L 150 120 L 280 280 Z"/>
    <path d="M 220 280 L 380 80 L 540 280 Z"/>
    <path d="M 480 280 L 620 140 L 760 280 Z"/>
    <!-- Mountain caps -->
    <path d="M 120 160 L 150 120 L 180 160 Z" fill="#FFFFFF"/>
    <path d="M 350 130 L 380 80 L 410 130 Z" fill="#FFFFFF"/>
    <!-- Sun -->
    <circle cx="400" cy="120" r="30"/>
    <!-- Hills -->
    <path d="M 0 380 Q 200 340 400 380 T 800 380 L 800 280 L 0 280 Z" fill="none"/>
    <!-- River -->
    <path d="M 350 280 Q 320 380 250 460 Q 180 530 100 600 L 700 600 Q 620 530 550 460 Q 480 380 450 280 Z"/>
    <path d="M 380 320 Q 350 400 290 470" fill="none" stroke-width="2"/>
    <path d="M 420 320 Q 450 400 510 470" fill="none" stroke-width="2"/>
    <!-- Boat -->
    <path d="M 340 530 Q 400 555 460 530 L 440 555 Q 400 565 360 555 Z"/>
    <line x1="400" y1="530" x2="400" y2="475" stroke-width="3"/>
    <path d="M 400 480 L 440 510 L 400 510 Z"/>
    '''),

    "06-pond": _wrap('''
    <!-- Pond ellipse -->
    <ellipse cx="400" cy="380" rx="320" ry="160"/>
    <ellipse cx="400" cy="380" rx="290" ry="140" fill="none" stroke-width="2"/>
    <!-- Lily pads -->
    <ellipse cx="250" cy="370" rx="55" ry="28"/>
    <path d="M 222 370 L 250 370" stroke-width="2"/>
    <ellipse cx="500" cy="400" rx="60" ry="30"/>
    <path d="M 470 400 L 500 400" stroke-width="2"/>
    <ellipse cx="380" cy="320" rx="48" ry="24"/>
    <!-- Lilies (flowers) -->
    <path d="M 250 365 Q 240 350 250 340 Q 260 350 250 365 Z"/>
    <path d="M 250 365 Q 235 360 235 350 Q 245 355 250 365 Z"/>
    <path d="M 250 365 Q 265 360 265 350 Q 255 355 250 365 Z"/>
    <path d="M 500 395 Q 485 378 500 368 Q 515 378 500 395 Z"/>
    <path d="M 500 395 Q 482 388 482 376 Q 495 382 500 395 Z"/>
    <path d="M 500 395 Q 518 388 518 376 Q 505 382 500 395 Z"/>
    <!-- Reeds -->
    <line x1="100" y1="320" x2="100" y2="240" stroke-width="3"/>
    <line x1="120" y1="325" x2="120" y2="255" stroke-width="3"/>
    <ellipse cx="100" cy="235" rx="6" ry="14"/>
    <ellipse cx="120" cy="250" rx="6" ry="14"/>
    <line x1="700" y1="320" x2="700" y2="245" stroke-width="3"/>
    <line x1="680" y1="325" x2="680" y2="260" stroke-width="3"/>
    <ellipse cx="700" cy="240" rx="6" ry="14"/>
    <ellipse cx="680" cy="255" rx="6" ry="14"/>
    <!-- Sun -->
    <circle cx="650" cy="120" r="40"/>
    '''),

    "07-snow": _wrap('''
    <!-- Ground -->
    <path d="M 0 480 Q 200 450 400 480 T 800 480 L 800 600 L 0 600 Z"/>
    <!-- Cottage -->
    <rect x="280" y="320" width="240" height="160" rx="4"/>
    <path d="M 260 320 L 400 220 L 540 320 Z"/>
    <rect x="370" y="380" width="60" height="100" rx="4"/>
    <rect x="310" y="360" width="40" height="40" rx="2"/>
    <rect x="450" y="360" width="40" height="40" rx="2"/>
    <line x1="330" y1="360" x2="330" y2="400" stroke-width="2"/>
    <line x1="310" y1="380" x2="350" y2="380" stroke-width="2"/>
    <line x1="470" y1="360" x2="470" y2="400" stroke-width="2"/>
    <line x1="450" y1="380" x2="490" y2="380" stroke-width="2"/>
    <!-- Chimney + smoke -->
    <rect x="460" y="240" width="30" height="60"/>
    <path d="M 475 230 Q 460 210 480 195 Q 495 180 475 165" fill="none" stroke-width="2"/>
    <!-- Pine tree -->
    <path d="M 100 480 L 100 380 L 70 380 L 100 320 L 75 320 L 100 260 L 130 320 L 105 320 L 130 380 L 100 380"/>
    <path d="M 700 480 L 700 400 L 675 400 L 700 350 L 680 350 L 700 300 L 720 350 L 700 350 L 725 400 L 700 400"/>
    <!-- Snowflakes -->
    <g stroke-width="2">
      <line x1="200" y1="100" x2="200" y2="130"/>
      <line x1="185" y1="115" x2="215" y2="115"/>
      <line x1="190" y1="105" x2="210" y2="125"/>
      <line x1="190" y1="125" x2="210" y2="105"/>
    </g>
    <g stroke-width="2">
      <line x1="600" y1="80" x2="600" y2="110"/>
      <line x1="585" y1="95" x2="615" y2="95"/>
      <line x1="590" y1="85" x2="610" y2="105"/>
      <line x1="590" y1="105" x2="610" y2="85"/>
    </g>
    <g stroke-width="2">
      <line x1="400" y1="140" x2="400" y2="170"/>
      <line x1="385" y1="155" x2="415" y2="155"/>
      <line x1="390" y1="145" x2="410" y2="165"/>
      <line x1="390" y1="165" x2="410" y2="145"/>
    </g>
    '''),

    "08-dew": _wrap('''
    <!-- Sun rising -->
    <circle cx="650" cy="180" r="80"/>
    <g stroke-width="3">
      <line x1="650" y1="80" x2="650" y2="50"/>
      <line x1="540" y1="180" x2="510" y2="180"/>
      <line x1="760" y1="180" x2="790" y2="180"/>
      <line x1="575" y1="105" x2="555" y2="85"/>
      <line x1="725" y1="105" x2="745" y2="85"/>
    </g>
    <!-- Grass blades -->
    <path d="M 80 600 Q 100 500 120 460" fill="none" stroke-width="3"/>
    <path d="M 130 600 Q 145 510 160 470" fill="none" stroke-width="3"/>
    <path d="M 180 600 Q 200 500 220 450" fill="none" stroke-width="3"/>
    <path d="M 240 600 Q 260 510 280 470" fill="none" stroke-width="3"/>
    <path d="M 320 600 Q 340 500 360 450" fill="none" stroke-width="3"/>
    <path d="M 400 600 Q 420 510 440 470" fill="none" stroke-width="3"/>
    <path d="M 480 600 Q 500 500 520 450" fill="none" stroke-width="3"/>
    <path d="M 560 600 Q 580 510 600 470" fill="none" stroke-width="3"/>
    <!-- Dewdrops -->
    <path d="M 120 460 Q 113 445 120 430 Q 127 445 120 460 Z"/>
    <path d="M 220 450 Q 213 435 220 420 Q 227 435 220 450 Z"/>
    <path d="M 360 450 Q 353 435 360 420 Q 367 435 360 450 Z"/>
    <path d="M 440 470 Q 433 455 440 440 Q 447 455 440 470 Z"/>
    <path d="M 520 450 Q 513 435 520 420 Q 527 435 520 450 Z"/>
    <!-- Spider web -->
    <line x1="200" y1="200" x2="320" y2="280" stroke-width="2"/>
    <line x1="320" y1="200" x2="200" y2="280" stroke-width="2"/>
    <line x1="260" y1="180" x2="260" y2="300" stroke-width="2"/>
    <ellipse cx="260" cy="240" rx="40" ry="20" fill="none" stroke-width="2"/>
    <ellipse cx="260" cy="240" rx="20" ry="10" fill="none" stroke-width="2"/>
    '''),

    "09-rainbow": _wrap('''
    <!-- Rainbow arches -->
    <path d="M 100 500 A 300 300 0 0 1 700 500" fill="none" stroke-width="14"/>
    <path d="M 130 500 A 270 270 0 0 1 670 500" fill="none" stroke-width="14"/>
    <path d="M 160 500 A 240 240 0 0 1 640 500" fill="none" stroke-width="14"/>
    <path d="M 190 500 A 210 210 0 0 1 610 500" fill="none" stroke-width="14"/>
    <!-- Cloud left -->
    <path d="M 50 480 Q 30 450 70 440 Q 90 415 130 435 Q 160 425 170 460 Q 190 485 150 500 Q 120 510 90 500 Q 60 510 50 480 Z"/>
    <!-- Cloud right -->
    <path d="M 650 480 Q 630 450 670 440 Q 690 415 730 435 Q 760 425 770 460 Q 790 485 750 500 Q 720 510 690 500 Q 660 510 650 480 Z"/>
    <!-- Tree -->
    <ellipse cx="400" cy="430" rx="60" ry="55"/>
    <rect x="385" y="480" width="30" height="50" rx="3"/>
    <!-- Ground -->
    <path d="M 0 530 Q 200 510 400 530 T 800 530 L 800 600 L 0 600 Z"/>
    '''),

    "10-frog": _wrap('''
    <!-- Water/pond -->
    <ellipse cx="400" cy="450" rx="350" ry="120"/>
    <path d="M 100 470 Q 200 450 300 470" fill="none" stroke-width="2"/>
    <path d="M 500 470 Q 600 450 700 470" fill="none" stroke-width="2"/>
    <!-- Lily pad (large) -->
    <ellipse cx="400" cy="430" rx="180" ry="80"/>
    <path d="M 220 430 L 400 430" stroke-width="2"/>
    <!-- Frog body -->
    <ellipse cx="400" cy="370" rx="90" ry="70"/>
    <!-- Frog eyes -->
    <circle cx="370" cy="305" r="22"/>
    <circle cx="430" cy="305" r="22"/>
    <circle cx="370" cy="305" r="8" fill="#3B2E25"/>
    <circle cx="430" cy="305" r="8" fill="#3B2E25"/>
    <!-- Frog smile -->
    <path d="M 365 380 Q 400 410 435 380" fill="none" stroke-width="3"/>
    <!-- Frog legs -->
    <path d="M 320 400 Q 280 430 290 460 Q 305 470 330 450"/>
    <path d="M 480 400 Q 520 430 510 460 Q 495 470 470 450"/>
    <!-- Drop on leaf -->
    <path d="M 540 425 Q 530 405 540 390 Q 550 405 540 425 Z"/>
    <!-- Smaller lily -->
    <ellipse cx="150" cy="490" rx="50" ry="22"/>
    '''),

    "11-fish": _wrap('''
    <!-- Water lines -->
    <path d="M 0 100 Q 200 80 400 100 T 800 100" fill="none" stroke-width="2"/>
    <path d="M 0 160 Q 200 140 400 160 T 800 160" fill="none" stroke-width="2"/>
    <!-- Fish body -->
    <path d="M 200 320 Q 280 240 480 280 Q 560 290 580 330 Q 560 370 480 380 Q 280 420 200 340 Z"/>
    <!-- Fish tail -->
    <path d="M 200 330 L 130 270 L 150 330 L 130 390 Z"/>
    <!-- Fish fin -->
    <path d="M 360 280 Q 380 240 410 270 Z"/>
    <path d="M 360 380 Q 380 420 410 390 Z"/>
    <!-- Fish eye -->
    <circle cx="500" cy="320" r="12"/>
    <circle cx="500" cy="320" r="5" fill="#3B2E25"/>
    <!-- Fish smile -->
    <path d="M 530 340 Q 550 350 565 340" fill="none" stroke-width="2"/>
    <!-- Scales -->
    <path d="M 280 290 Q 300 310 280 330" fill="none" stroke-width="2"/>
    <path d="M 320 280 Q 340 305 320 330" fill="none" stroke-width="2"/>
    <path d="M 360 280 Q 380 305 360 330" fill="none" stroke-width="2"/>
    <path d="M 400 280 Q 420 305 400 330" fill="none" stroke-width="2"/>
    <!-- Bubbles -->
    <circle cx="600" cy="240" r="14"/>
    <circle cx="640" cy="200" r="10"/>
    <circle cx="660" cy="160" r="7"/>
    <!-- Pebbles -->
    <ellipse cx="150" cy="510" rx="40" ry="18"/>
    <ellipse cx="280" cy="525" rx="50" ry="20"/>
    <ellipse cx="430" cy="510" rx="45" ry="18"/>
    <ellipse cx="580" cy="525" rx="55" ry="22"/>
    <ellipse cx="720" cy="510" rx="40" ry="18"/>
    <!-- Reeds -->
    <path d="M 80 510 Q 75 440 90 380" fill="none" stroke-width="3"/>
    <path d="M 100 510 Q 105 450 120 400" fill="none" stroke-width="3"/>
    <path d="M 700 510 Q 695 440 710 380" fill="none" stroke-width="3"/>
    '''),

    "12-cycle": _wrap('''
    <!-- Big circle as cycle path -->
    <circle cx="400" cy="300" r="240" fill="none" stroke-dasharray="6 8"/>
    <!-- Sun (top) -->
    <circle cx="400" cy="80" r="48"/>
    <g stroke-width="3">
      <line x1="400" y1="20" x2="400" y2="0"/>
      <line x1="340" y1="80" x2="320" y2="80"/>
      <line x1="460" y1="80" x2="480" y2="80"/>
    </g>
    <!-- Cloud (top right) -->
    <path d="M 590 150 Q 575 130 600 122 Q 615 105 640 122 Q 660 115 670 138 Q 690 152 670 175 Q 650 185 625 178 Q 605 188 590 175 Q 575 175 590 150 Z"/>
    <!-- Rain drops -->
    <path d="M 605 195 Q 600 210 605 222 Q 610 210 605 195 Z"/>
    <path d="M 635 200 Q 630 215 635 227 Q 640 215 635 200 Z"/>
    <path d="M 665 195 Q 660 210 665 222 Q 670 210 665 195 Z"/>
    <!-- Mountain (right) -->
    <path d="M 540 380 L 620 280 L 700 380 Z"/>
    <!-- River (bottom right to bottom) -->
    <path d="M 620 380 Q 580 440 500 480 Q 430 510 400 530" fill="none" stroke-width="6"/>
    <!-- Sea (bottom) -->
    <path d="M 100 540 Q 200 510 300 540 T 500 540 T 700 540 L 700 600 L 100 600 Z"/>
    <!-- Evaporation drops (left side, going up) -->
    <path d="M 180 420 Q 175 405 180 392 Q 185 405 180 420 Z"/>
    <path d="M 150 360 Q 145 345 150 332 Q 155 345 150 360 Z"/>
    <path d="M 130 290 Q 125 275 130 262 Q 135 275 130 290 Z"/>
    <path d="M 150 220 Q 145 205 150 192 Q 155 205 150 220 Z"/>
    <!-- Arrow pointers along cycle (subtle) -->
    <path d="M 150 175 L 165 185 L 155 195" fill="none" stroke-width="2"/>
    <path d="M 640 470 L 625 480 L 635 490" fill="none" stroke-width="2"/>
    '''),
}


def get_outline_svg(scene_id: str) -> str | None:
    if scene_id in OUTLINES:
        return OUTLINES[scene_id]
    try:
        from scene_outlines_extra import EXTRA_OUTLINES
        return EXTRA_OUTLINES.get(scene_id)
    except Exception:
        return None
