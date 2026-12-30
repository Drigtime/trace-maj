/* CARNET D'ENTRAÎNEMENT. Tout reste dans le téléphone (localStorage `trace-carnet`).
   Deux carnets séparés : `d` donne la discipline de la séance, et il y a un brouillon par discipline (version 3).
   Une séance : {id, d:'freestyle' | 'artistique', date:'AAAA-MM-JJ', duree (minutes, 0 si non notée), note, moves:[{m:id du mouvement, r:0 bloqué | 1 ça vient | 2 réussi, e:étape qui bloque ou null, c:0 | 1 côté, null = les deux}]} */
window.Carnet=({nomNiv,manque,T,DISC,liste,mem,garde,dit,app,etats,apresRestaure,parcours})=>{
const CLE='trace-carnet',$=s=>app.querySelector(s),R=[$t('Bloqué'),$t('Ça vient'),$t('Réussi')],DUREES=[30,45,60,90,120];
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),mv=id=>T.find(m=>m.id===id);
const jour=(d=new Date())=>`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,0)}-${String(d.getDate()).padStart(2,0)}`;
const enDate=s=>{const[a,m,j]=s.split('-').map(Number);return new Date(a,m-1,j)};
const depuis=s=>Math.round((enDate(jour())-enDate(s))/864e5);
const ilya=s=>{const n=depuis(s);return n<=0?$t("aujourd'hui"):n===1?$t('hier'):n<14?`${$t('il y a {0} jours',n)}`:n<60?`${$t('il y a {0} semaines',Math.round(n/7))}`:`${$t('il y a {0} mois',Math.round(n/30))}`};
const lisible=s=>{const d=enDate(s),o={weekday:'long',day:'numeric',month:'long'};if(d.getFullYear()!==new Date().getFullYear())o.year='numeric';const t=d.toLocaleDateString(Langue.locale,o);return t[0].toUpperCase()+t.slice(1)};
const temps=n=>n<60?`${$t('{0} min',n)}`:`${Math.floor(n/60)} h${n%60?' '+String(n%60).padStart(2,0):''}`;
/* contrôle de ce qui est lu (mémoire ou fichier de sauvegarde) */
/* avant la version 2, Canon avant avait 4 étapes au lieu de 6 */
const maj=(s,v)=>{if(!(v>=2)&&s&&Array.isArray(s.moves))s.moves.forEach(x=>{if(x&&x.m==='canon-avant'&&[0,1,2,3].includes(x.e))x.e=[0,2,3,4][x.e]});return s};
const propre=s=>{if(!s||!/^\d{4}-\d\d-\d\d$/.test(s.date)||isNaN(enDate(s.date))||!Number.isFinite(+s.id))return null;const vu=new Set;
  const d=DISC[s.d]?s.d:'freestyle';
  return{id:+s.id,d,date:s.date,duree:Math.max(0,Math.min(1440,Math.round(+s.duree)||0)),note:String(s.note||'').slice(0,2000),
    moves:(Array.isArray(s.moves)?s.moves:[]).filter(x=>x&&mv(x.m)&&mv(x.m).disc===d&&[0,1,2].includes(x.r)&&!vu.has(x.m)&&vu.add(x.m)).map(x=>({m:x.m,r:x.r,e:x.r<2&&Number.isInteger(x.e)&&x.e>=0&&x.e<mv(x.m).steps.length?x.e:null,c:x.c===0||x.c===1?x.c:null}))}};
let L=[],br={},stock=true,avis='';
try{const j=JSON.parse(localStorage.getItem(CLE));if(j){L=(j.seances||[]).map(s=>propre(maj(s,j.v))).filter(Boolean);for(const[d,b]of j.v>=3?Object.entries(j.brouillon||{}):[['freestyle',j.brouillon]]){const x=DISC[d]&&b&&propre(maj({...b,d},j.v));if(x)br[d]=x}}}catch(e){}
const ecrit=()=>{try{localStorage.setItem(CLE,JSON.stringify({v:3,seances:L,brouillon:br}));stock=true}catch(e){stock=false}return stock};
const tri=()=>L.sort((a,b)=>b.date.localeCompare(a.date)||b.id-a.id);tri();
const histo=id=>L.flatMap(s=>s.moves.filter(x=>x.m===id).map(x=>({...x,date:s.date}))); // du plus récent au plus ancien
const ici=()=>L.filter(s=>s.d===mem.disc),long=()=>DISC[mem.disc].long;
const vide=()=>({id:Date.now(),d:mem.disc,date:jour(),duree:0,note:'',moves:[]});
const etape=(x,m)=>x.e===null?'':`${$t('étape {0}, {1}',x.e+1,dit(m.steps[x.e].t,x.c===1||x.c===null&&mem.cote[m.id]===1).replace(/^./,c=>Langue.bas(c)))}`;

