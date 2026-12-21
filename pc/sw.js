// v2: sempre la versió més nova del joc (sense memòria cau)
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const r=e.request;if(r.mode==='navigate'||(r.method==='GET'&&new URL(r.url).origin===location.origin)){e.respondWith(fetch(r,{cache:'no-store'}).catch(()=>fetch(r)))}});
