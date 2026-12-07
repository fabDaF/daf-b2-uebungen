#!/usr/bin/env python3
"""Prüfdaten (Vorher/Nachher pro Stelle) für ein Redewendungs-Paket erzeugen.
  python3 scripts/redewendung_pruefdaten.py daf-materialien/Redewendungen/pakete/paket-02.json
"""
import json, re, html, sys, os
D = {r['nr']: r for r in json.load(open('daf-materialien/Redewendungen/redewendungen.json', encoding='utf-8'))['redewendungen']}
def paras(h):
    m = re.search(r'<div class="(story-text|lese-text)[^"]*"', h); s = m.start(); t = 0; e = len(h)
    for mm in re.finditer(r'<(/?)div\b', h[s:]):
        t += -1 if mm.group(1) else 1
        if t == 0: e = s + mm.end(); break
    return re.findall(r'<p\b[^>]*>(.*?)</p>', h[s:e], re.S)
def plain(x, mark=False):
    if mark: x = re.sub(r'<span class="idiom[^"]*" data-nr="\d+"[^>]*>(.*?)</span>', r'⟦\1⟧', x)
    return html.unescape(re.sub(r'<[^>]+>', '', x)).strip()
pfad = sys.argv[1]; out = []
for i, b in enumerate(json.load(open(pfad, encoding='utf-8')), 1):
    f = b['datei']
    if b.get('korrektur'):
        out.append({"id": i, "datei": os.path.basename(f), "nr": 0, "grundform": "Korrektur (keine Redewendung)", "bedeutung": "Fehler im Original",
                    "register": "", "vorher": plain(b['alt']), "nachher": plain(b['neu']), "pruefer": b.get('pruefer', 'ok'), "notiz": b.get('notiz', '')})
        continue
    nr = int(re.findall(r'\{\{(\d+):', b['neu'])[0])
    neu = open(f, encoding='utf-8').read(); alt = open(f + '.bak-vor-redewendung', encoding='utf-8').read()
    pn = [p for p in paras(neu) if 'data-nr="%d"' % nr in p]
    first = plain(b['alt'])[:30]; pa = [p for p in paras(alt) if first and first in plain(p)]
    out.append({"id": i, "datei": os.path.basename(f), "nr": nr, "grundform": D[nr]['grundform'], "bedeutung": D[nr]['bedeutung'],
                "register": D[nr]['register_text'], "vorher": plain(pa[0]) if pa else plain(b['alt']),
                "nachher": plain(pn[0], True) if pn else plain(b['neu']), "pruefer": b.get('pruefer', 'ok'), "notiz": b.get('notiz', '')})
ziel = pfad.replace('.json', '-pruefdaten.json')
json.dump(out, open(ziel, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('✅', ziel, len(out))
