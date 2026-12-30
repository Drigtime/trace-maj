/* SIGNALEMENTS : dire qu'un mouvement est faux. Tout est d'abord gardé dans le téléphone (localStorage `trace-signal`).
   LIEN : lien prérempli du Google Form, où chaque réponse est l'un des mots de CHAMPS (voir outils/formulaire-google.gs). Vide : on partage le texte à la main.
   L'app n'envoie rien toute seule : elle ouvre le formulaire rempli dans le navigateur, et la personne appuie sur Envoyer. */
window.Signaler=({T,DISC,mem,app,dit})=>{
const VERSION=window.Maj.VERSION,LIEN='https://docs.google.com/forms/d/e/1FAIpQLScelQR8FSrFC4OqaW5106RWzejVksLP8QWtJMm_9nExfFu-BA/viewform?usp=pp_url&entry.1140804244=MOUVEMENT&entry.708452295=ESPACE&entry.1433820144=ETAPE&entry.1158637895=COTE&entry.521534655=PROBLEME&entry.980323940=COMMENTAIRE&entry.649219364=VIDEO&entry.1951854357=VERSION&entry.682882931=CODE',CLE='trace-signal',MAX=200,$=s=>app.querySelector(s);
const TYPES=['Ordre des pieds','Trajet des pieds','Sens ou rotation','Posture du personnage','Texte ou étape','Vidéo ou lien','Autre'];
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),mv=id=>T.find(m=>m.id===id);
const propre=x=>{const m=x&&mv(x.m);if(!m||!Number.isFinite(+x.id)||!TYPES.includes(x.type))return null;
  return{id:+x.id,m:m.id,type:x.type,e:Number.isInteger(x.e)&&x.e>=0&&x.e<m.steps.length?x.e:null,c:x.c===1?1:0,note:String(x.note||'').slice(0,800),video:String(x.video||'').slice(0,300),v:String(x.v||'').slice(0,12),etat:[0,1,2].includes(x.etat)?x.etat:0}};
let L=[],code='';
try{const j=JSON.parse(localStorage.getItem(CLE));if(j){L=(j.liste||[]).map(propre).filter(Boolean);code=/^[A-Z2-9]{6}$/.test(j.code)?j.code:''}}catch(e){}
if(!code){const A='ABCDEFGHJKLMNPQRSTUVWXYZ23456789';code=[...crypto.getRandomValues(new Uint8Array(6))].map(n=>A[n%32]).join('')}
const ecrit=()=>{try{localStorage.setItem(CLE,JSON.stringify({code,liste:L}));return true}catch(e){return false}};
const etape=x=>{const m=mv(x.m);return x.e===null?'Tout le mouvement':`Étape ${x.e+1} : ${dit(m.steps[x.e].t,x.c===1)}`};
const quand=x=>new Date(x.id).toLocaleDateString('fr-FR',{day:'numeric',month:'long'});
const CHAMPS=x=>{const m=mv(x.m);return{MOUVEMENT:`${m.nom} (${m.id})`,ESPACE:DISC[m.disc].nom,ETAPE:etape(x),COTE:m.cotes[x.c],PROBLEME:x.type,COMMENTAIRE:x.note||'-',VIDEO:x.video||'-',VERSION:x.v,CODE:code}};
const lien=x=>{const c=CHAMPS(x);return LIEN.replace(new RegExp(`=(${Object.keys(c).join('|')})(?=&|$)`,'g'),(_,k)=>'='+encodeURIComponent(c[k]))};
const texte=x=>{const c=CHAMPS(x);return`Tracé, signalement\nMouvement : ${c.MOUVEMENT}\nEspace : ${c.ESPACE}\nÉtape : ${c.ETAPE}\nCôté : ${c.COTE}\nProblème : ${c.PROBLEME}\nCommentaire : ${c.COMMENTAIRE}\nVidéo : ${c.VIDEO}\nVersion : ${c.VERSION}\nCode : ${c.CODE}`};
const attente=()=>L.filter(x=>x.etat<2).length;
const dis=s=>{const a=$('#avis');if(a)a.textContent=s};
const copie=async t=>{try{await navigator.clipboard.writeText(t);return true}catch(e){const z=document.createElement('textarea');z.value=t;z.style.cssText='position:fixed;opacity:0';document.body.append(z);z.select();let ok=false;try{ok=document.execCommand('copy')}catch(x){}z.remove();return ok}};
const partage=async t=>{if(window.Telephone&&window.Telephone.partage){window.Telephone.partage(t);return}
  if(navigator.share)try{await navigator.share({text:t});return}catch(e){if(e.name==='AbortError')return}
  dis(await copie(t)?'Texte copié. Colle-le dans un message.':"Le texte n'a pas pu être copié.")};

