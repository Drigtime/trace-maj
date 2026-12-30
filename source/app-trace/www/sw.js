/* Hors ligne. outils/site_pwa.py remplit H (empreinte de chaque fichier) et V à chaque version : un fichier abîmé ou d'une autre version
   fait échouer l'installation, et l'ancienne version reste en service. */
const V='trace-36', F=['./','index.html','style.css','moves.js','figures.js','app.js','langue.js','langue-en.js','langue-es.js','langue-de.js','carnet.js','patinoire.js','comparer.js','maj.js','installer.js','signaler.js','parcours.js','erreurs.js','enchainer.js','perso.js','patineur.js','corps.js','three-0.159.min.js','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png','fonts/barlow-400.woff2','fonts/barlow-500.woff2','fonts/barlow-700.woff2'];
const H={};
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(F.map(f=>new Request(f,{cache:'reload',...(H[f]?{integrity:H[f]}:{})})))).catch(x=>caches.delete(V).then(()=>{throw x}))));
self.addEventListener('message',e=>{if(e.data==='passe')self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V&&x.startsWith('trace-')).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method==='GET'&&new URL(e.request.url).origin===location.origin)e.respondWith(caches.open(V).then(c=>c.match(e.request,{ignoreSearch:true})).then(r=>r||fetch(e.request)))});
