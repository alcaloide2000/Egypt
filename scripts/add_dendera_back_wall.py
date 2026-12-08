import re
A = '/home/user/Egypt/artifacts/'

def woman(cx, crown='cleo', gold=True):
    # facing right; feet at 340
    o = []
    o.append(f'<path d="M{cx-13},152 L{cx+11},152 L{cx+15},338 L{cx-13},338 Z" class="fig"/>')            # sheath dress
    o.append(f'<path d="M{cx-15},128 Q{cx-16},150 {cx-12},168 L{cx-2},168 L{cx-2},128 Z" class="wig"/>')   # wig
    o.append(f'<circle cx="{cx+2}" cy="136" r="12" class="fig"/>')
    o.append(f'<path d="M{cx-14},128 Q{cx+2},116 {cx+15},130 L{cx-12},134 Z" class="wig"/>')               # vulture cap
    o.append(f'<rect x="{cx-9}" y="113" width="20" height="7" class="crown"/>')                          # modius
    o.append(f'<path d="M{cx-14},104 Q{cx+1},120 {cx+16},104" class="horn"/>')                            # horns
    o.append(f'<circle cx="{cx+1}" cy="99" r="10" class="disk"/>')
    if crown == 'cleo':
        o.append(f'<path d="M{cx-4},92 L{cx-1},48 L{cx+2},92 Z M{cx+1},92 L{cx+5},48 L{cx+8},92 Z" class="crown"/>')  # plumes
    o.append(f'<path d="M{cx+16},140 l6,3 l-6,2" class="line"/>')
    return o

def cleopatra(cx):
    o = woman(cx)
    o.append(f'<path d="M{cx+6},162 L{cx+34},150" class="arm"/>')                       # arm raising sistrum
    o.append(f'<path d="M{cx+34},150 L{cx+34},126 M{cx+30},126 a4,7 0 1 1 8,0 Z" class="tool"/>')
    o.append(f'<path d="M{cx+4},172 L{cx+30},190" class="arm"/>')                       # menat
    o.append(f'<circle cx="{cx+32}" cy="194" r="5" class="tool"/>')
    return o

def king(cx):
    o = []
    o.append(f'<path d="M{cx-10},152 L{cx+12},152 L{cx+8},228 L{cx-8},228 Z" class="fig"/>')            # torso
    o.append(f'<path d="M{cx-12},228 L{cx+12},228 L{cx+26},272 L{cx-12},272 Z" class="kilt"/>')         # kilt
    o.append(f'<path d="M{cx-6},272 L{cx-10},338 M{cx+6},272 L{cx+22},338" class="leg"/>')             # striding legs
    o.append(f'<path d="M{cx-12},338 h8 M{cx+18},338 h10" class="leg"/>')
    o.append(f'<circle cx="{cx+2}" cy="138" r="12" class="fig"/>')
    o.append(f'<path d="M{cx-12},132 L{cx-12},104 L{cx-4},104 L{cx-4},118 L{cx+14},118 L{cx+14},134 Z" class="red"/>')  # red crown
    o.append(f'<path d="M{cx-6},118 Q{cx-2},74 {cx+3},70 Q{cx+9},74 {cx+10},118 Z" class="white"/>')                   # white crown
    o.append(f'<path d="M{cx+6},162 L{cx+62},160" class="arm"/>')                        # censer arm
    o.append(f'<path d="M{cx+56},154 h10 v6 h-10 Z" class="tool"/>')
    o.append(f'<path d="M{cx+61},152 q-4,-8 0,-14 q4,6 0,14" class="flame"/>')
    o.append(f'<path d="M{cx+6},172 L{cx+42},178" class="arm"/>')
    return o

def child(cx):  # Ihy facing left
    o = []
    o.append(f'<path d="M{cx-9},236 L{cx+9},236 L{cx+7},290 L{cx-7},290 Z" class="fig"/>')
    o.append(f'<path d="M{cx-5},290 L{cx-7},338 M{cx+5},290 L{cx+7},338" class="leg"/>')
    o.append(f'<circle cx="{cx-1}" cy="224" r="10" class="fig"/>')
    o.append(f'<path d="M{cx+8},220 q8,10 2,22" class="lock"/>')                          # sidelock
    o.append(f'<path d="M{cx-6},246 L{cx-26},236 M{cx-26},236 L{cx-26},214 M{cx-30},214 a4,7 0 1 1 8,0 Z" class="tool"/>')
    return o

