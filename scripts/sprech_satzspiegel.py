#!/usr/bin/env python3
"""sprech_satzspiegel.py — gibt dem Sprechen-Tab (#sec-sprechen) denselben Satzspiegel wie die übrigen Tabs.

Problem (Frank, 2026-12-10, „Satzspiegel“): Der Sprech-Trainer setzt `#sec-sprechen { padding: 0 0 10px; }`,
dadurch klebt Überschrift, Text und Steuerung am Rand der Karte, während alle anderen Tabs einen Innenrand haben.
Fix: eigener Style-Block, B = Banner-Einzug, C = Text-Einzug der übrigen Tabs (per Browser gemessen).
Aufruf: python3 scripts/sprech_satzspiegel.py MAPPING.json   (MAPPING: {datei: [B, C]}) — idempotent.
"""
import json, re, sys
MARK = 'fb-sprech-satzspiegel'
m = json.load(open(sys.argv[1], encoding='utf-8'))
n = 0
for f, (B, C) in m.items():
    try:
        h = open(f, encoding='utf-8').read()
    except FileNotFoundError:
        print('fehlt', f); continue
    inner = max(C - B, 0)
    css = ('<style id="%s">/* Satzspiegel Sprechen-Tab v1 */\n'
           '#sec-sprechen{padding-left:%dpx!important;padding-right:%dpx!important}\n'
           '#sec-sprechen>:not(.tab-banner){margin-left:%dpx;margin-right:%dpx}\n'
           '@media (max-width:600px){#sec-sprechen>:not(.tab-banner){margin-left:%dpx;margin-right:%dpx}}\n'
           '</style>') % (MARK, B, B, inner, inner, min(inner, 16), min(inner, 16))
    h2 = re.sub(r'<style id="%s">.*?</style>' % MARK, '', h, flags=re.S)
    i = h2.rfind('</head>')
    if i < 0: print('kein </head>', f); continue
    h2 = h2[:i] + css + '\n' + h2[i:]
    if h2 != h:
        open(f, 'w', encoding='utf-8').write(h2); n += 1
print('geändert:', n, 'von', len(m))
