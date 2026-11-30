# deixa o jogo instalável (PWA): manifesto, ícones e service worker que guarda tudo pra jogar offline
import json,hashlib,os,shutil,re
S='/home/claude/site';P='/home/claude/arte/pwa'
for f in ['icon-192.png','icon-512.png','icon-maskable-192.png','icon-maskable-512.png','apple-touch-icon.png']:shutil.copy(P+'/'+f,S+'/'+f)
man={"name":"Matraqueado","short_name":"Matraqueado","description":"Jogo de dados de bar — KAT4 House","start_url":"./","scope":"./",
 "display":"fullscreen","display_override":["fullscreen","standalone"],"orientation":"portrait","background_color":"#1a0508","theme_color":"#1a0508",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},
          {"src":"icon-maskable-192.png","sizes":"192x192","type":"image/png","purpose":"maskable"},{"src":"icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}
json.dump(man,open(S+'/manifest.webmanifest','w'),ensure_ascii=False,indent=1)
h=open(S+'/index.html',encoding='utf-8').read()
assets=sorted(set(re.findall(r'assets/[A-Za-z0-9_./-]+\.(?:png|svg)\?[0-9a-f]{8}',h)))
ver=hashlib.md5((h+(open(S+'/cutscene.html',encoding='utf-8').read() if os.path.exists(S+'/cutscene.html') else '')).encode()).hexdigest()[:10]
sw='''// Matraqueado — guarda o jogo no celular pra abrir rápido e funcionar offline
const V="matraq-%s",PRE=%s;
self.addEventListener("install",e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(PRE)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET")return;const u=new URL(r.url);
  if(r.mode==="navigate"){ // página: sempre tenta a versão nova; sem internet, usa a guardada
    e.respondWith(fetch(r).then(x=>{const c=x.clone();caches.open(V).then(k=>k.put("./",c));return x}).catch(()=>caches.match("./")));return}
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(x=>{if(x.ok&&(u.origin===location.origin||/fonts\\.(googleapis|gstatic)/.test(u.host))){const c=x.clone();caches.open(V).then(k=>k.put(r,c))}return x})))});
'''%(ver,json.dumps(['./','manifest.webmanifest','icon-192.png','icon-512.png']+assets))
open(S+'/sw.js','w').write(sw)
head='''<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#1a0508"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="icon" type="image/png" sizes="192x192" href="icon-192.png"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="Matraqueado">'''
reg='<script>if("serviceWorker"in navigator&&location.protocol==="https:")addEventListener("load",function(){navigator.serviceWorker.register("sw.js").catch(function(){})});</script>'
h=h.replace('</head>',head+'</head>',1);k=h.rindex('</body>');h=h[:k]+reg+h[k:]
open(S+'/index.html','w',encoding='utf-8').write(h);print('pwa ok',ver,len(assets),'assets')
