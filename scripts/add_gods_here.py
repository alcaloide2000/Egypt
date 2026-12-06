"""Insert a 'Gods you can see here' section into each temple guide (EN + ES)."""
import re, sys, os
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'artifacts') + '/'
GEN = 'https://claude.ai/artifact/XwXFmoRfJCzEmt8bgrej2o#god-'
GES = 'https://claude.ai/artifact/2BxeijiRHBny2UkhyPvtsh#god-'
NAME_ES = {'ra': 'Ra', 'amun': 'Amón', 'aten': 'Atón', 'ptah': 'Ptah', 'osiris': 'Osiris', 'isis': 'Isis', 'seth': 'Set',
           'nephthys': 'Neftis', 'horus': 'Horus', 'nut': 'Nut', 'anubis': 'Anubis', 'thoth': 'Thot', 'maat': 'Maat',
           'hathor': 'Hathor', 'sobek': 'Sobek', 'khnum': 'Jnum', 'hapi': 'Hapi', 'bes': 'Bes'}
NAME_EN = {'ra': 'Ra', 'amun': 'Amun', 'aten': 'Aten', 'ptah': 'Ptah', 'osiris': 'Osiris', 'isis': 'Isis', 'seth': 'Seth',
           'nephthys': 'Nephthys', 'horus': 'Horus', 'nut': 'Nut', 'anubis': 'Anubis', 'thoth': 'Thoth', 'maat': 'Maat',
           'hathor': 'Hathor', 'sobek': 'Sobek', 'khnum': 'Khnum', 'hapi': 'Hapi', 'bes': 'Bes'}
