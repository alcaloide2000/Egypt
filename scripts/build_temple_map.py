"""Write the "temples on the Nile" overview pages (EN + ES) for the guides hub:
a sketch map of the Nile with every temple that has a guide, an inset of Luxor
(Thebes), and a timeline of when each temple was built.

Usage: python scripts/build_temple_map.py
Writes artifacts/temple-map.html and artifacts/mapa-de-templos.html. Map links point
at the guides' claude.ai URLs; inside the hub they switch tabs.
"""
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'artifacts')
A = 'https://claude.ai/artifact/'

# key, EN name, ES name, lat, lon, EN id, ES id, light colour, dark colour,
# main build (start, end), later work (end or None), EN dates, ES dates
SITES = [
    ('abu-simbel', 'Abu Simbel', 'Abu Simbel', 22.336, 31.626, '1x954Y6L1mbjz3FA3cZHqc', '45NPzC1hj7feRToDRBRDiE', '#b5551f', '#e58a4d',
     (-1264, -1244), None, 'c. 1264–1244 BC', 'h. 1264–1244 a. C.'),
    ('philae', 'Philae', 'File', 24.025, 32.884, 'NPqkTfiqcjS1p5aFeSzGU6', 'JTK8UQPrao8JVmKy8Jm3mg', '#2e6e77', '#6fc2c4',
     (-380, 200), 537, 'c. 380 BC – AD 537', 'h. 380 a. C. – 537 d. C.'),
    ('kom-ombo', 'Kom Ombo', 'Kom Ombo', 24.452, 32.928, '8QKk33aTGuyvRtCoUqWgSL', 'R1KcBKc14bKtCGdadwmWm2', '#4f6b3a', '#9fbf7a',
     (-180, 200), None, 'c. 180 BC – AD 2nd c.', 'h. 180 a. C. – s. II d. C.'),
    ('edfu', 'Edfu', 'Edfu', 24.978, 32.873, 'KQ8oJAQRCnyB7QonPKpkPu', 'EsBmPiiHuuDSxH5UaWiGaD', '#8a5a12', '#e0a74a',
     (-237, -57), None, '237–57 BC', '237–57 a. C.'),
    ('valley', 'Valley of the Kings', 'Valle de los Reyes', 25.7402, 32.6014, 'TDqmmyV6vEBtU6zDTkSqSh', 'UmCdh2K4RjaCoyfPUAmFUV', '#6b4a2a', '#c79a6a',
     (-1500, -1070), None, 'c. 1500–1070 BC', 'h. 1500–1070 a. C.'),
    ('hatshepsut', 'Hatshepsut', 'Hatshepsut', 25.7380, 32.6066, 'ESRCqbteiQ2G2YmxqrRz13', 'TusFkeUYdbZd7TZWPpxR5B', '#9c3f5e', '#e08aa6',
     (-1473, -1458), None, 'c. 1473–1458 BC', 'h. 1473–1458 a. C.'),
    ('karnak', 'Karnak', 'Karnak', 25.7188, 32.6573, '3nT4c7GL9wbhSUtZRoBuvH', '6Dv3kzuMmGC41bmux3QUHU', '#2f4f8a', '#8db4ea',
     (-1950, -1070), -30, 'c. 1950 BC to Roman times', 'h. 1950 a. C. a época romana'),
    ('luxor', 'Luxor Temple', 'Templo de Luxor', 25.6995, 32.6392, 'Lf4xNhpHbVNyTtevaJ5SF5', '1unJc2wMLQpNTMpiEeyE9w', '#7a3b6b', '#d48cc4',
     (-1390, -1213), 300, 'c. 1390 BC to Roman times', 'h. 1390 a. C. a época romana'),
    ('dendera', 'Dendera', 'Dendera', 26.142, 32.670, 'BZHb4TdCwgpJoeRpJvx5Ah', 'LWoTFA8KaokoPsW3y5foRK', '#a0522d', '#e3976a',
     (-54, 100), None, '54 BC – AD 100', '54 a. C. – 100 d. C.'),
    ('abydos', 'Abydos', 'Abidos', 26.185, 31.919, 'VSSyo5qJJy7ndEi8anbRSv', 'VhG9PLCwiQZGWnCVCQX7R6', '#5a4a8a', '#b3a2e6',
     (-1290, -1279), None, 'c. 1290–1279 BC', 'h. 1290–1279 a. C.'),
]
S = {s[0]: s for s in SITES}

