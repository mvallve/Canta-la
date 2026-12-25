#!/usr/bin/env python3
"""Genera pc/index.html (ordinador i tele) i index.html (mòbil) a partir de src.html.

Les cançons, les preguntes i les regles són les mateixes: només canvia el disseny,
els enllaços (obren l'app de Spotify de l'ordinador) i s'hi afegeixen dreceres de teclat.
Executeu-lo cada vegada que canvieu src.html:  python3 tools/build_pc.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
src = (ROOT / "src.html").read_text(encoding="utf-8")


def rep(s, a, b, count=1):
    n = s.count(a)
    if n < 1 or (count and n != count):
        raise SystemExit(f"No trobo exactament {count} vegada(es): {a[:70]!r} (n={n})")
    return s.replace(a, b)


s = src
s = rep(s, "const CLAPIMG='img/clap.webp'", "const CLAPIMG='../img/clap.webp'")
s = rep(s, "<title>Reus, París, Londres · El gran joc de la música</title>",
        "<title>Reus, París, Londres · El gran joc de la música · versió ordinador</title>")

# Enllaços: app de Spotify de l'ordinador en lloc de la web
s = rep(s, "`https://open.spotify.com/track/${q.slice(1)}`", "`spotify:track:${q.slice(1)}`")
s = rep(s, "`https://open.spotify.com/search/${encodeURIComponent(q)}`", "`spotify:search:${encodeURIComponent(q)}`")
s = rep(s, 'href="https://open.spotify.com/track/${SILENCE}"', 'href="spotify:track:${SILENCE}"')

# Textos de les instruccions
s = rep(s, "No ensenyeu la pantalla (Spotify hi mostra el títol!). ", "Spotify hi mostra el títol, per això ")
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
body.playing,body.playing main{padding-bottom:0;margin-bottom:0}
body.playing .score{position:sticky;top:0;z-index:5}
.score .team{font-size:20px}
.score .team b{font-size:30px}
/* Ruleta a l'esquerra, joc a la dreta */
.emoplay:has(> .wheel){display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:40px;align-items:center;justify-items:center;text-align:center}
.emoplay:has(> .wheel) > .wheel{grid-column:1;grid-row:1 / span 6;width:min(100%,calc((100vh - 70px) / var(--z) - 300px));max-width:none}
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
/* Pantalles sense ruleta: dues columnes (pregunta a l'esquerra, opcions i botons a la dreta) */
.splitbox{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:48px;align-items:center}
.splitbox > .colL,.splitbox > .colR{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;text-align:center;min-width:0}
.splitbox > .colR .qopts,.splitbox > .colR .rank{width:100%}
.big.win .trophy{max-height:24vh}
.splitbox.karasplit{grid-template-columns:minmax(0,1.8fr) minmax(0,1fr)}
.splitbox.karasplit > .colL{align-items:stretch}.splitbox.lyrsplit{grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);align-items:center}.splitbox.lyrsplit .lyr{max-width:none;width:100%;height:calc((100vh - 300px) / var(--z));min-height:360px}.splitbox.karasplit > .colL > .gname{align-self:center}
.splitbox.karasplit .kara{max-width:none;width:100%;max-height:calc((100vh - 260px) / var(--z))}
@media (max-width:900px){.splitbox{grid-template-columns:1fr}}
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
<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-192.png"><meta name="theme-color" content="#f6c400">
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
  if(a&&window.__spOK)return; // amb Spotify connectat sona dins del joc: no cal tapar-se els ulls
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
  const a=e.target.closest&&e.target.closest('a[href^="spotify:"]');if(!a||window.__spOK)return;
  if((a.hasAttribute('data-play3')||a.hasAttribute('data-lh'))&&!eyes.contains(a))return; // primer passa per la pantalla d'ulls tapats
  const h=a.getAttribute('href'),id=++spPend;spLeft=false;hideToast();
  setTimeout(()=>{if(id!==spPend||spLeft||document.hidden)return;
    toast.innerHTML=`<span>No s'ha obert l'app de Spotify?</span><a href="${webUrl(h)}" target="spotify-web" rel="noopener">Obre-la al navegador</a><button type="button" aria-label="Tancar">×</button>`;
    toast.classList.add('on');toast.querySelector('button').onclick=hideToast;setTimeout(()=>{if(id===spPend)hideToast()},20000)},2000);
},true);
// Pantalla completa automàtica: el joc s'hi posa sol en començar i en girar la ruleta
const isFs=()=>!!document.fullscreenElement;
const goFs=()=>{if(isFs())return;try{const p=document.documentElement.requestFullscreen();p&&p.catch&&p.catch(()=>{})}catch(e){}};
document.addEventListener('click',e=>{if(!e.target.closest)return;if(e.target.closest('#sppill,a,#gAsk,#gNew'))return;if(document.querySelector('#stage .kspot,#stage .kara,#stage .kopts'))return;goFs()},true);
if('serviceWorker' in navigator&&location.protocol==='https:'){const had=!!navigator.serviceWorker.controller;navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(r=>r.update()).catch(()=>{});
  navigator.serviceWorker.addEventListener('controllerchange',()=>{if(had&&!sessionStorage.getItem('swr')&&!/[?&](code|error)=/.test(location.search)){sessionStorage.setItem('swr','1');location.reload()}})}
// Karaoke: surt de la pantalla completa (per veure Spotify al costat) i hi torna en puntuar
let karaFsOff=false;
// Meitat esquerra de la pantalla (a l'app instal·lada el joc pot moure i redimensionar la seva finestra)
const halfL=()=>{try{const x=screen.availLeft||0,y=screen.availTop||0;window.moveTo(x,y);window.resizeTo(Math.round(screen.availWidth/2),screen.availHeight)}catch(e){}};
let karaHalf=false;
document.addEventListener('fullscreenchange',()=>{if(!isFs()&&karaHalf){karaHalf=false;halfL();setTimeout(halfL,250);setTimeout(halfL,700)}});
new MutationObserver(()=>{const k=!!document.querySelector('#stage .kspot,#stage .kara');
  if(k&&!karaFsOff){karaFsOff=true;karaHalf=true;if(isFs())document.exitFullscreen().catch(()=>{});else{karaHalf=false;halfL()}}}).observe(document.getElementById('stage'),{childList:true,subtree:true});
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('#gOk,#gOk1,#gKo,[data-dw]');
  if(b&&karaFsOff&&document.querySelector('#stage .kspot,#stage .kara')){karaFsOff=false;goFs()}},true);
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
// Tot ha de cabre a la pantalla: si no hi cap, reduïm el zoom (sense haver de fer scroll)
const mainEl=document.querySelector('main'),scoreEl=document.querySelector('.score');
let fitting=false;
const fit=()=>{if(fitting)return;fitting=true;
  const base=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--z'))||1;
  if(!document.body.classList.contains('playing')){if(mainEl.style.zoom)mainEl.style.zoom='';fitting=false;return}
  const z=parseFloat(mainEl.style.zoom)||base,mt=mainEl.getBoundingClientRect().top+scrollY,r=document.getElementById('stage').getBoundingClientRect();
  const natural=(r.bottom+scrollY-mt)*base/z,avail=innerHeight-mt-10;
  let want=natural>avail?Math.max(.5,base*avail/natural):base;
  if(Math.abs(want-z)>.01)mainEl.style.zoom=want===base?'':String(want);
  if(scrollY>0&&natural*want/base<=avail+2)scrollTo(0,0);
  fitting=false};
new ResizeObserver(()=>requestAnimationFrame(fit)).observe(document.getElementById('stage'));
addEventListener('resize',()=>requestAnimationFrame(fit));
// Amaga la portada mentre es juga i afegeix els rètols de les tecles
const stage=$('stage');
const deco=()=>{
  document.body.classList.toggle('playing',!!stage.querySelector('.big')&&!stage.querySelector('.how'));
  const add=(q,k)=>{const el=document.querySelector(q);if(el&&!el.querySelector('kbd.k'))el.insertAdjacentHTML('beforeend',`<kbd class="k">${k}</kbd>`)};
  // Dues columnes a les pantalles sense ruleta i a la del guanyador
  const split=(box,isLeft)=>{if(!box||box.classList.contains('splitbox')||box.dataset.nosplit)return;
    const L=document.createElement('div'),R=document.createElement('div');L.className='colL';R.className='colR';
    [...box.children].forEach(c=>{if(getComputedStyle(c).position==='absolute')return;(isLeft(c)?L:R).appendChild(c)});
    if(!L.children.length||!R.children.length){box.dataset.nosplit='1';[...L.children,...R.children].forEach(c=>box.appendChild(c));return}
    box.classList.add('splitbox');box.append(L,R)};
  const gb=stage.querySelector('.emoplay');if(gb&&gb.querySelector(':scope > .kara')){split(gb,c=>c.matches('.kara'));gb.classList.add('karasplit')}else if(gb&&gb.querySelector(':scope > .lyr,:scope > .lyw')){split(gb,c=>!c.matches('.lyr,.lyw'));gb.classList.add('lyrsplit')}else if(gb&&!gb.querySelector(':scope > .wheel'))split(gb,c=>c.matches('.gname,.ch,.bigemo,.hintbox,.sol'));
  add('#gSpin','Espai');['#gNext','#gPlay','a[data-play3]','#gDoble','#gRespin','#gGo','#gTie'].forEach(q=>add(q,'Intro'));
  const how=stage.querySelector('.how');
  if(how&&!stage.querySelector('.pcnote'))how.insertAdjacentHTML('beforebegin','<p class="pcnote">Versió per a ordinador i tele: el joc comença sol en obrir l’app i es posa a pantalla completa amb la primera tecla o el primer clic (no cal F11). Al karaoke en surt sol perquè vegeu Spotify al costat, i hi torna en puntuar. <b>Espai</b> gira la ruleta i <b>Intro</b> passa al següent. Les tecles <b>+</b> i <b>−</b> pugen i baixen el volum de la música. La tecla <b>V</b> canvia la veu del joc (proveu les «Multilingual», que pronuncien bé l’anglès i el castellà). Millor encara: connecteu Spotify amb el botó de dalt a la dreta i les cançons sonaran dins del joc, sense sortir de la pantalla. Si no el connecteu, el navegador obrirà l\'app de Spotify (marqueu «Permetre sempre»). <b>Karaoke:</b> amb Spotify connectat, la cançó sona per Spotify, sense anuncis. Poseu el joc a la meitat esquerra (Windows + ←) i l\'app de Spotify a la dreta (Windows + →), amb la lletra oberta.</p>');
};
new MutationObserver(()=>{deco();requestAnimationFrame(fit)}).observe(stage,{childList:true,subtree:true});deco();fit();
}
</script>
</body>"""
s = rep(s, "</body>", PC_JS)

