#!/usr/bin/env python3
"""nav_reparatur.py — repariert Lektionen, in denen Nav-Buttons auf falsche/leere Bereiche zeigen
(Ursache: Sprech-Trainer-Rollout hängte „sec-sprechen“ an, die Lektion schaltet aber per ID 'sec-'+n).
Fügt einen Block FB-NAV-FIX ein: Klick auf den n-ten Nav-Button zeigt genau den Bereich MAP[n]
(Capture-Phase, alte Handler laufen nicht mehr); showSection(n) wird ebenfalls umgeleitet.
Aufruf: python3 scripts/nav_reparatur.py MAP.json [BASIS]   (MAP: {datei: [section-id je Nav-Button]})"""
import json, sys, re, os
M = json.load(open(sys.argv[1])); B = sys.argv[2] if len(sys.argv) > 2 else '.'
JS = '''<script id="fb-nav-fix">/* FB-NAV-FIX v1 */
(function(){
var MAP=__MAP__;
var NAVSEL=document.querySelector('.nav-btn')?'.nav-btn':'.tab-btn';
function top(){return Array.prototype.filter.call(document.querySelectorAll('.section,.tab-content'),function(s){return !s.parentElement.closest('.section,.tab-content');});}
function zeige(n){
  var ziel=document.getElementById(MAP[n]); if(!ziel) return;
  top().forEach(function(s){s.classList.remove('active','aktiv'); s.style.display='';});
  ziel.classList.add('active','aktiv'); ziel.style.display='block';
  Array.prototype.forEach.call(document.querySelectorAll(NAVSEL),function(b,i){b.classList.toggle('active',i===n); b.classList.toggle('aktiv',i===n);});
  try{ window.scrollTo({top:0,behavior:'instant'}); }catch(e){}
}
window.showSection=function(n){ if(typeof n==='number'&&MAP[n]) zeige(n); };
if(!document.querySelector('.nav-btn')) window.showTab=function(n){ if(typeof n==='number'&&MAP[n]) zeige(n); };
document.addEventListener('click',function(e){
  var b=e.target.closest&&e.target.closest('.nav-btn,.tab-btn'); if(!b) return;
  var i=Array.prototype.indexOf.call(document.querySelectorAll(NAVSEL),b); if(i<0||!MAP[i]) return;
  e.stopImmediatePropagation(); e.preventDefault(); zeige(i);
},true);
})();
</script>'''
for f, mp in M.items():
    p = os.path.join(B, f); h = open(p, encoding='utf-8').read()
    h = re.sub(r'<script id="fb-nav-fix">.*?</script>\n?', '', h, flags=re.S)
    i = h.rindex('</body>'); h = h[:i] + JS.replace('__MAP__', json.dumps(mp)) + '\n' + h[i:]
    open(p, 'w', encoding='utf-8').write(h); print('ok', f)