TXT = {
    'en': dict(
        lang='en', title='Temples on the Nile', eyebrow='Upper Egypt and Nubia · ten temples · c. 1950 BC – AD 537',
        h1='The temples on the Nile',
        lede='Where each temple stands along the river, and when it was built. The river flows north, from Lake Nasser past Aswan and Luxor towards Cairo; most visitors sail or drive it in the same order as the tabs, from Abu Simbel in the south to Abydos in the north. Tap a temple on the map or the timeline to open its guide.',
        mapTitle='Along the river', mapNote='A sketch map, south at the bottom. The four Luxor sites are too close together to show at this scale, so they have their own inset.',
        mapAria='Sketch map of the Nile from Abydos in the north to Abu Simbel in the south, with the ten temples that have a guide. From north to south: Abydos, west of the river; Dendera, on the bend at Qena; the four Luxor sites (shown in the inset); Edfu; Kom Ombo; Philae, on its island just south of Aswan; and Abu Simbel, far south on the west shore of Lake Nasser.',
        insetTitle='Luxor (ancient Thebes)', insetAria='Inset of Luxor. On the east bank, Karnak to the north and Luxor Temple by the river to the south. On the west bank, under the cliffs, the Temple of Hatshepsut at Deir el-Bahari and, behind the cliffs, the Valley of the Kings.',
        cairo='Cairo, c. 450 km ↑', upper='UPPER EGYPT', nubia='NUBIA', lake='Lake Nasser', nile='Nile', luxor='Luxor', aswan='Aswan', qena='Qena',
        west='West bank', east='East bank', cliffs='Theban cliffs', hatsub='Deir el-Bahari', km='km',
        caption='Sketch, positions approximate. Distances by road: Aswan–Luxor c. 210 km, Luxor–Dendera c. 70 km, Luxor–Abydos c. 170 km, Aswan–Abu Simbel c. 280 km.',
        tlTitle='When they were built', tlNote='Solid bars show the main building work; the paler part, later additions. The temples span two thousand years, from the Middle Kingdom to the last pagan rites at Philae.',
        tlAria='Timeline from 2000 BC to AD 600 with one bar per temple. Karnak, from about 1950 BC to Roman times; the Valley of the Kings, about 1500 to 1070 BC; the Temple of Hatshepsut, about 1473 to 1458 BC; Luxor Temple, from about 1390 BC; Abydos, about 1290 to 1279 BC; Abu Simbel, about 1264 to 1244 BC; Philae, from about 380 BC to AD 537; Edfu, 237 to 57 BC; Kom Ombo, from about 180 BC to the 2nd century AD; Dendera, 54 BC to about AD 100.',
        eras=[(-2055, -1650, 'Middle Kingdom'), (-1550, -1069, 'New Kingdom'), (-664, -332, 'Late Period'), (-332, -30, 'Ptolemies'), (-30, 395, 'Rome')],
        ticks=[(-2000, '2000 BC'), (-1500, '1500 BC'), (-1000, '1000 BC'), (-500, '500 BC'), (0, '1 BC | AD 1'), (500, 'AD 500')],
        swipe='Scroll sideways to see the whole timeline.', last='last hieroglyphs, AD 394',
        foot='The guides hold the details: plans, numbered notes and tips for each temple.'),
    'es': dict(
        lang='es', title='Templos del Nilo', eyebrow='Alto Egipto y Nubia · diez templos · h. 1950 a. C. – 537 d. C.',
        h1='Los templos en el Nilo',
        lede='Dónde está cada templo a lo largo del río y cuándo se construyó. El Nilo corre hacia el norte, desde el lago Nasser, pasando por Asuán y Luxor, hacia El Cairo; casi todos los visitantes lo recorren en el mismo orden que las pestañas, de Abu Simbel, al sur, a Abidos, al norte. Pulsa un templo en el mapa o en la línea del tiempo para abrir su guía.',
        mapTitle='A lo largo del río', mapNote='Un mapa esquemático, con el sur abajo. Los cuatro lugares de Luxor están demasiado juntos para esta escala, así que tienen su propio recuadro.',
        mapAria='Mapa esquemático del Nilo desde Abidos, al norte, hasta Abu Simbel, al sur, con los diez templos que tienen guía. De norte a sur: Abidos, al oeste del río; Dendera, en la curva de Qena; los cuatro lugares de Luxor (en el recuadro); Edfu; Kom Ombo; File, en su isla al sur de Asuán; y Abu Simbel, muy al sur, en la orilla oeste del lago Nasser.',
        insetTitle='Luxor (la antigua Tebas)', insetAria='Recuadro de Luxor. En la orilla este, Karnak al norte y el templo de Luxor junto al río, al sur. En la orilla oeste, bajo los acantilados, el templo de Hatshepsut en Deir el-Bahari y, detrás de los acantilados, el Valle de los Reyes.',
        cairo='El Cairo, a unos 450 km ↑', upper='ALTO EGIPTO', nubia='NUBIA', lake='Lago Nasser', nile='Nilo', luxor='Luxor', aswan='Asuán', qena='Qena',
        west='Orilla oeste', east='Orilla este', cliffs='Acantilados de Tebas', hatsub='Deir el-Bahari', km='km',
        caption='Esquema, posiciones aproximadas. Distancias por carretera: Asuán–Luxor unos 210 km, Luxor–Dendera unos 70 km, Luxor–Abidos unos 170 km, Asuán–Abu Simbel unos 280 km.',
        tlTitle='Cuándo se construyeron', tlNote='Las barras macizas son la construcción principal; la parte más clara, añadidos posteriores. Los templos abarcan dos mil años, desde el Reino Medio hasta los últimos ritos paganos en File.',
        tlAria='Línea del tiempo del 2000 a. C. al 600 d. C., con una barra por templo. Karnak, desde hacia el 1950 a. C. hasta época romana; el Valle de los Reyes, hacia 1500–1070 a. C.; el templo de Hatshepsut, hacia 1473–1458 a. C.; el templo de Luxor, desde hacia el 1390 a. C.; Abidos, hacia 1290–1279 a. C.; Abu Simbel, hacia 1264–1244 a. C.; File, desde hacia el 380 a. C. hasta el 537 d. C.; Edfu, 237–57 a. C.; Kom Ombo, desde hacia el 180 a. C. hasta el siglo II d. C.; Dendera, del 54 a. C. hacia el 100 d. C.',
        eras=[(-2055, -1650, 'Reino Medio'), (-1550, -1069, 'Reino Nuevo'), (-664, -332, 'Época Baja'), (-332, -30, 'Ptolomeos'), (-30, 395, 'Roma')],
        ticks=[(-2000, '2000 a. C.'), (-1500, '1500 a. C.'), (-1000, '1000 a. C.'), (-500, '500 a. C.'), (0, '1 a. C. | 1 d. C.'), (500, '500 d. C.')],
        swipe='Desliza de lado para ver toda la línea del tiempo.', last='últimos jeroglíficos, 394 d. C.',
        foot='Las guías tienen los detalles: plano, notas numeradas y consejos para cada templo.'),
}


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def P(lat, lon):  # main map projection
    return 30 + (lon - 31.3) * 108.7, 20 + (26.6 - lat) * 120