/* quoi travailler : ce qui bloque, puis ce qui vient, puis ce qui se perd, puis une nouveauté */
const idees=()=>{const l=[];for(const m of liste()){const h=histo(m.id),x=h[0],et=mem.etat[m.id]|0;
    if(x&&x.r===0)l.push({m,x,p:0,t:x.e!==null?`${$t('Tu bloquais {0} : {1}.',ilya(x.date),etape(x,m))}`:`${$t('Tu bloquais {0}.',ilya(x.date))}`});
    else if(x&&x.r===1)l.push({m,x,p:1,t:x.e!==null?`${$t('Ça venait {0}. À revoir : {1}.',ilya(x.date),etape(x,m))}`:`${$t('Ça venait {0}. Continue dessus.',ilya(x.date))}`});
    else if(x&&et<2)l.push(h[1]&&h[1].r===2?{m,x,p:1,acquis:1,t:$t('Réussi deux séances de suite.')}:{m,x,p:2,t:`${$t('Réussi {0}. Confirme-le à la prochaine séance.',ilya(x.date))}`});
    else if(x&&depuis(x.date)>=21)l.push({m,x,p:3,t:`${$t('Acquis, mais pas retravaillé depuis {0} jours.',depuis(x.date))}`});
    else if(!x&&et<2&&!m.alerte)l.push({m,p:4,niv:m.niv+(manque(m).length?100:0)-et*.5,t:et?$t('Tu as suivi les étapes. À essayer sur la glace.'):`${$t('Nouveau pour toi. {0}.',nomNiv(m.niv))}`})}
  l.sort((a,b)=>a.p-b.p||(a.p===4?a.niv-b.niv:a.x.date.localeCompare(b.x.date)));
  const anciens=l.filter(i=>i.p<4),neufs=l.filter(i=>i.p===4);return anciens.length?[...anciens.slice(0,3),...neufs.slice(0,1)].slice(0,3):neufs.slice(0,3)};

/* la barre du haut, la même sur les deux onglets : elle reste visible quand on défile */
const ROUE='<svg viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"><path d="'+(()=>{let d='';for(let i=0;i<8;i++)for(const[a,r]of[[-13,7.3],[-8,9.9],[8,9.9],[13,7.3]]){const t=(i*45+a)*Math.PI/180;d+=(d?'L':'M')+(12+r*Math.sin(t)).toFixed(2)+' '+(12-r*Math.cos(t)).toFixed(2)}return d+'Z'})()+'"/><circle cx="12" cy="12" r="3.1"/></g></svg>';
/* un point sur la roue quand plusieurs séances n'ont pas encore de copie */
const rappel=()=>aCopier()>=5,roue=()=>`<a class="roue" href="#reglages" aria-label="${rappel()?$t('Réglages, sauvegarde conseillée'):$t('Réglages')}">${ROUE}${rappel()?'<i class="point"></i>':''}</a>`;
const onglets=o=>`<div class="barre"><nav class="seg onglets" aria-label="${$t('Parties de l\'app')}">${[['accueil',$t('Mouvements')],['carnet',$t('Entraînement')]].map(([h,t],i)=>`<a href="#${h}"${o===i?' aria-current="page"':''}>${t}</a>`).join('')}</nav>${roue()}</div>`;
const barres=h=>`<span class="traces" role="img" aria-label="${$t('Dernières séances, de la plus ancienne à la plus récente : {0}',h.slice(0,8).reverse().map(x=>Langue.bas(R[x.r])).join(', '))}">${h.slice(0,8).reverse().map(x=>`<i class="r${x.r}"></i>`).join('')}</span>`;
const bilan=()=>{const L=ici(),m=jour().slice(0,7),l=L.filter(s=>s.date.startsWith(m)),n=l.reduce((a,s)=>a+s.duree,0);
  if(!l.length)return L.length?`${$t('Aucune séance ce mois-ci. Dernière séance : {0}.',ilya(L[0].date))}`:'';
  return `${$t('{0} séance{1} ce mois-ci{2}.',l.length,Langue.s(l.length),n?`${$t(', {0} de patinage',temps(n))}`:'')}`};
