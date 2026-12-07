#!/usr/bin/env python3
"""Redewendung in einen fabDaF-Lesetext einbauen und markieren.

Einbauen (ersetzt genau einen Satz/Satzteil im HTML-Quelltext):
  python3 scripts/redewendung_einbauen.py DATEI.html \
      --alt "alter Text, exakt wie im Quelltext" \
      --neu "neuer Text mit {{90:sprangen}} jedem sofort {{90:ins Auge}}"

  {{NR:Text}} markiert einen Teil der Redewendung NR aus
  daf-materialien/Redewendungen/redewendungen.json. Getrennte Teile
  (Verbklammer) bekommen dieselbe NR.

Nur Baustein/Daten aktualisieren:   --nur-baustein
Prüfen (für daf-audit):             --pruefen

Der Baustein (CSS, Hinweis, JS, Daten) wird idempotent eingefügt:
mehrfaches Ausführen erzeugt keine Dubletten.
"""
import argparse, html, json, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
JSON_PFAD = os.path.normpath(os.path.join(HIER, '..', 'daf-materialien', 'Redewendungen', 'redewendungen.json'))
VERSION = 'v2'

CSS = """<style id="redewendung-css">/* REDEWENDUNG-BAUSTEIN %s */
.idiom{background:#bdeedb;color:#0b4d3c;border-radius:4px;padding:1px 4px;cursor:pointer;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.idiom.idiom-ende::after{content:" \\1F4AC";font-size:.72em;vertical-align:.3em}
.idiom.idiom-aktiv{background:#9fe1cb}
.idiom:focus-visible{outline:2px solid #1d9e75;outline-offset:2px}
.idiom-hint{font-family:system-ui,-apple-system,sans-serif;font-size:.88rem;color:#0b4d3c;background:#e8f8f1;border-left:4px solid #5dcaa5;border-radius:6px;padding:.55rem .9rem;margin:0 0 1rem}
.idiom-hint .idiom-probe{background:#bdeedb;color:#0b4d3c;border-radius:4px;padding:0 4px}
.idiom-pop{position:absolute;z-index:9999;max-width:340px;background:#fff;color:#1f2937;border:1px solid #5dcaa5;border-radius:10px;box-shadow:0 8px 24px rgba(0,0,0,.18);padding:.85rem 1rem;font-family:system-ui,-apple-system,sans-serif;font-size:.9rem;line-height:1.45;text-align:left;hyphens:none}
.idiom-pop h4{margin:0 0 .4rem;font-size:1rem;color:#0f6e56}
.idiom-pop p{margin:.3rem 0;text-indent:0}
.idiom-pop .lbl{font-weight:600}
.idiom-pop .warn{color:#b91c1c}
#wortschatzContainer .luecken-item.ws-rw{border-left-color:#5dcaa5!important;background:#e8f8f1!important}
.ws-item.ws-rw{border-left:4px solid #5dcaa5}
.ws-item.ws-rw:not(.correct):not(.wrong){background:#e8f8f1}
#wortschatzContainer .luecken-item.ws-rw>div:first-child{color:#0f6e56!important}
html[data-theme="dark"] .idiom{background:#145444;color:#c9f5e4}
html[data-theme="dark"] .idiom.idiom-aktiv{background:#1d6b56}
html[data-theme="dark"] .idiom-hint{background:#143533;color:#9fe1cb}
html[data-theme="dark"] .idiom-hint .idiom-probe{background:#145444;color:#c9f5e4}
html[data-theme="dark"] .idiom-pop{background:#2a2d45;color:#e5e7eb}
html[data-theme="dark"] .idiom-pop h4{color:#9fe1cb}
html[data-theme="dark"] #wortschatzContainer .luecken-item.ws-rw{background:#143533!important}
html[data-theme="dark"] .ws-item.ws-rw:not(.correct):not(.wrong){background:#143533}
html[data-theme="dark"] #wortschatzContainer .luecken-item.ws-rw>div:first-child{color:#9fe1cb!important}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) .idiom{background:#145444;color:#c9f5e4}:root:not([data-theme="light"]) .idiom.idiom-aktiv{background:#1d6b56}:root:not([data-theme="light"]) .idiom-hint{background:#143533;color:#9fe1cb}:root:not([data-theme="light"]) .idiom-hint .idiom-probe{background:#145444;color:#c9f5e4}:root:not([data-theme="light"]) .idiom-pop{background:#2a2d45;color:#e5e7eb}:root:not([data-theme="light"]) .idiom-pop h4{color:#9fe1cb}:root:not([data-theme="light"]) #wortschatzContainer .luecken-item.ws-rw{background:#143533!important}:root:not([data-theme="light"]) #wortschatzContainer .luecken-item.ws-rw>div:first-child{color:#9fe1cb!important}}
</style>""" % VERSION

