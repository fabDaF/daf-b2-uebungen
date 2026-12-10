#!/usr/bin/env python3
"""Fügt den Übungstab „💬 Redewendungen“ in eine Lektion ein (generische Fassung von redewendung_tab_1056R.py).
Aufruf: python3 scripts/redewendung_tab.py LEKTION.html daf-materialien/Redewendungen/redewendungen.json KONFIG.py NACH_SECTION_ID
KONFIG.py: NRS, STICKY_TITEL, STICKY (Liste HTML-Zeilen), MC [{nr,frage,opts,ok}], WB [{s,ok,why}], KERN [{a,l,b}], SIT [{s,ok}], SIT_REIHE, JETZT (Liste HTML), MC_ANL
Der Tab wird direkt nach der Section NACH_SECTION_ID eingefügt; alle Nav-Indizes werden neu durchnummeriert."""
import base64, json, re, sys

pfad = sys.argv[1]
jpfad = sys.argv[2]
import importlib.util
_sp=importlib.util.spec_from_file_location('k',sys.argv[3]); K=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(K)
NACH=sys.argv[4]
h = open(pfad, encoding='utf-8').read()
D = {r['nr']: r for r in json.load(open(jpfad, encoding='utf-8'))['redewendungen']}

if 'id="sec-redewendungen"' in h:
    sys.exit('Tab existiert schon')

SVG = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 200" role="img" aria-label="Sprechblasen über einem Dorf — Redewendungen">
<rect width="1200" height="200" fill="#E6F7F5"/>
<path d="M0,150 C200,132 420,166 640,150 C860,134 1030,164 1200,150 V200 H0 Z" fill="#0F766E"/>
<g fill="#115E59"><rect x="140" y="104" width="70" height="48" rx="3"/><path d="M132,106 L175,72 L218,106 Z"/>
<rect x="250" y="116" width="54" height="36" rx="3"/><path d="M244,118 L277,92 L310,118 Z"/>
<rect x="330" y="96" width="16" height="56"/><path d="M322,100 L338,60 L354,100 Z"/></g>
<g><rect x="520" y="30" width="230" height="80" rx="22" fill="#ffffff" stroke="#0D9488" stroke-width="5"/>
<path d="M580,108 L566,138 L612,108 Z" fill="#ffffff" stroke="#0D9488" stroke-width="5" stroke-linejoin="round"/>
<path d="M556,70 q16,-14 32,0 t32,0 t32,0 t32,0 t32,0" fill="none" stroke="#0D9488" stroke-width="6" stroke-linecap="round"/></g>
<g><rect x="800" y="58" width="170" height="64" rx="20" fill="#CCFBF1" stroke="#14B8A6" stroke-width="4"/>
<path d="M930,120 L948,146 L912,120 Z" fill="#CCFBF1" stroke="#14B8A6" stroke-width="4" stroke-linejoin="round"/>
<circle cx="850" cy="90" r="7" fill="#0F766E"/><circle cx="885" cy="90" r="7" fill="#0F766E"/><circle cx="920" cy="90" r="7" fill="#0F766E"/></g>
<circle cx="1080" cy="52" r="26" fill="#FDE68A"/>
</svg>'''
BANNER = 'data:image/svg+xml;base64,' + base64.b64encode(SVG.encode()).decode()

NRS = K.NRS
DATA = {n: {k: D[n][k] for k in ('grundform', 'bedeutung', 'bild', 'register_text', 'hinweis', 'beispiel')} for n in NRS}

SECTION = '''
    <!-- REDEWENDUNGEN-TAB v1 -->
    <div class="section" id="sec-redewendungen">
  <img class="tab-banner" src="''' + BANNER + '''" alt="Sprechblasen über einem Dorf">
        <div class="tab-content">
            <div class="section-title">💬 Redewendungen</div>

            <div class="rw-sticky">
                <div class="rw-sticky-titel">''' + K.STICKY_TITEL + '''</div>
                ''' + '\n                '.join(K.STICKY) + '''
            </div>

            <div class="rw-block">
                <h3 class="rw-h">1 · Was bedeutet das?</h3>
                <p class="rw-anl">''' + K.MC_ANL + '''</p>
                <div id="rw-mc"></div>
            </div>

            <div class="rw-block">
                <h3 class="rw-h">2 · Wörtlich oder bildlich?</h3>
                <p class="rw-anl">Viele Redewendungen gibt es auch wörtlich. Was ist hier gemeint?</p>
                <div id="rw-wb"></div>
            </div>

            <div class="rw-block">
                <h3 class="rw-h">3 · Der feste Kern</h3>
                <p class="rw-anl">In einer Redewendung darf man die Wörter nicht austauschen. Ergänzen Sie das fehlende Wort.</p>
                <div id="rw-kern"></div>
            </div>

            <div class="rw-block">
                <h3 class="rw-h">4 · Welche Redewendung passt?</h3>
                <p class="rw-anl">Lesen Sie die Situation und wählen Sie die passende Redewendung.</p>
                <div id="rw-sit"></div>
            </div>

            <div class="rw-block rw-fazit">
                <h3 class="rw-h">5 · Jetzt Sie</h3>
                <p class="rw-anl">Sprechen Sie laut, in zwei oder drei Sätzen:</p>
                <ul class="rw-liste">
                    ''' + '\n                    '.join('<li>'+x+'</li>' for x in K.JETZT) + '''
                </ul>
            </div>
        </div>
    </div>
    <!-- /REDEWENDUNGEN-TAB -->