def goddess(cx):  # Hathor facing left
    o = []
    o.append(f'<path d="M{cx-11},152 L{cx+13},152 L{cx+13},338 L{cx-15},338 Z" class="fig"/>')
    o.append(f'<path d="M{cx+15},128 Q{cx+16},150 {cx+12},168 L{cx+2},168 L{cx+2},128 Z" class="wig"/>')
    o.append(f'<circle cx="{cx-2}" cy="136" r="12" class="fig"/>')
    o.append(f'<path d="M{cx+14},128 Q{cx-2},116 {cx-15},130 L{cx+12},134 Z" class="wig"/>')
    o.append(f'<path d="M{cx+14},106 Q{cx-1},122 {cx-16},106" class="horn"/>')
    o.append(f'<circle cx="{cx-1}" cy="100" r="11" class="disk"/>')
    o.append(f'<path d="M{cx-8},170 L{cx-30},170 M{cx-30},120 L{cx-30},336 M{cx-30},120 l-5,-4 M{cx-30},336 l-4,4 l8,0" class="tool"/>')  # was sceptre
    o.append(f'<path d="M{cx+2},200 L{cx-6},236 M{cx-6},236 v18 M{cx-12},244 h12 M{cx-6},236 a5,6 0 1 1 0.1,0" class="tool"/>')       # ankh
    return o

def table(cx):
    return [f'<path d="M{cx-14},338 L{cx-6},300 L{cx+6},300 L{cx+14},338 Z" class="fig"/>',
            f'<path d="M{cx-22},300 h44 M{cx-16},300 q4,-14 10,-14 q2,8 0,14 M{cx},300 q2,-20 10,-22 q2,12 -2,22 M{cx+8},300 q6,-10 12,-8 q-2,6 -4,8" class="tool"/>']

def cols(x0, n, y0=56, y1=96):
    out = []
    for i in range(n):
        x = x0 + i * 12
        out.append(f'<path d="M{x},{y0} V{y1+60}" class="col"/>')
        for y in range(y0 + 6, y1 + 56, 14):
            out.append(f'<rect x="{x+3}" y="{y}" width="6" height="7" rx="1.5" class="glyph"/>')
    return out

def half():
    o = []
    o += cols(18, 3, 56, 40)
    o.append('<ellipse cx="108" cy="78" rx="8" ry="20" class="cart"/><ellipse cx="128" cy="78" rx="8" ry="20" class="cart"/>')
    o.append('<ellipse cx="170" cy="82" rx="8" ry="20" class="cart"/>')
    o += cleopatra(80)
    o += king(150)
    o += table(232)
    o += child(270)
    o += goddess(318)
    return o

def hathor_face(cx=380):
    return [f'<path d="M{cx-34},128 L{cx+34},128 L{cx+30},300 L{cx-30},300 Z" class="niche"/>',
            f'<path d="M{cx-22},96 h44 v28 h-44 Z M{cx-28},96 h56" class="crown"/>',                    # shrine (sistrum top)
            f'<path d="M{cx-14},96 l14,-16 l14,16" class="line"/>',
            f'<path d="M{cx-26},140 Q{cx-30},210 {cx-22},262 Q{cx-12},272 {cx-12},250 L{cx-12},150 Z M{cx+26},140 Q{cx+30},210 {cx+22},262 Q{cx+12},272 {cx+12},250 L{cx+12},150 Z" class="wig"/>',
            f'<ellipse cx="{cx}" cy="184" rx="18" ry="30" class="fig"/>',
            f'<path d="M{cx-18},160 q-16,-12 -20,4 q8,10 20,6 M{cx+18},160 q16,-12 20,4 q-8,10 -20,6" class="fig"/>',  # cow ears
            f'<path d="M{cx-9},176 h6 M{cx+3},176 h6 M{cx},182 v10 M{cx-5},200 q5,4 10,0" class="line"/>',
            f'<path d="M{cx-22},300 h44 v40 h-44 Z" class="fig"/>']