def Q(lat, lon):  # Luxor inset projection
    return 20 + (lon - 32.585) * 2011, 22 + (25.765 - lat) * 2235


def path(pts, proj, close=False):
    xy = [proj(*p) for p in pts]
    d = 'M' + ' L'.join('%.1f,%.1f' % p for p in xy)
    return d + (' Z' if close else '')


def name(k, L):
    s = S[k]
    return s[1] if L == 'en' else s[2]


def url(k, L):
    s = S[k]
    return A + (s[5] if L == 'en' else s[6])


def link(k, L, inner):
    return '<a class="site" href="%s" target="_blank" rel="noopener noreferrer" style="--s: var(--s-%s);">%s</a>' % (url(k, L), k, inner)


NILE = [(26.62, 31.66), (26.45, 31.80), (26.34, 31.89), (26.20, 32.06), (26.05, 32.25), (26.08, 32.45), (26.16, 32.71),
        (26.02, 32.81), (25.92, 32.77), (25.80, 32.70), (25.70, 32.64), (25.50, 32.55), (25.29, 32.55), (25.10, 32.70),
        (24.98, 32.88), (24.72, 32.91), (24.46, 32.95), (24.25, 32.90), (24.09, 32.89), (23.97, 32.88)]
LAKE = [(23.97, 32.86), (23.70, 32.92), (23.40, 32.86), (23.10, 32.62), (22.85, 32.32), (22.60, 32.02), (22.38, 31.74),
        (22.10, 31.48), (21.90, 31.36), (21.86, 31.24), (22.05, 31.33), (22.30, 31.56), (22.55, 31.86), (22.80, 32.14),
        (23.05, 32.42), (23.30, 32.66), (23.62, 32.76), (23.92, 32.82)]