HINWEIS = '<div class="idiom-hint" id="redewendung-hinweis"><span class="idiom-probe">So markiert</span> = Redewendung. Die Bedeutung ist hier nicht wörtlich. Tippen Sie darauf.</div>'

JS = r"""<script id="redewendung-js">/* REDEWENDUNG-BAUSTEIN %s */
(function(){
  var D={};try{JSON.parse(document.getElementById('redewendungen-daten').textContent).forEach(function(r){D[r.nr]=r;});}catch(e){}
  var pop=null,aktiv=null;
  function teile(nr){return document.querySelectorAll('.idiom[data-nr="'+nr+'"]');}
  function zu(){if(pop){pop.remove();pop=null;} if(aktiv){teile(aktiv).forEach(function(x){x.classList.remove('idiom-aktiv');});aktiv=null;}}
  function auf(el){
    var nr=el.getAttribute('data-nr'),r=D[nr]; if(!r) return;
    zu(); aktiv=nr; teile(nr).forEach(function(x){x.classList.add('idiom-aktiv');});
    pop=document.createElement('div'); pop.className='idiom-pop'; pop.setAttribute('role','dialog');
    var h=document.createElement('h4'); h.textContent='💬 '+r.grundform; pop.appendChild(h);
    function zeile(l,v,k){if(!v)return;var p=document.createElement('p');if(k)p.className=k;var b=document.createElement('span');b.className='lbl';b.textContent=l+' ';p.appendChild(b);p.appendChild(document.createTextNode(v));pop.appendChild(p);}
    zeile('Bedeutung:',r.bedeutung); zeile('Das Bild dahinter:',r.bild);
    zeile('Wo sagt man das?',r.register_text); zeile('⚠️',r.hinweis,'warn'); zeile('Beispiel:',r.beispiel);
    document.body.appendChild(pop);
    var q=el.getBoundingClientRect(),w=document.documentElement.clientWidth;
    pop.style.left=Math.max(8,Math.min(window.scrollX+q.left,window.scrollX+w-pop.offsetWidth-12))+'px';
    pop.style.top=(window.scrollY+q.bottom+8)+'px';
  }
  document.addEventListener('click',function(e){
    var el=e.target.closest?e.target.closest('.idiom'):null;
    if(el){e.stopPropagation(); if(aktiv===el.getAttribute('data-nr')){zu();}else{auf(el);} return;}
    if(pop&&!pop.contains(e.target)) zu();
  });
  document.addEventListener('keydown',function(e){
    if(e.key==='Escape'){zu();return;}
    var el=document.activeElement;
    if((e.key==='Enter'||e.key===' ')&&el&&el.classList&&el.classList.contains('idiom')){e.preventDefault();auf(el);}
  });
  window.addEventListener('resize',zu);
  function wsMark(){document.querySelectorAll('#wortschatzContainer .luecken-item, .ws-item').forEach(function(r){var f=r.firstElementChild;if(f&&f.textContent.indexOf('\uD83D\uDCAC')!==-1)r.classList.add('ws-rw');});}
  wsMark();if(window.MutationObserver)new MutationObserver(function(){wsMark();}).observe(document.body,{childList:true,subtree:true});
})();
</script>""" % VERSION

MARK = re.compile(r'\{\{(\d+):([^{}]+)\}\}')


def lade_daten():
    with open(JSON_PFAD, encoding='utf-8') as f:
        return {r['nr']: r for r in json.load(f)['redewendungen']}


def span(nr, text, ende):
    k = 'idiom idiom-ende' if ende else 'idiom'
    return '<span class="%s" data-nr="%d" tabindex="0" role="button">%s</span>' % (k, nr, text)


def markiere(neu, daten):
    treffer = list(MARK.finditer(neu))
    if not treffer:
        sys.exit('❌ --neu enthält keine {{NR:Text}}-Markierung')
    letzte = {}
    for m in treffer:
        nr = int(m.group(1))
        if nr not in daten:
            sys.exit('❌ Nr. %d steht nicht in redewendungen.json' % nr)
        letzte[nr] = m.start()
    def ersatz(m):
        nr = int(m.group(1))
        return span(nr, m.group(2), m.start() == letzte[nr])
    return MARK.sub(ersatz, neu), sorted(letzte)


