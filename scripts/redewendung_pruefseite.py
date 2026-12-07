#!/usr/bin/env python3
"""Prüfseite für ein Redewendungs-Paket bauen.

  python3 scripts/redewendung_pruefseite.py daf-materialien/Redewendungen/pakete/paket-01-pruefdaten.json

Schreibt daneben paket-XX-pruefseite.html (eigenständig, ohne Netz).
"""
import json, os, re, sys

TPL = r'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITEL__</title>
<style>
body{margin:0;font-family:system-ui,-apple-system,sans-serif;background:linear-gradient(135deg,#667eea,#764ba2);min-height:100vh;color:#1f2937}
.wrap{max-width:980px;margin:24px auto;background:#fff;border-radius:16px;padding:24px 28px;box-shadow:0 10px 30px rgba(0,0,0,.2)}
h1{margin:0 0 4px;color:#4c51bf;font-size:1.5rem}.sub{color:#6b7280;margin:0 0 14px}
.bar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;position:sticky;top:0;background:#fff;padding:10px 0;z-index:2;border-bottom:1px solid #e5e7eb;margin-bottom:12px}
select,button{padding:7px 12px;border-radius:8px;border:1px solid #d1d5db;background:#f9fafb;font-size:.92rem;cursor:pointer}
button.primary{background:#0d9488;color:#fff;border-color:#0d9488}
.count{font-weight:600;color:#374151}
.card{border:1px solid #e5e7eb;border-radius:12px;padding:14px 16px;margin:0 0 14px}
.card.ja{border-left:6px solid #16a34a}.card.nein{border-left:6px solid #dc2626}.card.anders{border-left:6px solid #f59e0b}
.kopf{display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:8px}
.gf{font-weight:700;color:#0f766e}.datei{font-size:.8rem;color:#6b7280}
.bed{font-size:.85rem;color:#4b5563}
.lbl{font-size:.75rem;font-weight:700;letter-spacing:.04em;color:#6b7280;text-transform:uppercase;margin:8px 0 2px}
.txt{font-family:Georgia,serif;line-height:1.6;font-size:1rem}
.vorher{color:#6b7280}
.id{background:rgba(13,148,136,.14);text-decoration:underline wavy #0d9488;text-underline-offset:4px;padding:0 2px;border-radius:3px}
.notiz{font-size:.85rem;margin-top:8px;padding:6px 10px;border-radius:8px;background:#f3f4f6}
.notiz.angepasst{background:#eff6ff;color:#1e3a8a}.notiz.zweifel{background:#fef3c7;color:#92400e;font-weight:600}
.vote{display:flex;gap:6px;margin-top:10px;flex-wrap:wrap}
.vote button.on.ja{background:#16a34a;color:#fff;border-color:#16a34a}
.vote button.on.nein{background:#dc2626;color:#fff;border-color:#dc2626}
.vote button.on.anders{background:#f59e0b;color:#fff;border-color:#f59e0b}
textarea{width:100%;min-height:70px;margin-top:8px;border:1px solid #d1d5db;border-radius:8px;padding:8px;font-family:Georgia,serif;font-size:.95rem;box-sizing:border-box}
#out{display:none;min-height:140px;font-family:ui-monospace,monospace;font-size:.85rem}
</style></head><body><div class="wrap">
<h1>💬 __TITEL__</h1>
<p class="sub">Pro Stelle: <b>✅ passt</b> · <b>❌ zurücknehmen</b> · <b>✏️ anders</b> (eigene Formulierung eintragen). Ihre Auswahl bleibt in diesem Browser gespeichert.</p>
<div class="bar"><select id="f"><option value="">alle</option><option value="offen">noch offen</option><option value="zweifel">Zweifel des Zweitprüfers</option><option value="angepasst">nach Zweitprüfung angepasst</option><option value="nein">❌</option><option value="anders">✏️</option></select>
<span class="count" id="c"></span><button class="primary" id="ex">Ergebnis kopieren</button></div>
<textarea id="out" readonly></textarea>
<div id="liste"></div></div>
<script>
var R=__DATA__,KEY='__KEY__',S={};
try{S=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){S={}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function esc(s){var d=document.createElement('div');d.textContent=s||'';return d.innerHTML}
function mark(s){return esc(s).replace(/⟦/g,'<span class="id">').replace(/⟧/g,'</span>')}
function render(){var f=document.getElementById('f').value,L=document.getElementById('liste'),n=0;L.innerHTML='';
R.forEach(function(r){var s=S[r.id]||{};
 if(f==='offen'&&s.v)return; if((f==='nein'||f==='anders')&&s.v!==f)return; if((f==='zweifel'||f==='angepasst')&&r.pruefer!==f)return;
 n++;var c=document.createElement('div');c.className='card '+(s.v||'');
 c.innerHTML='<div class="kopf"><div><span class="gf">'+r.id+'. '+esc(r.grundform)+'</span> <span class="bed">– '+esc(r.bedeutung)+'</span></div><div class="datei">'+esc(r.datei)+'</div></div>'+
 '<div class="lbl">Vorher</div><div class="txt vorher">'+esc(r.vorher)+'</div>'+
 '<div class="lbl">Nachher</div><div class="txt">'+mark(r.nachher)+'</div>'+
 (r.notiz?'<div class="notiz '+r.pruefer+'">'+esc(r.notiz)+'</div>':'')+
 '<div class="vote">'+[['ja','✅ passt'],['nein','❌ zurücknehmen'],['anders','✏️ anders']].map(function(k){return '<button class="'+k[0]+(s.v===k[0]?' on':'')+'" data-id="'+r.id+'" data-v="'+k[0]+'">'+k[1]+'</button>'}).join('')+'</div>'+
 (s.v==='anders'||s.v==='nein'?'<textarea data-id="'+r.id+'" placeholder="Ihre Formulierung oder Anmerkung …">'+esc(s.t||'')+'</textarea>':'');
 L.appendChild(c)});
var d=R.filter(function(r){return S[r.id]&&S[r.id].v}).length;document.getElementById('c').textContent=n+' angezeigt · '+d+'/'+R.length+' geprüft'}
document.getElementById('liste').addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var id=b.dataset.id,s=S[id]||{};s.v=s.v===b.dataset.v?'':b.dataset.v;S[id]=s;save();render()});
document.getElementById('liste').addEventListener('input',function(e){if(e.target.tagName!=='TEXTAREA')return;var id=e.target.dataset.id;S[id]=S[id]||{};S[id].t=e.target.value;save()});
document.getElementById('f').addEventListener('change',render);
document.getElementById('ex').addEventListener('click',function(){var o=document.getElementById('out'),z=['__TITEL__'];
R.forEach(function(r){var s=S[r.id]||{};if(s.v==='nein'||s.v==='anders')z.push(r.id+'. '+r.datei+' ('+r.grundform+'): '+(s.v==='nein'?'❌ zurücknehmen':'✏️ anders')+(s.t?' – '+s.t:''))});
z.push('Geprüft: '+R.filter(function(r){return S[r.id]&&S[r.id].v}).length+'/'+R.length+' · ✅ '+R.filter(function(r){return S[r.id]&&S[r.id].v==='ja'}).length);
o.value=z.join('\n');o.style.display='block';o.select();try{navigator.clipboard.writeText(o.value).catch(function(){})}catch(e){}});
render();
</script></body></html>'''


def main():
    pfad = sys.argv[1]
    daten = json.load(open(pfad, encoding='utf-8'))
    m = re.search(r'paket-(\d+)', os.path.basename(pfad))
    nr = m.group(1) if m else 'xx'
    titel = 'Redewendungen – Paket %s – Prüfung' % nr
    html = (TPL.replace('__TITEL__', titel).replace('__KEY__', 'fab-redewendungen-paket-' + nr)
            .replace('__DATA__', json.dumps(daten, ensure_ascii=False).replace('</', '<\\/')))
    ziel = os.path.join(os.path.dirname(pfad), 'paket-%s-pruefseite.html' % nr)
    open(ziel, 'w', encoding='utf-8').write(html)
    print('✅', ziel, '–', len(daten), 'Stellen')


if __name__ == '__main__':
    main()
