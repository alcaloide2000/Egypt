"""Copy the temple guides (EN + ES) into OUT/g/ for the "Nile Temple Guides" hub.

Each guide is saved without a doctype (the artifact service adds one to the main
page only), so a minimal <!doctype html> head is prepended here. The Spanish audio
guides are copied next to them because the guides load them by relative URL.
Usage: python scripts/build_guides_hub.py OUT_DIR
"""
import json, os, re, shutil, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'artifacts')
HUB = os.path.join(ROOT, 'nile-temple-guides.html')
out = os.path.join(sys.argv[1], 'g')
os.makedirs(out, exist_ok=True)
pairs = re.findall(r"(?:en|es): \['([\w-]+)'", open(HUB).read())
files = {}
for name in pairs:
    src = open(os.path.join(ROOT, name + '.html')).read()
    lang = 'en' if re.search(r"en: \['" + name + "'", open(HUB).read()) else 'es'
    page = '<!doctype html>\n<html lang="%s">\n<meta charset="utf-8">\n%s' % (lang, src)
    open(os.path.join(out, name + '.html'), 'w').write(page)
    files['g/%s.html' % name] = os.path.join(out, name + '.html')
    for mp3 in re.findall(r'src="([\w-]+\.mp3)"', src):
        shutil.copy(os.path.join(ROOT, mp3), os.path.join(out, mp3))
        files['g/' + mp3] = os.path.join(out, mp3)
json.dump(files, open(os.path.join(sys.argv[1], 'files.json'), 'w'), indent=1)
print(len(files), 'files')