# refs: note ids ("gt-3") or (anchor, en label, es label) for a section
SITES = {
 ('abu-simbel', 'abu-simbel-es'): ('--great', [
  ('ra', 'Falcon-headed Ra-Horakhty in the niche above the Great Temple door, and seated in the sanctuary.',
         'Ra-Horajti, con cabeza de halcón, en el nicho sobre la puerta del Gran Templo, y sentado en el santuario.', ['gt-3', 'gt-10']),
  ('amun', 'Amun-Ra, one of the four seated statues in the sanctuary.', 'Amón-Ra, una de las cuatro estatuas sentadas del santuario.', ['gt-10']),
  ('ptah', 'Ptah, the sanctuary statue the rising sun never reaches.', 'Ptah, la estatua del santuario a la que nunca llega el sol.', ['gt-10']),
  ('osiris', 'Ramesses as Osiris, arms crossed, on the pillars of the first hall.', 'Ramsés como Osiris, con los brazos cruzados, en los pilares de la primera sala.', ['gt-5']),
  ('maat', 'A small figure beside Ra-Horakhty above the door, part of the king\'s name.', 'Una pequeña figura junto a Ra-Horajti sobre la puerta, parte del nombre del rey.', ['gt-3']),
  ('hathor', 'Her face on the pillars of the Small Temple, and Hathor as a cow in its sanctuary.', 'Su rostro en los pilares del Templo Pequeño y Hathor como vaca en su santuario.', ['st-3', 'st-5']),
  ('isis', 'With Hathor, crowning Nefertari in the Small Temple.', 'Con Hathor, corona a Nefertari en el Templo Pequeño.', ['st-4']),
 ]),
 ('philae', 'philae-es'): ('--small', [
  ('isis', 'The lady of the island: on the first pylon, in the birth house and in her sanctuary.', 'La señora de la isla: en el primer pilono, en la casa del nacimiento y en su santuario.', ['ph-4', 'ph-5', 'ph-8']),
  ('horus', 'Her son, nursed by Isis in the birth house, and beside her on the first pylon.', 'Su hijo, amamantado por Isis en la casa del nacimiento, y a su lado en el primer pilono.', ['ph-4', 'ph-5']),
  ('hathor', 'Her face on the columns of the kiosk and the birth house, and a small temple of her own.', 'Su rostro en las columnas del quiosco y de la casa del nacimiento, y un pequeño templo propio.', ['ph-1', 'ph-5', 'ph-10']),
  ('bes', 'The dwarf god making music for Hathor in her temple.', 'El dios enano tocando música para Hathor en su templo.', ['ph-10']),
  ('hapi', 'Crouching in his cave under Bigeh and pouring out the Nile, on Hadrian\'s Gate.', 'Agachado en su cueva bajo Bigeh, vertiendo el Nilo, en la Puerta de Adriano.', ['ph-9']),
  ('osiris', 'His tomb was believed to lie on Bigeh, the island across the water.', 'Se creía que su tumba estaba en Bigeh, la isla de enfrente.', ['ph-12']),
 ]),
 ('kom-ombo', 'kom-ombo-es'): ('--sobek', [
  ('sobek', 'Lord of the southern half: his sanctuary on the right, and the mummified crocodiles in the museum.', 'Señor de la mitad sur: su santuario a la derecha y los cocodrilos momificados del museo.', ['ko-6', 'ko-8', 'ko-12']),
  ('horus', 'As Haroeris, Horus the Elder, lord of the northern half, on the left; he also purifies the king in the outer hall.', 'Como Haroeris, Horus el Viejo, señor de la mitad norte, a la izquierda; también purifica al rey en la sala exterior.', ['ko-5', 'ko-6', 'ko-8']),
  ('thoth', 'With Horus, purifying and crowning Ptolemy XII in the outer hypostyle hall.', 'Con Horus, purifica y corona a Ptolomeo XII en la sala hipóstila exterior.', ['ko-5']),
  ('hathor', 'Her small chapel by the gate, where crocodile mummies were once piled up.', 'Su pequeña capilla junto a la puerta, donde antes se amontonaban momias de cocodrilo.', ['ko-2']),
 ]),
 ('edfu', 'edfu-es'): ('--horus', [
  ('horus', 'Everywhere: the granite falcons at the door, the smiting scene on the pylon, the naos in the sanctuary.', 'En todas partes: los halcones de granito de la puerta, la escena de castigo del pilono y el naos del santuario.', ['ed-2', 'ed-3', 'ed-9']),
  ('hathor', 'His wife, who sailed from Dendera to visit him; she nurses their child in the birth house.', 'Su esposa, que llegaba en barco desde Dendera a visitarle; amamanta a su hijo en la casa del nacimiento.', ['ed-1', ('meetTitle', 'Festival ↓', 'Fiesta ↓')]),
  ('bes', 'Grimacing from the tops of the birth-house columns, guarding mother and child.', 'Hace muecas desde lo alto de las columnas de la casa del nacimiento, protegiendo a la madre y al niño.', ['ed-1']),
  ('seth', 'The small hippopotamus that Horus harpoons in the passage round the temple.', 'El pequeño hipopótamo que Horus arponea en el pasillo que rodea el templo.', ['ed-11']),
  ('osiris', 'Avenged by his son in the Triumph of Horus, with a chapel behind the sanctuary.', 'Vengado por su hijo en el Triunfo de Horus, con una capilla detrás del santuario.', ['ed-10', 'ed-11']),
  ('nut', 'The sky goddess on the ceiling of the New Year chapel.', 'La diosa del cielo en el techo de la capilla del Año Nuevo.', ['ed-8']),
 ]),
 ('valley-of-the-kings', 'valle-de-los-reyes'): ('--kv', [
  ('ra', 'The sun god sailing through the night hours on the tomb walls, ram-headed in the underworld.', 'El dios del sol navegando por las horas de la noche en los muros, con cabeza de carnero en el más allá.', [('booksTitle', 'Books ↓', 'Libros ↓'), ('kv2Title', 'KV2 ↓', 'KV2 ↓')]),
  ('nut', 'Stretched across the burial-chamber ceilings of Ramesses VI and Ramesses IV.', 'Tendida en los techos de las cámaras funerarias de Ramsés VI y Ramsés IV.', ['kv-3', 'kv-7']),
  ('osiris', 'King of the dead: he embraces Tutankhamun on his chamber wall, and Merneptah is carved as Osiris on his sarcophagus lid.', 'Rey de los muertos: abraza a Tutankamón en el muro de su cámara, y Merenptah está tallado como Osiris en la tapa de su sarcófago.', ['kv-2', 'kv-6']),
  ('isis', 'With her sister Nephthys, worshipping the sun disk at the entrance of KV2.', 'Con su hermana Neftis, adora el disco solar en la entrada de KV2.', [('kv2Title', 'KV2 ↓', 'KV2 ↓')]),
  ('nephthys', 'With Isis at the entrance of KV2: the two sisters who mourned Osiris.', 'Con Isis en la entrada de KV2: las dos hermanas que lloraron a Osiris.', [('kv2Title', 'KV2 ↓', 'KV2 ↓')]),
  ('hathor', 'Welcomes Tutankhamun on a wall of his burial chamber.', 'Recibe a Tutankamón en un muro de su cámara funeraria.', ['kv-2']),
  ('anubis', 'The jackal god of embalming, beside Tutankhamun on his chamber wall.', 'El dios chacal del embalsamamiento, junto a Tutankamón en el muro de su cámara.', ['kv-2']),
 ]),
 ('hatshepsut-temple', 'templo-de-hatshepsut'): ('--hat', [
  ('amun', 'Lord of the temple: his sanctuary cut into the cliff, and his visit to queen Ahmose in the birth colonnade.', 'Señor del templo: su santuario excavado en el acantilado y su visita a la reina Ahmose en el pórtico del nacimiento.', ['ht-6', 'ht-10', 'ht-11']),
  ('hathor', 'Her chapel at the south end: columns with her face, and Hathor as a cow licking the queen\'s hand.', 'Su capilla en el extremo sur: columnas con su rostro y Hathor como vaca lamiendo la mano de la reina.', ['ht-7', ('chapelsTitle', 'Chapels ↓', 'Capillas ↓')]),
  ('anubis', 'His chapel at the north end, with sixteen-sided columns and bright colours.', 'Su capilla en el extremo norte, con columnas de dieciséis caras y colores vivos.', ['ht-8', ('chapelsTitle', 'Chapels ↓', 'Capillas ↓')]),
  ('khnum', 'The ram-headed potter shaping Hatshepsut on his wheel in the birth colonnade.', 'El alfarero con cabeza de carnero que modela a Hatshepsut en su torno, en el pórtico del nacimiento.', ['ht-6']),
  ('osiris', 'Hatshepsut as Osiris in the statues of the upper portico.', 'Hatshepsut como Osiris en las estatuas del pórtico superior.', ['ht-9']),
  ('ra', 'As Ra-Horakhty, with a great open-air altar in the sun court.', 'Como Ra-Horajti, con un gran altar al aire libre en el patio solar.', ['ht-12']),
 ]),
 ('karnak', 'karnak-es'): ('--amun', [
  ('amun', 'The house of Amun, with his wife Mut and their son Khonsu: the ram sphinxes, the triple shrine, his granite barque shrine.', 'La casa de Amón, con su esposa Mut y su hijo Jonsu: los carneros, la capilla triple y su capilla de granito para la barca.', ['kk-1', 'kk-3', 'kk-8']),
  ('aten', 'Hidden inside the Second Pylon: thousands of blocks from Akhenaten\'s temples to the sun disk.', 'Escondido dentro del Segundo Pilono: miles de bloques de los templos de Ajenatón al disco solar.', ['kk-4']),
  ('ra', 'The giant granite scarab by the Sacred Lake stands for the rising sun.', 'El gran escarabajo de granito junto al Lago Sagrado representa el sol naciente.', ['kk-11']),
 ]),
 ('luxor-temple', 'templo-de-luxor'): ('--lux', [
  ('amun', 'The temple is his: the triple shrine he shares with Mut and Khonsu, the Opet reliefs, his barque shrine and sanctuary.', 'El templo es suyo: la capilla triple que comparte con Mut y Jonsu, los relieves de Opet, su capilla de la barca y su santuario.', ['lu-4', 'lu-6', 'lu-10', 'lu-12']),
  ('khnum', 'Shaping Amenhotep III on his potter\'s wheel in the birth room.', 'Modela a Amenhotep III en su torno de alfarero en la sala del nacimiento.', ['lu-11']),
 ]),
 ('dendera', 'templo-de-dendera'): ('--hat2', [
  ('hathor', 'Lady of the temple: her face crowns every column of the pronaos, and her statue lived in the sanctuary.', 'Señora del templo: su rostro corona cada columna del pronaos y su estatua vivía en el santuario.', ['dn-5', 'dn-8', ('hathorTitle', 'Hathor ↓', 'Hathor ↓')]),
  ('nut', 'Stretched across the astronomical ceiling, swallowing the sun and giving birth to it.', 'Tendida en el techo astronómico, se traga el sol y lo da a luz.', ['dn-6']),
  ('horus', 'Hathor\'s husband, father of the child Ihy celebrated in the birth houses.', 'El esposo de Hathor, padre del niño Ihy celebrado en las casas del nacimiento.', ['dn-2']),
  ('bes', 'On the walls of the Roman birth house, protecting mothers and babies.', 'En los muros de la casa del nacimiento romana, protegiendo a madres y bebés.', ['dn-2']),
  ('osiris', 'His mysteries were celebrated in the roof chapels.', 'Sus misterios se celebraban en las capillas del tejado.', ['dn-11']),
 ]),
 ('abydos', 'templo-de-abidos'): ('--aby', [
  ('osiris', 'Lord of Abydos: his own chapel, the Osiris suite behind it, and his symbolic tomb, the Osireion.', 'Señor de Abidos: su capilla, las salas de Osiris detrás y su tumba simbólica, el Osireion.', ['ab-5', 'ab-6', 'ab-11']),
  ('isis', 'Her chapel next to Osiris\'s, and again in the Osiris suite.', 'Su capilla junto a la de Osiris, y de nuevo en las salas de Osiris.', ['ab-5', 'ab-6']),
  ('horus', 'The last of the seven chapels, beside his mother Isis.', 'La última de las siete capillas, junto a su madre Isis.', ['ab-5', 'ab-6']),
  ('amun', 'As Amun-Ra, the central chapel of the seven.', 'Como Amón-Ra, la capilla central de las siete.', ['ab-5']),
  ('ra', 'As Ra-Horakhty, a chapel beside Amun-Ra\'s.', 'Como Ra-Horajti, una capilla junto a la de Amón-Ra.', ['ab-5']),
  ('ptah', 'A chapel next to the one of the deified Seti.', 'Una capilla junto a la del propio Seti divinizado.', ['ab-5']),
 ]),
}
CSS = '''
  /* Gods you can see here */
  .gh { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 230px), 1fr)); gap: 0.7rem; }
  .gh li { background: var(--panel); border: 1px solid var(--line); border-left: 4px solid var(--gh); border-radius: 10px; padding: 0.7rem 0.85rem; display: grid; gap: 0.35rem; align-content: start; min-width: 0; }
  .gh .gh-name { font-family: var(--display); font-weight: 600; font-size: 1.1rem; color: var(--ink); text-decoration: none; border-bottom: 1px solid var(--line); justify-self: start; }
  .gh .gh-name:hover, .gh .gh-name:focus-visible { border-bottom-color: currentColor; }
  .gh p { margin: 0; font-size: 0.88rem; color: var(--ink-soft); }
  .gh .gh-at { display: flex; flex-wrap: wrap; gap: 0.35rem; align-items: center; font-family: var(--mono); font-size: 0.72rem; color: var(--ink-soft); }
  .gh .gh-at a { min-width: 1.6rem; height: 1.6rem; padding: 0 0.45rem; border-radius: 999px; background: var(--ink); color: var(--panel); display: inline-grid; place-items: center; text-decoration: none; }
  .gh .gh-at a:hover, .gh .gh-at a:focus-visible { background: var(--gh); }
'''
T = {'en': ('Gods you can see here', 'The gods carved and painted here, and where to find them. Each name opens that god on the gods page; the numbers jump to the numbered notes.', 'See', 'Note'),
     'es': ('Dioses que se ven aquí', 'Los dioses tallados y pintados aquí, y dónde encontrarlos. Cada nombre abre ese dios en la página de los dioses; los números llevan a las notas numeradas.', 'Ver', 'Nota')}

