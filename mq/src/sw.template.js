// Matraqueado — guarda o jogo no celular pra abrir rápido e funcionar offline
const V="matraq-@@VERSAO@@",PRE=@@ARQUIVOS@@;
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(PRE)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET")return;const u=new URL(r.url);
  if(r.mode==="navigate"){ // página: sempre tenta a versão nova; sem internet, usa a guardada
    e.respondWith(fetch(r).then(x=>{const c=x.clone();caches.open(V).then(k=>k.put("./",c));return x}).catch(()=>caches.match("./")));return}
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(x=>{if(x.ok&&(u.origin===location.origin||/fonts\.(googleapis|gstatic)/.test(u.host))){const c=x.clone();caches.open(V).then(k=>k.put(r,c))}return x})))});
