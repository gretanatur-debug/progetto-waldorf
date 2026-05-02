"""20 SVG outline aggiuntivi (scene 13-32) in stile Waldorf line-art."""

def _wrap(content: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600">
  <rect width="800" height="600" fill="#FFFFFF"/>
  <g fill="#FFFFFF" stroke="#3B2E25" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
{content}
  </g>
</svg>'''


EXTRA_OUTLINES = {
    "13-well": _wrap('''
    <!-- Ground -->
    <path d="M 0 480 Q 200 460 400 480 T 800 480 L 800 600 L 0 600 Z"/>
    <!-- Well stones -->
    <ellipse cx="400" cy="490" rx="160" ry="40"/>
    <rect x="240" y="290" width="320" height="200" rx="6"/>
    <ellipse cx="400" cy="290" rx="160" ry="40"/>
    <ellipse cx="400" cy="290" rx="130" ry="30" fill="#3B2E25" opacity="0.05"/>
    <!-- Stone pattern -->
    <line x1="280" y1="340" x2="320" y2="340" stroke-width="2"/>
    <line x1="350" y1="380" x2="400" y2="380" stroke-width="2"/>
    <line x1="430" y1="340" x2="480" y2="340" stroke-width="2"/>
    <line x1="290" y1="430" x2="340" y2="430" stroke-width="2"/>
    <line x1="450" y1="430" x2="500" y2="430" stroke-width="2"/>
    <!-- Roof posts -->
    <line x1="270" y1="290" x2="270" y2="120" stroke-width="4"/>
    <line x1="530" y1="290" x2="530" y2="120" stroke-width="4"/>
    <!-- Roof -->
    <path d="M 230 130 L 400 60 L 570 130 Z"/>
    <!-- Bucket on rope -->
    <line x1="400" y1="130" x2="400" y2="220" stroke-width="2"/>
    <path d="M 380 220 L 420 220 L 415 270 L 385 270 Z"/>
    <ellipse cx="400" cy="220" rx="20" ry="6"/>
    <!-- Wildflowers -->
    <circle cx="120" cy="500" r="10"/>
    <circle cx="110" cy="490" r="6"/>
    <circle cx="130" cy="490" r="6"/>
    <line x1="120" y1="510" x2="120" y2="540" stroke-width="2"/>
    <circle cx="680" cy="500" r="10"/>
    <circle cx="670" cy="490" r="6"/>
    <circle cx="690" cy="490" r="6"/>
    <line x1="680" y1="510" x2="680" y2="540" stroke-width="2"/>
    '''),

    "14-mill": _wrap('''
    <!-- Brook -->
    <path d="M 0 480 Q 200 460 400 470 T 800 460 L 800 600 L 0 600 Z"/>
    <path d="M 50 510 Q 250 495 450 505 T 750 495" fill="none" stroke-width="2"/>
    <!-- Mill house -->
    <rect x="450" y="240" width="280" height="220" rx="4"/>
    <path d="M 430 240 L 590 140 L 750 240 Z"/>
    <rect x="540" y="290" width="60" height="80" rx="3"/>
    <rect x="640" y="290" width="50" height="50" rx="2"/>
    <!-- Water wheel -->
    <circle cx="320" cy="430" r="120"/>
    <circle cx="320" cy="430" r="20" fill="#3B2E25"/>
    <line x1="320" y1="310" x2="320" y2="550" stroke-width="3"/>
    <line x1="200" y1="430" x2="440" y2="430" stroke-width="3"/>
    <line x1="235" y1="345" x2="405" y2="515" stroke-width="3"/>
    <line x1="235" y1="515" x2="405" y2="345" stroke-width="3"/>
    <!-- Splash -->
    <path d="M 240 540 Q 250 520 240 500 Q 245 525 240 540 Z"/>
    <path d="M 270 555 Q 280 535 270 515 Q 275 540 270 555 Z"/>
    '''),

    "15-waterfall": _wrap('''
    <!-- Cliff outline -->
    <path d="M 100 100 L 250 100 L 250 280 L 550 280 L 550 100 L 700 100" fill="none" stroke-width="3"/>
    <path d="M 250 100 L 100 100" fill="none"/>
    <!-- Falling water -->
    <line x1="290" y1="280" x2="290" y2="500" stroke-width="3"/>
    <line x1="340" y1="280" x2="340" y2="510" stroke-width="3"/>
    <line x1="400" y1="280" x2="400" y2="520" stroke-width="3"/>
    <line x1="460" y1="280" x2="460" y2="510" stroke-width="3"/>
    <line x1="510" y1="280" x2="510" y2="500" stroke-width="3"/>
    <!-- Pool at bottom -->
    <path d="M 200 540 Q 400 510 600 540 L 600 600 L 200 600 Z"/>
    <!-- Mist clouds -->
    <path d="M 220 510 Q 200 490 230 480 Q 260 480 270 500 Q 270 520 240 520 Q 210 525 220 510 Z"/>
    <path d="M 540 510 Q 520 490 550 480 Q 580 480 590 500 Q 590 520 560 520 Q 530 525 540 510 Z"/>
    <!-- Rocks -->
    <ellipse cx="170" cy="540" rx="35" ry="14"/>
    <ellipse cx="640" cy="540" rx="40" ry="16"/>
    <!-- Ferns -->
    <path d="M 90 480 Q 80 440 100 410" fill="none" stroke-width="2"/>
    <path d="M 100 480 Q 110 440 130 415" fill="none" stroke-width="2"/>
    <path d="M 720 480 Q 730 440 750 410" fill="none" stroke-width="2"/>
    <path d="M 710 480 Q 700 440 680 415" fill="none" stroke-width="2"/>
    '''),

    "16-droplet": _wrap('''
    <!-- Big smiling drop -->
    <path d="M 400 100 Q 320 240 320 360 Q 320 460 400 460 Q 480 460 480 360 Q 480 240 400 100 Z"/>
    <!-- Drop face -->
    <circle cx="370" cy="320" r="10" fill="#3B2E25"/>
    <circle cx="430" cy="320" r="10" fill="#3B2E25"/>
    <path d="M 360 360 Q 400 395 440 360" fill="none" stroke-width="3"/>
    <!-- Cheeks -->
    <circle cx="345" cy="350" r="8" fill="none" stroke-width="2"/>
    <circle cx="455" cy="350" r="8" fill="none" stroke-width="2"/>
    <!-- Little arms -->
    <path d="M 320 360 Q 270 380 250 410" fill="none" stroke-width="3"/>
    <path d="M 480 360 Q 530 380 550 410" fill="none" stroke-width="3"/>
    <circle cx="247" cy="415" r="10"/>
    <circle cx="553" cy="415" r="10"/>
    <!-- Cloud overhead -->
    <path d="M 200 100 Q 180 70 220 60 Q 240 35 280 55 Q 310 35 340 65 Q 380 70 360 110 Q 350 130 310 125 Q 280 145 240 125 Q 210 125 200 100 Z"/>
    <!-- Small drops -->
    <path d="M 600 120 Q 595 105 600 92 Q 605 105 600 120 Z"/>
    <path d="M 640 160 Q 635 145 640 132 Q 645 145 640 160 Z"/>
    <path d="M 600 200 Q 595 185 600 172 Q 605 185 600 200 Z"/>
    <!-- Ground -->
    <path d="M 0 530 Q 200 510 400 525 T 800 510 L 800 600 L 0 600 Z"/>
    '''),

    "17-mirror-lake": _wrap('''
    <!-- Sky -->
    <line x1="0" y1="300" x2="800" y2="300" stroke-width="2" stroke-dasharray="4 6"/>
    <!-- Mountains (sky) -->
    <path d="M 50 300 L 200 100 L 350 300 Z"/>
    <path d="M 280 300 L 450 80 L 620 300 Z"/>
    <path d="M 540 300 L 670 140 L 800 300 Z"/>
    <!-- Mountain caps -->
    <path d="M 175 140 L 200 100 L 225 140 Z" fill="#FFFFFF"/>
    <path d="M 425 120 L 450 80 L 475 120 Z" fill="#FFFFFF"/>
    <!-- Sun -->
    <circle cx="400" cy="180" r="40"/>
    <!-- Reflected mountains (mirror) -->
    <path d="M 50 300 L 200 500 L 350 300 Z" fill="none" stroke-dasharray="3 3"/>
    <path d="M 280 300 L 450 520 L 620 300 Z" fill="none" stroke-dasharray="3 3"/>
    <path d="M 540 300 L 670 460 L 800 300 Z" fill="none" stroke-dasharray="3 3"/>
    <!-- Reflected sun -->
    <circle cx="400" cy="420" r="40" fill="none" stroke-dasharray="3 3"/>
    <!-- Ripples on lake -->
    <path d="M 100 540 Q 200 530 300 540" fill="none" stroke-width="2"/>
    <path d="M 350 560 Q 450 550 550 560" fill="none" stroke-width="2"/>
    <path d="M 600 540 Q 700 530 800 540" fill="none" stroke-width="2"/>
    '''),

    "18-puddle": _wrap('''
    <!-- Ground -->
    <path d="M 0 480 Q 200 460 400 480 T 800 480 L 800 600 L 0 600 Z"/>
    <!-- Puddle -->
    <ellipse cx="400" cy="500" rx="220" ry="50"/>
    <ellipse cx="380" cy="495" rx="60" ry="14" fill="none" stroke-width="2"/>
    <ellipse cx="450" cy="510" rx="40" ry="10" fill="none" stroke-width="2"/>
    <!-- Boots (yellow rain boots) -->
    <path d="M 320 380 Q 320 360 340 360 L 380 360 Q 400 360 400 380 L 400 460 L 380 480 L 320 480 Z"/>
    <path d="M 420 380 Q 420 360 440 360 L 480 360 Q 500 360 500 380 L 500 460 L 480 480 L 420 480 Z"/>
    <!-- Splash drops -->
    <path d="M 230 470 Q 225 450 230 435 Q 235 450 230 470 Z"/>
    <path d="M 200 490 Q 195 470 200 455 Q 205 470 200 490 Z"/>
    <path d="M 600 470 Q 595 450 600 435 Q 605 450 600 470 Z"/>
    <path d="M 630 490 Q 625 470 630 455 Q 635 470 630 490 Z"/>
    <!-- Sun -->
    <circle cx="700" cy="120" r="50"/>
    <line x1="700" y1="50" x2="700" y2="30" stroke-width="3"/>
    <line x1="630" y1="120" x2="610" y2="120" stroke-width="3"/>
    <!-- Flowers -->
    <circle cx="100" cy="490" r="10"/>
    <line x1="100" y1="500" x2="100" y2="530" stroke-width="2"/>
    '''),

    "19-shell": _wrap('''
    <!-- Sand horizon -->
    <path d="M 0 380 Q 200 360 400 380 T 800 380" fill="none" stroke-width="2"/>
    <!-- Sea waves -->
    <path d="M 0 320 Q 100 300 200 320 T 400 320 T 600 320 T 800 320" fill="none" stroke-width="2"/>
    <path d="M 0 280 Q 100 260 200 280 T 400 280 T 600 280 T 800 280" fill="none" stroke-width="2"/>
    <!-- Big spiral shell -->
    <path d="M 400 480 Q 280 480 280 380 Q 280 280 380 280 Q 460 280 460 360 Q 460 420 410 420 Q 370 420 370 380 Q 370 350 400 350 Q 420 350 420 370" fill="none" stroke-width="3"/>
    <path d="M 280 470 Q 290 510 360 520 Q 440 525 510 510 Q 540 490 530 460" fill="none" stroke-width="3"/>
    <!-- Shell ridges -->
    <path d="M 320 320 Q 340 380 400 410" fill="none" stroke-width="2"/>
    <path d="M 350 290 Q 360 360 410 400" fill="none" stroke-width="2"/>
    <!-- Sand details -->
    <circle cx="120" cy="500" r="3"/>
    <circle cx="160" cy="520" r="3"/>
    <circle cx="640" cy="510" r="3"/>
    <circle cx="700" cy="500" r="3"/>
    <!-- Small shells -->
    <path d="M 130 480 L 110 500 L 150 500 Z"/>
    <path d="M 670 480 L 650 500 L 690 500 Z"/>
    <!-- Sun -->
    <circle cx="700" cy="100" r="35"/>
    '''),

    "20-paper-boat": _wrap('''
    <!-- Brook surface -->
    <path d="M 0 360 Q 200 340 400 360 T 800 360 L 800 600 L 0 600 Z"/>
    <path d="M 50 410 Q 250 395 450 410 T 750 395" fill="none" stroke-width="2"/>
    <path d="M 100 470 Q 300 455 500 470 T 750 455" fill="none" stroke-width="2"/>
    <!-- Paper boat -->
    <path d="M 280 320 L 320 240 L 480 240 L 520 320 L 460 360 L 340 360 Z"/>
    <line x1="400" y1="240" x2="400" y2="350" stroke-width="3"/>
    <path d="M 320 240 L 480 240" stroke-width="2"/>
    <path d="M 340 360 L 460 360" stroke-width="2"/>
    <!-- Falling leaf -->
    <path d="M 150 200 Q 130 220 150 250 Q 170 220 150 200 Z"/>
    <line x1="150" y1="250" x2="150" y2="270" stroke-width="2"/>
    <path d="M 600 180 Q 580 200 600 230 Q 620 200 600 180 Z"/>
    <line x1="600" y1="230" x2="600" y2="250" stroke-width="2"/>
    <!-- Banks with rocks -->
    <ellipse cx="80" cy="365" rx="35" ry="12"/>
    <ellipse cx="730" cy="370" rx="38" ry="14"/>
    <!-- Ferns -->
    <path d="M 50 360 Q 40 320 30 295" fill="none" stroke-width="2"/>
    <path d="M 770 360 Q 780 320 790 295" fill="none" stroke-width="2"/>
    <!-- Sun -->
    <circle cx="660" cy="100" r="40"/>
    '''),

    "21-ducks": _wrap('''
    <!-- Pond -->
    <ellipse cx="400" cy="450" rx="360" ry="120"/>
    <!-- Mother duck -->
    <ellipse cx="350" cy="370" rx="80" ry="50"/>
    <circle cx="290" cy="330" r="35"/>
    <path d="M 260 320 L 240 320 L 252 335 Z"/>
    <circle cx="280" cy="328" r="3" fill="#3B2E25"/>
    <!-- Mom tail -->
    <path d="M 415 360 L 445 350 L 425 380 Z"/>
    <!-- Duckling 1 -->
    <ellipse cx="490" cy="420" rx="35" ry="22"/>
    <circle cx="465" cy="402" r="16"/>
    <path d="M 452 397 L 442 400 L 450 408 Z"/>
    <circle cx="460" cy="402" r="2" fill="#3B2E25"/>
    <!-- Duckling 2 -->
    <ellipse cx="570" cy="450" rx="35" ry="22"/>
    <circle cx="545" cy="432" r="16"/>
    <path d="M 532 427 L 522 430 L 530 438 Z"/>
    <circle cx="540" cy="432" r="2" fill="#3B2E25"/>
    <!-- Duckling 3 -->
    <ellipse cx="650" cy="430" rx="32" ry="20"/>
    <circle cx="628" cy="414" r="14"/>
    <path d="M 617 410 L 607 412 L 614 420" fill="#FFFFFF" stroke="#3B2E25"/>
    <circle cx="623" cy="414" r="2" fill="#3B2E25"/>
    <!-- Ripples -->
    <path d="M 100 480 Q 180 470 260 480" fill="none" stroke-width="2"/>
    <path d="M 100 510 Q 180 500 260 510" fill="none" stroke-width="2"/>
    <!-- Reeds -->
    <line x1="80" y1="380" x2="80" y2="320" stroke-width="3"/>
    <line x1="100" y1="385" x2="100" y2="335" stroke-width="3"/>
    <line x1="720" y1="385" x2="720" y2="320" stroke-width="3"/>
    <!-- Sun -->
    <circle cx="100" cy="100" r="40"/>
    '''),

    "22-swan": _wrap('''
    <!-- Lake -->
    <ellipse cx="400" cy="450" rx="380" ry="130"/>
    <!-- Swan body -->
    <path d="M 280 420 Q 280 350 380 340 Q 510 340 540 400 Q 545 440 510 460 Q 400 480 290 460 Q 270 445 280 420 Z"/>
    <!-- Swan tail -->
    <path d="M 280 410 L 240 380 L 250 420 Z"/>
    <!-- Long curved neck -->
    <path d="M 510 380 Q 540 300 510 250 Q 500 210 470 200" fill="none" stroke-width="3"/>
    <!-- Head -->
    <ellipse cx="465" cy="200" rx="22" ry="18"/>
    <!-- Beak -->
    <path d="M 445 200 L 425 200 L 440 210 Z"/>
    <!-- Eye -->
    <circle cx="460" cy="195" r="3" fill="#3B2E25"/>
    <!-- Wing details -->
    <path d="M 320 380 Q 380 340 440 380" fill="none" stroke-width="2"/>
    <path d="M 340 400 Q 400 370 460 400" fill="none" stroke-width="2"/>
    <!-- Reflection (dashed) -->
    <path d="M 510 460 Q 540 540 510 580" fill="none" stroke-width="2" stroke-dasharray="4 4"/>
    <ellipse cx="465" cy="585" rx="20" ry="6" fill="none" stroke-dasharray="3 3"/>
    <!-- Ripples -->
    <path d="M 100 470 Q 180 460 260 470" fill="none" stroke-width="2"/>
    <path d="M 600 510 Q 680 500 760 510" fill="none" stroke-width="2"/>
    <!-- Mountains background -->
    <path d="M 50 340 L 150 230 L 250 340 Z"/>
    <path d="M 600 340 L 700 240 L 780 340 Z"/>
    '''),

    "23-dragonfly": _wrap('''
    <!-- Lily pad -->
    <ellipse cx="400" cy="430" rx="200" ry="80"/>
    <path d="M 200 430 L 400 430" stroke-width="2"/>
    <!-- Lotus flower -->
    <path d="M 400 430 Q 380 380 400 340 Q 420 380 400 430 Z"/>
    <path d="M 400 430 Q 360 400 350 360 Q 380 380 400 430 Z"/>
    <path d="M 400 430 Q 440 400 450 360 Q 420 380 400 430 Z"/>
    <!-- Dragonfly body -->
    <ellipse cx="400" cy="220" rx="10" ry="60"/>
    <circle cx="400" cy="160" r="14"/>
    <circle cx="394" cy="155" r="3" fill="#3B2E25"/>
    <circle cx="406" cy="155" r="3" fill="#3B2E25"/>
    <!-- Wings -->
    <ellipse cx="350" cy="200" rx="60" ry="22"/>
    <ellipse cx="450" cy="200" rx="60" ry="22"/>
    <ellipse cx="345" cy="250" rx="55" ry="20"/>
    <ellipse cx="455" cy="250" rx="55" ry="20"/>
    <!-- Wing detail -->
    <path d="M 320 200 Q 350 195 380 200" fill="none" stroke-width="1"/>
    <path d="M 420 200 Q 450 195 480 200" fill="none" stroke-width="1"/>
    <!-- Antennae -->
    <line x1="395" y1="148" x2="385" y2="135" stroke-width="2"/>
    <line x1="405" y1="148" x2="415" y2="135" stroke-width="2"/>
    <!-- Water surface -->
    <path d="M 0 510 Q 200 495 400 510 T 800 495" fill="none" stroke-width="2"/>
    <!-- Reeds -->
    <line x1="100" y1="430" x2="100" y2="360" stroke-width="3"/>
    <line x1="700" y1="430" x2="700" y2="360" stroke-width="3"/>
    '''),

    "24-snail": _wrap('''
    <!-- Big leaf -->
    <path d="M 100 400 Q 200 200 500 280 Q 700 350 700 430 Q 600 480 350 460 Q 150 450 100 400 Z"/>
    <path d="M 150 400 Q 350 380 600 410" fill="none" stroke-width="2"/>
    <!-- Snail shell (spiral) -->
    <circle cx="450" cy="360" r="60"/>
    <circle cx="450" cy="360" r="40" fill="none"/>
    <circle cx="450" cy="360" r="22" fill="none"/>
    <circle cx="450" cy="360" r="8"/>
    <!-- Snail body -->
    <path d="M 380 380 Q 320 400 280 410 Q 270 430 290 440 Q 380 440 410 420 Q 420 400 380 380 Z"/>
    <!-- Antennae -->
    <line x1="295" y1="410" x2="280" y2="385" stroke-width="2"/>
    <circle cx="280" cy="385" r="4"/>
    <line x1="310" y1="408" x2="305" y2="383" stroke-width="2"/>
    <circle cx="305" cy="383" r="4"/>
    <!-- Eye -->
    <circle cx="295" cy="420" r="3" fill="#3B2E25"/>
    <!-- Dewdrops on leaf -->
    <path d="M 200 350 Q 195 335 200 322 Q 205 335 200 350 Z"/>
    <path d="M 600 380 Q 595 365 600 352 Q 605 365 600 380 Z"/>
    <path d="M 350 320 Q 345 305 350 292 Q 355 305 350 320 Z"/>
    '''),

    "25-watering": _wrap('''
    <!-- Ground -->
    <path d="M 0 480 Q 200 460 400 480 T 800 480 L 800 600 L 0 600 Z"/>
    <!-- Child body -->
    <circle cx="280" cy="280" r="60"/>
    <!-- Eyes & smile -->
    <circle cx="260" cy="270" r="4" fill="#3B2E25"/>
    <circle cx="300" cy="270" r="4" fill="#3B2E25"/>
    <path d="M 260 295 Q 280 310 300 295" fill="none" stroke-width="2"/>
    <!-- Body -->
    <path d="M 230 340 Q 230 420 280 460 Q 330 420 330 340 Q 330 320 280 320 Q 230 320 230 340 Z"/>
    <!-- Legs -->
    <line x1="260" y1="460" x2="255" y2="495" stroke-width="6"/>
    <line x1="300" y1="460" x2="305" y2="495" stroke-width="6"/>
    <!-- Arm with watering can -->
    <line x1="330" y1="380" x2="400" y2="380" stroke-width="6"/>
    <!-- Watering can -->
    <rect x="400" y="350" width="80" height="60" rx="6"/>
    <path d="M 480 360 L 530 340 L 540 360 L 480 380 Z"/>
    <path d="M 400 360 Q 380 350 380 340" fill="none" stroke-width="3"/>
    <!-- Water drops from can -->
    <path d="M 530 360 Q 530 380 530 395" fill="none" stroke-width="2"/>
    <path d="M 545 365 Q 545 385 545 400" fill="none" stroke-width="2"/>
    <path d="M 560 370 Q 560 390 560 405" fill="none" stroke-width="2"/>
    <!-- Flowers -->
    <line x1="540" y1="445" x2="540" y2="490" stroke-width="3"/>
    <circle cx="540" cy="430" r="14"/>
    <circle cx="528" cy="418" r="8"/>
    <circle cx="552" cy="418" r="8"/>
    <line x1="600" y1="450" x2="600" y2="490" stroke-width="3"/>
    <circle cx="600" cy="435" r="14"/>
    <line x1="660" y1="445" x2="660" y2="490" stroke-width="3"/>
    <circle cx="660" cy="430" r="14"/>
    <!-- Sun -->
    <circle cx="120" cy="100" r="40"/>
    '''),

    "26-frost": _wrap('''
    <!-- Branch curving -->
    <path d="M 50 350 Q 250 320 400 340 T 750 320" fill="none" stroke-width="6"/>
    <!-- Twigs -->
    <line x1="200" y1="335" x2="180" y2="280" stroke-width="3"/>
    <line x1="320" y1="338" x2="310" y2="270" stroke-width="3"/>
    <line x1="450" y1="342" x2="440" y2="280" stroke-width="3"/>
    <line x1="580" y1="332" x2="570" y2="260" stroke-width="3"/>
    <line x1="280" y1="338" x2="295" y2="395" stroke-width="3"/>
    <line x1="500" y1="345" x2="510" y2="400" stroke-width="3"/>
    <!-- Frost crystals -->
    <g stroke-width="2">
      <line x1="180" y1="280" x2="180" y2="255"/>
      <line x1="170" y1="275" x2="190" y2="260"/>
      <line x1="170" y1="260" x2="190" y2="275"/>
    </g>
    <g stroke-width="2">
      <line x1="310" y1="270" x2="310" y2="245"/>
      <line x1="300" y1="265" x2="320" y2="250"/>
      <line x1="300" y1="250" x2="320" y2="265"/>
    </g>
    <g stroke-width="2">
      <line x1="440" y1="280" x2="440" y2="255"/>
      <line x1="430" y1="275" x2="450" y2="260"/>
    </g>
    <g stroke-width="2">
      <line x1="570" y1="260" x2="570" y2="235"/>
      <line x1="560" y1="255" x2="580" y2="240"/>
      <line x1="560" y1="240" x2="580" y2="255"/>
    </g>
    <!-- Big snowflakes floating -->
    <g stroke-width="2">
      <line x1="120" y1="150" x2="120" y2="200"/>
      <line x1="95" y1="175" x2="145" y2="175"/>
      <line x1="103" y1="158" x2="137" y2="192"/>
      <line x1="103" y1="192" x2="137" y2="158"/>
    </g>
    <g stroke-width="2">
      <line x1="680" y1="160" x2="680" y2="210"/>
      <line x1="655" y1="185" x2="705" y2="185"/>
      <line x1="663" y1="168" x2="697" y2="202"/>
      <line x1="663" y1="202" x2="697" y2="168"/>
    </g>
    <!-- Ground -->
    <path d="M 0 510 Q 200 490 400 510 T 800 490 L 800 600 L 0 600 Z"/>
    '''),

    "27-fog": _wrap('''
    <!-- Trees (silhouettes) -->
    <path d="M 100 500 L 100 350 L 70 350 L 100 280 L 80 280 L 100 220 L 120 280 L 100 280 L 130 350 L 100 350"/>
    <path d="M 250 500 L 250 360 L 220 360 L 250 290 L 230 290 L 250 220 L 270 290 L 250 290 L 280 360 L 250 360"/>
    <path d="M 400 500 L 400 340 L 365 340 L 400 260 L 380 260 L 400 200 L 420 260 L 400 260 L 435 340 L 400 340"/>
    <path d="M 550 500 L 550 360 L 520 360 L 550 290 L 530 290 L 550 220 L 570 290 L 550 290 L 580 360 L 550 360"/>
    <path d="M 700 500 L 700 350 L 670 350 L 700 280 L 680 280 L 700 220 L 720 280 L 700 280 L 730 350 L 700 350"/>
    <!-- Fog clouds -->
    <path d="M 0 380 Q 100 360 200 380 Q 300 365 400 380 Q 500 360 600 380 Q 700 365 800 380 L 800 420 Q 700 405 600 420 Q 500 400 400 420 Q 300 405 200 420 Q 100 400 0 420 Z"/>
    <path d="M 0 280 Q 100 265 200 280 Q 300 268 400 280 Q 500 265 600 280 Q 700 270 800 280 L 800 320 Q 700 305 600 320 Q 500 300 400 320 Q 300 305 200 320 Q 100 305 0 320 Z" fill="#FFFFFF" opacity="0.7"/>
    <!-- Ground -->
    <path d="M 0 510 Q 200 490 400 510 T 800 490 L 800 600 L 0 600 Z"/>
    '''),

    "28-icicle": _wrap('''
    <!-- Roof -->
    <path d="M 100 280 L 400 100 L 700 280" fill="none" stroke-width="4"/>
    <line x1="60" y1="280" x2="740" y2="280" stroke-width="4"/>
    <!-- Snow on roof -->
    <path d="M 60 280 Q 200 250 400 270 Q 600 250 740 280" fill="none" stroke-width="2"/>
    <!-- Icicles hanging -->
    <path d="M 100 280 L 95 360 L 105 360 Z"/>
    <path d="M 160 280 L 152 380 L 168 380 Z"/>
    <path d="M 230 280 L 220 410 L 240 410 Z"/>
    <path d="M 310 280 L 302 350 L 318 350 Z"/>
    <path d="M 380 280 L 370 400 L 390 400 Z"/>
    <path d="M 450 280 L 442 360 L 458 360 Z"/>
    <path d="M 520 280 L 510 420 L 530 420 Z"/>
    <path d="M 590 280 L 582 360 L 598 360 Z"/>
    <path d="M 660 280 L 650 380 L 670 380 Z"/>
    <path d="M 720 280 L 712 350 L 728 350 Z"/>
    <!-- Drips -->
    <circle cx="225" cy="430" r="4"/>
    <circle cx="375" cy="420" r="4"/>
    <circle cx="515" cy="440" r="4"/>
    <!-- Ground with snow -->
    <path d="M 0 510 Q 200 490 400 510 T 800 490 L 800 600 L 0 600 Z"/>
    <!-- Sun -->
    <circle cx="700" cy="100" r="35"/>
    '''),

    "29-bubbles": _wrap('''
    <!-- Brook -->
    <path d="M 0 380 Q 200 360 400 380 T 800 360 L 800 600 L 0 600 Z"/>
    <path d="M 50 430 Q 250 415 450 430 T 750 415" fill="none" stroke-width="2"/>
    <path d="M 100 480 Q 300 465 500 480 T 750 465" fill="none" stroke-width="2"/>
    <!-- Big bubbles -->
    <circle cx="200" cy="320" r="50"/>
    <circle cx="180" cy="305" r="10" fill="none" stroke-width="2"/>
    <circle cx="380" cy="280" r="40"/>
    <circle cx="365" cy="270" r="8" fill="none" stroke-width="2"/>
    <circle cx="520" cy="320" r="35"/>
    <circle cx="510" cy="310" r="7" fill="none" stroke-width="2"/>
    <circle cx="650" cy="290" r="45"/>
    <circle cx="635" cy="278" r="10" fill="none" stroke-width="2"/>
    <!-- Small bubbles -->
    <circle cx="100" cy="200" r="14"/>
    <circle cx="280" cy="170" r="10"/>
    <circle cx="450" cy="150" r="16"/>
    <circle cx="600" cy="180" r="12"/>
    <circle cx="730" cy="200" r="14"/>
    <circle cx="160" cy="120" r="6"/>
    <circle cx="330" cy="100" r="8"/>
    <circle cx="500" cy="80" r="10"/>
    <circle cx="680" cy="110" r="6"/>
    <!-- Stones -->
    <ellipse cx="100" cy="395" rx="35" ry="14"/>
    <ellipse cx="700" cy="385" rx="42" ry="16"/>
    '''),

    "30-sun-pond": _wrap('''
    <!-- Hill silhouettes -->
    <path d="M 0 360 Q 200 280 400 320 Q 600 280 800 360"/>
    <!-- Sun (low) -->
    <circle cx="400" cy="280" r="80"/>
    <g stroke-width="3">
      <line x1="400" y1="180" x2="400" y2="150"/>
      <line x1="290" y1="280" x2="260" y2="280"/>
      <line x1="510" y1="280" x2="540" y2="280"/>
      <line x1="320" y1="200" x2="298" y2="178"/>
      <line x1="480" y1="200" x2="502" y2="178"/>
    </g>
    <!-- Pond -->
    <ellipse cx="400" cy="490" rx="380" ry="100"/>
    <!-- Sun reflection on water -->
    <ellipse cx="400" cy="490" rx="80" ry="20"/>
    <ellipse cx="400" cy="465" rx="60" ry="8" fill="none" stroke-width="2"/>
    <ellipse cx="400" cy="515" rx="60" ry="8" fill="none" stroke-width="2"/>
    <!-- Ripples -->
    <path d="M 100 480 Q 180 470 260 480" fill="none" stroke-width="2"/>
    <path d="M 540 510 Q 620 500 700 510" fill="none" stroke-width="2"/>
    <path d="M 80 540 Q 200 530 320 540" fill="none" stroke-width="2"/>
    <!-- Reeds -->
    <line x1="80" y1="460" x2="80" y2="380" stroke-width="3"/>
    <line x1="100" y1="465" x2="100" y2="395" stroke-width="3"/>
    <ellipse cx="80" cy="378" rx="5" ry="12"/>
    <line x1="720" y1="460" x2="720" y2="380" stroke-width="3"/>
    <ellipse cx="720" cy="378" rx="5" ry="12"/>
    '''),

    "31-rain-tree": _wrap('''
    <!-- Tree crown -->
    <ellipse cx="400" cy="280" rx="200" ry="160"/>
    <!-- Trunk -->
    <rect x="380" y="430" width="40" height="100" rx="6"/>
    <!-- Roots -->
    <path d="M 380 530 Q 360 540 340 545" fill="none" stroke-width="3"/>
    <path d="M 420 530 Q 440 540 460 545" fill="none" stroke-width="3"/>
    <!-- Leaves details -->
    <path d="M 320 250 Q 340 280 360 250" fill="none" stroke-width="2"/>
    <path d="M 400 240 Q 420 270 440 240" fill="none" stroke-width="2"/>
    <path d="M 460 270 Q 480 300 500 270" fill="none" stroke-width="2"/>
    <path d="M 280 320 Q 300 350 320 320" fill="none" stroke-width="2"/>
    <!-- Cloud above -->
    <path d="M 250 80 Q 230 50 270 40 Q 290 15 340 35 Q 400 15 450 50 Q 510 50 530 90 Q 560 110 530 140 Q 510 160 460 150 Q 400 170 340 150 Q 290 165 260 145 Q 230 130 250 80 Z"/>
    <!-- Rain drops -->
    <path d="M 280 175 Q 275 195 280 210 Q 285 195 280 175 Z"/>
    <path d="M 330 180 Q 325 200 330 215 Q 335 200 330 180 Z"/>
    <path d="M 380 175 Q 375 195 380 210 Q 385 195 380 175 Z"/>
    <path d="M 430 180 Q 425 200 430 215 Q 435 200 430 180 Z"/>
    <path d="M 480 175 Q 475 195 480 210 Q 485 195 480 175 Z"/>
    <!-- Ground -->
    <path d="M 0 540 Q 200 520 400 540 T 800 520 L 800 600 L 0 600 Z"/>
    '''),

    "32-water-flower": _wrap('''
    <!-- Pond surface -->
    <ellipse cx="400" cy="450" rx="380" ry="120"/>
    <!-- Lily pad -->
    <ellipse cx="400" cy="480" rx="180" ry="50"/>
    <path d="M 220 480 L 400 480" stroke-width="2"/>
    <!-- Lotus center -->
    <circle cx="400" cy="350" r="30"/>
    <!-- Petal layer 1 (outer) -->
    <path d="M 400 350 Q 320 320 280 380 Q 320 420 400 400 Q 480 420 520 380 Q 480 320 400 350 Z"/>
    <!-- Petal layer 2 -->
    <path d="M 400 350 Q 360 280 400 250 Q 440 280 400 350 Z"/>
    <path d="M 400 350 Q 340 290 320 320 Q 360 360 400 350 Z"/>
    <path d="M 400 350 Q 460 290 480 320 Q 440 360 400 350 Z"/>
    <!-- Petal tips -->
    <circle cx="400" cy="280" r="3"/>
    <circle cx="335" cy="320" r="3"/>
    <circle cx="465" cy="320" r="3"/>
    <!-- Ripples -->
    <path d="M 100 510 Q 200 500 300 510" fill="none" stroke-width="2"/>
    <path d="M 500 540 Q 600 530 700 540" fill="none" stroke-width="2"/>
    <!-- Background reeds -->
    <line x1="80" y1="430" x2="80" y2="350" stroke-width="3"/>
    <line x1="720" y1="430" x2="720" y2="350" stroke-width="3"/>
    <!-- Sun rays from above -->
    <line x1="400" y1="100" x2="400" y2="140" stroke-width="2" stroke-dasharray="3 3"/>
    <line x1="350" y1="120" x2="370" y2="160" stroke-width="2" stroke-dasharray="3 3"/>
    <line x1="450" y1="120" x2="430" y2="160" stroke-width="2" stroke-dasharray="3 3"/>
    '''),
}
