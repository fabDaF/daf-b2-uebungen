#!/usr/bin/env python3
"""
lektion_aus_vorlage.py — Neubau einer Textarbeit-Lektion (daf-textarbeit) aus einer
GEPRÜFTEN Vorlage-Lektion. Engine, CSS, Dunkelmodus, Wortbank, Satzbau-Gerüst,
Sprech-Trainer und Schreibwerkstatt werden 1:1 aus der Vorlage übernommen; ersetzt
werden NUR Inhalte und Daten. Dadurch laufen die Gates in der Regel auf Anhieb durch.

Erprobt am 2026-12-02 (Kulturkampf B1/B2/C1, Vorlage DE_B2_FASTEN01X-spartaner-und-fasten.html).

Aufruf:
  python3 scripts/lektion_aus_vorlage.py VORLAGE.html INHALT.py BILDER.json ZIEL.html

  VORLAGE.html  fertige, gate-grüne 10-Tab-Lektion (Vorentlastung, Lesetext, Grammatik,
                Genus, Lückentext, Verständnis, Satzbau, Wortschatz, Sprechen, Schreibwerkstatt)
  INHALT.py     Inhaltsdatei (Muster: scripts/lektion_inhalte/beispiel_kulturkampf_b1.py)
  BILDER.json   {schlüssel: "data:image/jpeg;base64,…"} — Banner per Skill pexels-bild-check
                (Base64, nie Hotlinks); Schlüssel werden in INHALT.BANNERS referenziert
  ZIEL.html     neue Lektionsdatei

Danach IMMER (Reihenfolge):
  node scripts/geruest_patch.js ZIEL.html --write   # Satzbau-Gerüst (SBGAP) neu berechnen
  python3 scripts/fix_nav.py ZIEL.html
  python3 scripts/check_all.py ZIEL.html            # alle blockierenden Gates grün?
  Live-Test im Browser (alle Tabs, Live-Feedback), Dashboard-Karte, safe-commit.sh

Inhaltsdatei — Pflichtfelder (siehe Beispiel):
  NIVEAU, CODE, TITLE_TAB, H1, SUBTITLE, EMOJI, QUELLE, BANNERS (je Foto-Banner der
  Vorlage ein (bildschlüssel, alt)), LESE_TITLE, LESETEXT_HTML ([[Wort]] = Vokabel-
  Hervorhebung), VORENTLASTUNG [(term, def)], GENUS [(wort, der|die|das|pl)],
  LUECKEN [10 Absätze, je genau eine {{Lösung}}], MC [(frage, [4 opts], idx)],
  SATZBAU [10 Sätze, Satzanfang klein außer Nomen], WORTSCHATZ [('n',en,art,de,plural)
  | ('p'|'a',en,de)], AUFGABEN [5 × (titel, frage)], GR_H2, GR_REGEL_HTML (gr-karte-
  Blöcke), GR_ZONEN [4 Spaltentitel], GR_KASTEN, GR_CHIPS [(text, gz-a..gz-d)],
  GR_HINTS [2], GR_UMFORM [8 × (vor, pre, a1, mid, a2, post[, h1, h2])] — h1/h2 = Feld-Beschriftung dieser Zeile, wenn GR_HINTS nicht passt (z. B. Verb statt Präposition) — beide Lücken müssen
  echte Grammatik prüfen, nie bloß ein Wort aus 'vor' abschreiben.
"""
import re, json, sys, html, importlib.util