def svg(L):
    T = {'en': dict(aria="Simplified drawing of the outer back wall of the Temple of Hathor at Dendera. In the centre, a large face of Hathor with cow's ears and a heavy wig, crowned by a small shrine, sits in a shallow niche. On each side the same scene is carved as a mirror image: Cleopatra VII, wearing a vulture cap with cow horns, sun disk and two tall plumes, shakes a sistrum behind her son Caesarion, who wears the double crown and holds out a burning incense arm towards an offering table. Facing them stand the child god Ihy with a sistrum and Hathor with her horned sun disk, a sceptre and an ankh. Columns of hieroglyphs and cartouches fill the space above.",
                    labs=[(72, 'Cleopatra VII'), (162, 'Caesarion'), (232, 'offerings'), (270, 'Ihy'), (318, 'Hathor')], face='Hathor face', mirror='the same scene, mirrored'),
         'es': dict(aria="Dibujo simplificado de la cara exterior del muro trasero del templo de Hathor en Dendera. En el centro, un gran rostro de Hathor con orejas de vaca y una pesada peluca, coronado por una pequeña capilla, en un nicho poco profundo. A cada lado se repite la misma escena en espejo: Cleopatra VII, con tocado de buitre, cuernos de vaca, disco solar y dos altas plumas, agita un sistro detrás de su hijo Cesarión, que lleva la doble corona y tiende un brazo incensario encendido hacia una mesa de ofrendas. Frente a ellos están el niño dios Ihy con un sistro y Hathor con su disco solar entre cuernos, un cetro y un anj. Columnas de jeroglíficos y cartuchos llenan el espacio de arriba.",
                    labs=[(72, 'Cleopatra VII'), (162, 'Cesarión'), (232, 'ofrendas'), (270, 'Ihy'), (318, 'Hathor')], face='rostro de Hathor', mirror='la misma escena, en espejo')}[L]
    h = half()
    o = [f'<svg viewBox="0 0 760 380" role="img" aria-label="{T["aria"]}">',
         '<rect width="760" height="380" class="wall"/>',
         '<path d="M0,0 H760 V26 H0 Z" class="sky"/>',
         '<path d="M0,26 H760" class="line"/>',
         '<path d="M0,340 H760" class="ground"/>',
         '<g>' + ''.join(h) + '</g>',
         '<g transform="translate(760,0) scale(-1,1)" class="ghost">' + ''.join(h) + '</g>']
    o += hathor_face()
    for x, t in T['labs']:
        o.append(f'<text class="t-sub" x="{x}" y="358" text-anchor="middle">{t}</text>')
    o.append(f'<text class="t-sub" x="380" y="373" text-anchor="middle">{T["face"]}</text>')
    o.append(f'<text class="t-sub" x="590" y="373" text-anchor="middle">{T["mirror"]}</text>')
    o.append('</svg>')
    return '\n'.join(o)

CSS = '''
  /* Back wall drawing */
  .bw .wall { fill: var(--rock); } .bw .sky { fill: var(--hat2); opacity: 0.35; }
  .bw .line, .bw .col { fill: none; stroke: var(--ink-soft); stroke-width: 1; } .bw .col { opacity: 0.4; }
  .bw .ground { stroke: var(--ink); stroke-width: 1.5; }
  .bw .fig, .bw .kilt, .bw .niche { fill: var(--rock); stroke: var(--ink); stroke-width: 1.4; stroke-linejoin: round; }
  .bw .kilt { fill: var(--cut); } .bw .niche { fill: var(--cut); opacity: 0.6; stroke-dasharray: 4 3; }
  .bw .wig { fill: var(--ink-soft); stroke: var(--ink); stroke-width: 1; }
  .bw .crown, .bw .disk { fill: var(--sun); stroke: var(--ink); stroke-width: 1.2; }
  .bw .horn { fill: none; stroke: var(--ink); stroke-width: 2.2; }
  .bw .red { fill: var(--great); stroke: var(--ink); stroke-width: 1.2; } .bw .white { fill: var(--cut); stroke: var(--ink); stroke-width: 1.2; }
  .bw .arm, .bw .leg { fill: none; stroke: var(--ink); stroke-width: 3; stroke-linecap: round; }
  .bw .tool, .bw .lock { fill: none; stroke: var(--ink); stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
  .bw .flame { fill: var(--great); stroke: none; }
  .bw .glyph { fill: var(--ink-soft); opacity: 0.45; } .bw .cart { fill: none; stroke: var(--ink); stroke-width: 1.3; }
  .bw .ghost { opacity: 0.45; }
  .bw .t-sub { paint-order: stroke; stroke: var(--rock); stroke-width: 3px; }
  .bw-photos { display: grid; gap: 1rem; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); margin: 0 0 1rem; }
  .bw-photos figure { margin: 0; } .bw-photos img { display: block; width: 100%; height: auto; border-radius: 8px; border: 1px solid var(--line); }
  .bw-photos figcaption { font-size: 0.82rem; color: var(--ink-soft); margin-top: 0.4rem; line-height: 1.4; }
'''