TNILE = [(25.77, 32.657), (25.74, 32.646), (25.72, 32.638), (25.70, 32.630), (25.675, 32.619)]


def main_map(L):
    t = TXT[L]
    o = ['<svg class="map" viewBox="0 0 310 600" role="img" aria-label="%s">' % esc(t['mapAria'])]
    o.append('<rect width="310" height="600" class="bgr"/>')
    o.append('<path d="%s" class="lake"/>' % path(LAKE, P, True))
    o.append('<path d="%s" class="river"/>' % path(NILE, P))
    o.append('<text class="t-region" x="40" y="190">%s</text>' % t['upper'])
    o.append('<text class="t-region" x="40" y="420">%s</text>' % t['nubia'])
    x, y = P(23.05, 32.55)
    o.append('<text class="t-water" x="%.0f" y="%.0f">%s</text>' % (x + 8, y, t['lake']))
    x, y = P(25.30, 32.55)
    o.append('<text class="t-water" x="%.0f" y="%.0f" text-anchor="end">%s</text>' % (x - 8, y, t['nile']))
    o.append('<text class="t-sub" x="12" y="14">%s</text>' % t['cairo'])
    # towns
    for lat, lon, lab, side in [(24.09, 32.89, t['aswan'], 'end'), (25.70, 32.64, t['luxor'], 'end'), (26.16, 32.72, t['qena'], 'start')]:
        x, y = P(lat, lon)
        dx = -9 if side == 'end' else 10
        if lab == t['qena']:
            o.append('<rect x="%.1f" y="%.1f" width="5" height="5" class="town"/>' % (x - 2.5 + 6, y - 2.5 - 6))
            o.append('<text class="t-town" x="%.0f" y="%.0f">%s</text>' % (x + 12, y - 12, lab))
        elif lab == t['aswan']:
            o.append('<rect x="%.1f" y="%.1f" width="5" height="5" class="town"/>' % (x - 2.5, y - 2.5))
            o.append('<text class="t-town" x="%.0f" y="%.0f" text-anchor="end">%s</text>' % (x + dx, y + 3, lab))
    # Luxor cluster
    x, y = P(25.722, 32.630)
    o.append('<circle cx="%.1f" cy="%.1f" r="13" class="cluster"/>' % (x, y))
    o.append('<path d="M%.1f,%.1f L300,%.1f" class="leader"/>' % (x + 13, y, y))
    o.append('<text class="t-town" x="%.0f" y="%.0f" text-anchor="end">%s</text>' % (x - 17, y + 4, t['luxor']))
    for k in ['valley', 'hatshepsut', 'karnak', 'luxor']:
        s = S[k]
        sx, sy = P(s[3], s[4])
        o.append('<circle cx="%.1f" cy="%.1f" r="2.6" style="fill: var(--s-%s);"/>' % (sx, sy, k))
    o.append('<text class="t-sub" x="%.0f" y="%.0f">%s →</text>' % (x + 18, y - 6, t['insetTitle'].split(' (')[0]))
    # sites (not Luxor)
    labs = {'abydos': ('end', -10, 4), 'dendera': ('start', 10, 4), 'edfu': ('start', 11, 4), 'kom-ombo': ('start', 11, 4),
            'philae': ('start', 11, 8), 'abu-simbel': ('start', 11, 4)}
    for k, (anc, dx, dy) in labs.items():
        s = S[k]
        x, y = P(s[3], s[4])
        o.append(link(k, L, '<circle cx="%.1f" cy="%.1f" r="6.5" class="dot"/><text class="t-site" x="%.0f" y="%.0f" text-anchor="%s">%s</text>'
                      % (x, y, x + dx, y + dy, anc, name(k, L))))
    # north arrow and scale (50 km)
    o.append('<g class="na" transform="translate(276,556)"><path d="M0,-16 L6,4 L0,0 L-6,4 Z"/><text x="0" y="16" text-anchor="middle">N</text></g>')
    o.append('<path d="M150,582 h54" class="scale"/><path d="M150,578 v8 M204,578 v8" class="scale"/>')
    o.append('<text class="t-sub" x="177" y="575" text-anchor="middle">50 %s</text>' % t['km'])
    o.append('</svg>')
    return '\n'.join(o)


