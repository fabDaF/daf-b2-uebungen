#!/usr/bin/env python3
"""Passt 'alt' in einem Paket an das HTML an, wenn es dort nur wegen Tags (<em>, Vokabel-Spans, &shy;) nicht wörtlich vorkommt.
Getaggte Wörter werden in 'neu' mit denselben Tags übernommen, wenn sie dort vorkommen."""
import json, re, sys, html as H
P = sys.argv[1]; e = json.load(open(P, encoding='utf-8'))
def plain_map(h):
    out, pos, i = [], [], 0
    while i < len(h):
        if h[i] == '<':
            j = h.find('>', i); i = j + 1; continue
        if h[i] == '&':
            m = re.match(r'&(#\d+|#x[0-9a-f]+|\w+);', h[i:], re.I)
            if m:
                ch = H.unescape(m.group(0))
                if ch != '­': out.append(ch); pos.append(i)
                i += len(m.group(0)); continue
        if h[i] != '­': out.append(h[i]); pos.append(i)
        i += 1
    return ''.join(out), pos
fix = 0
for x in e:
    h = open(x['datei'], encoding='utf-8').read()
    if h.count(x['alt']) == 1 or (x.get('alle') and h.count(x['alt']) > 1): continue
    alt_plain = x['alt'].replace('­', '')
    pl, pos = plain_map(h)
    k = pl.find(alt_plain)
    if k < 0 or pl.count(alt_plain) != 1: print('✗', x['datei'][14:20], x['alt'][:70]); continue
    s, t = pos[k], pos[k + len(alt_plain) - 1] + 1
    seg = h[s:t]
    # öffnende Tags am Anfang / schließende am Ende ausbalancieren
    opens = re.findall(r'<(em|strong|span)\b[^>]*>', seg); closes = re.findall(r'</(em|strong|span)>', seg)
    while len(closes) > len(opens) and h[s-1:s] == '>':
        m = re.search(r'<(em|strong|span)\b[^>]*>$', h[:s])
        if not m: break
        s = m.start(); seg = h[s:t]; opens = re.findall(r'<(em|strong|span)\b[^>]*>', seg)
    while len(opens) > len(closes):
        m = re.match(r'</(em|strong|span)>', h[t:])
        if not m: break
        t += m.end(); seg = h[s:t]; closes = re.findall(r'</(em|strong|span)>', seg)
    neu = x['neu']
    for m in re.finditer(r'(<(em|strong|span)\b[^>]*>)([^<]+)(</\2>)', seg):
        inner = m.group(3)
        if inner in neu and m.group(0) not in neu:
            neu = neu.replace(inner, m.group(1) + inner + m.group(4), 1)
    x['alt'], x['neu'] = seg, neu; fix += 1
json.dump(e, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('angepasst:', fix)
