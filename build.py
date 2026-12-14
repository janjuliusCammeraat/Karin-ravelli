#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build.py — lokale bouwstap, exact hetzelfde resultaat als build.js.

Node.js staat op deze machine niet geinstalleerd; Python wel. Netlify blijft
build.js draaien bij elke deploy. Dit script bestaat zodat je lokaal kunt
zien wat er straks live komt te staan:

    python build.py

Doet hetzelfde als build.js:
  /merken/     -> index.html      (merkenmuur: logo + merknaam eronder)
  /kettingen/  -> kettingen.html  (galerij + lightbox)
  /oorbellen/  -> oorbellen.html
  /tassen/     -> tassen.html
  <span class="build-year"> -> huidig jaar
"""
import io, os, re, sys
from datetime import date

DIR  = os.path.dirname(os.path.abspath(__file__))
EXT  = {'.jpg', '.jpeg', '.png', '.webp', '.avif', '.gif'}
YEAR = str(date.today().year)


def read_file(name):
    """Leest het bestand en onthoudt de regeleindes, zodat de diff schoon blijft."""
    with io.open(os.path.join(DIR, name), encoding='utf-8-sig', newline='') as fh:
        raw = fh.read()
    eol = '\r\n' if raw.count('\r\n') > raw.count('\n') - raw.count('\r\n') else '\n'
    return raw.replace('\r\n', '\n'), eol


def write_file(name, content, eol):
    with io.open(os.path.join(DIR, name), 'w', encoding='utf-8', newline='') as fh:
        fh.write(content.replace('\n', eol))


def get_images(folder):
    # .sort() in JS sorteert op tekencode: hoofdletters eerst. Python doet hetzelfde.
    return sorted(f for f in os.listdir(os.path.join(DIR, folder))
                  if os.path.splitext(f)[1].lower() in EXT)


def esc(s):
    """& en aanhalingstekens veilig in HTML (zelfde als esc in build.js)."""
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def to_label(stem):
    """barong-barong -> Barong Barong, rose--camellia -> Rose & Camellia (zelfde als toLabel in build.js)."""
    return ' & '.join(re.sub(r'\b\w', lambda m: m.group().upper(), re.sub(r'[-_]+', ' ', part).strip())
                      for part in stem.split('--'))


def gallery_alt(f, i, label, brand_label):
    """merk-NN-Merknaam.jpg -> 'Ketting van Merknaam'; Karins eigen foto's (01.jpg) -> 'Ketting 1'."""
    m = re.match(r'^merk-\d+-(.+)$', os.path.splitext(f)[0])
    return '%s van %s' % (brand_label, to_label(m.group(1))) if m else '%s %d' % (label, i)


def inject(html, marker, content):
    pattern = r'<!--BUILD:%s-->[\s\S]*?<!--/BUILD:%s-->' % (marker, marker)
    if not re.search(pattern, html):
        sys.exit('Marker BUILD:%s niet gevonden in de HTML' % marker)
    return re.sub(pattern,
                  lambda _: '<!--BUILD:%s-->\n%s\n<!--/BUILD:%s-->' % (marker, content, marker),
                  html)


def set_year(html):
    return re.sub(r'(<span class="build-year">)\d*(</span>)', r'\g<1>' + YEAR + r'\2', html)


# 1. Merkenmuur: logo op witte tegel + merknaam eronder (alt leeg: de naam staat in de figcaption)
merken = get_images('merken')
merken_html = '\n'.join(
    '  <figure class="merk">\n'
    '    <div class="merk-tile"><img src="merken/%s" alt="" loading="lazy"></div>\n'
    '    <figcaption>%s</figcaption>\n'
    '  </figure>' % (f, esc(to_label(os.path.splitext(f)[0])))
    for f in merken)

html, eol = read_file('index.html')
html = set_year(inject(html, 'MERKEN', merken_html))
write_file('index.html', html, eol)
print('index.html  -- %d merken' % len(merken))

# 2. Galerijen
for folder, page, label, brand_label in (('kettingen', 'kettingen.html', 'Ketting', 'Ketting'),
                                         ('oorbellen', 'oorbellen.html', 'Oorbel',  'Oorbellen'),
                                         ('tassen',    'tassen.html',    'Tas',     'Tas')):
    fotos = get_images(folder)
    tiles = '\n'.join(
        '  <div class="foto-tile" tabindex="0" role="button" aria-label="Open foto %d">\n'
        '    <img src="%s/%s" alt="%s" loading="lazy">\n'
        '  </div>' % (i, folder, f, esc(gallery_alt(f, i, label, brand_label)))
        for i, f in enumerate(fotos, 1))

    html, eol = read_file(page)
    html = set_year(inject(html, 'GALERIJ', tiles))
    write_file(page, html, eol)
    print("%-14s -- %d foto's" % (page, len(fotos)))

# 3. Overige pagina's: alleen het jaartal in de footer
for page in ('savr.html', 'bedankt.html', 'privacy.html', '404.html'):
    html, eol = read_file(page)
    write_file(page, set_year(html), eol)