/* les premiers éléments, puis le reste replié */
const replie=(l,n,balise,plus)=>l.length<=n+1?`<ul class="${balise}">${l.join('')}</ul>`:`<ul class="${balise}">${l.slice(0,n).join('')}</ul><details><summary>${plus(l.length-n)}</summary><ul class="${balise}">${l.slice(n).join('')}</ul></details>`;
const page=()=>{
  const L=ici(),faits=liste().map(m=>[m,histo(m.id)]).filter(x=>x[1].length).sort((a,b)=>b[1][0].date.localeCompare(a[1][0].date)),id=idees(),P=parcours();
  app.className='fiche carnet parcours';
  app.innerHTML=`${onglets(1)}<div class="pad"><h1>${$t('Entraînement')}</h1><p class="r">${bilan()||$t('Note chaque séance : ce que tu as travaillé et ce qui bloque. L\'app te dira quoi reprendre la fois suivante.')}</p>
  ${stock?'':$t('<p class="doute">Le stockage est bloqué ici : tes séances seront perdues en fermant. Utilise l’application installée.</p>')}
  ${P.semaine()}<p id="avis" role="status">${esc(avis)}</p>
  <a class="main" href="#seance">${br[mem.disc]?$t('Reprendre la séance en cours'):$t('Noter une séance')}</a>
  ${id.length?`<section><h2>${$t('À travailler')}</h2><ul class="idees">${id.map(i=>`<li><h3>${i.m.nom}</h3><p>${i.t}</p>${i.acquis?`<button data-acquis="${i.m.id}">${$t('Marquer comme acquis')}</button>`:`<a href="#${i.m.id}${i.x&&i.x.r<2&&i.x.e!==null?`${$t('-etapes-{0}">Revoir cette étape',i.x.e+1)}`:$t('">Ouvrir la fiche')}</a>`}</li>`).join('')}</ul></section>`:''}
  ${P.objectif()}
  ${faits.length?`<section><h2>${$t('Progression')}</h2><p class="leg"><span class="traces"><i class="r0"></i></span> ${$t('Bloqué')} <span class="traces"><i class="r1"></i></span> ${$t('Ça vient')} <span class="traces"><i class="r2"></i></span> ${$t('Réussi')}</p>${replie(faits.map(([m,h])=>`<li><a href="#${m.id}"><span><b>${m.nom}</b><small>${$t('{0} séance{1}, {2} {3}',h.length,Langue.s(h.length),Langue.bas(R[h[0].r]),ilya(h[0].date))}</small></span>${barres(h)}</a></li>`),4,'prog',n=>$t('Voir les {0} autres mouvements',n))}</section>`:''}
  ${L.length?`<section><h2>${$t('Séances')}</h2>${replie(L.map(s=>`<li><a href="#seance-${s.id}"><b>${lisible(s.date)}</b>${s.duree?`<span>${temps(s.duree)}</span>`:''}<small>${s.moves.map(x=>`${mv(x.m).nom} (${Langue.bas(R[x.r])})`).join(', ')||$t('Aucun mouvement noté')}</small>${s.note?`<em>${esc(s.note)}</em>`:''}</a></li>`),3,'hist',n=>$t('Voir les {0} séances plus anciennes',n))}</section>`:''}</div>`;
  P.branche(page);
  avis='';
  app.querySelectorAll('[data-acquis]').forEach(b=>b.onclick=()=>{mem.etat[b.dataset.acquis]=2;garde();avis=`${$t('{0} est marqué comme acquis.',mv(b.dataset.acquis).nom)}`;page()})};
const dis=t=>{const a=$('#avis');if(a){a.textContent=t;a.scrollIntoView({block:'center'})}};
/* SAUVEGARDE : un fichier pour toute la progression (les deux disciplines, les réglages, le personnage), sans les vidéos.
   La restauration ajoute sans rien effacer : le meilleur état de chaque mouvement est gardé. */
const EXTRA=['objectif','coche','semaine','ench','corps','cote','dernier','theme','debit','voix','auto','annonce','allure','vitesseV','lent','trace'];
const aCopier=()=>L.filter(s=>s.id>((mem.copie||{}).le||0)).length;
const pl=(n,k)=>$t(k,n,Langue.s(n));
const etatCopie=()=>{const c=mem.copie,n=aCopier();if(!c)return L.length||Object.values(mem.etat).some(v=>v)?$t('Aucune copie pour l\'instant. Tout est seulement sur ce téléphone.'):$t('Rien à sauvegarder pour l\'instant.');const d=new Date(c.le);
  return `${$t('Dernière copie {0}. {1}',ilya(jour(d)),n?`${$t('{0} séance{1} ajoutée{1} depuis.',n,Langue.s(n))}`:$t('Aucune nouvelle séance depuis.'))}`};
const contenu=()=>{const plus={};for(const k of EXTRA)if(mem[k]!==undefined)plus[k]=mem[k];return{app:'trace',v:3,le:Date.now(),disc:mem.disc,seances:L,etat:mem.etat,fav:mem.fav,plus}};
const compte=j=>{const l=[pl(j.seances.length,'{0} séance{1}')],e=T.filter(m=>(j.etat||{})[m.id]===2).length,f=T.filter(m=>(j.fav||{})[m.id]).length,c=Object.values((j.plus||{}).ench||{}).reduce((a,x)=>a+(Array.isArray(x)?x.length:0),0);
  if(e)l.push(pl(e,'{0} mouvement{1} acquis'));if(f)l.push(pl(f,'{0} favori{1}'));if(c)l.push(pl(c,'{0} enchaînement{1}'));return l.length>1?l.slice(0,-1).join(', ')+$t(' et ')+l[l.length-1]:l[0]};
const sauve=()=>{const j=contenu(),fait=()=>{mem.copie={le:j.le};garde()},nom=`trace-sauvegarde-${jour()}.json`,t=JSON.stringify(j,null,1);
  /* iPhone : une app installée ne sait pas toujours télécharger, on passe par le menu de partage (« Enregistrer dans Fichiers ») */
  if(Installer.ios&&navigator.canShare){const f=new File([t],nom,{type:'application/json'});if(navigator.canShare({files:[f]})){navigator.share({files:[f]}).then(()=>{fait();sauvegarde();dis($t('Copie enregistrée.'))},e=>dis(e&&e.name==='AbortError'?$t('La copie n\'a pas été enregistrée.'):$t('Le partage n\'a pas marché. Réessaie.')));return}}
  const a=document.createElement('a'),u=URL.createObjectURL(new Blob([t],{type:'application/json'}));a.href=u;a.download=nom;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),5e3);fait();sauvegarde();dis($t('Copie envoyée dans tes téléchargements.'))};
const lis=async e=>{const f=e.target.files[0];e.target.value='';if(!f)return;let j;
  try{if(f.size>5e6)throw 0;j=JSON.parse(await f.text());if(!j||j.app!=='trace'||!Array.isArray(j.seances))throw 0;j.seances=j.seances.map(s=>propre(maj(s,j.v))).filter(Boolean)}
  catch(x){dis($t('Ce fichier n\'est pas une copie de l\'app. Choisis un fichier trace-sauvegarde ou carnet-patinage.'));return}
  const la=new Set(L.map(s=>s.id)),n=j.seances.filter(s=>!la.has(s.id)).length,z=$('#apercu');z.innerHTML=`<h3>${$t('Cette copie contient')}</h3><p>${compte(j)}${Number.isFinite(j.le)?`${$t(', enregistrés {0}',ilya(jour(new Date(j.le))))}`:''}. ${L.length?`${$t('{0} Rien de ce que tu as ici ne sera effacé.',n?`${$t('{0} séance{1} {1|n’est|ne sont} pas encore sur ce téléphone.',n,Langue.s(n))}`:$t('Toutes ces séances sont déjà sur ce téléphone.'))}`:''}</p><button class="main" id="ok">${$t('Restaurer cette copie')}</button><button class="main second" id="non">${$t('Annuler')}</button>`;
  dis('');z.scrollIntoView({block:'center'});$('#non').onclick=()=>z.innerHTML='';$('#ok').onclick=()=>restaure(j)};
const objet=x=>x&&typeof x==='object'&&!Array.isArray(x)?x:{};
const restaure=j=>{const la=new Set(L.map(s=>s.id)),neuf=j.seances.filter(s=>!la.has(s.id)&&la.add(s.id)),vierge=!L.length&&!Object.keys(mem.etat).length;L.push(...neuf);tri();
  for(const m of T){const v=objet(j.etat)[m.id];if([1,2].includes(v)&&v>(mem.etat[m.id]|0))mem.etat[m.id]=v;if(objet(j.fav)[m.id])mem.fav[m.id]=1;if(objet(objet(j.plus).cote)[m.id]===1&&mem.cote[m.id]===undefined)mem.cote[m.id]=1}
  const p=objet(j.plus);if(p.objectif)mem.objectif={...objet(p.objectif),...mem.objectif};if(p.semaine&&!mem.semaine)mem.semaine=Math.max(0,Math.min(5,+p.semaine|0));if(p.coche)mem.coche={...objet(p.coche),...mem.coche};
  for(const d in DISC){for(const e of Array.isArray(objet(p.ench)[d])?p.ench[d]:[]){if(!e)continue;const l=Array.isArray(e.l)?e.l.filter(x=>Array.isArray(x)&&mv(x[0])).map(x=>[x[0],x[1]?1:0]).slice(0,8):[];mem.ench=mem.ench||{};const z=mem.ench[d]=mem.ench[d]||[];if(+e.id&&!z.some(y=>y.id===+e.id))z.push({id:+e.id,nom:String(e.nom||$t('Enchaînement')).slice(0,60),l})}
    const c=objet(objet(p.corps)[d]),k=(v,n)=>Number.isInteger(v)&&v>=0&&v<n?v:0;if(c.sexe&&!(mem.corps||{})[d])mem.corps={...mem.corps,[d]:{sexe:c.sexe==='F'?'F':'H',teint:k(c.teint,4),cheveux:k(c.cheveux,4),tenue:k(c.tenue,3),jambes:k(c.jambes,2)}};
    const q=objet(objet(p.dernier)[d]);if(mv(q.id)&&!(mem.dernier||{})[d])mem.dernier={...mem.dernier,[d]:{id:q.id,e:Math.max(1,+q.e|0)}}}
  /* téléphone neuf : les réglages reviennent aussi */
  if(vierge){if(['','light','dark'].includes(p.theme))mem.theme=p.theme;if([.8,1,1.25].includes(p.debit))mem.debit=p.debit;for(const k of['voix','auto','annonce','lent'])if(typeof p[k]==='boolean')mem[k]=p[k];if(['carre','pied'].includes(p.trace))mem.trace=p.trace}
  if(!mem.disc)mem.disc=DISC[j.disc]?j.disc:(neuf[0]||{d:'freestyle'}).d;garde();
  const ok=ecrit();apresRestaure();sauvegarde();dis(!ok?$t('Le stockage est plein ou bloqué : la copie n\'a pas pu être restaurée.'):neuf.length?`${$t('{0} séance{1} ajoutée{1} à ton carnet. Le reste est à jour.',neuf.length,Langue.s(neuf.length))}`:$t('Toutes ces séances étaient déjà là. Le reste est à jour.'))};
const sauvegarde=()=>{app.className='fiche carnet';
  app.innerHTML=`<nav class="top">${Retour(0,'accueil')}</nav><div class="pad"><h1>${$t('Sauvegarde')}</h1><p class="r">${etatCopie()}</p><p id="avis" role="status"></p>
  <button class="main" id="sauve">${$t('Enregistrer une copie')}</button>
  <p class="petit">${$t('La copie contient {0}, avec tes objectifs, tes réglages et ton personnage, pour les deux disciplines. Tes vidéos n\'y sont pas. Range le fichier hors du téléphone, dans ton Drive ou par mail, pour le retrouver s\'il est perdu.',(c=>c===pl(0,'{0} séance{1}')?$t('tes séances'):c)(compte(contenu())))}</p>
  <section><h2>${$t('Restaurer')}</h2><p>${$t('Après un changement de téléphone ou une réinstallation, choisis le fichier de ta copie.')}</p><label class="ajout" for="cfile">${$t('Choisir une copie')}<input id="cfile" type="file" accept="application/json,.json"></label><div id="apercu"></div></section></div>`;
  $('#sauve').onclick=sauve;$('#cfile').onchange=lis};

/* noter ou corriger une séance ; une nouvelle séance est gardée en brouillon à chaque geste */
const seance=(id,avec)=>{
  const vieux=id?ici().find(s=>s.id===id):null;if(id&&!vieux){location.replace('#carnet');return}
  const S=vieux?JSON.parse(JSON.stringify(vieux)):br[mem.disc]||vide(),note=()=>{const A=$('#avis');if(A)A.textContent='';if(!vieux){br[S.d]=S;ecrit()}};
  if(avec&&mv(avec)&&mv(avec).disc===S.d&&!S.moves.some(x=>x.m===avec)){S.moves.push({m:avec,r:1,e:null,c:null});note()}
  const ligne=m=>{const x=S.moves.find(y=>y.m===m.id),b=(a,v,t,on)=>`<button data-${a}="${v}" aria-pressed="${on}">${t}</button>`;
    return `<button class="mvt" data-mv aria-expanded="${!!x}"><span>${m.nom}</span><i>${x?$t('Retirer'):$t('Ajouter')}</i></button>${x?`<div class="det"><div class="seg three" role="group" aria-label="${$t('Résultat')}">${R.map((t,i)=>b('r',i,t,x.r===i)).join('')}</div>
    <div class="seg three" role="group" aria-label="${$t('Côté travaillé')}">${b('c','',$t('Les deux côtés'),x.c===null)}${m.cotes.map((t,i)=>b('c',i,t,x.c===i)).join('')}</div>
    ${x.r<2?`<label>${$t('Étape qui bloque')}<select data-e><option value="">${$t('Aucune en particulier')}</option>${m.steps.map((s,i)=>`<option value="${i}"${x.e===i?' selected':''}>${i+1}. ${dit(s.t,x.c===1)}</option>`).join('')}</select></label>`:''}</div>`:''}`};
  app.className='fiche carnet';
  app.innerHTML=`<nav class="top"><a href="#carnet">${$t('‹ Entraînement')}</a></nav><form class="pad" novalidate><h1>${vieux?$t('Corriger la séance'):$t('Noter une séance')}</h1>
  <label>${$t('Date')}<input type="date" id="date" value="${S.date}" max="${jour()}"></label>
  <h2>${$t('Durée')}</h2><div class="chips" role="group" aria-label="${$t('Durée')}">${[...new Set([...DUREES,...(S.duree?[S.duree]:[])])].sort((a,b)=>a-b).map(n=>`<button type="button" data-n="${n}" aria-pressed="${S.duree===n}">${temps(n)}</button>`).join('')}</div>
  <h2>${$t('Mouvements travaillés')}</h2><ul class="mvts">${liste().map(m=>`<li data-m="${m.id}">${ligne(m)}</li>`).join('')}</ul>
  <label>${$t('Remarques')}<textarea id="note" rows="4" maxlength="2000" placeholder="${$t('Glace, sensations, ce que tu veux retenir')}">${esc(S.note)}</textarea></label>
  <p id="avis" role="alert"></p><button class="main" type="submit">${$t('Enregistrer la séance')}</button><button class="main second" type="button" id="suppr">${vieux?$t('Supprimer la séance'):$t('Effacer ce brouillon')}</button></form>`;
  const F=$('form');
  F.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.type==='submit'&&!b.closest('.mvts'))return;
    if(b.id==='suppr'){if(!b.dataset.sur){b.dataset.sur=1;b.textContent=vieux?$t('Confirmer la suppression'):$t('Confirmer');return}
      if(vieux)L=L.filter(s=>s.id!==id);else delete br[S.d];ecrit();avis=vieux?$t('Séance supprimée.'):$t('Brouillon effacé.');location.hash='carnet';return}
    if(b.dataset.n){const n=+b.dataset.n;S.duree=S.duree===n?0:n;F.querySelectorAll('[data-n]').forEach(z=>z.setAttribute('aria-pressed',+z.dataset.n===S.duree));note();return}
    const li=b.closest('[data-m]');if(!li)return;e.preventDefault();const m=mv(li.dataset.m),x=S.moves.find(y=>y.m===m.id);let q='[data-mv]';
    if('mv' in b.dataset){if(x)S.moves.splice(S.moves.indexOf(x),1);else S.moves.push({m:m.id,r:1,e:null,c:null})}
    else if(b.dataset.r){x.r=+b.dataset.r;if(x.r===2)x.e=null;q=`[data-r="${x.r}"]`}
    else if('c' in b.dataset){x.c=b.dataset.c===''?null:+b.dataset.c;q=`[data-c="${b.dataset.c}"]`}
    li.innerHTML=ligne(m);li.querySelector(q).focus({preventScroll:true});note()});
  F.addEventListener('input',e=>{const t=e.target;if(t.id==='note')S.note=t.value;else if(t.id==='date')S.date=t.value;else if('e' in t.dataset)S.moves.find(y=>y.m===t.closest('[data-m]').dataset.m).e=t.value===''?null:+t.value;if(S.date)note()});
  F.onsubmit=e=>{e.preventDefault();const A=$('#avis');
    if(!/^\d{4}-\d\d-\d\d$/.test(S.date)||S.date>jour()){A.textContent=S.date>jour()?$t('Choisis une date passée ou celle d\'aujourd\'hui.'):$t('Choisis la date de la séance.');return}
    if(!S.moves.length&&!S.duree&&!S.note.trim()){A.textContent=$t('Ajoute au moins un mouvement, une durée ou une remarque.');return}
    const av=L,ab={...br};L=[...L.filter(s=>s.id!==S.id),S];tri();if(!vieux)delete br[S.d];
    if(!ecrit()){L=av;br=ab;A.textContent=$t('La séance n\'a pas pu être enregistrée : le stockage est plein ou bloqué. Libère de la place, puis réessaie.');return}
    for(const x of S.moves)if(!mem.etat[x.m])mem.etat[x.m]=1;garde();avis=(Installer.garde(),vieux)?$t('Séance corrigée.'):$t('Séance enregistrée.');location.hash='carnet'}};
const surFiche=m=>{const h=histo(m.id),x=h[0];return `${x?`<p class="vu">${$t('Travaillé dans {0} séance{1}, {2} {3}{4}. {5}',h.length,Langue.s(h.length),Langue.bas(R[x.r]),ilya(x.date),x.e!==null?` : ${etape(x,m)}`:'',barres(h))}</p>`:''}<a class="main second" href="#seance-avec-${m.id}">${$t('Noter dans une séance')}</a>`};
/* true si l'adresse appartient au carnet */
const route=(h,ouvre)=>{const v=/^seance-avec-(.+)$/.exec(h),q=/^seance-(\d+)$/.exec(h),d=v?(mv(v[1])||{}).disc:q?(L.find(s=>s.id===+q[1])||{}).d:null;if(d)ouvre(d);
  if(h==='carnet'){page();return true}if(h==='seance'){seance();return true}
  let r=/^seance-(\d+)$/.exec(h);if(r){seance(+r[1]);return true}r=/^seance-avec-(.+)$/.exec(h);if(r){seance(0,r[1]);return true}return false};
/* résultat noté depuis le mode patinoire : il rejoint la séance en cours */
const ajoute=(id,r,c)=>{const S=br[mem.disc]=br[mem.disc]||vide(),x=S.moves.find(y=>y.m===id);if(x){x.r=r;if(r===2)x.e=null;if(x.c!==null&&x.c!==c)x.c=null}else S.moves.push({m:id,r,e:null,c});if(!mem.etat[id]){mem.etat[id]=1;garde()}return ecrit()};
/* séances de la semaine, du lundi au dimanche, et semaines de suite où l'objectif est atteint */
const semaine=()=>{const lundi=k=>{const d=new Date();d.setHours(12,0,0,0);d.setDate(d.getDate()-(d.getDay()+6)%7+7*k);return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,0)+'-'+String(d.getDate()).padStart(2,0)},n=k=>{const a=lundi(k),b=lundi(k+1);return ici().filter(s=>s.date>=a&&s.date<b).length},but=mem.semaine||0;let serie=0;if(but)for(let k=n(0)>=but?0:-1;k>-200&&n(k)>=but;k--)serie++;return{n:n(0),serie}};
return{route,onglets,roue,rappel,surFiche,ajoute,semaine,sauvegarde,etatCopie};
};
