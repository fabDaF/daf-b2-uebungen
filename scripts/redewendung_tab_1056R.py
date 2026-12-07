#!/usr/bin/env python3
"""Fügt den Tab „💬 Redewendungen“ in DE_B1_1056R ein (idempotent über Marker)."""
import base64, json, re, sys

pfad = sys.argv[1]
jpfad = sys.argv[2]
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

NRS = [82, 37, 24, 22]
DATA = {n: {k: D[n][k] for k in ('grundform', 'bedeutung', 'bild', 'register_text', 'hinweis', 'beispiel')} for n in NRS}

SECTION = '''
    <!-- REDEWENDUNGEN-TAB v1 -->
    <div class="section" id="sec-redewendungen">
  <img class="tab-banner" src="''' + BANNER + '''" alt="Sprechblasen über einem Dorf">
        <div class="tab-content">
            <div class="section-title">💬 Redewendungen</div>

            <div class="rw-sticky">
                <div class="rw-sticky-titel">Aus dem Lesetext</div>
                <p>Stefan: „Deshalb hat mein Bruder Florian dem Dorf <b class="rw-hl">den Rücken gekehrt</b>.“</p>
                <p>Klaus: „… man passt aufeinander auf, man <b class="rw-hl">greift</b> sich gegenseitig <b class="rw-hl">unter die Arme</b>.“</p>
            </div>

            <div class="rw-block">
                <h3 class="rw-h">1 · Was bedeutet das?</h3>
                <p class="rw-anl">Wählen Sie die Bedeutung. Danach sehen Sie das Bild hinter der Redewendung. Die Nummern 3 und 4 kennen Sie aus anderen Lektionen.</p>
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
                    <li>Wem haben Sie schon einmal <b>unter die Arme gegriffen</b> – oder wer Ihnen?</li>
                    <li>Kennen Sie jemanden, der seiner Heimat <b>den Rücken gekehrt</b> hat? Warum?</li>
                    <li>Was ist in Ihrem Land <b>gang und gäbe</b>, in Deutschland aber nicht?</li>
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
var MC=[
 {nr:82,frage:'Florian hat dem Dorf <b>den Rücken gekehrt</b>. Das heißt:',opts:['Er hat das Dorf verlassen und ist weggegangen.','Er hat sich umgedreht, um das Dorf anzusehen.','Er hat das Dorf heimlich beobachtet.'],ok:0},
 {nr:37,frage:'Im Dorf <b>greift</b> man sich gegenseitig <b>unter die Arme</b>. Das heißt:',opts:['Man hält sich fest, damit niemand wegläuft.','Man hilft sich gegenseitig.','Man umarmt sich zur Begrüßung.'],ok:1},
 {nr:24,frage:'Auf dem Land ist es <b>gang und gäbe</b>, die Nachbarn zu grüßen. Das heißt:',opts:['Es ist selten.','Es ist üblich und ganz normal.','Es ist verboten.'],ok:1},
 {nr:22,frage:'Mit dem kleinen Gehalt <b>kommt</b> er kaum <b>über die Runden</b>. Das heißt:',opts:['Er hat gerade so genug Geld zum Leben.','Er macht nach der Arbeit Sport.','Er hat viele Freunde.'],ok:0}
];
var WB=[
 {s:'Karim kehrte Stefan den Rücken und ging zur Tür.',ok:'wörtlich',why:'Karim dreht sich wirklich um.'},
 {s:'Viele junge Leute kehren ihrem Dorf den Rücken.',ok:'bildlich',why:'Sie ziehen weg – niemand dreht sich um.'},
 {s:'Der Sanitäter griff dem Verletzten unter die Arme und hob ihn hoch.',ok:'wörtlich',why:'Die Hände sind wirklich unter den Armen.'},
 {s:'Die Stadt greift den Vereinen finanziell unter die Arme.',ok:'bildlich',why:'Die Stadt hilft mit Geld.'}
];
var KERN=[
 {a:'Nach dem Streit hat sie der Firma den ',l:'Rücken',b:' gekehrt.'},
 {a:'Meine Eltern haben mir beim Umzug unter die ',l:'Arme',b:' gegriffen.'},
 {a:'Kannst du mir heute ein bisschen unter die Arme ',l:'greifen',b:'?'},
 {a:'Mit 900 Euro im Monat kommt man in München kaum über die ',l:'Runden',b:'.'},
 {a:'Auf dem Land ist es gang und ',l:'gäbe',b:', dass man sich kennt.'},
 {a:'Immer mehr Menschen kehren der Großstadt den Rücken und ziehen aufs ',l:'Land',b:'.'}
];
var SIT=[
 {s:'Mein Gehalt ist klein, aber es reicht gerade so bis zum Monatsende.',ok:22},
 {s:'Als mein Kollege krank war, habe ich zwei Wochen lang seine Arbeit mitgemacht.',ok:37},
 {s:'Nach zwanzig Jahren hat sie ihre Heimatstadt verlassen. Jetzt lebt sie in Hamburg.',ok:82},
 {s:'In unserer Firma duzen sich alle, auch die Chefin. Das ist bei uns völlig normal.',ok:24}
];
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
var sit=document.getElementById('rw-sit'),reihe=[82,37,24,22];
SIT.forEach(function(q,i){var it=el('div','rw-item');it.appendChild(el('div','rw-frage',(i+1)+'. '+esc(q.s)));knopfgruppe(it,reihe.map(function(n){return RW[n].grundform;}),reihe.indexOf(q.ok));sit.appendChild(it);});
})();
</script>'''.replace('__DATA__', json.dumps({str(k): v for k, v in DATA.items()}, ensure_ascii=False).replace('</', '<\\/'))

# 1. Section vor dem Schreib-Tab
m = re.search(r'\n[ \t]*<div class="section" id="sec-schreib">', h)
assert m, 'sec-schreib nicht gefunden'
h = h[:m.start()] + SECTION + h[m.start():]
# 2. Nav-Button vor Schreiben, Schreiben-Index +1
alt_nav = '<div class="nav-btn schreib-last" onclick="showSection(8)">'
assert h.count(alt_nav) == 1
h = h.replace(alt_nav, '<div class="nav-btn" onclick="showSection(8)"><span class="nav-emoji">💬</span><span class="nav-label">Redewendungen</span></div>\n    <div class="nav-btn schreib-last" onclick="showSection(9)">')
# 3. CSS + JS
i = h.index('</head>'); h = h[:i] + CSS + '\n' + h[i:]
i = h.rindex('</body>'); h = h[:i] + JS + '\n' + h[i:]
open(pfad, 'w', encoding='utf-8').write(h)
# Kontrolle Reihenfolge
secs = re.findall(r'<div class="section[^"]*" id="([^"]+)"', h)
print('Sektionen:', secs)
print('Redewendungen-Index:', secs.index('sec-redewendungen'), '· Schreiben-Index:', secs.index('sec-schreib'))