def inset(L):
    t = TXT[L]
    o = ['<svg class="inset" viewBox="0 0 300 250" role="img" aria-label="%s">' % esc(t['insetAria'])]
    o.append('<rect width="300" height="250" class="bgr"/>')
    o.append('<path d="M18,40 C40,60 62,62 70,70 C80,82 74,110 66,140 C60,170 64,200 58,250 L0,250 L0,40 Z" class="hills"/>')
    o.append('<path d="M70,70 C80,82 74,110 66,140 C60,170 64,200 58,250" class="cliff"/>')
    o.append('<text class="t-sub" transform="translate(34,236) rotate(-90)">%s</text>' % t['cliffs'])
    o.append('<path d="%s" class="river wide"/>' % path(TNILE, Q))
    x, y = Q(25.688, 32.6245)
    o.append('<text class="t-water" x="%.0f" y="%.0f" text-anchor="end">%s</text>' % (x - 10, y, t['nile']))
    o.append('<text class="t-sub" x="12" y="16">%s</text>' % t['west'])
    o.append('<text class="t-sub" x="290" y="16" text-anchor="end">%s</text>' % t['east'])
    labs = {'valley': ('start', -24, -12), 'hatshepsut': ('start', 10, 18), 'karnak': ('start', 10, 4), 'luxor': ('start', 10, 4)}
    for k, (anc, dx, dy) in labs.items():
        s = S[k]
        x, y = Q(s[3], s[4])
        extra = ''
        if k == 'hatshepsut':
            extra = '<text class="t-sub" x="%.0f" y="%.0f">%s</text>' % (x + dx, y + dy + 14, t['hatsub'])
        o.append(link(k, L, '<circle cx="%.1f" cy="%.1f" r="6" class="dot"/><text class="t-site" x="%.0f" y="%.0f" text-anchor="%s">%s</text>%s'
                      % (x, y, x + dx, y + dy, anc, name(k, L), extra)))
    o.append('<path d="M230,236 h40" class="scale"/><path d="M230,232 v8 M270,232 v8" class="scale"/>')
    o.append('<text class="t-sub" x="250" y="229" text-anchor="middle">2 %s</text>' % t['km'])
    o.append('</svg>')
    return '\n'.join(o)


Y0, Y1, X0, X1 = -2000, 600, 200, 748


def X(year):
    return X0 + (year - Y0) * (X1 - X0) / (Y1 - Y0)


