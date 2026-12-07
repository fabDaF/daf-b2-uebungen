#!/usr/bin/env python3
"""Wendet ein Paket an: Redewendungs-Einträge über redewendung_einbauen.py,
Korrektur-Einträge (\"korrektur\": true) als schlichte Ersetzung (\"alle\": true = jedes Vorkommen).
Aufruf: python3 scripts/redewendung_paket_anwenden.py PAKET.json [--neu-von-bak]"""
import json, sys, shutil, subprocess, os
P = sys.argv[1]; e = json.load(open(P, encoding='utf-8'))
dateien = list(dict.fromkeys(x['datei'] for x in e))
for f in dateien:
    b = f + '.bak-vor-redewendung'
    if not os.path.exists(b): shutil.copy(f, b)
    elif '--neu-von-bak' in sys.argv: shutil.copy(b, f)
fehler = 0
for x in e:
    if x.get('korrektur'): continue
    r = subprocess.run(['python3', 'scripts/redewendung_einbauen.py', x['datei'], '--alt', x['alt'], '--neu', x['neu']], capture_output=True, text=True)
    if r.returncode or '❌' in r.stdout + r.stderr:
        fehler += 1; print('❌', x['datei'], (r.stdout + r.stderr).strip()[-200:])
for x in e:
    if not x.get('korrektur'): continue
    h = open(x['datei'], encoding='utf-8').read(); n = h.count(x['alt'])
    if n == 0 or (n > 1 and not x.get('alle')):
        fehler += 1; print('❌ Korrektur', n, x['datei'], x['alt'][:50]); continue
    open(x['datei'], 'w', encoding='utf-8').write(h.replace(x['alt'], x['neu']))
print('fertig,', fehler, 'Fehler')