'''

CSS = '''<style id="rw-tab-css">/* REDEWENDUNGEN-TAB v1 */
#sec-redewendungen .rw-sticky{position:sticky;top:0;z-index:5;background:var(--bg-f8f9ff,#f8f9ff);border-left:4px solid #0d9488;border-radius:10px;padding:10px 16px;margin:0 0 18px;box-shadow:0 2px 8px rgba(0,0,0,.08);font-family:Georgia,'Times New Roman',serif}
#sec-redewendungen .rw-sticky p{margin:.3em 0;line-height:1.6}
#sec-redewendungen .rw-sticky-titel{font-family:system-ui,-apple-system,sans-serif;font-size:.78rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase;color:#0f766e}
#sec-redewendungen .rw-hl{font-weight:inherit;background:#bdeedb;color:#0b4d3c;padding:1px 4px;border-radius:4px}html[data-theme="dark"] #sec-redewendungen .rw-hl{background:#145444;color:#c9f5e4}@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) #sec-redewendungen .rw-hl{background:#145444;color:#c9f5e4}}
#sec-redewendungen .rw-block{margin:0 0 26px}
#sec-redewendungen .rw-h{font-size:1.08rem;color:#0f766e;margin:0 0 4px}
#sec-redewendungen .rw-anl{margin:0 0 12px;opacity:.85}
#sec-redewendungen .rw-item{border:1px solid rgba(127,127,127,.25);border-radius:10px;padding:12px 14px;margin:0 0 10px}
#sec-redewendungen .rw-frage{font-family:Georgia,'Times New Roman',serif;font-size:1.02rem;line-height:1.6;margin:0 0 8px}
#sec-redewendungen .rw-opts{display:flex;flex-wrap:wrap;gap:8px}
#sec-redewendungen .rw-opt{border:2px solid rgba(127,127,127,.35);background:transparent;color:inherit;border-radius:20px;padding:7px 14px;font-size:.95rem;cursor:pointer;font-family:inherit}
#sec-redewendungen .rw-opt:hover{border-color:#0d9488}
#sec-redewendungen .rw-opt.correct{border-color:var(--bd-27ae60);background:var(--bg-e8f5e9);color:var(--tx-2e7d32);font-weight:700}
#sec-redewendungen .rw-opt.wrong{border-color:var(--bd-e74c3c);background:var(--bg-ffebee);color:var(--tx-c62828)}
#sec-redewendungen .rw-opt:disabled{cursor:default}
#sec-redewendungen .rw-karte{display:none;margin-top:10px;padding:10px 12px;border-radius:8px;background:rgba(13,148,136,.08);font-size:.93rem;line-height:1.5}
#sec-redewendungen .rw-karte.offen{display:block}
#sec-redewendungen .rw-karte b{color:#0f766e}
#sec-redewendungen .rw-warn{color:var(--tx-c62828)}
#sec-redewendungen .rw-kern{font-family:Georgia,'Times New Roman',serif;font-size:1.02rem;line-height:2;margin:0 0 6px}
#sec-redewendungen input.rw-inp{border:none;border-bottom:2px solid rgba(127,127,127,.6);background:transparent;color:inherit;font:inherit;text-align:center;padding:0 4px;outline:none}
#sec-redewendungen input.rw-inp.correct{border-bottom-color:var(--bd-27ae60);background:var(--bg-e8f8f0);color:var(--tx-27ae60);font-weight:700}
#sec-redewendungen input.rw-inp.wrong{border-bottom-color:var(--bd-e74c3c);background:var(--bg-fdeaea)}
#sec-redewendungen .rw-stand{font-size:.9rem;font-weight:600;color:#0f766e;margin-top:6px}
#sec-redewendungen .rw-liste{margin:0;padding-left:1.2em;line-height:1.8;font-family:Georgia,'Times New Roman',serif}
html[data-theme="dark"] #sec-redewendungen .rw-sticky{background:#22253a}
html[data-theme="dark"] #sec-redewendungen .rw-h,html[data-theme="dark"] #sec-redewendungen .rw-sticky-titel,html[data-theme="dark"] #sec-redewendungen .rw-karte b{color:#5eead4}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]) #sec-redewendungen .rw-sticky{background:#22253a}:root:not([data-theme="light"]) #sec-redewendungen .rw-h,:root:not([data-theme="light"]) #sec-redewendungen .rw-sticky-titel,:root:not([data-theme="light"]) #sec-redewendungen .rw-karte b{color:#5eead4}}
</style>'''

JS = r'''<script id="rw-tab-js">/* REDEWENDUNGEN-TAB v1 */
(function(){
var RW=__DATA__;
var MC=__MC__;
var WB=__WB__;
var KERN=__KERN__;
var SIT=__SIT__;
function el(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e;}
function esc(s){var d=document.createElement('div');d.textContent=s||'';return d.innerHTML;}
function karte(nr){var r=RW[nr],k=el('div','rw-karte');
 k.innerHTML='<b>'+esc(r.grundform)+'</b> – '+esc(r.bedeutung)+(r.bild?'<br>🖼️ '+esc(r.bild):'')+'<br>'+esc(r.register_text)+(r.hinweis?'<br><span class="rw-warn">⚠️ '+esc(r.hinweis)+'</span>':'')+'<br>✍️ <i>'+esc(r.beispiel)+'</i>';return k;}
function knopfgruppe(box,labels,okIdx,onOk){var o=el('div','rw-opts');labels.forEach(function(t,i){var b=el('button','rw-opt');b.type='button';b.textContent=t;
 b.addEventListener('click',function(){if(b.disabled)return;if(i===okIdx){b.classList.add('correct');o.querySelectorAll('button').forEach(function(x){x.disabled=true;});if(onOk)onOk();}else{b.classList.add('wrong');b.disabled=true;}});o.appendChild(b);});box.appendChild(o);}
var mc=document.getElementById('rw-mc');
MC.forEach(function(q,i){var it=el('div','rw-item');it.appendChild(el('div','rw-frage',(i+1)+'. '+q.frage));var k=karte(q.nr);knopfgruppe(it,q.opts,q.ok,function(){k.classList.add('offen');});it.appendChild(k);mc.appendChild(it);});
var wb=document.getElementById('rw-wb');
WB.forEach(function(q,i){var it=el('div','rw-item');it.appendChild(el('div','rw-frage',(i+1)+'. '+esc(q.s)));var w=el('div','rw-karte');w.textContent='💡 '+q.why;knopfgruppe(it,['wörtlich','bildlich'],q.ok==='wörtlich'?0:1,function(){w.classList.add('offen');});it.appendChild(w);wb.appendChild(it);});
var kern=document.getElementById('rw-kern'),stand=el('div','rw-stand');
function norm(s){return s.trim();}
function zaehle(){var n=kern.querySelectorAll('input.rw-inp.correct').length;stand.textContent=n+' von '+KERN.length+' richtig'+(n===KERN.length?' 🎉':'');}
KERN.forEach(function(q,i){var p=el('div','rw-kern');p.appendChild(document.createTextNode((i+1)+'. '+q.a));var inp=el('input','rw-inp');inp.type='text';inp.autocomplete='off';inp.spellcheck=false;inp.setAttribute('autocapitalize','off');inp.size=Math.max(6,q.l.length+2);inp.setAttribute('aria-label','Lücke '+(i+1));
 inp.addEventListener('input',function(){var v=norm(inp.value),z=norm(q.l);inp.classList.remove('correct','wrong');if(!v){zaehle();return;}if(v===z)inp.classList.add('correct');else if(z.indexOf(v)!==0)inp.classList.add('wrong');zaehle();});
 p.appendChild(inp);p.appendChild(document.createTextNode(q.b));kern.appendChild(p);});
kern.appendChild(stand);zaehle();
var sit=document.getElementById('rw-sit'),reihe=__REIHE__;
SIT.forEach(function(q,i){var it=el('div','rw-item');it.appendChild(el('div','rw-frage',(i+1)+'. '+esc(q.s)));knopfgruppe(it,reihe.map(function(n){return RW[n].grundform;}),reihe.indexOf(q.ok));sit.appendChild(it);});
})();
</script>'''.replace('__DATA__', json.dumps({str(k): v for k, v in DATA.items()}, ensure_ascii=False).replace('</', '<\\/')).replace('__MC__', json.dumps(K.MC, ensure_ascii=False)).replace('__WB__', json.dumps(K.WB, ensure_ascii=False)).replace('__KERN__', json.dumps(K.KERN, ensure_ascii=False)).replace('__SIT__', json.dumps(K.SIT, ensure_ascii=False)).replace('__REIHE__', json.dumps(K.SIT_REIHE))

# 1. Section direkt nach NACH einfügen (Tag-Balancer)
m = re.search(r'<div class="section[^"]*" id="%s"' % re.escape(NACH), h); assert m, NACH
tiefe = 0
for mm in re.finditer(r'<(/?)div\b', h[m.start():]):
    tiefe += -1 if mm.group(1) else 1
    if tiefe == 0: ende = h.index(">", m.start() + mm.end()) + 1; break
idx = len(re.findall(r'<div class="section[^"]*" id="', h[:m.start()]))  # DOM-Index von NACH
h = h[:ende] + SECTION + h[ende:]
# 2. Nav-Button nach dem Button von NACH, dann alle onclick-Indizes neu durchnummerieren
btns = list(re.finditer(r'<div class="nav-btn[^"]*" onclick="showSection\(\d+\)">.*?</div>', h, re.S))
ziel = btns[idx]
h = h[:ziel.end()] + '\n    <div class="nav-btn" onclick="showSection(0)"><span class="nav-emoji">💬</span><span class="nav-label">Redewendungen</span></div>' + h[ziel.end():]
zaehler = iter(range(1000))
h = re.sub(r'(<div class="nav-btn[^"]*" onclick="showSection\()\d+(\)">)', lambda mm: mm.group(1) + str(next(zaehler)) + mm.group(2), h)
# 3. CSS + JS
# Satzspiegel: Vorlagen ohne eigenes .tab-content-Padding (z. B. Rotstift-Vorlage mit .sec-inner)
# bekommen denselben Innenabstand wie die übrigen Tabs (Frank, 2026-12-10).
css = CSS
if not re.search(r'\.tab-content\s*\{[^}]*padding', h):
    m = re.search(r'\.sec-inner\s*\{[^}]*padding\s*:\s*([^;}]+)', h)
    pad = m.group(1).strip() if m else '24px'
    css = css.replace('/* REDEWENDUNGEN-TAB v1 */', '/* REDEWENDUNGEN-TAB v1 */\n#sec-redewendungen>.tab-content{padding:%s}' % pad)
i = h.index('</head>'); h = h[:i] + css + '\n' + h[i:]
i = h.rindex('</body>'); h = h[:i] + JS + '\n' + h[i:]
open(pfad, 'w', encoding='utf-8').write(h)
# Kontrolle Reihenfolge
secs = re.findall(r'<div class="section[^"]*" id="([^"]+)"', h)
print('Sektionen:', secs)
print('Redewendungen-Index:', secs.index('sec-redewendungen'))