def timeline(L):
    t = TXT[L]
    order = sorted(SITES, key=lambda s: s[9][0])
    top, row = 46, 36
    h = top + row * len(order) + 34
    o = ['<svg class="tl" viewBox="0 0 760 %d" role="img" aria-label="%s">' % (h, esc(t['tlAria']))]
    o.append('<rect width="760" height="%d" class="bgr"/>' % h)
    for i, (a, b, lab) in enumerate(t['eras']):
        o.append('<rect x="%.1f" y="22" width="%.1f" height="%d" class="era"/>' % (X(a), X(b) - X(a), h - 22 - 30))
        o.append('<text class="t-era" x="%.1f" y="16" text-anchor="middle">%s</text>' % ((X(a) + X(b)) / 2, lab))
    for yr, lab in t['ticks']:
        o.append('<path d="M%.1f,22 V%d" class="tick"/>' % (X(yr), h - 30))
        o.append('<text class="t-sub" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (X(yr), h - 14, lab))
    for i, s in enumerate(order):
        k, (a, b), later = s[0], s[9], s[10]
        y = top + i * row
        if i % 2 == 0:
            o.append('<rect x="0" y="%d" width="760" height="%d" class="zebra"/>' % (y - 4, row))
        if later:
            o.append('<rect x="%.1f" y="%d" width="%.1f" height="14" rx="3" style="fill: var(--s-%s);" class="later"/>' % (X(b), y + 5, X(later) - X(b), k))
        w = max(X(b) - X(a), 5)
        lab = '<text class="t-site" x="10" y="%d">%s</text><text class="t-sub" x="10" y="%d">%s</text>' % (y + 12, name(k, L), y + 25, s[11] if L == 'en' else s[12])
        o.append(link(k, L, '<rect x="0" y="%d" width="760" height="%d" class="hit"/>%s<rect x="%.1f" y="%d" width="%.1f" height="14" rx="3" class="bar"/>'
                      % (y - 4, row, lab, X(a), y + 5, w)))
        if k == 'philae':
            o.append('<path d="M%.1f,%d v20" class="mark"/><text class="t-sub" x="%.1f" y="%d" text-anchor="end">%s</text>' % (X(394), y + 2, X(394) - 4, y + 2, t['last']))
    o.append('</svg>')
    return '\n'.join(o)


CSS = '''
  :root {
    --bg: #ede3cc; --panel: #f7f1e1; --ink: #2b2420; --ink-soft: #5b4f3f; --line: #c9b48c;
    --water: #a9cfd0; --water-ink: #2e6e77; --hill: #e2d2ae; --era: #e6d8b8;
%s
    --display: "Fraunces", Georgia, serif; --body: "Public Sans", system-ui, sans-serif; --mono: "IBM Plex Mono", ui-monospace, monospace;
  }
  @media (prefers-color-scheme: dark) {
    :root:not([data-theme="light"]) {
      --bg: #302f2c; --panel: #3a3936; --ink: #ede3cc; --ink-soft: #b8a98a; --line: #57544c;
      --water: #3d5552; --water-ink: #6fc2c4; --hill: #47433c; --era: #44423d;
%s
      color-scheme: dark;
    }
  }
  :root[data-theme="dark"] {
    --bg: #302f2c; --panel: #3a3936; --ink: #ede3cc; --ink-soft: #b8a98a; --line: #57544c;
    --water: #3d5552; --water-ink: #6fc2c4; --hill: #47433c; --era: #44423d;
%s
    color-scheme: dark;
  }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--ink); font-family: var(--body); line-height: 1.55; }
  .page { max-width: 1080px; margin: 0 auto; padding-block: clamp(1.5rem, 4vw, 3rem) 3rem;
    padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
  .eyebrow { font-family: var(--mono); font-size: 0.72rem; letter-spacing: 0.14em; text-transform: uppercase; color: var(--s-karnak); margin: 0 0 0.7rem; }
  h1 { font-family: var(--display); font-weight: 600; font-size: clamp(2rem, 6vw, 3.2rem); line-height: 1.04; margin: 0 0 0.8rem; text-wrap: balance; }
  h2 { font-family: var(--display); font-weight: 600; font-size: clamp(1.35rem, 3.5vw, 1.8rem); line-height: 1.15; margin: 0 0 0.5rem; }
  h3 { font-family: var(--display); font-weight: 600; font-size: 1.05rem; margin: 0 0 0.4rem; }
  p { margin: 0; }
  .lede { max-width: 46rem; color: var(--ink-soft); font-size: 1.05rem; }
  section { margin-top: clamp(2rem, 6vw, 3.25rem); }
  .section-note { color: var(--ink-soft); font-size: 0.94rem; max-width: 46rem; margin-bottom: 1rem; }
  .figure { background: var(--panel); border: 1px solid var(--line); border-radius: 14px; padding: clamp(0.75rem, 2vw, 1.2rem); }
  .figure svg { display: block; width: 100%%; height: auto; }
  .caption { font-family: var(--mono); font-size: 0.72rem; color: var(--ink-soft); margin-top: 0.6rem; }
  .maps { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 1rem; align-items: start; }
  @media (max-width: 700px) { .maps { grid-template-columns: 1fr; } }
  .maps .map { max-width: 420px; margin: 0 auto; }
  .tlwrap { overflow-x: auto; }
  .tlwrap svg { min-width: 680px; }
  .swipe { display: none; }
  @media (max-width: 720px) { .swipe { display: block; } }
  svg text { font-family: var(--body); }
  .bgr { fill: var(--panel); }
  .lake { fill: var(--water); }
  .river { fill: none; stroke: var(--water); stroke-width: 5; stroke-linecap: round; stroke-linejoin: round; }
  .river.wide { stroke-width: 12; }
  .hills { fill: var(--hill); }
  .cliff { fill: none; stroke: var(--ink-soft); stroke-width: 1.2; stroke-dasharray: 3 3; }
  .town { fill: var(--ink-soft); }
  .cluster { fill: none; stroke: var(--ink-soft); stroke-width: 1.2; stroke-dasharray: 3 2; }
  .leader { fill: none; stroke: var(--ink-soft); stroke-width: 1; stroke-dasharray: 3 3; }
  .scale { fill: none; stroke: var(--ink); stroke-width: 1.5; }
  .na path { fill: var(--ink); } .na text { font-family: var(--mono); font-size: 10px; fill: var(--ink); }
  .t-site { font-family: var(--display); font-weight: 600; font-size: 13px; fill: var(--ink); paint-order: stroke; stroke: var(--panel); stroke-width: 3px; stroke-linejoin: round; }
  .t-sub { font-family: var(--mono); font-size: 9.5px; fill: var(--ink-soft); paint-order: stroke; stroke: var(--panel); stroke-width: 3px; stroke-linejoin: round; }
  .t-town { font-size: 11px; fill: var(--ink-soft); font-style: italic; paint-order: stroke; stroke: var(--panel); stroke-width: 3px; }
  .t-water { font-family: var(--display); font-style: italic; font-size: 12px; fill: var(--water-ink); letter-spacing: 0.04em; }
  .t-region { font-family: var(--mono); font-size: 10px; letter-spacing: 0.3em; fill: var(--ink-soft); opacity: 0.7; }
  .t-era { font-family: var(--mono); font-size: 9.5px; letter-spacing: 0.06em; fill: var(--ink-soft); }
  .dot { fill: var(--s); stroke: var(--panel); stroke-width: 2; }
  a.site { text-decoration: none; cursor: pointer; }
  a.site:hover .t-site, a.site:focus-visible .t-site { fill: var(--s); text-decoration: underline; }
  a.site:hover .dot, a.site:focus-visible .dot { stroke: var(--ink); }
  a.site:focus { outline: none; }
  a.site:focus-visible .hit, a.site:hover .hit { fill: var(--bg); }
  .era { fill: var(--era); opacity: 0.6; }
  .tick { stroke: var(--line); stroke-width: 1; stroke-dasharray: 2 3; }
  .zebra { fill: var(--bg); opacity: 0.35; }
  .hit { fill: transparent; }
  .bar { fill: var(--s); }
  .later { opacity: 0.35; }
  .mark { stroke: var(--ink-soft); stroke-width: 1.2; }
  .foot { margin-top: 2.5rem; font-size: 0.85rem; color: var(--ink-soft); }
'''


def page(L):
    t = TXT[L]
    light = '\n'.join('    --s-%s: %s;' % (s[0], s[7]) for s in SITES)
    dark = '\n'.join('      --s-%s: %s;' % (s[0], s[8]) for s in SITES)
    css = CSS % (light, dark, dark)
    return f'''<title>{t["title"]}</title>
<meta name="viewport" content="width=device-width, initial-scale=1" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Public+Sans:wght@400;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>{css}</style>
<div class="page">
  <p class="eyebrow">{t["eyebrow"]}</p>
  <h1>{t["h1"]}</h1>
  <p class="lede">{t["lede"]}</p>

  <section aria-labelledby="mapTitle">
    <h2 id="mapTitle">{t["mapTitle"]}</h2>
    <p class="section-note">{t["mapNote"]}</p>
    <div class="maps">
      <div class="figure">
{main_map(L)}
      </div>
      <div class="figure">
        <h3>{t["insetTitle"]}</h3>
{inset(L)}
        <p class="caption">{t["caption"]}</p>
      </div>
    </div>
  </section>

  <section aria-labelledby="tlTitle">
    <h2 id="tlTitle">{t["tlTitle"]}</h2>
    <p class="section-note">{t["tlNote"]}</p>
    <div class="figure">
      <p class="caption swipe">{t["swipe"]}</p>
      <div class="tlwrap">
{timeline(L)}
      </div>
    </div>
  </section>

  <p class="foot">{t["foot"]}</p>
</div>
'''


for L, fn in (('en', 'temple-map.html'), ('es', 'mapa-de-templos.html')):
    open(os.path.join(ROOT, fn), 'w').write(page(L))
    print('wrote', fn)
