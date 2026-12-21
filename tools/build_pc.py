#!/usr/bin/env python3
"""Genera pc/index.html (versió per a ordinador i tele) a partir de index.html (versió mòbil).

Les cançons, les preguntes i les regles són les mateixes: només canvia el disseny,
els enllaços (obren l'app de Spotify de l'ordinador) i s'hi afegeixen dreceres de teclat.
Executeu-lo cada vegada que canvieu index.html:  python3 tools/build_pc.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "index.html").read_text(encoding="utf-8")


def rep(s, a, b, count=1):
    n = s.count(a)
    if n < 1 or (count and n != count):
        raise SystemExit(f"No trobo exactament {count} vegada(es): {a[:70]!r} (n={n})")
    return s.replace(a, b)


s = src
s = rep(s, "<title>Canta-la! El gran joc de la música en català</title>",
        "<title>Canta-la! El gran joc de la música en català · versió ordinador</title>")

# Enllaços: app de Spotify de l'ordinador en lloc de la web
s = rep(s, "`https://open.spotify.com/track/${q.slice(1)}`", "`spotify:track:${q.slice(1)}`")
s = rep(s, "`https://open.spotify.com/search/${encodeURIComponent(q)}`", "`spotify:search:${encodeURIComponent(q)}`")
s = rep(s, 'href="https://open.spotify.com/track/${SILENCE}"', 'href="spotify:track:${SILENCE}"')

# Textos de les instruccions
s = rep(s, "No ensenyeu la pantalla (Spotify hi mostra el títol!). ", "Spotify hi mostra el títol, per això ")
s = rep(s, "Compte: Spotify mostra el títol, no ensenyeu la pantalla!", "Spotify mostra el títol: abans, tothom es tapa els ulls.")
s = rep(s, "Torneu al joc (amb «◀ Safari»)",
        "tothom es tapa els ulls mentre s\\'obre, i qui presenta torna al joc amb Alt+Tab")

PC_CSS = r"""
<style id="pc">
/* ===== Versió ordinador / tele ===== */
:root{--z:1}
@media (min-width:1200px){:root{--z:1.15}}
@media (min-width:1500px){:root{--z:1.4}}
@media (min-width:2200px){:root{--z:1.9}}
body{padding:0 2vw 2vh}
.wrap{max-width:1500px}
.score,main,nav.rounds{zoom:var(--z)}
body.playing .hero,body.playing nav.rounds,body.playing .note{display:none}
body.playing .score{position:sticky;top:0;z-index:5}
.score .team{font-size:20px}
.score .team b{font-size:30px}
/* Ruleta a l'esquerra, joc a la dreta */
.emoplay:has(> .wheel){display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:40px;align-items:center;justify-items:center;text-align:center}
.emoplay:has(> .wheel) > .wheel{grid-column:1;grid-row:1 / span 6;width:min(100%,calc((100vh - 70px) / var(--z) - 230px));max-width:none}
body.playing .prog{display:flex;flex-wrap:wrap;align-items:baseline;column-gap:28px;row-gap:4px;margin:10px 0 12px}
body.playing .prog > span:first-child{font-size:34px}
body.playing .prog .newg{margin-left:auto}
body.playing .emoplay{padding-top:20px;padding-bottom:20px}
.emoplay .acts button,.emoplay .acts a,.emoplay a.ansgo,.emoplay .qopts button{font-size:24px;min-height:64px;padding-left:28px;padding-right:28px}
.emoplay:has(> .wheel) > :not(.wheel){grid-column:2}
.emoplay .landed{font-size:44px;padding:14px 28px}
.emoplay .bigbtn,.emoplay a.ansgo.bigbtn{font-size:30px;min-height:96px;padding:0 40px}
.emoplay .ch{font-size:clamp(30px,3vw,52px)}
.emoplay .sub,.emoplay .turn{font-size:22px}
.emoplay .gname{font-size:22px}
@media (max-width:900px){.emoplay:has(> .wheel){grid-template-columns:1fr}.emoplay:has(> .wheel) > *{grid-column:1!important;grid-row:auto!important}}
kbd.k{display:inline-block;margin-left:12px;padding:2px 9px;border-radius:8px;border:2px solid currentColor;font:800 .55em Archivo,sans-serif;opacity:.65;vertical-align:middle}
/* Pantalla de "tapeu-vos els ulls" */
#eyes{position:fixed;inset:0;z-index:50;background:#120d0b;color:#fbf3e4;display:none;flex-direction:column;align-items:center;justify-content:center;gap:28px;text-align:center;padding:5vh 5vw}
#eyes.on{display:flex}
#eyes .e1{font-size:14vh;line-height:1}
#eyes h2{font-size:clamp(40px,6vw,96px);color:#f6c400}
#eyes p{font-size:clamp(20px,2vw,32px);max-width:40ch;margin:0;color:#d9c9b8}
#eyes a,#eyes button{font:800 clamp(24px,2.4vw,36px) Archivo,sans-serif;background:#1f9d55;color:#fff;border-radius:20px;padding:22px 40px;text-decoration:none;border:0;cursor:pointer}
#eyes button{background:#f6c400;color:#1a1210}
#sptoast{position:fixed;left:50%;bottom:4vh;transform:translateX(-50%);z-index:60;display:none;align-items:center;gap:18px;background:#fbf3e4;color:#1a1210;border:3px solid #1f9d55;border-radius:18px;padding:14px 18px 14px 24px;font:600 clamp(18px,1.4vw,26px) Archivo,sans-serif;box-shadow:0 10px 40px rgba(0,0,0,.45)}
#sptoast.on{display:flex}
#sptoast a{background:#1f9d55;color:#fff;border-radius:12px;padding:10px 18px;text-decoration:none;font-weight:800}
#sptoast button{background:transparent;color:#1a1210;font-size:1.4em;min-height:0;padding:0 6px}
.pcnote{background:#f6c400;color:#1a1210;border-radius:14px;padding:12px 18px;font-weight:600;margin:16px 0}
</style>
</head>"""
s = rep(s, "</head>", PC_CSS)

PC_JS = r"""
<div id="eyes" role="dialog" aria-modal="true" aria-live="polite"></div>
<script>
{
const $=i=>document.getElementById(i),eyes=$('eyes');
let armed=false,waiting=false,left=false;
const showEyes1=(href,attr)=>{eyes.innerHTML=`<div class="e1">🙈</div><h2>Tothom, tapeu-vos els ulls!</h2><p>Qui presenta: prem el botó verd. S'obrirà Spotify amb la cançó (i el títol!). Quan soni, torna al joc amb <b>Alt+Tab</b>.</p><a href="${href}" ${attr}="1" id="eyesGo">Posa la cançó</a>`;eyes.classList.add('on');armed=true;setTimeout(()=>$('eyesGo')?.focus(),50)};
const showEyes2=()=>{eyes.innerHTML=`<div class="e1">🎧</div><h2>Ja podeu mirar!</h2><p>Escolteu bé i digueu el títol i el grup.</p><button id="eyesOk">Som-hi! <kbd class="k">Intro</kbd></button>`;setTimeout(()=>$('eyesOk')?.focus(),50)};
const closeEyes=()=>{eyes.classList.remove('on');eyes.innerHTML='';armed=false;waiting=false;left=false};
// Escolta i endevina: abans d'obrir Spotify, tothom es tapa els ulls
document.addEventListener('click',e=>{
  const a=e.target.closest&&e.target.closest('a[data-play3],a[data-lh]');
  if(a&&!eyes.contains(a)){e.preventDefault();e.stopImmediatePropagation();showEyes1(a.getAttribute('href'),a.hasAttribute('data-lh')?'data-lh':'data-play3');return}
  if(a&&eyes.contains(a)){waiting=true;left=false;return}
  if(e.target.closest&&e.target.closest('#eyesOk')){closeEyes()}
},true);
// Quan qui presenta torna al joc (Alt+Tab), destapem
window.addEventListener('blur',()=>{if(armed&&waiting)left=true});
document.addEventListener('visibilitychange',()=>{if(document.hidden&&armed&&waiting)left=true;else if(!document.hidden&&armed&&waiting&&left)showEyes2()});
window.addEventListener('focus',()=>{if(armed&&waiting&&left)showEyes2()});
// Si l'app de Spotify no s'obre (no instal·lada o bloquejada), oferim obrir-la al navegador
let spPend=0,spLeft=false;
const webUrl=h=>h.startsWith('spotify:track:')?'https://open.spotify.com/track/'+h.slice(14):h.startsWith('spotify:search:')?'https://open.spotify.com/search/'+h.slice(15):'https://open.spotify.com/';
const toast=document.createElement('div');toast.id='sptoast';document.body.appendChild(toast);
const hideToast=()=>{toast.classList.remove('on');toast.innerHTML=''};
window.addEventListener('blur',()=>{spLeft=true});
document.addEventListener('click',e=>{
  if(e.target.closest&&e.target.closest('#sptoast a')){setTimeout(hideToast,200);return}
  const a=e.target.closest&&e.target.closest('a[href^="spotify:"]');if(!a)return;
  if((a.hasAttribute('data-play3')||a.hasAttribute('data-lh'))&&!eyes.contains(a))return; // primer passa per la pantalla d'ulls tapats
  const h=a.getAttribute('href'),id=++spPend;spLeft=false;hideToast();
  setTimeout(()=>{if(id!==spPend||spLeft||document.hidden)return;
    toast.innerHTML=`<span>No s'ha obert l'app de Spotify?</span><a href="${webUrl(h)}" target="spotify-web" rel="noopener">Obre-la al navegador</a><button type="button" aria-label="Tancar">×</button>`;
    toast.classList.add('on');toast.querySelector('button').onclick=hideToast;setTimeout(()=>{if(id===spPend)hideToast()},20000)},2000);
},true);
// Dreceres de teclat
const vis=el=>el&&el.offsetParent!==null;
const first=sels=>{for(const q of sels){const el=document.querySelector(q);if(vis(el)&&!el.disabled)return el}return null};
document.addEventListener('keydown',e=>{
  const t=e.target;if(t&&(t.tagName==='INPUT'||t.tagName==='TEXTAREA'||t.isContentEditable))return;
  if(e.ctrlKey||e.metaKey||e.altKey)return;
  if(eyes.classList.contains('on')){if(e.key==='Enter'||e.key===' '){const b=$('eyesOk')||$('eyesGo');if(b){e.preventDefault();b.click()}}else if(e.key==='Escape')closeEyes();return}
  if(e.key===' '){const b=first(['#gSpin']);if(b){e.preventDefault();b.click()}return}
  if(e.key==='Enter'){const b=first(['#gNext','#gPlay','a[data-play3]','#gDoble','#gRespin','#gGo','#gTie','#gShow']);if(b){e.preventDefault();b.click()}}
});
// Amaga la portada mentre es juga i afegeix els rètols de les tecles
const stage=$('stage');
const deco=()=>{
  document.body.classList.toggle('playing',!!stage.querySelector('.prog'));
  const add=(q,k)=>{const el=document.querySelector(q);if(el&&!el.querySelector('kbd.k'))el.insertAdjacentHTML('beforeend',`<kbd class="k">${k}</kbd>`)};
  add('#gSpin','Espai');['#gNext','#gPlay','a[data-play3]','#gDoble','#gRespin','#gGo','#gTie'].forEach(q=>add(q,'Intro'));
  const how=stage.querySelector('.how');
  if(how&&!stage.querySelector('.pcnote'))how.insertAdjacentHTML('beforebegin','<p class="pcnote">Versió per a ordinador i tele: poseu el navegador a pantalla completa amb <b>F11</b>. <b>Espai</b> gira la ruleta i <b>Intro</b> passa al següent. La primera vegada, el navegador preguntarà si pot obrir Spotify: marqueu «Permetre sempre».</p>');
};
new MutationObserver(deco).observe(stage,{childList:true,subtree:true});deco();
}
</script>
</body>"""
s = rep(s, "</body>", PC_JS)

out = ROOT / "pc" / "index.html"
out.write_text(s, encoding="utf-8")
print("Generat", out.relative_to(ROOT), len(s), "bytes")
