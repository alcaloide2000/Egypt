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


def clean(src, keep_ids):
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
    return src

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'artifacts')
HUB = os.path.join(ROOT, 'nile-temple-guides.html')
out = os.path.join(sys.argv[1], 'g')
os.makedirs(out, exist_ok=True)
hub = open(HUB).read()
pairs = re.findall(r"(?:en|es): \['([\w-]+)'", hub)
keep = set(re.findall(r"(?:en|es): \['[\w-]+', '([A-Za-z0-9]+)'", hub))
files = {}
for name in pairs:
    src = clean(open(os.path.join(ROOT, name + '.html')).read(), keep)
    lang = 'en' if re.search(r"en: \['" + name + "'", open(HUB).read()) else 'es'
    page = '<!doctype html>\n<html lang="%s">\n<meta charset="utf-8">\n%s' % (lang, src)
    open(os.path.join(out, name + '.html'), 'w').write(page)
    files['g/%s.html' % name] = os.path.join(out, name + '.html')
    for mp3 in re.findall(r'src="([\w-]+\.mp3)"', src):
        shutil.copy(os.path.join(ROOT, mp3), os.path.join(out, mp3))
        files['g/' + mp3] = os.path.join(out, mp3)
json.dump(files, open(os.path.join(sys.argv[1], 'files.json'), 'w'), indent=1)
print(len(files), 'files')