def main(vorlage, inhalt, bilder, ziel):
    t = open(vorlage, encoding='utf-8').read()
    spec = importlib.util.spec_from_file_location('c', inhalt); c = importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
    imgs = json.load(open(bilder))
    J = lambda v: json.dumps(v, ensure_ascii=False, indent=1)

    def one(pat, s, flags=re.S):
        ms = list(re.finditer(pat, s, flags)); assert len(ms) == 1, ('Muster nicht eindeutig', pat[:70], len(ms)); return ms[0]
    def put(m, grp, new, s): return s[:m.start(grp)] + new + s[m.end(grp):]

    # Kopf
    t = put(one(r'<title>(.*?)</title>', t), 1, html.escape(c.TITLE_TAB), t)
    m = one(r'<div class="header">(.*?)\n</div>', t)
    head = m.group(1)
    head = re.sub(r'<h1>.*?</h1>', lambda _: '<h1>%s</h1>' % c.H1, head, count=1, flags=re.S)
    head = re.sub(r'<p>.*?</p>', lambda _: '<p>%s</p>' % c.SUBTITLE, head, count=1, flags=re.S)
    head = re.sub(r'<div class="big-emoji">.*?</div>', lambda _: '<div class="big-emoji">%s</div>' % c.EMOJI, head, count=1, flags=re.S)
    t = put(m, 1, head, t)

    # Foto-Banner (SVG-Banner der Vorlage bleiben); Hotlinks werden dabei ersetzt
    photos = list(re.finditer(r'<img class="tab-banner"[^>]*src="(?:https?://|data:image/(?:jpeg|jpg|png|webp))[^"]*"[^>]*>', t))
    assert len(photos) == len(c.BANNERS), ('Anzahl Foto-Banner Vorlage/Inhalt', len(photos), len(c.BANNERS))
    for m, (key, alt) in reversed(list(zip(photos, c.BANNERS))):
        t = t[:m.start()] + '<img class="tab-banner" src="%s" alt="%s">' % (imgs[key], html.escape(alt)) + t[m.end():]

    # Lesetext
    hl = lambda s: re.sub(r'\[\[(.+?)\]\]', r'<span class="vocab-hl" title="📖 Vokabel aus der Vorentlastung">\1</span>', s)
    t = put(one(r'<div class="section-title">📄 ([^<]*)</div>', t), 1, c.LESE_TITLE, t)
    m = one(r'<div class="lese-text" id="lesetext">\n(.*?)\n    </div>\n    <div class="story-source">([^<]*)</div>', t)
    t = t[:m.start(1)] + hl(c.LESETEXT_HTML) + t[m.end(1):m.start(2)] + c.QUELLE + t[m.end(2):]

    # Grammatik
    t = put(one(r'<div class="section" id="sec-gr">.*?<h2>(.*?)</h2>', t), 1, c.GR_H2, t)
    t = put(one(r'<div class="gr-regel">\n(.*?)\n    </div>\n    <div class="gr-bank"', t), 1, c.GR_REGEL_HTML, t)
    titles = re.findall(r'<div class="gr-col-title">[^<]*</div>', t); assert len(titles) == len(c.GR_ZONEN)
    for old, new in zip(titles, c.GR_ZONEN):
        t = t.replace(old, '<div class="gr-col-title">%s</div>' % new, 1)
    t = put(one(r'<div class="gr-kasten">([^<]*)</div>', t), 1, c.GR_KASTEN, t)

    # Lückentext (kanonisch: Story, genau 10 Lücken)
    story = '\n'.join('    <p>%s</p>' % re.sub(r'\{\{(.+?)\}\}', r'<input class="blank" data-answer="\1">', p) for p in c.LUECKEN)
    assert story.count('<input') == 10, 'Lückentext braucht genau 10 Lücken'
    t = put(one(r'<div id="lueckenContainer" class="luecken-story">\n(.*?)\n    </div>\n  </div>\n</div>', t), 1, story, t)

    # Daten
    def var(name, val, s):
        m = one(r'var %s = (.*?\n\]);' % name, s); return s[:m.start(1)] + val + s[m.end(1):]
    t = var('VORENTLASTUNG', J([{'term': a, 'def': b} for a, b in c.VORENTLASTUNG]), t)
    t = var('GENUS_DATA', J([{'word': w, 'cat': k} for w, k in c.GENUS]), t)
    t = var('MC_DATA', J([{'frage': q, 'opts': o, 'correct': k} for q, o, k in c.MC]), t)
    sb = []
    for s in c.SATZBAU:
        words = s[:-1].replace(',', ' ,').split(); sb.append({'parts': words, 'valid': [words], 'punct': s[-1]})
    t = var('satzbauData', J(sb), t)
    ws = []
    for i, e in enumerate(c.WORTSCHATZ, 1):
        ws.append({'id': i, 'type': 'n', 'en': e[1], 'artikel': e[2], 'de': e[3], 'plural': e[4]} if e[0] == 'n'
                  else {'id': i, 'type': e[0], 'en': e[1], 'de': e[2]})
    t = var('WORTSCHATZ', J(ws), t)
    t = var('AUFGABEN', J([{'nr': n + 1, 'titel': a, 'frage': b} for n, (a, b) in enumerate(c.AUFGABEN)]), t)
    t = var('GR_CHIPS', J([{'w': w, 'z': z} for w, z in c.GR_CHIPS]), t)
    t = put(one(r'var GR_HINTS = (\[[^\]]*\]);', t), 1, json.dumps(c.GR_HINTS, ensure_ascii=False), t)
    t = var('GR_UMFORM', J([dict(zip(['vor', 'pre', 'a1', 'mid', 'a2', 'post', 'h1', 'h2'], u)) for u in c.GR_UMFORM]), t)
    t = put(one(r"var SCHREIB_NIVEAU = '([^']*)';", t), 1, c.NIVEAU, t)
    t = put(one(r"var SCHREIB_CODE   = '([^']*)';", t), 1, c.CODE, t)
    sp = []
    for e in c.WORTSCHATZ:
        if e[0] == 'n': sp.append({'cue': e[1], 'luecke': '', 'ok': [e[3].lower()[:5] + '|' + e[2]], 'loesung': e[2] + ' ' + e[3]})
        else: sp.append({'cue': e[1], 'luecke': '', 'ok': [e[2].lower().replace('sich ', '')[:5]], 'loesung': e[2]})
    t = var('SP_DATA', J(sp), t)
    # Zitatblöcke im Lesetext (B2/C1-Originalton), dunkelmodusfest über Tokens
    if '.lese-text blockquote' not in t:
        t = t.replace('.lese-text .lead {', '.lese-text blockquote { border-left:4px solid var(--bd-667eea); background:var(--bg-f5f7ff); padding:10px 16px; margin:0 0 1em; border-radius:0 8px 8px 0; text-align:left; }\n.lese-text .lead {', 1)
    open(ziel, 'w', encoding='utf-8').write(t)
    print('ok', ziel, len(t), 'Bytes — jetzt geruest_patch.js, fix_nav.py, check_all.py')

if __name__ == '__main__':
    if len(sys.argv) != 5: sys.exit(__doc__)
    main(*sys.argv[1:])