# ===== Connexió amb Spotify (Web Playback SDK): la música sona dins del joc =====
SPOTIFY_CLIENT_ID = "6a0184398fd54156854609c3edbb532e"  # Client ID de l'app creada a developer.spotify.com

SP_JS = r"""
<style>
#sppill{position:fixed;right:2.5vw;top:1.6vh;z-index:40;font:700 15px Archivo,sans-serif;padding:8px 16px;border-radius:999px;background:#1a1210;color:#fbf3e4;border:2px solid #1f9d55;min-height:0;cursor:pointer;box-shadow:0 4px 16px rgba(0,0,0,.3)}
#sppill.ok{background:#1f9d55;color:#fff}
#sppill.ok,#sppill.wait,body:not(.supl) #sppill{display:none!important}
body.spok a[data-tmus]{display:none!important}#sppill.wait{opacity:.8}
</style>
<script>
{
const CID='__CID__';
const RED=location.hostname.endsWith('github.io')?'https://mvallve.github.io/Canta-la/pc/':location.origin+location.pathname;
const SC='streaming user-read-email user-read-private user-modify-playback-state user-read-playback-state';
const LS={get:k=>{try{return JSON.parse(localStorage.getItem('sp_'+k))}catch(e){return null}},set:(k,v)=>{try{localStorage.setItem('sp_'+k,JSON.stringify(v))}catch(e){}},del:k=>{try{localStorage.removeItem('sp_'+k)}catch(e){}}};
const pill=document.createElement('button');pill.id='sppill';pill.type='button';document.body.appendChild(pill);
let tok=LS.get('tok'),dev=null,player=null,ask=false;const T_SP=Date.now();
// Al mòbil la música sona a l'app de Spotify del mòbil (Spotify Connect): el joc la controla a distància
const MOB=/Android|iPhone|iPad|iPod/i.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);let CONN=false,noVol=false,volT=null;
const toSp=h=>{h=String(h||'');let m=h.match(/^https:\/\/open\.spotify\.com\/track\/([A-Za-z0-9]+)/);if(m)return'spotify:track:'+m[1];m=h.match(/^https:\/\/open\.spotify\.com\/search\/(.+)$/);if(m)return'spotify:search:'+m[1];return h};
const render=()=>{document.body.classList.toggle('spok',!!dev);if(!CID){pill.style.display='none';return}
  if(!tok){pill.textContent='🎵 Connecta Spotify';pill.className=''}
  else if(dev){pill.textContent=ask?'Desconnectar Spotify?':'🎵 Spotify connectat';pill.className='ok'}
  else if(Date.now()-T_SP>8000){pill.textContent='🎵 Torna a connectar Spotify';pill.className=''}else{pill.textContent='🎵 Connectant Spotify…';pill.className='wait';setTimeout(render,1000)}};
const note=html=>{const t=document.getElementById('sptoast');if(!t)return;t.innerHTML=`<span>${html}</span><button type="button" aria-label="Tancar">×</button>`;t.classList.add('on');t.querySelector('button').onclick=()=>{t.classList.remove('on');t.innerHTML=''};setTimeout(()=>{t.classList.remove('on')},15000)};
const b64u=buf=>btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
async function login(){const v=b64u(crypto.getRandomValues(new Uint8Array(48)));LS.set('ver',v);if(!/\/pc\/?$/.test(location.pathname))LS.set('ret',location.pathname);else LS.del('ret');
  const ch=b64u(await crypto.subtle.digest('SHA-256',new TextEncoder().encode(v)));
  location.href='https://accounts.spotify.com/authorize?'+new URLSearchParams({response_type:'code',client_id:CID,scope:SC,redirect_uri:RED,code_challenge_method:'S256',code_challenge:ch})}
async function tokenReq(body){const r=await fetch('https://accounts.spotify.com/api/token',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(body)});
  if(!r.ok)throw new Error('token '+r.status);const j=await r.json();tok={a:j.access_token,r:j.refresh_token||(tok&&tok.r),e:Date.now()+(j.expires_in-60)*1000};LS.set('tok',tok);return tok}
async function access(){if(!tok)return null;if(Date.now()>tok.e){try{await tokenReq({grant_type:'refresh_token',refresh_token:tok.r,client_id:CID})}catch(e){tok=null;LS.del('tok');dev=null;window.__spOK=false;render();return null}}return tok.a}
async function api(path,opt={}){const a=await access();if(!a)throw new Error('no token');
  const r=await fetch('https://api.spotify.com/v1'+path,{...opt,headers:{Authorization:'Bearer '+a,'Content-Type':'application/json'}});
  if(!r.ok)throw new Error('api '+r.status);return r.status===204?null:r.json().catch(()=>null)}
async function handleCode(){const q=new URLSearchParams(location.search),c=q.get('code'),err=q.get('error');if(!c&&!err)return;
  history.replaceState(null,'',location.pathname+location.hash);
  if(err){note("No s'ha connectat Spotify.");return}
  try{await tokenReq({grant_type:'authorization_code',code:c,redirect_uri:RED,client_id:CID,code_verifier:LS.get('ver')})}catch(e){note("No s'ha pogut connectar Spotify. Torneu-ho a provar.")}
  const ret=LS.get('ret');if(ret&&ret!==location.pathname){LS.del('ret');location.replace(ret);await new Promise(()=>{})}}
// Mode mòbil: busca l'app de Spotify oberta (aquest mòbil, un altaveu o la tele) i la fa servir
async function pickDev(){const j=await api('/me/player/devices');const D=(j&&j.devices)||[];return D.find(x=>x.is_active)||D.find(x=>x.type==='Smartphone')||D[0]||null}
async function connInit(){CONN=true;window.__spConn='cerca';let warned=false;const find=async()=>{if(!tok)return;try{const d=await pickDev();
    if(d){dev=d.id;window.__spDevName=d.name;window.__spConn='ok';window.__spOK=true;render();
      // Activa l'app de Spotify com a aparell de reproducció (sense posar música encara)
      try{if(!d.is_active)await api('/me/player',{method:'PUT',body:JSON.stringify({device_ids:[dev],play:false})})}catch(e){}
      setTimeout(recheck,20000);return}}catch(e){if(!tok)return}
    window.__spConn='nodev';if(!warned){warned=true;note('Obriu l\'app de Spotify al mòbil i poseu-hi qualsevol cançó un moment; després torneu al joc.')}setTimeout(find,2500)};
  const recheck=async()=>{if(!CONN||!tok)return;try{const d=await pickDev();if(d){dev=d.id;window.__spDevName=d.name}}catch(e){}setTimeout(recheck,20000)};find()}
function loadSDK(){if(player||!tok)return;if(MOB){if(!CONN)connInit();return}
  window.onSpotifyWebPlaybackSDKReady=()=>{player=new Spotify.Player({name:'Reus, París, Londres (joc)',volume:VOL_HI,getOAuthToken:cb=>{access().then(a=>a&&cb(a))}});
    player.addListener('ready',({device_id})=>{dev=device_id;window.__spOK=true;render()});
    player.addListener('not_ready',()=>{dev=null;window.__spOK=false;render()});
    player.addListener('authentication_error',()=>{tok=null;LS.del('tok');dev=null;window.__spOK=false;render();note('Torneu a connectar Spotify.')});
    player.addListener('account_error',()=>{note('Per fer sonar la música dins del joc cal Spotify Premium.')});
    player.addListener('initialization_error',()=>{note('Aquest navegador no pot fer sonar Spotify dins del joc. Feu servir Chrome o Edge.')});
    player.connect()};
  const sc=document.createElement('script');sc.src='https://sdk.scdn.co/spotify-player.js';document.head.appendChild(sc)}
// Volum: alt mentre sona la cançó; més baix després del resultat; molt baix mentre parla la veu
let VOL_HI=0.7,VOL_LO=0.7,VOL_DUCK=0.2;try{const v=+localStorage.getItem('rpl_mvol');if(v>=0.1&&v<=1){VOL_HI=v;VOL_DUCK=v/4}}catch(e){}
document.addEventListener('keydown',e=>{if(/INPUT|TEXTAREA/.test(document.activeElement?.tagName||''))return;if(e.key!=='+'&&e.key!=='-')return;VOL_HI=Math.round(Math.min(1,Math.max(0.1,VOL_HI+(e.key==='+'?0.1:-0.1)))*10)/10;VOL_DUCK=VOL_HI/4;try{localStorage.setItem('rpl_mvol',VOL_HI)}catch(_){}if(!ducked){volBase=norm();ramp(volBase)}
  const t=document.getElementById('sptoast');if(t){t.textContent='🎵 Volum de la música: '+Math.round(VOL_HI*100)+'%';t.classList.add('on');clearTimeout(window.__vt);window.__vt=setTimeout(()=>t.classList.remove('on'),1500)}});let volBase=VOL_HI,volNow=VOL_HI,volTm=null,ducked=false;
function setV(v){if(player){try{player.setVolume(Math.max(0.01,v))}catch(e){}return}if(!CONN||noVol||!dev)return;clearTimeout(volT);volT=setTimeout(()=>{fetchVol(Math.round(Math.max(1,v*100)))},180)}
async function fetchVol(p){try{const a=await access();const r=await fetch('https://api.spotify.com/v1/me/player/volume?'+new URLSearchParams({volume_percent:p,device_id:dev}),{method:'PUT',headers:{Authorization:'Bearer '+a}});if(r.status===403)noVol=true}catch(e){}}
function ramp(to){clearInterval(volTm);if(CONN){volNow=to;setV(to);return}const from=volNow,n=to>from?12:5;let k=0;const st=()=>{k++;volNow=from+(to-from)*k/n;setV(volNow);if(k>=n)clearInterval(volTm)};st();volTm=setInterval(st,50)}
let LEVEL=null;const norm=()=>LEVEL!=null?Math.min(LEVEL,VOL_HI):VOL_HI;
window.__setLevel=lv=>{if(lv===LEVEL)return;LEVEL=lv;volBase=norm();if((player||CONN)&&!ducked)ramp(volBase)};
window.__duck=on=>{if(!player&&!CONN)return;ducked=on;ramp(on?Math.min(VOL_DUCK,norm()):(volBase=norm()))};
window.__musicLow=()=>{};window.__isDucked=()=>ducked;
window.__spIntro=async hs=>{spAct=true;try{player&&player.activateElement&&await player.activateElement()}catch(e){}const uris=[].concat(hs).map(toSp).filter(h=>h&&h.startsWith('spotify:track:'));if(!uris.length)return;volBase=norm();ducked=!!(window.__talking&&window.__talking());ramp(ducked?VOL_DUCK:volBase);
  try{await api('/me/player/play?device_id='+encodeURIComponent(dev),{method:'PUT',body:JSON.stringify({uris})})}catch(e){if(CONN){try{const d=await pickDev();if(d){dev=d.id;try{await api('/me/player',{method:'PUT',body:JSON.stringify({device_ids:[dev],play:false})})}catch(_){}await new Promise(r=>setTimeout(r,700));await api('/me/player/play?device_id='+encodeURIComponent(dev),{method:'PUT',body:JSON.stringify({uris})})}}catch(_){window.__spConn='nodev'}}}};
window.__musicMid=()=>{};
window.__spIntroEnd=()=>{volBase=VOL_HI;ducked=false;clearInterval(volTm);const from=volNow;let k=0;volTm=setInterval(()=>{k++;volNow=from*(1-k/12);if(!CONN)setV(volNow);if(k>=12){clearInterval(volTm);pause().then(()=>{volNow=VOL_HI;setV(VOL_HI)})}},80)};
const UC={};async function resolveUri(h){h=toSp(h);if(h.startsWith('spotify:track:'))return h;if(UC[h])return UC[h];
  if(h.startsWith('spotify:search:')){const j=await api('/search?'+new URLSearchParams({q:decodeURIComponent(h.slice(15)),type:'track',limit:'1'}));const u=j&&j.tracks&&j.tracks.items&&j.tracks.items[0]&&j.tracks.items[0].uri;if(u)UC[h]=u;return u}return null}
let curH='';async function play(h,force){h=toSp(h);if(h===curH&&spAct&&!force)return;curH=h;spAct=true;try{player&&player.activateElement&&await player.activateElement()}catch(e){}volBase=norm();ducked=!!(window.__talking&&window.__talking());ramp(ducked?VOL_DUCK:volBase);
  const uri=await resolveUri(h);
  if(!uri)throw new Error('no uri');
  try{await api('/me/player/play?device_id='+encodeURIComponent(dev),{method:'PUT',body:JSON.stringify({uris:[uri]})})}
  catch(e){if(!CONN)throw e;try{const d=await pickDev();if(!d)throw e;dev=d.id;try{await api('/me/player',{method:'PUT',body:JSON.stringify({device_ids:[dev],play:false})})}catch(_){}await new Promise(r=>setTimeout(r,700));await api('/me/player/play?device_id='+encodeURIComponent(dev),{method:'PUT',body:JSON.stringify({uris:[uri]})})}catch(e2){window.__spConn='nodev';note('No puc posar la música: obriu l\'app de Spotify al mòbil, poseu-hi una cançó un moment i torneu al joc.');throw e2}}}
let spAct=false;window.__spActive=()=>spAct&&!!window.__spOK;
async function pause(){spAct=false;curH='';try{await api('/me/player/pause?device_id='+encodeURIComponent(dev),{method:'PUT'})}catch(e){}}
pill.addEventListener('click',()=>{try{player&&player.activateElement&&player.activateElement()}catch(e){}
  if(!tok||!dev){LS.del('tok');tok=null;login();return}
  if(dev){if(ask){try{player.disconnect()}catch(e){}tok=null;LS.del('tok');dev=null;player=null;window.__spOK=false;ask=false;render()}else{ask=true;render();setTimeout(()=>{ask=false;render()},4000)}}});
document.addEventListener('click',e=>{if(!window.__spOK)return;
  const a=e.target.closest&&e.target.closest('a[href^="spotify:"],a[href^="https://open.spotify.com/"]');if(!a)return;
  e.preventDefault(); // no surt del joc; la resta del joc continua (marca la resposta, etc.)
  const h=a.getAttribute('href');
  if(a.hasAttribute('data-draw')){pause();return}
  play(h).catch(()=>note(`No s'ha pogut posar la cançó. <a href="${h}">Obre-la a l'app</a>`));
},true);
// En girar la ruleta, la música s'atura
// La música continua mentre gira la ruleta; s'atura quan l'agulla cau en un joc
window.__spPause=()=>{if(window.__spOK)pause()};window.__spPos=async()=>{try{if(CONN){const j=await api('/me/player');if(!j||!j.item)return null;return{pos:j.progress_ms,paused:!j.is_playing,name:j.item.name}}const st=player&&await player.getCurrentState();if(!st)return null;const tr=st.track_window&&st.track_window.current_track;return{pos:st.position,paused:st.paused,name:tr?tr.name:''}}catch(e){return null}};window.__spLogin=()=>{try{LS.del('tok')}catch(e){}tok=null;login()};window.__spHasTok=()=>!!tok;window.__spActivate=()=>{try{player&&player.activateElement&&player.activateElement()}catch(e){}};window.__spPlayH=h=>{if(window.__spOK)play(h).catch(()=>{})};
// Trivial: si la pregunta parla d'un grup o d'una cançó, la música comença sola
window.__karaSP=true; // amb Spotify connectat, el karaoke sona per Spotify (sense anuncis)
let lastAuto=null,karaSeen=false,lastKar=null;
new MutationObserver(()=>{const k=!!document.querySelector('#stage .kara iframe');if(k&&!karaSeen&&window.__spOK)pause();karaSeen=k;
  const au=document.querySelector('#stage a[data-auto]');if(au&&window.__spOK)play(au.getAttribute('href')).catch(()=>{});
  const ka=document.querySelector('#stage a[data-karsp]');if(!ka)lastKar=null;else if(window.__spOK&&ka.getAttribute('href')!==lastKar){lastKar=ka.getAttribute('href');const hk=lastKar;
    if(ka.hasAttribute('data-tw')){resolveUri(hk).catch(()=>{});const t0=Date.now(),still=()=>{const x=document.querySelector('#stage a[data-karsp]');return x&&x.getAttribute('href')===hk};
      // Duel: primer s'acaba de llegir el repte i després comença la cançó
      const w=()=>{if(!still())return;const tk=window.__talking&&window.__talking();if((Date.now()-t0<1500||tk)&&Date.now()-t0<40000){setTimeout(w,80);return}try{window.__duelGo&&window.__duelGo()}catch(e){}play(hk,true).catch(()=>{})};setTimeout(w,80)}
    else play(hk,true).catch(()=>{})}
  const a=document.querySelector('#stage a[data-tmus]'),q=document.querySelector('#stage .q3');
  if(!a||!q){lastAuto=null;return}
  const key=q.textContent+'|'+a.getAttribute('href');if(key===lastAuto)return;lastAuto=key;
  if(window.__spOK)play(a.getAttribute('href')).catch(()=>{});
}).observe(document.getElementById('stage'),{childList:true,subtree:true});
(async()=>{render();if(!CID)return;await handleCode();render();if(tok)loadSDK()})();
}
</script>
</body>"""
s = rep(s, "</body>", SP_JS.replace("__CID__", SPOTIFY_CLIENT_ID))