def block(lang, acc, items):
    h, note, see, nl = T[lang]
    out = ['  <section aria-labelledby="godsTitle" style="--gh: var(%s);">' % acc,
           '    <h2 id="godsTitle">%s</h2>' % h, '    <p class="section-note">%s</p>' % note, '    <ul class="gh">']
    for key, en, es, refs in items:
        name = (NAME_EN if lang == 'en' else NAME_ES)[key]
        url = (GEN if lang == 'en' else GES) + key
        chips = []
        for r in refs:
            if isinstance(r, tuple):
                chips.append('<a href="#%s">%s</a>' % (r[0], r[1] if lang == 'en' else r[2]))
            else:
                n = r.split('-')[1]
                chips.append('<a href="#%s" aria-label="%s %s">%s</a>' % (r, nl, n, n))
        lab = see
        pre = {r.split('-')[0] for r in refs if not isinstance(r, tuple)}
        if pre & {'gt', 'st'}:
            lab = {'gt': {'en': 'Great Temple', 'es': 'Gran Templo'}, 'st': {'en': 'Small Temple', 'es': 'Templo Pequeño'}}[pre.pop()][lang]
        out.append('      <li><a class="gh-name" href="%s" target="_blank" rel="noopener noreferrer">%s ↗</a><p>%s</p><p class="gh-at">%s %s</p></li>'
                   % (url, name, en if lang == 'en' else es, lab, ' '.join(chips)))
    out += ['    </ul>', '  </section>', '', '']
    return '\n'.join(out)

for (fen, fes), (acc, items) in SITES.items():
    for f, lang in ((fen, 'en'), (fes, 'es')):
        p = A + f + '.html'
        s = open(p).read()
        s = re.sub(r'\n  /\* Gods you can see here \*/.*?(?=\n</style>)', '', s, flags=re.S)
        s = re.sub(r'  <section aria-labelledby="godsTitle".*?</section>\n\n', '', s, flags=re.S)
        for r in [x for it in items for x in it[3]]:
            rid = r[0] if isinstance(r, tuple) else r
            assert ('id="%s"' % rid) in s, (f, rid)
        i = s.index('</style>'); s = s[:i] + CSS.rstrip('\n').lstrip('\n').join(['', '\n']) + s[i:]
        i = re.search(r'  <section aria-labelledby="(?!audioTitle)', s).start()
        s = s[:i] + block(lang, acc, items) + s[i:]
        open(p, 'w').write(s)
        print('ok', f)
