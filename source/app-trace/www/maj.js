/* MISES À JOUR de l'APK, sans magasin d'applications.
   VERSION : à changer à chaque version (signaler.js la lit aussi). DEPOT : 'pseudo/trace-maj', le dépôt GitHub public qui contient version.json ; l'APK est dans ses Releases (la 0.33 le lit encore dans main/trace.apk). Vide : rien n'est vérifié.
   L'app lit version.json au plus une fois par jour, sans rien envoyer sur la personne. Elle n'installe rien : elle ouvre le téléchargement dans le navigateur, puis Android demande l'accord.
   La version web n'est pas concernée : elle est toujours à jour. */
window.Maj=(()=>{
const VERSION='0.36',DEPOT='Drigtime/trace-maj',CLE='trace-maj',JOUR=864e5;
const actif=()=>!!(DEPOT&&window.Telephone);
let s={auto:true,vu:0,v:'',notes:[],tait:''};
const num=v=>String(v).split('.').map(Number),neuve=v=>{const a=num(v),b=num(VERSION);for(let i=0;i<Math.max(a.length,b.length);i++){const d=(a[i]||0)-(b[i]||0);if(d)return d>0}return false};
const propre=j=>j&&/^\d{1,3}(\.\d{1,4}){1,2}$/.test(j.version)?{v:j.version,notes:(Array.isArray(j.nouveautes)?j.nouveautes:[]).filter(x=>typeof x==='string').slice(0,6).map(x=>x.slice(0,200))}:null;
try{const j=JSON.parse(localStorage.getItem(CLE));if(j){const p=propre({version:j.v,nouveautes:j.notes});s={auto:j.auto!==false,vu:+j.vu||0,v:p?p.v:'',notes:p?p.notes:[],tait:String(j.tait||'')}}}catch(e){}
const garde=()=>{try{localStorage.setItem(CLE,JSON.stringify(s))}catch(e){}};
const apk=()=>`https://github.com/${DEPOT}/releases/download/v${s.v}/trace.apk`;
const esc=t=>t.replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
/* renvoie 'neuve', 'ok' ou 'erreur' */
const cherche=async()=>{const c=new AbortController,t=setTimeout(()=>c.abort(),8000);
  try{const r=await fetch(`https://raw.githubusercontent.com/${DEPOT}/main/version.json`,{cache:'no-store',credentials:'omit',referrerPolicy:'no-referrer',signal:c.signal});if(!r.ok)return 'erreur';
    const p=propre(await r.json());if(!p)return 'erreur';s.v=p.v;s.notes=p.notes;s.vu=Date.now();garde();return neuve(p.v)?'neuve':'ok'}catch(e){return 'erreur'}finally{clearTimeout(t)}};
const prete=()=>actif()&&s.v&&neuve(s.v);
const contenu=()=>`<h2>Mise à jour ${s.v} disponible</h2>${s.notes.length?`<ul>${s.notes.map(n=>`<li>${esc(n)}</li>`).join('')}</ul>`:''}<a class="main" href="${apk()}">Télécharger</a><p class="petit">Ouvre ensuite le fichier trace.apk. Tes séances et tes réglages restent en place.</p>`;
const bandeau=()=>prete()&&s.tait!==s.v?`<section class="maj" aria-label="Mise à jour">${contenu()}<button class="lien" id="maj-tait">Plus tard</button></section>`:'';
const branche=z=>{const b=z.querySelector('#maj-tait');if(b)b.onclick=()=>{s.tait=s.v;garde();b.closest('.maj').remove()}};
/* au lancement ; `montre` redessine l'accueil si une version vient d'être trouvée */
const auto=async montre=>{if(actif()&&s.auto&&navigator.onLine!==false&&Math.abs(Date.now()-s.vu)>JOUR&&await cherche()==='neuve'&&s.tait!==s.v)montre()};
const reglage=()=>`<section class="majr"><h2>Mises à jour</h2><p>Version installée : ${VERSION}.${actif()?'':' La version web se met à jour toute seule.'}</p>${actif()?`<p>Une fois par jour, l'app demande à GitHub s'il existe une version plus récente. Rien sur toi ni sur tes séances n'est envoyé.</p><div class="seg" role="group" aria-label="Vérification automatique"><button data-maj="1" aria-pressed="${s.auto}">Automatique</button><button data-maj="0" aria-pressed="${!s.auto}">Seulement à la main</button></div><button class="main second" id="maj-voir">Vérifier maintenant</button><div id="maj-res" role="status">${prete()?contenu():''}</div>`:''}</section>`;
const brancheReglage=z=>{z.querySelectorAll('[data-maj]').forEach(b=>b.onclick=()=>{s.auto=b.dataset.maj==='1';garde();z.querySelectorAll('[data-maj]').forEach(x=>x.setAttribute('aria-pressed',x===b))});
  const b=z.querySelector('#maj-voir');if(b)b.onclick=async()=>{const r=z.querySelector('#maj-res');b.disabled=true;r.innerHTML='<p>Vérification…</p>';const e=await cherche();b.disabled=false;r.innerHTML=e==='neuve'?contenu():e==='ok'?'<p>Tu as déjà la dernière version.</p>':"<p>La vérification n'a pas abouti. Vérifie ta connexion, puis réessaie.</p>"}};
return{VERSION,bandeau,branche,auto,reglage,brancheReglage}})();