def lesetext_start(h):
    m = re.search(r'<div class="(story-text|lese-text)[^"]*"', h)
    if not m:
        sys.exit('❌ Kein .story-text / .lese-text gefunden')
    return m.start()


def baustein(h, daten):
    # alte Fassung entfernen (idempotent)
    h = re.sub(r'<style id="redewendung-css">.*?</style>', '', h, flags=re.S)
    h = re.sub(r'<script id="redewendung-js">.*?</script>\s*', '', h, flags=re.S)
    h = re.sub(r'<script id="redewendungen-daten" type="application/json">.*?</script>\s*', '', h, flags=re.S)
    h = re.sub(r'<div class="idiom-hint" id="redewendung-hinweis">.*?</div>\s*', '', h, flags=re.S)
    nrs = sorted({int(n) for n in re.findall(r'class="idiom[^"]*" data-nr="(\d+)"', h)})
    h, _ = training(h, nrs, daten)
    if not nrs:
        return h, nrs
    i = h.index('</head>'); h = h[:i] + CSS + '\n' + h[i:]
    s = lesetext_start(h); h = h[:s] + HINWEIS + '\n            ' + h[s:]
    felder = ('nr', 'grundform', 'bedeutung', 'bild', 'register_text', 'hinweis', 'beispiel')
    eintraege = [{k: daten[n][k] for k in felder} for n in nrs]
    block = '<script id="redewendungen-daten" type="application/json">%s</script>\n' % json.dumps(eintraege, ensure_ascii=False).replace('</', '<\\/')
    i = h.rindex('</body>'); h = h[:i] + block + JS + '\n' + h[i:]
    return h, nrs


RW_MARK = '/*RW*/'
WS_NAMEN = ('WORTSCHATZ', 'WS_DATA', 'WORT_DATA', 'vocabData', 'wsData')


def array_bereich(h, name):
    m = re.search(r'(?:var|const|let)\s+%s\s*=\s*\[' % name, h)
    if not m:
        return None
    i, tiefe, instr = m.end(), 1, None
    while i < len(h):
        c = h[i]
        if instr:
            if c == '\\': i += 2; continue
            if c == instr: instr = None
        elif c in '"\'': instr = c
        elif c == '[': tiefe += 1
        elif c == ']':
            tiefe -= 1
            if tiefe == 0:
                return m.end(), i
        i += 1
    return None


def training(h, nrs, daten):
    """Redewendungen ins Vokabeltraining (WORTSCHATZ) und in den Sprech-Trainer (SP_DATA) eintragen."""
    gemeldet = []
    ws = next((n for n in WS_NAMEN if array_bereich(h, n)), None)
    for name in ([ws] if ws else []) + ['SP_DATA']:
        b = array_bereich(h, name)
        if not b:
            continue
        a, e = b
        inhalt = '\n'.join(z for z in h[a:e].split('\n') if RW_MARK not in z).rstrip()
        neu = []
        for n in nrs:
            r = daten[n]
            if not r.get('kern'):
                continue
            if name == 'wsData':
                eintrag = {'q': '\U0001F4AC ' + r['bedeutung'] + ':', 'a': r['kern']}
            elif name != 'SP_DATA':
                eintrag = {'id': 'rw%d' % n, 'type': 'p', 'en': '\U0001F4AC ' + r['en'], 'de': r['kern'], 'plural': ''}
            else:
                eintrag = {'cue': '\U0001F4AC ' + r['en'], 'luecke': '', 'ok': r['sprech_ok'], 'loesung': r['kern'] + ' (' + r['bedeutung'] + ')'}
            neu.append(' ,' + json.dumps(eintrag, ensure_ascii=False) + ' ' + RW_MARK)
        if not inhalt.strip():
            neu = [z.replace(' ,', ' ', 1) for z in neu[:1]] + neu[1:]
        h = h[:a] + inhalt + ('\n' + '\n'.join(neu) + '\n' if neu else '\n') + h[e:]
        if neu: gemeldet.append(name)
    return h, gemeldet


