#!/usr/bin/env python3
"""Gibt die Absätze des Lesetexts als Klartext aus (für die Auswahl der Stellen)."""
import sys, re, html, importlib.util
spec = importlib.util.spec_from_file_location('e', __file__.replace('redewendung_lesetext_dump.py','redewendung_einbauen.py'))
e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
for p in sys.argv[1:]:
    h = open(p, encoding='utf-8').read()
    try: w, abs_ = e.lesetext_info(h)
    except SystemExit: print('##', p, 'KEIN LESETEXT'); continue
    print(f'## {p.split("/")[-1]} ({w} W.)')
    for i, a in enumerate(abs_, 1):
        t = html.unescape(re.sub(r'<[^>]+>', '', a)); t = re.sub(r'\s+', ' ', t).strip()
        if t: print(f'[{i}] {t}')