const formulaire=(m,e0)=>{const c=mem.cote[m.id]===1?1:0;let type='';
  app.className='fiche carnet signal';
  app.innerHTML=`<nav class="top"><a href="#${m.id}">‹ ${m.nom}</a></nav><div class="pad"><h1>Signaler une erreur</h1><p class="r">${m.nom}, ${m.cotes[c].toLowerCase()}. Dis ce qui ne ressemble pas au vrai mouvement.</p>
  <form novalidate><h2 id="qt">Qu'est-ce qui ne va pas ?</h2><div class="chips" role="group" aria-labelledby="qt">${TYPES.map(t=>`<button type="button" data-t="${t}" aria-pressed="false">${t}</button>`).join('')}</div>
  <label>À quel moment ?<select id="et"><option value="">Tout le mouvement</option>${m.steps.map((s,i)=>`<option value="${i}" ${i===e0?'selected':''}>${i+1}. ${esc(dit(s.t,c===1))}</option>`).join('')}</select></label>
  <label>Ce que tu vois, et ce qu'il faudrait<textarea id="no" rows="4" maxlength="800" placeholder="Exemple : le pied droit devrait passer devant, pas derrière."></textarea></label>
  <label>Lien d'une vidéo qui montre le bon geste (facultatif)<input type="url" id="vi" maxlength="300" inputmode="url" autocomplete="off" placeholder="https://"></label>
  <p id="avis" role="status"></p><button class="main">Enregistrer le signalement</button></form>
  <p class="petit">Le signalement est gardé sur ce téléphone, même sans réseau. Il contient la version de l'app et un code tiré au hasard (${code}), qui relie tes signalements entre eux. N'écris pas d'information personnelle.</p></div>`;
  app.querySelectorAll('[data-t]').forEach(b=>b.onclick=()=>{type=b.dataset.t;app.querySelectorAll('[data-t]').forEach(z=>z.setAttribute('aria-pressed',z===b));dis('')});
  $('form').onsubmit=e=>{e.preventDefault();const note=$('#no').value.trim(),video=$('#vi').value.trim();
    if(!type){dis("Choisis d'abord ce qui ne va pas.");return $('[data-t]').focus()}
    if(type==='Autre'&&!note){dis('Explique en quelques mots ce qui ne va pas.');return $('#no').focus()}
    if(video&&!/^https?:\/\/\S+\.\S+$/i.test(video)){dis('Le lien doit commencer par https://');return $('#vi').focus()}
    const v=$('#et').value,x={id:Date.now(),m:m.id,type,e:v===''?null:+v,c,note,video,v:VERSION,etat:0};L.unshift(x);while(L.length>MAX){const i=L.map(y=>y.etat).lastIndexOf(2);L.splice(i>0?i:L.length-1,1)}
    if(!ecrit()){L=L.filter(y=>y!==x);return dis("Le stockage du téléphone est plein ou bloqué : le signalement n'est pas enregistré.")}
    location.hash='signalements'}};

const ETATS=['À envoyer','Formulaire ouvert','Envoyé'];
const page=msg=>{const n=attente();app.className='fiche carnet signal';
  app.innerHTML=`<nav class="top"><a href="#accueil">‹ Mouvements</a></nav><div class="pad"><h1>Mes signalements</h1><p class="r">${L.length?n?`${n} signalement${n>1?'s':''} à envoyer.`:'Tout est envoyé.':"Tu n'as rien signalé. Ouvre un mouvement, puis « Signaler une erreur » en bas de sa fiche."}</p><p id="avis" role="status">${msg||''}</p>
  ${n>1?`<button class="main${LIEN?' second':''}" id="tout">Partager les ${n} en un seul message</button>`:''}
  <ul class="signaux">${L.map(x=>`<li data-id="${x.id}"><p class="ou">${ETATS[x.etat]}, ${quand(x)}</p><h2><a href="#${x.m}">${mv(x.m).nom}</a></h2><p><b>${x.type}</b><br>${esc(etape(x))}</p>${x.note?`<p>${esc(x.note)}</p>`:''}${x.video?`<p class="petit">${esc(x.video)}</p>`:''}
    ${x.etat===2?'':x.etat===1?`<p>As-tu appuyé sur Envoyer dans le formulaire ?</p><div class="actions"><button data-a="oui">Oui, envoyé</button><button data-a="non">Pas encore</button></div>`:`${LIEN?`<a class="main" data-a="form" href="${esc(lien(x))}" target="_blank" rel="noopener">Envoyer</a>`:''}<div class="actions"><button data-a="part">Partager</button><button data-a="fait">Marquer envoyé</button></div>`}
    <button class="lien" data-a="sup">Supprimer</button></li>`).join('')}</ul>
  <p class="petit">${LIEN?"« Envoyer » ouvre un formulaire Google déjà rempli : il reste à appuyer sur Envoyer. ":''}Un signalement ne change jamais une fiche tout seul : chaque remarque est d'abord comparée à une vidéo.</p></div>`;
  const z=(id,e)=>{const x=L.find(y=>y.id===id);if(x){x.etat=e;ecrit()}};
  if($('#tout'))$('#tout').onclick=()=>partage(L.filter(x=>x.etat<2).map(texte).join('\n\n'));
  app.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{const id=+b.closest('li').dataset.id,a=b.dataset.a,x=L.find(y=>y.id===id);
    if(a==='form'){z(id,1);setTimeout(page,600)}else if(a==='part')partage(texte(x));else if(a==='oui'||a==='fait'){z(id,2);page('Merci, le signalement est noté comme envoyé.')}else if(a==='non'){z(id,0);page()}
    else if(b.dataset.sur){L=L.filter(y=>y!==x);ecrit();page('Signalement supprimé.')}else{b.dataset.sur=1;b.textContent='Confirmer la suppression'}})};
const surFiche=m=>{const n=L.filter(x=>x.m===m.id).length;return`<section><h2>Quelque chose cloche ?</h2><p>Si le mouvement ne ressemble pas au vrai, dis-le : il sera vérifié sur vidéo.${n?` Tu as déjà fait ${n} signalement${n>1?'s':''} ici.`:''}</p><a class="main second" href="#${m.id}-signaler">Signaler une erreur</a></section>`};
return{formulaire,page,surFiche,attente}};
