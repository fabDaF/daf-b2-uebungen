// gr_umform_hinweise.js — Feld-Beschriftungen der Umformungs-Übung (Grammatik-Tab) pro Zeile korrigieren.
// Hintergrund (Frank, 2026-12-10): „behalten ist keine Präposition“ — die globalen GR_HINTS passten nicht auf jede Zeile.
// Fix: optionale Zeilen-Beschriftungen h1/h2 im GR_UMFORM-Objekt; JS nutzt it.h1||GR_HINTS[0].
// Aufruf: node scripts/gr_umform_hinweise.js FIXES.json   — FIXES: {datei: {"hints":[..]?, "rows": {idx: [h1,h2]}}}
const fs = require('fs');
const fixes = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const ALT = 'feld(it.a1, GR_HINTS[0]); txt(it.mid); feld(it.a2, GR_HINTS[1]);';
const NEU = 'feld(it.a1, it.h1 || GR_HINTS[0]); txt(it.mid); feld(it.a2, it.h2 || GR_HINTS[1]);';
for (const [f, fx] of Object.entries(fixes)) {
  let h = fs.readFileSync(f, 'utf8');
  if (h.includes(ALT)) h = h.replace(ALT, NEU);
  else if (!h.includes(NEU)) { console.log('JS-MUSTER FEHLT', f); continue; }
  if (fx.hints) h = h.replace(/var GR_HINTS = \[[^\]]*\];/, 'var GR_HINTS = ' + JSON.stringify(fx.hints) + ';');
  if (fx.rows) {
    const m = h.match(/var GR_UMFORM = (\[[\s\S]*?\]);(\s*\n)/);
    const U = eval(m[1]);
    for (const [i, [h1, h2]] of Object.entries(fx.rows)) { U[+i].h1 = h1; U[+i].h2 = h2; }
    h = h.replace(m[0], 'var GR_UMFORM = ' + JSON.stringify(U, null, 1) + ';' + m[2]);
  }
  fs.writeFileSync(f, h); console.log('ok', f.split('/').pop());
}