def lesetext_info(h):
    s = lesetext_start(h)
    tiefe, i, ende = 0, s, len(h)
    for m in re.finditer(r'<(/?)div\b', h[s:]):
        tiefe += -1 if m.group(1) else 1
        if tiefe == 0:
            ende = s + m.end(); break
    teil = h[s:ende]
    text = html.unescape(re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', teil, flags=re.S))
    woerter = len(re.findall(r'[A-Za-zÄÖÜäöüß]+', text))
    absaetze = re.findall(r'<p\b.*?</p>', teil, flags=re.S)
    return woerter, absaetze


def pruefen(pfad, daten):
    h = open(pfad, encoding='utf-8').read()
    nrs = sorted({int(n) for n in re.findall(r'class="idiom[^"]*" data-nr="(\d+)"', h)})
    fehler, warn = [], []
    woerter, absaetze = lesetext_info(h)
    if not nrs:
        (warn if woerter < 250 else fehler).append('keine Redewendung im Lesetext (%d Wörter)' % woerter)
    else:
        for tag, n in (('redewendung-css', 1), ('redewendung-js', 1), ('redewendungen-daten', 1), ('redewendung-hinweis', 1)):
            if h.count('id="%s"' % tag) != n:
                fehler.append('Baustein-Teil %s fehlt oder doppelt' % tag)
        try:
            blk = re.search(r'<script id="redewendungen-daten" type="application/json">(.*?)</script>', h, re.S).group(1)
            im_block = sorted(r['nr'] for r in json.loads(blk.replace('<\\/', '</')))
            if im_block != nrs:
                fehler.append('Datenblock passt nicht zu den Markierungen (%s vs. %s)' % (im_block, nrs))
        except Exception as e:
            fehler.append('Datenblock unlesbar: %s' % e)
        for n in nrs:
            if n not in daten: fehler.append('Nr. %d nicht in redewendungen.json' % n)
            if h.count('data-nr="%d"' % n) and not re.search(r'class="idiom idiom-ende" data-nr="%d"' % n, h):
                fehler.append('Nr. %d ohne Endmarke (💬)' % n)
        ws = next((n for n in WS_NAMEN if array_bereich(h, n)), None)
        if not ws: warn.append('kein Vokabeltraining gefunden – Redewendungen fehlen dort')
        if not array_bereich(h, 'SP_DATA'): warn.append('kein Sprech-Trainer gefunden – Redewendungen fehlen dort')
        for name in ([ws] if ws else []) + ['SP_DATA']:
            b = array_bereich(h, name)
            if b:
                n_rw = h[b[0]:b[1]].count(RW_MARK)
                if n_rw != len(nrs):
                    fehler.append('%s enthält %d statt %d Redewendungen' % (name, n_rw, len(nrs)))
        obergrenze = max(1, round(woerter / 275))
        if len(nrs) > obergrenze:
            warn.append('%d Redewendungen bei %d Wörtern (Richtwert höchstens %d)' % (len(nrs), woerter, obergrenze))
        for a in absaetze:
            im = {int(n) for n in re.findall(r'data-nr="(\d+)"', a)}
            if len(im) > 1:
                warn.append('mehrere Redewendungen in einem Absatz: %s' % sorted(im))
    print('📄 %s — %d Wörter — Redewendungen: %s' % (os.path.basename(pfad), woerter,
          ', '.join('%d %s' % (n, daten.get(n, {}).get('grundform', '?')) for n in nrs) or '–'))
    for f in fehler: print('  ❌', f)
    for w in warn: print('  ⚠️ ', w)
    if not fehler and not warn: print('  ✅ in Ordnung')
    return 1 if fehler else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('datei', nargs='+')
    ap.add_argument('--alt'); ap.add_argument('--neu')
    ap.add_argument('--nur-baustein', action='store_true')
    ap.add_argument('--pruefen', action='store_true')
    a = ap.parse_args()
    daten = lade_daten()
    if a.pruefen:
        sys.exit(max(pruefen(p, daten) for p in a.datei))
    if len(a.datei) != 1:
        sys.exit('❌ Einbauen nur für genau eine Datei')
    pfad = a.datei[0]
    h = open(pfad, encoding='utf-8').read()
    if not a.nur_baustein:
        if not (a.alt and a.neu):
            sys.exit('❌ --alt und --neu angeben')
        n = h.count(a.alt)
        if n != 1:
            sys.exit('❌ --alt kommt %d-mal vor (muss genau 1-mal sein)' % n)
        neu, _ = markiere(a.neu, daten)
        h = h.replace(a.alt, neu)
    h, nrs = baustein(h, daten)
    open(pfad, 'w', encoding='utf-8').write(h)
    print('✅ gespeichert — Redewendungen in der Datei:', ', '.join(str(n) for n in nrs))
    sys.exit(pruefen(pfad, daten))


if __name__ == '__main__':
    main()
