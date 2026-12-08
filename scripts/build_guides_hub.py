"""Copy the temple guides (EN + ES) into OUT/g/ for the "Nile Temple Guides" hub.

Each guide is saved without a doctype (the artifact service adds one to the main
page only), so a minimal <!doctype html> head is prepended here. The Spanish audio
guides are copied next to them because the guides load them by relative URL.
Usage: python scripts/build_guides_hub.py OUT_DIR
"""
import json, os, re, shutil, sys

# The hub is for anyone, not just the tour group: the copies drop every mention
# of the Alimaña tour and its days, and every link to pages outside the hub
# (main page, gods pages, photo diary, UNED pages), most of which are private.
FIXES = [
    (r' · Day \d of the Alimaña tour', ''), (r' · día \d del viaje Alimaña', ''),
    (r'For our visit', 'Tips for your visit'), (r'Para nuestra visita', 'Consejos para la visita'),
    (r'Philae, our Day 3, was', 'Philae was'), (r'Filé, nuestro día 3, se', 'File se'),
    (r' You will see Dendera, the other end of the journey, on Day 7\.', ''),
    (r' Dendera, el otro extremo del viaje, lo veremos el día 7\.', ''),
    (r', our Day 9\.', '.'), (r', nuestro día 9\.', '.'),
    (r'<p class="foot">(?:Part of|Forma parte del) <a [^>]*>[^<]*</a>(?: \(en inglés\))?\. ', '<p class="foot">'),
    (r'\s*<section aria-labelledby="unedTitle".*?</section>', ''),
    (r'<a href="#unedTitle">[^<]*</a>', ''),
]


# The gods pages point their "See it" lists at main-page cards and tour days.
# In the hub, a place that has its own guide links to that guide (the hub turns
# the link into a tab switch); other places stay as plain text; cards go.
MAIN = 'https://claude.ai/artifact/5LEkwRrpG4KFAx377J5y7k#card-'
CARD_SITE = {'abusimbel': 'abu-simbel', 'philae': 'philae', 'ptolemy6': 'kom-ombo',
             'ptolemy3': 'edfu', 'karnak': 'karnak', 'ramesses6': 'valley',
             'dendera': 'dendera', 'abydos': 'abydos'}
DAY = r'^(?:Days?|Días?) [\d–]+ · '
GODS_FOOT = {
    'en': '<p class="foot">"See it" links open the guide to the temple where you can see the god.</p>',
    'es': '<p class="foot">Los enlaces de «Dónde verlo» abren la guía del templo donde se ve al dios.</p>',
}


def gods(src, lang, site_ids):
    def card(m):
        slug, text = m.group(1), m.group(2)
        site = CARD_SITE.get(slug)
        if slug == 'amenhotep3' and 'Luxor' in text:
            site = 'luxor'
        if slug == 'seti1' and re.search('Valley|Valle', text):
            site = 'valley'
        had_day = re.search(DAY, text) or re.search(r', (?:Day|día) \d', text)
        text = re.sub(DAY, '', text)
        text = re.sub(r', (?:Day|día) \d+', '', text)
        text = text[:1].upper() + text[1:]
        if site:
            return '<a href="https://claude.ai/artifact/%s" target="_blank" rel="noopener noreferrer">%s</a>' % (
                site_ids[site][lang], text)
        if had_day:
            return text.replace(' ↗', '')
        return ''
    src = re.sub(r'<a href="' + re.escape(MAIN) + r'([\w-]+)"[^>]*>(.*?)</a>(?: \(en inglés\))?', card, src)
    src = re.sub(r'<li>(?:Days?|Días?) [\d–]+ · ', '<li>', src)
    src = re.sub(r', (?:where your hotel is|donde está vuestro hotel)', '', src)
    src = src.replace(' and where to see them on the trip.', ' and where to see them.')
    src = src.replace(' y dónde verlos durante el viaje.', ' y dónde verlos.')
    src = re.sub(r'<p class="foot">.*?</p>', GODS_FOOT[lang], src, flags=re.S)
    return src


def clean(src, keep_ids, lang='en', site_ids=None):
    if 'class="trip"' in src:
        src = gods(src, lang, site_ids)
    for a, b in FIXES:
        src = re.sub(a, b, src, flags=re.S)

    def link(m):
        if m.group(1) in keep_ids:
            return m.group(0)
        text = m.group(2)
        return '' if text.rstrip().endswith('↗') else text
    src = re.sub(r'<a [^>]*?href="https://claude\.ai/artifact/([A-Za-z0-9]+)[^"]*"[^>]*>(.*?)</a>(?: \((?:en inglés|englisch)\))?', link, src, flags=re.S)
    src = re.sub(r'(?: · )+(?=</p>)', '', src)
    src = re.sub(r'(<p class="see">)(?: · )+', r'\1', src)
    src = re.sub(r'( · ){2,}', ' · ', src)
    src = re.sub(r'<p class="(?:see|links)">\s*</p>', '', src)
    src = re.sub(r'<li>\s*</li>', '', src)
    src = re.sub(r'<div class="trip"><span class="trip-k">[^<]*</span><ul></ul></div>', '', src)
    return src

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'artifacts')
HUB = os.path.join(ROOT, 'nile-temple-guides.html')
out = os.path.join(sys.argv[1], 'g')
os.makedirs(out, exist_ok=True)
hub = open(HUB).read()
pairs = re.findall(r"(?:en|es): \['([\w-]+)'", hub)
keep = set(re.findall(r"(?:en|es): \['[\w-]+', '([A-Za-z0-9]+)'", hub))
site_ids = {k: {'en': en, 'es': es} for k, en, es in re.findall(
    r"k: '([\w-]+)'.*?en: \['[\w-]+', '([A-Za-z0-9]+)'.*?es: \['[\w-]+', '([A-Za-z0-9]+)'", hub)}
files = {}
for name in pairs:
    lang = 'en' if re.search(r"en: \['" + name + "'", hub) else 'es'
    src = clean(open(os.path.join(ROOT, name + '.html')).read(), keep, lang, site_ids)
    page = '<!doctype html>\n<html lang="%s">\n<meta charset="utf-8">\n%s' % (lang, src)
    open(os.path.join(out, name + '.html'), 'w').write(page)
    files['g/%s.html' % name] = os.path.join(out, name + '.html')
    for mp3 in re.findall(r'src="([\w-]+\.(?:mp3|jpg))"', src):
        shutil.copy(os.path.join(ROOT, mp3), os.path.join(out, mp3))
        files['g/' + mp3] = os.path.join(out, mp3)
json.dump(files, open(os.path.join(sys.argv[1], 'files.json'), 'w'), indent=1)
print(len(files), 'files')