SEC = {
 'en': ('The back wall: Cleopatra and Caesarion', 'Walk round to the outside of the temple\'s south wall, the back of the building. Two photographs of the real wall, then a simple drawing that picks out who is who.',
        'Simplified drawing, not an exact copy: the real wall has more registers and many more figures.',
        [('Where', 'The temple faces north, towards the Nile, so its back wall is the south wall. Walk round the outside of the temple to reach it.'),
         ('The scene', 'Cleopatra VII walks behind her son Caesarion (Ptolemy XV), her child by Julius Caesar, and both make offerings to the gods of Dendera, led by Hathor and her son Ihy. Caesarion burns incense; Cleopatra shakes a sistrum, the goddess\'s sacred rattle, and wears Hathor\'s crown of cow horns, sun disk and plumes over a vulture cap.'),
         ('Not a portrait', 'The faces follow the old Egyptian ideal. They look nothing like the Cleopatra of her coins, with her strong nose, and Caesarion is shown as a grown pharaoh although he was a boy.'),
         ('Why it is here', 'It was carved around 44–30 BC, when Caesarion already ruled beside his mother. It is a message: Caesar\'s son stands before the gods as the rightful pharaoh, in the middle of Rome\'s civil wars. In 30 BC Octavian had him killed.'),
         ('Hathor\'s face', 'In the middle of the same wall a large face of Hathor is carved in high relief, right behind the sanctuary. People who could not enter the temple came here to pray to her. It is damaged but still clear.'),
         ('Along the sides', 'Look at the lion-headed water spouts on the side walls: they threw the rain off the roof, away from the stone.')],
        'The back wall ↓'),
 'es': ('El muro trasero: Cleopatra y Cesarión', 'Rodea el templo por fuera hasta su muro sur, la parte de atrás del edificio. Dos fotografías del muro real y después un dibujo sencillo que señala quién es quién.',
        'Dibujo simplificado, no una copia exacta: el muro real tiene más registros y muchas más figuras.',
        [('Dónde', 'El templo mira al norte, hacia el Nilo, así que el muro trasero es el del sur. Hay que rodear el templo por fuera.'),
         ('La escena', 'Cleopatra VII va detrás de su hijo Cesarión (Ptolomeo XV), el hijo que tuvo con Julio César, y los dos presentan ofrendas a los dioses de Dendera, con Hathor y su hijo Ihy a la cabeza. Cesarión quema incienso; Cleopatra agita un sistro, el sonajero sagrado de la diosa, y lleva la corona de Hathor, cuernos de vaca, disco solar y plumas, sobre un tocado de buitre.'),
         ('No es un retrato', 'Las caras siguen el ideal egipcio tradicional. No se parecen a la Cleopatra de las monedas, con su nariz marcada, y Cesarión aparece como un faraón adulto aunque era un niño.'),
         ('Por qué está ahí', 'Se talló hacia el 44–30 a. C., cuando Cesarión ya gobernaba con su madre. Es un mensaje: el hijo de César aparece ante los dioses como faraón legítimo, en plena guerra civil romana. En el 30 a. C. Octavio mandó matarlo.'),
         ('El rostro de Hathor', 'En medio del mismo muro hay una gran cara de Hathor en alto relieve, justo detrás del santuario. La gente que no podía entrar en el templo venía aquí a rezarle. Está dañada, pero se distingue.'),
         ('A los lados', 'Fíjate en las gárgolas con cabeza de león de los muros laterales: echaban fuera el agua de lluvia del tejado.')],
        'El muro trasero ↓'),
}