AUTO_JS = r"""
<style>.hero{display:none!important}
#launch{position:fixed;inset:0;z-index:300;background:#140c0a;background-image:radial-gradient(circle at 50% 45%,rgba(213,43,30,.4),transparent 65%);color:#fbf3e4;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2.5vh;text-align:center;cursor:pointer;user-select:none}
#launch .lst{position:absolute;left:0;right:0;top:0;height:3vh;min-height:14px;background:repeating-linear-gradient(90deg,#f6c400 0 4vw,#d52b1e 4vw 8vw)}
#launch .lr{font-family:"Archivo Black",sans-serif;font-size:clamp(70px,13vw,200px);line-height:.85;color:#f6c400;letter-spacing:-.03em;text-shadow:0 6px 0 #d52b1e}
#launch .lrow{display:flex;align-items:center;gap:clamp(16px,4vw,60px)}#launch .lrow span{font-family:"Archivo Black",sans-serif;font-size:clamp(28px,4.5vw,64px)}
#launch .ld{position:relative;width:clamp(170px,24vw,340px);aspect-ratio:1;border:0;background:none;padding:0;cursor:pointer;border-radius:50%;transition:transform .15s}#launch .ld:hover{transform:scale(1.04)}
#launch .ld .dsvg{width:100%;height:100%;animation:dspin 4s linear infinite}#launch .ld .hat{position:absolute;width:50%;left:-8%;top:-12%;transform:rotate(-22deg)}
#launch .lgo{font:900 clamp(28px,3.4vw,50px) "Archivo Black",sans-serif;background:#f6c400;color:#1a1210;border:4px solid #1a1210;border-radius:999px;padding:.35em 1.4em;box-shadow:6px 6px 0 #d52b1e;cursor:pointer;animation:lpulse 1.4s ease-in-out infinite}
@keyframes lpulse{50%{transform:scale(1.06)}}@media(max-width:640px){#launch .ld{width:36vw}#launch .lrow{gap:4vw}#launch .lrow span{font-size:8.5vw}#launch .lr{font-size:27vw}}#launch a.lcon{text-decoration:none;display:inline-block}#launch .lcon{font:800 clamp(18px,1.6vw,24px) Archivo,sans-serif;background:#1db954;color:#fff;border:3px solid #1a1210;border-radius:999px;padding:.5em 1.3em;cursor:pointer;box-shadow:4px 4px 0 #0e6b30}#launch .lver{position:absolute;right:2vw;bottom:2vh;font:600 13px Archivo,sans-serif;color:#8c7d70}#launch .lsp{font:700 16px Archivo,sans-serif;color:#e9dcc4;min-height:1.2em}
@media (display-mode: window-controls-overlay){body{padding-top:env(titlebar-area-height,0px)}body.xmbody::before{top:env(titlebar-area-height,0px)}body.xmbody .big .xcorner{top:calc(env(titlebar-area-height,0px) + 24px)!important}}</style>
<script>
{
// En obrir l'app: pantalla d'entrada amb el disc i «Comença». En prémer-lo: pantalla completa i presentació.
try{if(matchMedia('(display-mode: standalone),(display-mode: window-controls-overlay),(display-mode: minimal-ui)').matches){window.moveTo(screen.availLeft||0,screen.availTop||0);window.resizeTo(screen.availWidth,screen.availHeight)}}catch(e){}
const fs=()=>{if(document.fullscreenElement)return;try{const p=document.documentElement.requestFullscreen({navigationUI:'hide'});p&&p.catch&&p.catch(()=>{})}catch(e){}};
const L=document.createElement('div');L.id='launch';L.setAttribute('role','dialog');L.setAttribute('aria-label','Comença el joc');
L.innerHTML='<div class="lst"></div><div class="lr">Reus</div><div class="lrow"><span>París</span><button class="ld" type="button" aria-label="Comença">'+(window.__DISC||'')+'</button><span>Londres</span></div><button class="lgo" type="button">▶ Comença</button><div class="lsp"></div><button class="lcon" type="button" hidden>🎵 Connecta Spotify</button><a class="lcon lopen" href="spotify:" hidden>▶ Obre Spotify i posa-hi una cançó</a><div class="lver">versió __VER__</div>';
document.body.appendChild(L);
let hasTok=false;try{hasTok=!!localStorage.getItem('sp_tok')}catch(e){}
const sp=L.querySelector('.lsp'),con=L.querySelector('.lcon'),tl=Date.now();
const upd=()=>{if(!L.isConnected)return;const ok=!!window.__spOK,ht=window.__spHasTok?window.__spHasTok():hasTok,waitLong=Date.now()-tl>6000;
  L.querySelector('.lopen').hidden=window.__spConn!=='nodev';sp.textContent=window.__spConn==='nodev'?'Posa una cançó a Spotify i deixa-la sonant; després torna aquí (el joc la canviarà per «Reus»)':(ok&&window.__spDevName?'🎵 La música sonarà a: '+window.__spDevName:(!ok&&ht&&!waitLong?'Connectant Spotify…':(!ok&&ht&&waitLong?'Spotify no respon: torneu-lo a connectar':'')));
  con.hidden=ok||window.__spConn==='nodev'||window.__spConn==='cerca'||(ht&&!waitLong);con.textContent=ht?'🎵 Torna a connectar Spotify':'🎵 Connecta Spotify';if(ok&&window.__MOBV&&window.__preIntro)try{window.__preIntro()}catch(e){}setTimeout(upd,500)};upd();
L.querySelector('.lopen').addEventListener('click',e=>e.stopPropagation());con.addEventListener('click',e=>{e.stopPropagation();if(window.__spLogin)window.__spLogin()});
let going=false;const start=()=>{if(!L.isConnected||going)return;going=true;fs();try{if(window.speechSynthesis){const u=new SpeechSynthesisUtterance(' ');u.volume=0;speechSynthesis.speak(u)}}catch(e){}try{window.AC&&window.AC.resume&&window.AC.resume()}catch(e){}try{window.__spActivate&&window.__spActivate()}catch(e){}
  // Si Spotify s'està connectant, s'espera (fins a 8 s) perquè la presentació soni amb «Reus»
  const t0=Date.now(),go=()=>{if((window.__spHasTok?window.__spHasTok():hasTok)&&!window.__spOK&&Date.now()-t0<8000&&Date.now()-tl<9000){L.querySelector('.lgo').textContent='Un moment…';setTimeout(go,250);return}L.remove();const b=document.getElementById('heroGo');if(b)b.click()};go()};
L.addEventListener('click',start);
// Si Edge té permès la pantalla completa automàtica per a aquest lloc, comença sol sense prémer res
try{const p=document.documentElement.requestFullscreen({navigationUI:'hide'});p&&p.then&&p.then(()=>setTimeout(start,300)).catch(()=>{})}catch(e){}addEventListener('keydown',e=>{if(L.isConnected&&(e.key===' '||e.key==='Enter')){e.preventDefault();e.stopPropagation();start()}},true);
// Si mai se surt de la pantalla completa, la primera tecla la torna a posar
addEventListener('keydown',e=>{if(!L.isConnected&&e.key!=='Escape'&&e.key!=='F11')fs()},true);
}
</script>
</body>"""
import datetime as _dt
_v=(_dt.datetime.now(_dt.timezone.utc)+_dt.timedelta(hours=1)).strftime("%d/%m %H:%M")
s = rep(s, "</body>", AUTO_JS.replace("__VER__", _v))

out = ROOT / "pc" / "index.html"
out.write_text(s, encoding="utf-8")

# ===== Versió mòbil: el mateix joc, amb Spotify (via l'app del mòbil), lletres i pantalla d'entrada =====
m = src
m = rep(m, "</head>", '<link rel="manifest" href="manifest.webmanifest"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black"><meta name="apple-mobile-web-app-title" content="Reus París Londres"><link rel="apple-touch-icon" href="pc/icon-192.png"><meta name="theme-color" content="#140c0a">\n</head>')
m = rep(m, "</body>", SP_JS.replace("__CID__", SPOTIFY_CLIENT_ID))
m = rep(m, "</body>", AUTO_JS.replace("__VER__", _v))
(ROOT / "index.html").write_text(m, encoding="utf-8")
print("Generat index.html (mòbil)", len(m.encode()), "bytes")
print("Generat", out.relative_to(ROOT), len(s), "bytes")