PHOTOS = {
 'en': [('dendera-cleopatra-caesarion.jpg', 'Cleopatra VII and Caesarion carved on the south wall of the Temple of Hathor', 'The real relief: Cleopatra (left), with horns, sun disk and plumes, behind Caesarion in the double crown, who offers incense. Photo: <a href="https://commons.wikimedia.org/wiki/File:Dendera_Tempel_Kleopatra_C%C3%A4sarion_05.jpg" target="_blank" rel="noopener">Olaf Tausch</a>, CC BY 3.0, via Wikimedia Commons.'),
        ('dendera-back-wall-1900s.jpg', 'The whole back wall of the Temple of Hathor in an old black-and-white photograph', 'The middle of the same wall: the large Hathor emblem with the gods either side and the two lion-headed spouts above. Cleopatra and Caesarion stand at the outer ends. Lantern slide, early 20th century, <a href="https://commons.wikimedia.org/wiki/File:Dendera._Hathortempel_Exterieur_Reli%C3%ABf_op_de_zuidelijke_fa%C3%A7ade_met_centraal_offersc%C3%A8ne_van_Caesarion_en_Cleopatra_VII_Philopator_aan_de_enneade_van_Dendera,_GDE001186.jpg" target="_blank" rel="noopener">public domain</a>.')],
 'es': [('dendera-cleopatra-caesarion.jpg', 'Cleopatra VII y Cesarión tallados en el muro sur del templo de Hathor', 'El relieve real: Cleopatra (izquierda), con cuernos, disco solar y plumas, detrás de Cesarión con la doble corona, que ofrece incienso. Foto: <a href="https://commons.wikimedia.org/wiki/File:Dendera_Tempel_Kleopatra_C%C3%A4sarion_05.jpg" target="_blank" rel="noopener">Olaf Tausch</a>, CC BY 3.0, vía Wikimedia Commons.'),
        ('dendera-back-wall-1900s.jpg', 'El muro trasero entero del templo de Hathor en una antigua fotografía en blanco y negro', 'El centro del mismo muro: el gran emblema de Hathor con los dioses a cada lado y las dos gárgolas con cabeza de león encima. Cleopatra y Cesarión están en los extremos. Diapositiva de linterna, principios del siglo XX, <a href="https://commons.wikimedia.org/wiki/File:Dendera._Hathortempel_Exterieur_Reli%C3%ABf_op_de_zuidelijke_fa%C3%A7ade_met_centraal_offersc%C3%A8ne_van_Caesarion_en_Cleopatra_VII_Philopator_aan_de_enneade_van_Dendera,_GDE001186.jpg" target="_blank" rel="noopener">dominio público</a>.')],
}

for f, L in (('dendera', 'en'), ('templo-de-dendera', 'es')):
    p = A + f + '.html'; s = open(p).read()
    s = re.sub(r'\n  /\* Back wall drawing \*/(?:\n  \.bw[^\n]*)*', '', s)
    s = re.sub(r'  <section aria-labelledby="cleoTitle".*?</section>\n\n', '', s, flags=re.S)
    s = s.replace(' · <a href="#cleoTitle">%s</a>' % SEC[L][4], '')
    i = s.index('\n  /* Gods you can see here */'); s = s[:i] + CSS.rstrip('\n') + s[i:]
    title, note, cap, cards, see = SEC[L]
    sec = ('  <section aria-labelledby="cleoTitle" style="--c: var(--hat2);">\n    <h2 id="cleoTitle">%s</h2>\n    <p class="section-note">%s</p>\n'
           '%s    <div class="figure bw">\n%s\n      <p class="caption">%s</p>\n    </div>\n    <div class="tips" style="margin-top: 1rem;">%s</div>\n  </section>\n\n') % (
        title, note, '    <div class="bw-photos">' + ''.join('<figure><img src="%s" alt="%s" loading="lazy"><figcaption>%s</figcaption></figure>' % ph for ph in PHOTOS[L]) + '</div>\n', svg(L), cap, ''.join('<div class="tip"><h3>%s</h3><p>%s</p></div>' % c for c in cards))
    i = s.index('  <section aria-labelledby="carvingTitle"'); s = s[:i] + sec + s[i:]
    m = re.search(r'(<li id="dn-12">.*?<p class="see">.*?)(</p></div></li>)', s, re.S)
    s = s[:m.start(2)] + ' · <a href="#cleoTitle">%s</a>' % see + s[m.start(2):]
    open(p, 'w').write(s); print('ok', f)
