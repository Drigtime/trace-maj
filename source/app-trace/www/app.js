{
const $=s=>document.querySelector(s), app=$('#app'), T=window.MOVES, rad=Math.PI/180;
const reduit=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* échelons français du patinage artistique, dans l'ordre : `m.lame` d'une figure est l'un de ces noms */
const LAMES=['Patin vert','Patin bleu','Patin rouge','1re Lame',...[2,3,4,5,6,7,8].map(k=>k+'e Lame'),"Patin d'acier",...[1,2,3,4,5,6,7,8,9,10].map(k=>`Patin national ${k}${k===1?'er':'e'} degré`),'Hors tests officiels'];
T.forEach(m=>{m.niv=m.lame?LAMES.indexOf(m.lame)+1:m.niveauF||m.niveauE||1;m.disc=m.disc||'freestyle'});T.sort((a,b)=>a.niv-b.niv);
/* `niveaux` : les noms des niveaux de la discipline, dans l'ordre ; `m.niv` est le rang, à partir de 1.
   deux espaces séparés. T : tous les mouvements ; M : ceux de la discipline ouverte */
const DISC={
  freestyle:{nom:$t('Freestyle'),long:$t('patinage freestyle'),intro:$t('Le patinage freestyle, pied par pied.'),choix:$t('Footwork, freinages, hydroblading. Des figures près de la glace, nées de la rue.'),hero:'trois-exterieur',
    niveaux:[1,2,3,4,5].map(k=>$t('Niveau ')+k),nivTexte:$t('Les niveaux vont de 1 à 5.'),
    ref:`${$t('Référence des mouvements&nbsp;:')} <a href="https://freestylepedia.org/en">Freestylepedia</a>${$t(', par Blackbird Ice Freestyle. Application indépendante, sans lien avec ce site.')}`,niv:$t('Ils viennent de Freestylepedia, ou sont estimés quand le site n\'a pas le mouvement.')},
  artistique:{nom:$t('Artistique'),long:$t('patinage artistique'),intro:$t('Le patinage artistique, pied par pied.'),choix:$t('Attitudes, pas, pirouettes et sauts, avec leurs carres.'),hero:'',
    niveaux:LAMES,nivTexte:$t('Les échelons sont ceux des tests français : Patin vert, bleu et rouge, 1re à 8e Lame, Patin d\'acier, puis Patin national. Le Patin d\'acier demande la 5e Lame, pas la 8e. Les figures hors tests viennent à la fin. Seuls ceux qui ont une figure dans l\'app sont affichés.'),
    ref:`${$t('Les fiches s\'appuient sur les')} <a href="https://fr.wikipedia.org/wiki/Patinage_artistique">${$t('articles de Wikipédia sur le patinage artistique')}</a> ${$t('et sur les sources citées dans chacune. Application indépendante, sans lien avec une fédération.')}`,niv:$t('La fiche précise quand l\'échelon est estimé.')}};
let M=[],cats=[];
const nomNiv=(k,d=mem.disc)=>$t(DISC[d].niveaux[k-1]||'')||$t('Niveau ')+k;
const etats=[$t('À découvrir'),$t('En cours'),$t('Acquis')], poids=[$t('En l’air'),$t('Appui léger'),$t('Poids partagé'),$t('Tout le poids'),$t('Presque tout le poids')];
const carres={ext:$t('Carre extérieure'),int:$t('Carre intérieure'),plat:$t('Lame à plat')}, zones={avant:$t('sur l’avant de la lame'),milieu:$t('au milieu de la lame'),talon:$t('vers le talon')};

/* mémoire locale */
let mem={disc:null,etat:{},cote:{},fav:{},dernier:{},lent:false,vue:'perso',cat:''};
/* avant la version 0.17, il n'y avait que le freestyle : ces téléphones y restent, sans écran de choix */
try{const m=JSON.parse(localStorage.getItem('trace-v1'));if(m)mem={...mem,disc:'freestyle',...m};else if(localStorage.getItem('trace-carnet'))mem.disc='freestyle'}catch(e){}
const garde=()=>{try{localStorage.setItem('trace-v1',JSON.stringify(mem))}catch(e){}};

const theme=()=>{const r=document.documentElement;if(mem.theme)r.dataset.theme=mem.theme;else delete r.dataset.theme};theme();

/* espace insécable avant la ponctuation double */
const fr=o=>{for(const k in o)typeof o[k]==='string'?o[k]=o[k].replace(/ ([:;?!])/g,'\u00a0$1'):o[k]&&typeof o[k]==='object'&&fr(o[k])};Langue.code==='fr'?fr(T):T.forEach(Langue.fiche);if(Langue.code!=='fr')document.title=$t('Tracé patinage freestyle et artistique');

/* textes en miroir */
const dit=(s,mir)=>(Langue.cotes?Langue.cotes(s,mir):s.replace(/\[(ge|g|de|d)\]/g,(_,k)=>{const f=k.length>1,gauche=(k[0]==='g')!==!!mir;return gauche?'gauche':f?'droite':'droit'})).replace(/^./,c=>c.toUpperCase());

/* interpolation monotone : pas de dépassement entre deux positions */
const interp=(k,t,i)=>{
  if(t<=k[0][0])return k[0][i]; const n=k.length-1; if(t>=k[n][0])return k[n][i];
  let a=0;while(k[a+1][0]<t)a++;
  const s=j=>(k[j+1][i]-k[j][i])/(k[j+1][0]-k[j][0]);
  const m=j=>{if(j===0)return s(0);if(j===n)return s(n-1);const p=s(j-1),q=s(j);return p*q<=0?0:2*p*q/(p+q)};
  const h=k[a+1][0]-k[a][0],u=(t-k[a][0])/h,u2=u*u,u3=u2*u;
  return (2*u3-3*u2+1)*k[a][i]+(u3-2*u2+u)*h*m(a)+(3*u2-2*u3)*k[a+1][i]+(u3-u2)*h*m(a+1);
};
const place=(parts,t)=>{
  let p=parts[0];for(const q of parts)if(q.k[0][0]<=t)p=q;
  const v=[1,2,3].map(i=>interp(p.k,t,i));
  if(!p.c)return{x:v[0],y:v[1],h:v[2]};
  const a=v[1]*rad;return{x:p.c[0]+v[0]*Math.cos(a),y:p.c[1]-v[0]*Math.sin(a),h:v[2]-v[1],a:v[1]};
};
/* carre utilisée par un pied au temps t : 'ext' | 'int' | 'plat' | 'nul' (non précisée). Elle vient des étapes ;
   quand la carre change pendant l'étape (trois), elle bascule à la pointe du trois, sinon quand le pied tourne le plus vite. */
const carre=(m,c,t)=>{m._ca=m._ca||{};const N=m.steps.length,sur=x=>m.anim.glace[c].some(([a,b])=>x>=a&&x<=b),e=k=>m.steps[k]&&m.steps[k][c].edge||null;
  const l=m._ca[c]=m._ca[c]||m.steps.map((s,i)=>{const p=s[c];if(p.appui&&!p.edge){let v=-1,x=i+.5;for(let q=i+.05;q<i+.95;q+=.02){const d=Math.abs(place(m.anim[c],q+.02).h-place(m.anim[c],q-.02).h);if(d>v){v=d;x=q}}
      /* pointe du trois : l'instant où la lame passe de l'avant à l'arrière, s'il existe */
      const av1=q=>{const a=place(m.anim[c],q-.01),b=place(m.anim[c],q+.01);return(b.x-a.x)*Math.sin(b.h*rad)-(b.y-a.y)*Math.cos(b.h*rad)};for(let q=i+.05;q<i+.95;q+=.01)if(av1(q)*av1(q+.01)<0){x=q+.005;break}
      const ap=e(i+1)||'ext',av=i&&e(i-1)&&e(i-1)!==ap?e(i-1):ap==='ext'?'int':'ext';return[x,av,ap]}
    if(!p.edge&&!p.poids){const v=sur(i+.98)?e(i+1):sur(i+.02)?e(i-1):null;return[9e9,v||'nul']}return[9e9,p.edge||'nul']});
  const k=l[Math.max(0,Math.min(N-1,Math.floor(t)))];return t<k[0]?k[1]:k[2]};
const parCarre=()=>mem.trace!=='pied';
window.TRACE={chaine:m=>chaine(m),carre,parCarre,place,interp,patineur:d=>(mem.corps||{})[d]||{}};
const pose=(m,cle,t,mir)=>{ // cle : pied réel 'g' | 'd'
  const src=mir?(cle==='g'?'d':'g'):cle, p=place(m.anim[src],t);
  return{x:mir?-p.x:p.x,y:p.y,h:mir?-p.h:p.h,on:m.anim.glace[src].some(([a,b])=>t>=a&&t<=b),pt:((m.anim.pointe||{})[src]||[]).some(([a,b])=>t>=a&&t<=b)};
};
const infoPied=(e,cle,mir)=>e[mir?(cle==='g'?'d':'g'):cle];

/* traces : ligne si la lame glisse dans son axe, raclage si elle dérape */
const DT=.025;
const traces=(m,mir,t1,car)=>{
  let out='';
  for(const c of['g','d']){
    const L={},src=mir?(c==='g'?'d':'g'):c,N=Math.round(t1/DT);let prev=null,pr=null,pt=0;
    for(let i=0;i<=N;i++){
      const t=Math.min(t1,i*DT),p=pose(m,c,t,mir),k=car?carre(m,src,t):c;
      if(p.on&&p.pt){if(!pt){pt=1;out+=`<circle cx="${(p.x+Math.sin(p.h*rad)*8.4).toFixed(1)}" cy="${(p.y-Math.cos(p.h*rad)*8.4).toFixed(1)}" r="2.6" stroke="var(--${c})"/>`}pr=null}
      else if(p.on){
        if(prev&&prev.on){
          const q=L[k]=L[k]||{d:'',s:''},dx=p.x-prev.x,dy=p.y-prev.y,l=Math.hypot(dx,dy);
          const ax=Math.abs(dx*Math.sin(p.h*rad)-dy*Math.cos(p.h*rad));
          if(l>.05&&m.anim.derape&&ax/l<(m.anim.derape===true?.6:m.anim.derape)){const s=Math.sin(p.h*rad)*14,k=-Math.cos(p.h*rad)*14;q.s+=`M${(p.x-s).toFixed(1)} ${(p.y-k).toFixed(1)}L${(p.x+s).toFixed(1)} ${(p.y+k).toFixed(1)}`;pr=null}
          else{q.d+=(pr===k?'':`M${prev.x.toFixed(1)} ${prev.y.toFixed(1)}`)+`L${p.x.toFixed(1)} ${p.y.toFixed(1)}`;pr=k}
        }
      }else pr=null;
      prev=p;
    }
    /* à plat, la lame laisse deux fines rayures : un trait large, évidé au milieu */
    for(const k in L)out+=(L[k].d?`<path d="${L[k].d}" stroke="var(--${k})"${k==='plat'?' class="large"':''}/>${k==='plat'?`<path d="${L[k].d}" class="vide"/>`:''}`:'')+(L[k].s?`<path d="${L[k].s}" stroke="var(--${k})" class="sk"/>`:'');
  }
  return out;
};
/* légende des traces : seulement ce que ce mouvement utilise */
const legende=m=>{const vu=new Set();for(let t=0;t<=m.steps.length;t+=.05)for(const c of['g','d'])if(m.anim.glace[c].some(([a,b])=>t>=a&&t<=b))vu.add(carre(m,c,t));
  return (parCarre()?[['ext',$t('Extérieure')],['int',$t('Intérieure')],['plat',$t('À plat')],['nul',$t('Non précisée')]].filter(x=>vu.has(x[0])):[['g',$t('Pied gauche')],['d',$t('Pied droit')]]).map(([k,t])=>`<span><i class="t-${k}"></i>${t}</span>`).join('')};
const boite=(m,mir)=>{let a=1e9,b=1e9,c=-1e9,d=-1e9;for(let t=0;t<=m.steps.length;t+=.1)for(const k of['g','d']){const p=pose(m,k,t,mir);a=Math.min(a,p.x);c=Math.max(c,p.x);b=Math.min(b,p.y);d=Math.max(d,p.y)}return[a-24,b-24,c-a+48,d-b+48]};

/* pied vu de dessus : la barre épaisse marque la carre utilisée */
const pied=(c,p,i,o)=>{
  const l=Math.hypot(p.x-o.x,p.y-o.y)||1,q={x:(p.x-o.x)/l,y:(p.y-o.y)/l};
  const s=c==='g'?1:-1, ed=p.on&&i?(i.edge==='int'?4.4*s:i.edge==='ext'?-4.4*s:null):null, py={avant:-9,milieu:0,talon:9}[i&&i.part];
  return `<g transform="translate(${p.x.toFixed(2)} ${p.y.toFixed(2)}) rotate(${p.h.toFixed(1)})${p.on?'':' scale(1.12)'}" opacity="${p.on?1:.62}">
  <path d="M0 -15.5C${4.6*s} -15.5 ${5.8*s} -10 ${5.2*s} -3C${4.8*s} 2 ${4.8*s} 7 ${4.4*s} 11C${3.6*s} 15 ${-3.6*s} 15 ${-4*s} 11C${-4.4*s} 6 ${-6*s} 0 ${-5.8*s} -5C${-5.4*s} -12 ${-3.4*s} -15.5 0 -15.5Z" fill="${p.on?`var(--${c})`:'var(--ice)'}" stroke="var(--${c})" stroke-width="1.1" ${p.on?'':'stroke-dasharray="2.4 1.8"'}/>
  <path d="M0 -13V13" stroke="${p.on?'var(--bg)':`var(--${c})`}" stroke-width="1" opacity=".7"/>
  ${ed!==null?`<path d="M${ed*1.75} -11V11" stroke="var(--kick)" stroke-width="3.2" stroke-linecap="round"/><path d="M${ed*1.75} -11V11" stroke="#14252e" stroke-width=".7" stroke-linecap="round"/>`:''}
  ${p.on&&py!==undefined?`<circle cy="${py}" r="2.7" fill="var(--kick)" stroke="#14252e" stroke-width=".7"/>`:''}
  </g><text x="${(p.x+q.x*21).toFixed(1)}" y="${(p.y+q.y*21+3).toFixed(1)}" text-anchor="middle" font-size="9" font-weight="700" fill="var(--${c})" stroke="var(--ice)" stroke-width="2.5" paint-order="stroke">${Langue.lettre(c)}</text>`;
};
/* rayures de glace fixes, pour sentir le déplacement */
let ray='';{let z=7;const r=()=>(z=z*16807%2147483647)/2147483647;for(let i=0;i<150;i++){const x=r()*700-350,y=r()*700-350,a=r()*50-25,b=r()*30-15;ray+=`M${x|0} ${y|0}q${a/2|0} ${b|0} ${a|0} ${b|0}`}}
const fond=`<path d="${ray}" stroke="var(--scr)" fill="none" stroke-width="1"/>`;

const scene=(m,mir,t,fantome)=>{
  const n=m.steps.length, st=m.steps[Math.min(n-1,Math.max(0,Math.ceil(t-1e-6)-1))];
  const G=pose(m,'g',t,mir),D=pose(m,'d',t,mir);
  const E=m.anim.epaules, cx=(G.x+D.x)/2, cy=(G.y+D.y)/2;
  let h=interp(E.k,t,1);
  if(E.c){const px=mir?-cx:cx;h-=Math.atan2(-(cy-E.c[1]),px-E.c[0])/rad}
  if(E.suit){h+=place(m.anim.d,t).h}
  if(mir)h=-h;
  return fond+`<g fill="none" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="1 4" opacity=".55" class="gh">${fantome}</g>
  <g fill="none" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">${traces(m,mir,t,parCarre())}</g>
  <g transform="translate(${cx.toFixed(1)} ${cy.toFixed(1)}) rotate(${h.toFixed(1)})" opacity=".2" fill="var(--ink)"><ellipse rx="27" ry="6.5"/><path d="M-6 -8L0 -16L6 -8Z"/></g>
  ${pied('g',G,infoPied(st,'g',mir),D)}${pied('d',D,infoPied(st,'d',mir),G)}`;
};
const vignette=(m,mir,cls='')=>{const b=boite(m,mir);return `<svg ${cls} viewBox="${b.map(v=>v.toFixed(0)).join(' ')}" aria-hidden="true"><g fill="none" stroke-width="5" stroke-linecap="round">${traces(m,mir,m.steps.length)}</g></svg>`};

/* cheville vue de derrière */
const cheville=(c,i)=>{
  const s=c==='g'?1:-1, air=!i.poids&&!i.edge||i.poids===0, r=air?0:i.edge==='ext'?-16*s:i.edge==='int'?16*s:0;
  return `<svg viewBox="0 0 52 44" aria-hidden="true"><path d="M2 40H50" stroke="var(--soft)" stroke-width="2"/><g transform="translate(0 ${air?-6:0}) rotate(${r} 26 40)"><path d="M19 6H33L35 29H17Z" fill="var(--${c})"/><path d="M26 29V39" stroke="var(--${c})" stroke-width="4"/></g></svg>`;
};
const carte=(c,i,mir)=>`<div class="foot ${c}"><h2>${c==='g'?$t('Pied gauche'):$t('Pied droit')}${cheville(c,i)}</h2><b>${dit(i.dir,mir)}</b><span>${i.edge&&i.poids?carres[i.edge]:i.appui?$t('La carre change'):''}</span><span>${poids[i.poids]}${i.poids&&i.part?', '+zones[i.part]:''}</span><p>${dit(i.fait,mir)}</p></div>`;

const cotes=(m)=>`<div class="seg" role="group" aria-label="${$t('Côté')}">${m.cotes.map((n,i)=>`<button data-cote="${i}" aria-pressed="${(mem.cote[m.id]|0)===i}">${n}</button>`).join('')}</div>`;
const suivi=m=>`<div class="seg three" role="group" aria-label="${$t('Où tu en es')}">${etats.map((n,i)=>`<button data-etat="${i}" aria-pressed="${(mem.etat[m.id]|0)===i}">${n}</button>`).join('')}</div>`;
const branche=(m,re)=>{app.querySelectorAll('[data-cote]').forEach(b=>b.onclick=()=>{mem.cote[m.id]=+b.dataset.cote;garde();re();$(`[data-cote="${b.dataset.cote}"]`).focus()});
  app.querySelectorAll('[data-etat]').forEach(b=>b.onclick=()=>{mem.etat[m.id]=+b.dataset.etat;garde();app.querySelectorAll('[data-etat]').forEach(x=>x.setAttribute('aria-pressed',x===b))})};

/* vidéos personnelles : gardées dans le téléphone (IndexedDB) */
const base=()=>new Promise((ok,ko)=>{const q=indexedDB.open('trace-videos',1);q.onupgradeneeded=()=>q.result.createObjectStore('v',{keyPath:'id',autoIncrement:true}).createIndex('m','m');q.onsuccess=()=>ok(q.result);q.onerror=()=>ko(q.error)});
const bdd=async(mode,f)=>{const b=await base();try{return await new Promise((ok,ko)=>{const x=b.transaction('v',mode),q=f(x.objectStore('v'));x.oncomplete=()=>ok(q.result);x.onerror=x.onabort=()=>ko(x.error)})}finally{b.close()}};
let urls=[];const oublie=()=>{urls.forEach(u=>URL.revokeObjectURL(u));urls=[]};
const mesVideos=async m=>{
  const z=$('#mes');let l;
  try{l=await bdd('readonly',o=>o.index('m').getAll(m.id))}catch(e){z.textContent=$t('Le stockage est bloqué ici. Installe l’application pour garder tes vidéos.');return}
  if(!z.isConnected)return;oublie();z.replaceChildren(...l.map(v=>{
    const d=document.createElement('figure'),e=document.createElement('video'),c=document.createElement('figcaption'),n=document.createElement('span'),b=document.createElement('button');
    const u=URL.createObjectURL(v.blob);urls.push(u);Object.assign(e,{src:u+'#t=0.001',controls:true,playsInline:true,loop:true,preload:'metadata'});
    n.textContent=v.nom;b.textContent=$t('Supprimer');
    b.onclick=async()=>{if(!b.dataset.sur){b.dataset.sur=1;b.textContent=$t('Confirmer la suppression');return}await bdd('readwrite',o=>o.delete(v.id));mesVideos(m)};
    c.append(n,b);d.append(e,c);return d}));
};
const videos=m=>`<h3>${$t('Voir une vraie personne')}</h3><p>${m.videos.length?$t('Ces vidéos s\'ouvrent sur YouTube et demandent une connexion.'):$t('Aucune vidéo sûre trouvée pour cette figure. Demande à un entraîneur de te la montrer.')}</p><ul class="yt">${m.videos.map(([t,u])=>`<li><a href="${u}" target="_blank" rel="noopener">${t}</a></li>`).join('')}</ul>
  <h3>${$t('Mes vidéos hors connexion')}</h3><p>${$t('Ajoute une vidéo de ton téléphone : une que tu as filmée ou que tu as le droit d\'utiliser. Elle reste sur cet appareil.')}</p><div id="mes"></div><p id="vmsg" role="status"></p><label class="ajout" for="vfile">${$t('Ajouter une vidéo')}<input id="vfile" type="file" accept="video/*"></label>`;
const brancheVideos=m=>{mesVideos(m);$('#vfile').onchange=async e=>{const f=e.target.files[0],s=$('#vmsg');if(!f)return;e.target.value='';
  s.textContent=$t('Enregistrement de la vidéo…');
  try{Installer.garde();await bdd('readwrite',o=>o.add({m:m.id,nom:f.name,blob:f,le:Date.now()}));s.textContent=$t('Vidéo ajoutée.');await mesVideos(m)}
  catch(x){s.textContent=x&&x.name==='QuotaExceededError'?$t('Pas assez de place sur le téléphone pour cette vidéo. Essaie une vidéo plus courte.'):$t('La vidéo n’a pas pu être enregistrée. Essaie dans l’application installée.')}}};
/* niveaux : 1 (facile) à 5. Avant un mouvement : ses prérequis, puis le niveau juste en dessous dans la même catégorie. Rien n'est bloqué. */
const niv=m=>m.lame==='Hors tests officiels'?$t('Hors tests officiels : demandée à aucun échelon'):`${nomNiv(m.niv,m.disc)}${m.disc==='freestyle'?$t(' sur 5'):''}, ${m.niveauF?$t('d\'après Freestylepedia'):m.lame&&!m.lameE?$t('échelon des tests français'):$t('estimé par l\'app')}`, acquis=m=>mem.etat[m.id]===2;
/* freestyle : le niveau juste avant ; artistique : l'échelon précédent qui a une figure dans la même catégorie */
const dessous=m=>m.lame==='Hors tests officiels'?0:m.lame?Math.max(0,...T.filter(x=>x.disc===m.disc&&x.cat===m.cat&&x.niv<m.niv).map(x=>x.niv)):m.niv-1;
const avant=m=>M.filter(x=>x!==m&&((m.prerequis||[]).includes(x.id)||x.cat===m.cat&&x.niv===dessous(m)));
const manque=m=>acquis(m)?[]:avant(m).filter(x=>!acquis(x));
const pret=m=>{const l=manque(m);return acquis(m)?$t('Acquis'):m.alerte?$t('À haut risque, jamais sans entraîneur'):l.length>2?`${$t('Maîtrise d\'abord {0} mouvements plus simples',l.length)}`:l.length?`${$t('Maîtrise d\'abord {0}',l.map(x=>x.nom).join($t(' et ')))}`:mem.etat[m.id]?$t('En cours'):$t('Prêt à essayer')};
const prealables=m=>{const l=avant(m),r=manque(m).length;return l.length?`<p>${r?`${$t('Il te reste {0} à maîtriser avant celui-ci. Tu peux quand même regarder les étapes.',r>1?r+$t(' mouvements'):$t('un mouvement'))}`:m.alerte?$t('Tu connais les bases, mais ne l\'essaie jamais sans entraîneur.'):$t('Tu maîtrises tout ce qu\'il faut pour essayer.')}</p><ul class="av">${l.map(x=>`<li><a href="#${x.id}"><span>${x.nom}<small>${nomNiv(x.niv,x.disc)}${(m.prerequis||[]).includes(x.id)?$t(', indispensable'):''}</small></span><b class="${acquis(x)?'ok':''}">${etats[mem.etat[x.id]|0]}</b></a></li>`).join('')}</ul>`:''};

let raf=0,d3=null;const ferme3=()=>{if(d3){d3.fin();d3=null}};
/* outils partagés avec les autres écrans : l'écran ouvert se ferme tout seul au changement de page */
let ecran=null;const ferme=()=>{if(ecran){ecran.fin();ecran=null}};
const anime=f=>{cancelAnimationFrame(raf);if(!f)return;const b=x=>{f(x);raf=requestAnimationFrame(b)};raf=requestAnimationFrame(b)};
const monte3=async(cv,m,mir,o)=>{try{await Perso.charge();return cv.isConnected||o&&o.seul?Perso.monter(cv,m,mir,o):null}catch(e){return null}};
const dessinePieds=(svg,m,mir,t)=>{const G=pose(m,'g',t,mir),D=pose(m,'d',t,mir),r=svg.parentNode.getBoundingClientRect(),h=Math.max(118,150*Math.min(1,r.height/r.width*1.2)),w=h*r.width/Math.max(1,r.height);svg.setAttribute('viewBox',`${(G.x+D.x)/2-w/2} ${(G.y+D.y)/2-h/2} ${w} ${h}`);const f='f'+ +mir+ +parCarre();svg.innerHTML=scene(m,mir,t,m[f]=m[f]||traces(m,mir,m.steps.length,parCarre()))};
const carnet=window.Carnet({nomNiv,manque,T,DISC,liste:()=>M,mem,garde,dit,app,etats,apresRestaure:()=>{theme();ouvre()},parcours:()=>parcours});
const ouvre=d=>{if(DISC[d]&&mem.disc!==d){if(mem.disc)mem.cat='';mem.disc=d;garde()}M=T.filter(m=>m.disc===mem.disc);cats=[...new Set(M.map(m=>m.cat))];if(!cats.includes(mem.cat))mem.cat='';if(mem.disc)document.documentElement.dataset.disc=mem.disc};ouvre();
/* choix de la discipline : au premier lancement, puis depuis l'accueil */
const choix=()=>{app.className='choix';document.documentElement.removeAttribute('data-disc');
  app.innerHTML=`<header class="pad"><div class="tete"><h1>Tracé</h1>${carnet.roue()}</div><p>${$t('Que veux-tu travailler ? Chaque discipline a ses mouvements, ses niveaux et son carnet.')}</p></header>${Object.entries(DISC).map(([d,x])=>{const l=T.filter(m=>m.disc===d),a=l.filter(acquis).length,v=l.find(m=>m.id===x.hero)||l[0];return `<button data-disc="${d}" ${mem.disc===d?'aria-current="true"':''}>${v?vignette(v,false):''}<span><b>${x.nom}</b><small>${x.choix}</small><small class="st">${$t('{0} mouvements{1}',l.length,a?`${$t(', {0} acquis',a)}`:'')}</small></span></button>`}).join('')}`;
  app.querySelectorAll('button[data-disc]').forEach(b=>b.onclick=()=>{ouvre(b.dataset.disc);if(location.hash==='#accueil')route();else location.hash='accueil'})};
const patinoire=window.Patinoire({mem,garde,dit,app,carnet,monte3,anime,dessinePieds});const comparer=window.Comparer({mem,garde,dit,app,bdd,monte3}),enchainer=window.Enchainer({mem,garde,app,anime,monte3,liste:()=>M,T,DISC,nomNiv,dit});
const erreurs=window.Erreurs({mem,garde,app,dit,anime,monte3});
const signaler=window.Signaler({T,DISC,mem,app,dit});
const parcours=window.Parcours({mem,garde,app,carnet,liste:()=>M,DISC,LAMES,nomNiv,avant,acquis,etats,REGL:'https://csg-champigny.fr/wp-content/uploads/2026/09/CNSPA-Book-2026-2027-20260907.pdf'});
window.Patinoire.relance=m=>{ferme();ecran=patinoire(m,1)};
/* recherche : sans accents ni majuscules, dans le nom, le nom anglais, la catégorie, le niveau et le résumé */
const net=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,' ').trim();
const index=new Map(T.map(m=>[m,{nom:' '+net(m.nom+' '+(m.en||'')+' '+(m.fr?m.fr.nom:'')),tout:' '+net([m.nom,m.en||'',$t(m.cat),nomNiv(m.niv,m.disc),m.resume].join(' '))}]));
const cherche=(l,q)=>{const mots=net(q).split(' ').filter(Boolean),note=m=>{const x=index.get(m);let n=0;for(const k of mots){if(x.nom.includes(' '+k))n+=3;else if(x.nom.includes(k))n+=2;else if(x.tout.includes(' '+k))n+=1;else return 0}return n};return l.map(m=>[m,note(m)]).filter(x=>x[1]).sort((a,b)=>b[1]-a[1]).map(x=>x[0])};
const etoile=on=>`<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.2l2.7 5.6 6.1.8-4.5 4.3 1.1 6.1-5.4-3-5.4 3 1.1-6.1L3.2 9.6l6.1-.8z" fill="${on?'var(--kick)':'none'}" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>`;
const favori=m=>`<button class="fav" data-fav="${m.id}" aria-pressed="${!!mem.fav[m.id]}" aria-label="${$t('Favori : {0}',m.nom)}">${etoile(mem.fav[m.id])}</button>`;
const brancheFav=(z,apres)=>z.querySelectorAll('[data-fav]').forEach(b=>b.onclick=()=>{const i=b.dataset.fav;if(mem.fav[i])delete mem.fav[i];else mem.fav[i]=1;garde();b.setAttribute('aria-pressed',!!mem.fav[i]);b.innerHTML=etoile(mem.fav[i]);apres&&apres()});
const ETATS=[['',$t('Tout')],['0',$t('À découvrir')],['1',$t('En cours')],['2',$t('Acquis')],['f',$t('Favoris')]];let quete='';
const tuile=(m,plat)=>`<li><a href="#${m.id}">${vignette(m,mem.cote[m.id]===1)}<div><h3>${m.nom}</h3><p>${m.resume}</p><p class="st${manque(m).length?' pas':''}">${plat?nomNiv(m.niv)+', '+Langue.bas($t(m.cat))+'. ':mem.cat?'':$t(m.cat)+'. '}${pret(m)}</p></div></a>${favori(m)}</li>`;
const resultats=()=>{const z=$('#res'),D=DISC[mem.disc],trie=x=>(!mem.cat||x.cat===mem.cat)&&(!mem.tri||(mem.tri==='f'?!!mem.fav[x.id]:(mem.etat[x.id]|0)===+mem.tri)),l=M.filter(trie);
  if(net(quete)){const r=cherche(l,quete),hors=cherche(M,quete).length-r.length,a=Object.keys(DISC).find(d=>d!==mem.disc),la=cherche(T.filter(m=>m.disc===a),quete).length;
    z.innerHTML=`<p class="pad compte" role="status">${r.length?`${$t('{0} mouvement{1} trouvé{2}.',r.length,Langue.s(r.length),Langue.s(r.length))}`:$t('Aucun mouvement trouvé.')}</p>${r.length?`<ul class="list">${r.map(m=>tuile(m,1)).join('')}</ul>`:''}<div class="pad ailleurs">${hors?`<button id="tous">${$t('Voir aussi {0} mouvement{1} hors des filtres',hors,Langue.s(hors))}</button>`:''}${la?`<button id="autre">${$t('Chercher dans l\'espace {0} ({1})',Langue.bas(DISC[a].nom),la)}</button>`:''}</div>`;
    if($('#tous'))$('#tous').onclick=()=>{mem.cat=mem.tri='';garde();accueil()};if($('#autre'))$('#autre').onclick=()=>{ouvre(a);accueil()}}
  else z.innerHTML=l.length?D.niveaux.map((_,i)=>i+1).map(k=>[k,l.filter(m=>m.niv===k).sort((a,b)=>cats.indexOf(a.cat)-cats.indexOf(b.cat))]).filter(x=>x[1].length).map(([k,l])=>{const tt=M.filter(m=>m.niv===k&&(!mem.cat||m.cat===mem.cat)),a=tt.filter(acquis).length;return `<div class="cat pad"><h2>${nomNiv(k)}</h2><p>${$t('{0} acquis sur {1}{2}.',a,tt.length,a===tt.length?$t('. Passe à la suite'):'')}</p><i><b style="width:${a/tt.length*100}%"></b></i></div><ul class="list">${l.map(m=>tuile(m)).join('')}</ul>`}).join(''):`<p class="pad compte">${mem.tri==='f'?$t('Aucun favori ici. Touche l\'étoile d\'un mouvement pour le retrouver vite.'):$t('Aucun mouvement ici. Change le filtre.')}</p>`;
  brancheFav(z,()=>mem.tri==='f'&&resultats())};
/* reprendre là où on s'est arrêté */
const reprise=()=>{const d=(mem.dernier||{})[mem.disc],m=d&&M.find(x=>x.id===d.id);if(!m||acquis(m))return '';const e=Math.min(m.steps.length,d.e||1);return `<a class="reprise" href="#${m.id}-etapes-${e}">${vignette(m,mem.cote[m.id]===1)}<span><small>${$t('Reprendre')}</small><b>${m.nom}</b><small>${$t('Étape {0} sur {1}',e,m.steps.length)}</small></span></a>`};
const accueil=()=>{
  if(!M.length)return choix();
  const D=DISC[mem.disc],ok=M.filter(m=>mem.etat[m.id]===2).length, h=M.find(m=>m.id===D.hero)||M[0],hb=h.id==='trois-exterieur'?[-75,-112,240,150]:cadre(h);
  app.className='home';
  app.innerHTML=`${carnet.onglets(0)}<svg class="ice" id="hero" viewBox="${hb.join(' ')}" role="img" aria-label="${$t('Schéma animé : {0}',h.nom)}"></svg><div class="kick"></div>
  <header class="pad"><div class="tete"><h1>${D.nom}</h1><a href="#disciplines">${$t('Changer de discipline')}</a></div><p>${$t('{0} Choisis un mouvement et suis chaque étape sur la glace.{1}',D.intro,ok?` ${$t('{0} acquis sur {1}.',ok,M.length)}`:'')}</p></header>
  ${Installer.bandeau()}${reprise()}
  <div class="outils pad"><div class="cherche"><input type="search" id="q" enterkeyhint="search" autocomplete="off" placeholder="${$t('Chercher')}" aria-label="${$t('Chercher un mouvement')}"></div><label class="tri">${$t('Afficher')}<select id="tri">${ETATS.map(([v,t])=>`<option value="${v}"${(mem.tri||'')===v?' selected':''}>${t}</option>`).join('')}</select></label></div>
  <div class="chips" role="group" aria-label="${$t('Catégorie')}">${['',...cats].map(c=>`<button data-cat="${c}" aria-pressed="${mem.cat===c}">${c?$t(c):$t('Tous')}</button>`).join('')}</div>
  <p class="pad versench"><a href="#enchainements">${$t('Enchaîner plusieurs mouvements')}</a></p>
  <div id="res"></div>
  <div class="note pad"><p>${$t('Porte un casque et des protections, et travaille chaque mouvement lentement avant d\'ajouter de la vitesse.')}</p><p>${$t('{0} Finis un niveau avant le suivant : l\'app te dit ce qu\'il te manque, sans rien bloquer. {1}',D.nivTexte,D.niv)}</p><p>${$t('Première version, pas encore relue par un coach. Chaque fiche dit ce qui est confirmé et ce qui est supposé. Les postures du personnage 3D sont construites à partir des consignes, pas filmées : compare avec les vidéos.')}</p><p>${D.ref}</p></div>`;
  Installer.branche(app);const q=$('#q');q.value=quete;q.onfocus=()=>q.scrollIntoView({block:'start'});q.oninput=()=>{quete=q.value;resultats()};q.onkeydown=e=>{if(e.key==='Enter')q.blur()};$('#tri').onchange=e=>{mem.tri=e.target.value;garde();resultats()};resultats();
  app.querySelectorAll('[data-cat]').forEach(b=>b.onclick=()=>{mem.cat=b.dataset.cat;garde();app.querySelectorAll('[data-cat]').forEach(x=>x.setAttribute('aria-pressed',x===b));resultats()});
  const s=$('#hero'),n9=h.steps.length,f=traces(h,false,n9,parCarre());let t0=0;
  const im=n=>{t0=t0||n;const t=reduit?n9*.59:Math.min(n9,((n-t0)/1500)%(n9+1.2));s.innerHTML=scene(h,false,t,f);if(!reduit)raf=requestAnimationFrame(im)};im(performance.now());
};
/* cadre au format de l'accueil autour de toute la trace */
const cadre=m=>{const b=boite(m,false),w=Math.max(b[2],b[3]*1.6),hh=w/1.6;return[b[0]+b[2]/2-w/2,b[1]+b[3]/2-hh/2,w,hh]};
/* la fiche tient presque sur un écran : l'essentiel en haut, le reste dans des volets. Un volet ouvert le reste quand on revient sur la même fiche. */
let ouverts={id:'',v:new Set()};
const ICO={complet:'<path d="M8 5.5v13l10.5-6.5z"/>',patinoire:'<path d="M6.5 3.5h6V9c0 1.5 1 2.2 2.6 2.6 2.7.7 3.9 1.7 3.9 3.9v.5H6.5zM9 16v4M16 16v4M4.5 20h14a2 2 0 0 0 2-1.8"/>',comparer:'<path d="M4 5.5h7v13H4zM13 5.5h7v13h-7z"/>'};
/* la légende se pose dans le coin où elle cache le moins de traces et de pieds */
const coin=()=>{const z=$('.schema'),l=$('#ltr'),R=z.getBoundingClientRect(),w=l.offsetWidth+10,h=l.offsetHeight+8,n=[0,0,0,0];
  z.querySelectorAll('.ice path:not(.sk),.ice ellipse').forEach(p=>{const c=p.getScreenCTM(),d=p.getTotalLength();for(let i=0;i<=16;i++){const q=p.getPointAtLength(d*i/16).matrixTransform(c),x=q.x-R.left,y=q.y-R.top,g=x<w,r=x>R.width-w,t=y<h+6,b=y>R.height-h-6;if(r&&t)n[0]++;if(g&&t)n[1]++;if(r&&b)n[2]++;if(g&&b)n[3]++}});
  l.dataset.coin=['hd','hg','bd','bg'][n.indexOf(Math.min(...n))]};
const fiche=m=>{
  const mir=mem.cote[m.id]===1,b=boite(m,mir),n=m.steps.length,reste=manque(m).length;
  if(ouverts.id!==m.id)ouverts={id:m.id,v:new Set(m.alerte?['avant']:[])};
  app.className='fiche mouv';
  const w=Math.max(b[2],b[3]*1.8),hh=w/1.8;
  const vers=(k,court,long)=>`<a href="#${m.id}-${k}" aria-label="${long}"><svg viewBox="0 0 24 24" aria-hidden="true">${ICO[k]}</svg>${court}</a>`;
  const volet=(k,titre,info,corps)=>`<details data-volet="${k}"${ouverts.v.has(k)?' open':''}><summary><h2>${titre}</h2>${info?`<small>${info}</small>`:''}</summary><div class="corps">${corps}</div></details>`;
  app.innerHTML=`<nav class="top"><a href="#accueil">${$t('‹ Mouvements')}</a><b>${$t(m.cat)}</b>${favori(m)}</nav>
  <div class="schema"><svg class="ice" viewBox="${b[0]+b[2]/2-w/2} ${b[1]+b[3]/2-hh/2} ${w} ${hh}" role="img" aria-label="${$t('Trace complète sur la glace')}">${scene(m,mir,n,'')}</svg><button class="legt" id="ltr" title="${parCarre()?$t('Colorer par pied'):$t('Colorer par carre')}">${legende(m)}</button></div><div class="kick"></div>
  <div class="pad"><h1>${m.nom}</h1><p class="nv">${niv(m)}</p><p class="r">${m.resume}</p>${m.alerte?`<p class="alerte">${m.alerte}</p>`:''}
  ${cotes(m)}<a class="main" href="#${m.id}-etapes">${$t('Suivre les {0} étapes',n)}</a>
  <div class="vers">${vers('complet',$t('En entier'),$t('Voir le mouvement complet'))}${m.alerte?'':vers('patinoire',$t('Patinoire'),$t('Mode patinoire'))}${vers('comparer',$t('Comparer'),$t('Comparer avec ta vidéo'))}</div>
  <div class="etat">${suivi(m)}${carnet.surFiche(m)}</div>
  <div class="volets">${volet('avant',$t('Avant d\'essayer'),reste?$t('{0} à maîtriser',reste):'',`<p>${dit(m.avant,mir)}</p>${prealables(m)}`)}
  ${volet('etapes',$t('Les étapes'),n,`<ol class="pas">${m.steps.map((s,i)=>`<li><a href="#${m.id}-etapes-${i+1}">${dit(s.t,mir)}</a></li>`).join('')}</ol>`)}
  ${m.erreurs.length?volet('erreurs',$t('Erreurs fréquentes'),m.erreurs.length,erreurs.surFiche(m,mir)):''}
  ${volet('videos',$t('Vidéos'),m.videos.length||'',videos(m))}
  ${volet('sources',$t('Fiabilité et sources'),'',`<p>${m.confiance}</p><ul>${m.sources.map(([a,u])=>`<li><a href="${u}">${a}</a></li>`).join('')}${m.freestylepedia?`<li><a href="${m.freestylepedia[1]}">${$t('Freestylepedia : {0}',m.freestylepedia[0])}</a> ${$t('(nom, niveau et prérequis)')}</li>`:''}</ul>`)}
  ${signaler.surFiche(m)}</div></div>`;
  coin();
  app.querySelectorAll('[data-volet]').forEach(d=>d.ontoggle=()=>{ouverts.v[d.open?'add':'delete'](d.dataset.volet)});
  $('#ltr').onclick=()=>{mem.trace=parCarre()?'pied':'carre';garde();const y=scrollY;fiche(m);scrollTo(0,y);$('#ltr').focus({preventScroll:true})};branche(m,()=>{const y=scrollY;fiche(m);scrollTo(0,y)});brancheVideos(m);brancheFav(app);
};
/* pas qui s'enchaînent (`anim.cycles`) : le mouvement complet en montre plusieurs à la suite. Chaque cycle repart de l'endroit et du cap
   où le précédent finit ; le petit écart de raccord est résorbé pendant la première étape. */
const chaine=m=>{const A=m.anim,Z=A.cycles|0;if(Z<2)return m;if(m._ch)return m._ch;
  const n=m.steps.length,P=A.perso,gk=A.g[0].k,dk=A.d[0].k,fin=k=>k[k.length-1],mil=(a,b)=>[(a[1]+b[1])/2,(a[2]+b[2])/2];
  const S=mil(gk[0],dk[0]),E=mil(fin(gk),fin(dk)),th=fin(P.corps)[4]-P.corps[0][4],ca=Math.cos(th*rad),sa=Math.sin(th*rad),av=([x,y])=>[E[0]+(x-S[0])*ca-(y-S[1])*sa,E[1]+(x-S[0])*sa+(y-S[1])*ca];
  const suite=(k,f)=>{const o=k.map(x=>[...x]);let q=o;for(let i=1;i<Z;i++){q=q.map(x=>f?f(x,i):[x[0]+n,...x.slice(1)]);o.push(...q.slice(1))}return o};
  const pied=k=>{const [x0,y0]=av([k[0][1],k[0][2]]),e=fin(k),ex=e[1]-x0,ey=e[2]-y0,eh=((e[3]-k[0][3]-th+540)%360+360)%360-180,un=Math.round((e[3]-k[0][3]-th-eh)/360)*360;
    const o=k.map(x=>[...x]);for(let i=1;i<Z;i++){for(const x of k.slice(1)){let p=[x[1],x[2]],vx=ex,vy=ey,u=Math.min(1,x[0]),w=1-u*u*(3-2*u);p=av(p);p=[p[0]+vx*w,p[1]+vy*w];for(let j=1;j<i;j++)p=av(p);o.push([x[0]+n*i,p[0],p[1],x[3]+(th+un)*i+eh*w])}}return[{k:o}]};
  const iv=l=>{const o=[];for(let i=0;i<Z;i++)for(const[a,b]of l){const q=o[o.length-1];if(q&&Math.abs(q[1]-a-n*i)<.02)q[1]=b+n*i;else o.push([a+n*i,b+n*i])}return o};
  const parPied=(o,f)=>{const r={};for(const c in o)r[c]=Array.isArray(o[c])?f(o[c]):o[c];return r},tourne=c=>k=>suite(k,x=>{const y=[...x];y[0]+=n;y[c]+=th;return y});
  const Q={...P,leve:parPied(P.leve,suite),corps:tourne(4)(P.corps),bras:suite(P.bras)};for(const c of['tangage','roulis'])if(P[c])Q[c]=parPied(P[c],suite);for(const c of['saut','tete'])if(P[c])Q[c]=suite(P[c]);
  return m._ch={...m,_ca:null,steps:[].concat(...Array(Z).fill(m.steps)),anim:{...A,g:pied(gk),d:pied(dk),glace:parPied(A.glace,iv),...(A.pointe?{pointe:parPied(A.pointe,iv)}:{}),perso:Q,epaules:{k:tourne(1)(A.epaules.k)}}}};
const lecteur=(m,complet,depart)=>{ferme3();oublie();
  const mir=mem.cote[m.id]===1,n=m.steps.length,mc=chaine(m),nc=mc.steps.length,ff={},fant=()=>{const q=complet?mc:m,k=+parCarre()+(complet?2:0);return ff[k]=ff[k]||traces(q,mir,q.steps.length,parCarre())};let t=0,but=1,joue=false,last=0,etape=-1,attente=0;
  if(!mem.etat[m.id]){mem.etat[m.id]=1;garde()}
  app.className='play';
  app.innerHTML=`<nav class="top"><a href="#${m.id}">‹ ${m.nom}</a><div class="modes" role="group" aria-label="${$t('Lecture')}"><button data-mode="etapes">${$t('Étapes')}</button><button data-mode="complet">${$t('Complet')}</button></div></nav>
  <div class="stage"><svg class="ice" id="glace" role="img" aria-label="${$t('Schéma animé des pieds')}"></svg><canvas id="perso" role="img" aria-label="${$t('Personnage animé en 3D. Glisse le doigt pour tourner autour.')}"></canvas><p id="att" role="status"></p>
  <p class="cote">${m.cotes[mir?1:0]}</p><button class="legt" id="ltr" aria-label="${$t('Couleur des traces : par carre ou par pied')}">${legende(m)}</button><div class="vues" role="group" aria-label="${$t('Vue')}"><button data-vue="perso">${$t('Personnage')}</button><button data-vue="pieds">${$t('Pieds')}</button></div><button id="tour">${$t('Tourner la vue')}</button></div><div class="kick"></div>
  <div class="bar pad">${m.steps.map((s,i)=>`<button data-i="${i}" aria-label="${$t('Étape {0}',i+1)}"><i><b></b></i></button>`).join('')}</div>
  <div class="txt" id="txt" aria-live="polite"></div>
  <div class="ctl"><button id="prec" aria-label="${$t('Étape précédente')}">‹</button><button id="rejoue">${$t('Rejouer')}</button><button id="lent" aria-label="${$t('Ralenti')}" aria-pressed="${mem.lent}"></button><button id="suiv" class="n">${$t('Suivant')}</button></div>
  <div class="ctl2"><input type="range" id="pos" min="0" max="${nc}" step="0.01" value="0" aria-label="${$t('Position dans le mouvement')}"><button id="vite" aria-label="${$t('Vitesse')}"></button><button id="lire" class="n">${$t('Pause')}</button></div>`;
  const svg=$('#glace'),barres=[...app.querySelectorAll('.bar b')];
  /* mouvement complet : lecture en boucle, l'étape en cours est repérée dans la liste */
  const allures=[1,.5,.25,2];let actif=-1;
  const suitListe=()=>{const i=Math.min(nc-1,Math.max(0,Math.ceil(t-1e-6)-1))%n;if(i===actif)return;actif=i;app.querySelectorAll('.fil button').forEach((b,k)=>k===i?b.setAttribute('aria-current','step'):b.removeAttribute('aria-current'))};
  const fleche=()=>{$('#lire').textContent=joue?$t('Pause'):$t('Lire');$('#vite').textContent=Langue.nombre(allures[mem.allure|0])+'×'};
  const lit=()=>{cancelAnimationFrame(raf);if(t>=nc)t=0;attente=0;joue=true;last=performance.now();fleche();raf=requestAnimationFrame(tourneTout)};
  const pause=()=>{cancelAnimationFrame(raf);joue=false;fleche()};
  const tourneTout=x=>{if(!joue||!complet)return;const dt=Math.min(.05,(x-last)/1000);last=x;
    if(t>=nc){attente+=dt;if(attente>.9){attente=0;t=0;dessine()}}else{t=Math.min(nc,t+dt*allures[mem.allure|0]/1.05);dessine()}
    raf=requestAnimationFrame(tourneTout)};
  const mode=c=>{complet=c;cancelAnimationFrame(raf);joue=false;app.dataset.mode=c?'complet':'etapes';app.querySelectorAll('button[data-mode]').forEach(b=>b.setAttribute('aria-pressed',(b.dataset.mode==='complet')===c));
    if(!c){const i=Math.min(nc-1,Math.max(0,Math.ceil(t-1e-6)-1))%n;etape=-1;return va(i)}
    etape=actif=-1;t=0;$('#txt').scrollTop=0;$('#txt').innerHTML=`<h1>${$t('Mouvement complet')}</h1>${nc>n?`<p>${$t('{0} répétitions à la suite.',nc/n)}</p>`:''}<ol class="fil">${m.steps.map((s,i)=>`<li><button data-va="${i}">${i+1}. ${dit(s.t,mir)}</button></li>`).join('')}</ol>`;
    app.querySelectorAll('[data-va]').forEach(b=>b.onclick=()=>{t=+b.dataset.va+.001;dessine();if(!joue)fleche()});
    dessine();reduit?fleche():lit()};
  const dessine=()=>{
    const tc=complet&&t>0?t-n*Math.floor((t-1e-6)/n):t;barres.forEach((b,i)=>b.style.width=Math.max(0,Math.min(1,tc-i))*100+'%');
    if(complet){$('#pos').value=t;suitListe()}
    if(mem.vue==='perso'){if(d3)d3.dessine(t);return}
    const q=complet?mc:m,G=pose(q,'g',t,mir),D=pose(q,'d',t,mir),r=svg.parentNode.getBoundingClientRect(),h=Math.max(118,150*Math.min(1,r.height/r.width*1.2)),w=h*r.width/Math.max(1,r.height);
    svg.setAttribute('viewBox',`${(G.x+D.x)/2-w/2} ${(G.y+D.y)/2-h/2} ${w} ${h}`);
    svg.innerHTML=scene(q,mir,t,fant());
  };
  const vue=async v=>{mem.vue=v;garde();app.dataset.vue=v;app.querySelectorAll('[data-vue]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.vue===v));$('#att').textContent='';
    if(v==='perso'&&!d3){const cv=$('#perso');$('#att').textContent=$t('Chargement du personnage…');
      try{await Perso.charge();if(!cv.isConnected||d3)return;d3=Perso.monter(cv,mc,mir);$('#att').textContent='';if(mem.vue==='perso'&&!reduit&&!complet)return va(etape)}
      catch(e){if(cv.isConnected)$('#att').textContent=$t('La 3D ne marche pas sur cet appareil. Utilise la vue des pieds.');return}}
    dessine()};
  const texte=i=>{if(i===etape)return;etape=i;const s=m.steps[i];mem.dernier={...mem.dernier,[m.disc]:{id:m.id,e:i+1}};garde();
    $('#txt').innerHTML=`<h1>${i+1}. ${dit(s.t,mir)}</h1><p>${dit(s.d1,mir)}</p><div class="feet">${carte('g',infoPied(s,'g',mir),mir)}${carte('d',infoPied(s,'d',mir),mir)}</div><p><b>${$t('Haut du corps.')}</b> ${dit(s.corps,mir)}</p>${s.doute?`<p class="doute"><b>${$t('À vérifier.')}</b> ${dit(s.doute,mir)}</p>`:''}${erreurs.surEtape(m,i,mir)}`;
    $('#txt').scrollTop=0;$('#prec').disabled=i===0;$('#suiv').textContent=i===n-1?$t('Terminer'):$t('Suivant');dessine()};
  const boucle=x=>{if(!joue)return;const dt=Math.min(.05,(x-last)/1000);last=x;t=Math.min(but,t+dt/(mem.lent?4.4:2.2));dessine();if(t>=but)joue=false;else raf=requestAnimationFrame(boucle)};
  const va=i=>{cancelAnimationFrame(raf);t=i;but=i+1;texte(i);if(reduit){t=but;dessine();return}joue=true;last=performance.now();raf=requestAnimationFrame(boucle)};
  const vit=()=>{$('#lent').textContent=mem.lent?Langue.nombre(.5)+'×':'1×'};vit();
  $('#prec').onclick=()=>va(Math.max(0,etape-1));$('#rejoue').onclick=()=>va(etape);
  $('#lent').onclick=()=>{mem.lent=!mem.lent;garde();vit();$('#lent').setAttribute('aria-pressed',mem.lent);va(etape)};
  $('#suiv').onclick=()=>etape<n-1?va(etape+1):fin(m);
  app.querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>{if(complet){t=+b.dataset.i+.001;dessine()}else va(+b.dataset.i)});
  app.querySelectorAll('button[data-mode]').forEach(b=>b.onclick=()=>{const c=b.dataset.mode==='complet';if(c!==complet)mode(c)});
  $('#lire').onclick=()=>joue?pause():lit();$('#vite').onclick=()=>{mem.allure=((mem.allure|0)+1)%allures.length;garde();fleche()};$('#pos').oninput=e=>{pause();t=+e.target.value;dessine()};
  touche=e=>{if(complet){if(e.key===' '&&!e.target.closest('button,a')){e.preventDefault();$('#lire').click()}return}if(e.target.closest('button,a')&&e.key===' ')return;if(e.key==='ArrowRight')$('#suiv').click();if(e.key==='ArrowLeft')$('#prec').click();if(e.key===' '){e.preventDefault();$('#rejoue').click()}};
  app.querySelectorAll('button[data-vue]').forEach(b=>b.onclick=()=>vue(b.dataset.vue));$('#tour').onclick=()=>d3&&d3.tourne();$('#ltr').onclick=()=>{mem.trace=parCarre()?'pied':'carre';garde();$('#ltr').innerHTML=legende(m);if(d3)d3.traces();dessine()};
  redim=dessine;complet=!!complet;fleche();if(depart>1&&depart<=n)t=depart-1+.001;mode(complet);vue(mem.vue);
};
const fin=m=>{ferme3();cancelAnimationFrame(raf);touche=redim=null;const k=mem.cote[m.id]|0,sv=M[(M.indexOf(m)+1)%M.length];app.className='fiche';
  app.innerHTML=`<svg class="ice" viewBox="${boite(m,k===1).join(' ')}" style="max-height:38vh">${scene(m,k===1,m.steps.length,'')}</svg><div class="kick"></div><div class="pad fin"><h1>${$t('{0}&nbsp;: tu as tout suivi',m.nom)}</h1><p>${$t('Essaie-le sur la glace, puis note où tu en es.')}</p>${suivi(m)}<a class="main second" href="#seance-avec-${m.id}">${$t('Noter dans une séance')}</a>
  <a class="main" href="#${m.id}-complet">${$t('Voir le mouvement complet')}</a><button class="main second" id="autre">${$t('Voir l\'autre côté : {0}',Langue.bas(m.cotes[1-k]))}</button><section><p><a href="#${m.id}-etapes" id="encore">${$t('Reprendre les étapes')}</a></p><p><a href="#${sv.id}">${$t('Mouvement suivant : {0}',sv.nom)}</a></p><p><a href="#${m.id}-signaler">${$t('Signaler une erreur')}</a></p><p><a href="#accueil">${$t('Tous les mouvements')}</a></p></section></div>`;
  branche(m,()=>{});scrollTo(0,0);
  $('#autre').onclick=()=>{mem.cote[m.id]=1-k;garde();lecteur(m)};$('#encore').onclick=e=>{e.preventDefault();lecteur(m)};
};
/* petits écrans : réglages et lexique */
const choixDe=(cle,l,def)=>`<div class="seg three" role="group">${l.map(([v,t])=>`<button data-k="${cle}" data-v="${v}" aria-pressed="${String(mem[cle]??def)===String(v)}">${t}</button>`).join('')}</div>`;
const langues=()=>`<div class="chips langues" role="group" aria-label="${$t('Langue')}">${Object.entries(Langue.liste).map(([k,n])=>`<button data-langue="${k}" lang="${k}" aria-pressed="${k===Langue.code}">${n}</button>`).join('')}</div>`,brancheLangues=()=>app.querySelectorAll('[data-langue]').forEach(b=>b.onclick=()=>Langue.choisit(b.dataset.langue));
const reglages=()=>{const sauv=`<section><h2>${$t('Sauvegarde')}${carnet.rappel()?'<i class="point"></i>':''}</h2><p>${carnet.etatCopie()}</p><a class="main second" href="#sauvegarde">${$t('Sauvegarder ou restaurer')}</a></section>`;app.className='fiche';app.innerHTML=`<nav class="top">${Retour(1)}</nav><div class="pad"><h1>${$t('Réglages')}</h1>
  ${carnet.rappel()?sauv:''}
  ${mem.disc?`<section><h2>${$t('Mon personnage')}</h2><p>${$t('Femme ou homme, tenue, teint et couleur des jambes.')}</p><a class="main second" href="#personnage">${$t('Choisir mon personnage')}</a></section>`:''}
  <section><h2>${$t('Langue')}</h2>${langues()}</section>
  <section><h2>${$t('Affichage')}</h2><p>${$t('Le mode clair se lit mieux dehors, le sombre fatigue moins le soir.')}</p>${choixDe('theme',[['',$t('Automatique')],['light',$t('Clair')],['dark',$t('Sombre')]],'')}</section>
  <section><h2>${$t('Traces sur la glace')}</h2><p>${$t('Par carre, tu vois quand la lame passe de l\'extérieur à l\'intérieur. Par pied, la gauche est bleue et la droite rouge.')}</p>${choixDe('trace',[['carre',$t('Par carre')],['pied',$t('Par pied')]],'carre').replace('three','')}</section>
  <section><h2>${$t('Voix du mode patinoire')}</h2>${choixDe('debit',[[.8,$t('Lente')],[1,$t('Normale')],[1.25,$t('Rapide')]],1)}<button class="main second" id="essai">${$t('Essayer la voix')}</button><p id="vs" role="status"></p></section>
  <section><h2>${$t('Aide')}</h2><p class="liens"><a href="#lexique">${$t('Comprendre les mots du patinage')}</a><a href="#signalements">${$t('Mes signalements{0}',signaler.attente()?` (${signaler.attente()})`:'')}</a></p></section>
  ${carnet.rappel()?'':sauv}${Installer.actif()?$t('<section><h2>Installer</h2><p>Sur iPhone et Android, sans magasin. Tu y trouves aussi comment reprendre tes séances d\'un autre téléphone.</p><a class="main second" href="#installer">Installer Tracé</a></section>'):''}${Maj.reglage()}</div>`;
  app.querySelectorAll('[data-k]').forEach(b=>b.onclick=()=>{const v=b.dataset.v;mem[b.dataset.k]=b.dataset.k==='debit'?+v:v;garde();theme();reglages();$(`[data-k="${b.dataset.k}"][data-v="${v}"]`).focus()});
  brancheLangues();$('#essai').onclick=()=>{$('#vs').textContent=Voix.dis($t('Étape 1. Plie les genoux et regarde devant toi.'),mem.debit||1)?'':$t('Cet appareil n\'a pas de voix française. Installe-la dans les réglages du téléphone, à la rubrique synthèse vocale.')}};
/* le personnage : un par discipline, visible dans toutes les vues 3D */
const COUL={sexe:[['F',$t('Femme')],['H',$t('Homme')]],teint:['#efc09c','#d39a70','#a8683f','#6e4228'],cheveux:['#4a2c1c','#2a1b15','#a9793f','#17120f'],
  tenue:{artistiqueF:[['#7d1743','#d8416f',$t('Rose')],['#1f3f8f','#4aa3d8',$t('Bleue')],['#4a1f6e','#a06ad0',$t('Violette')]],artistiqueH:[['#23265e','#5a63c8',$t('Bleue')],['#5c1230','#b4305a',$t('Rouge')],['#0f4a4a','#2f9a8f',$t('Verte')]],freestyle:[['#e09a1f','#17394a',$t('Moutarde')],['#2f6f66','#e58a3c',$t('Verte')],['#8d7cc2','#f3c74f',$t('Lilas')]]}};
const personnage=()=>{const d=mem.disc,D=DISC[d];mem.corps=mem.corps||{};const P={sexe:d==='artistique'?'F':'H',teint:0,cheveux:0,tenue:0,jambes:0,...mem.corps[d]};let v3=null,vivant=true,t=0,last=0,tour=0;const reduit=matchMedia('(prefers-reduced-motion:reduce)').matches,m=M.find(x=>x.id===(d==='artistique'?'pa-arabesque-avant':'croise-avant'))||M[0];
  const pastille=(k,l,noms)=>`<div class="past" role="group" aria-label="${noms}">${l.map((c,i)=>`<button data-c="${k}" data-v="${i}" aria-pressed="${P[k]===i}" aria-label="${Array.isArray(c)?c[2]:noms+' '+(i+1)}" style="background:${Array.isArray(c)?`linear-gradient(135deg,${c[0]} 50%,${c[1]} 50%)`:c}"></button>`).join('')}</div>`;
  const cherT=()=>COUL.tenue[d==='artistique'?d+P.sexe:d];
  app.className='fiche ench1';app.innerHTML=`<nav class="top">${Retour()}</nav><div class="cadre grand"><canvas aria-label="${$t('Ton personnage en 3D. Glisse le doigt pour tourner autour.')}"></canvas><p id="quoi" role="status">${$t('Chargement du personnage…')}</p></div><div class="kick"></div><div class="pad" id="opt"></div>`;
  const options=()=>{$('#opt').innerHTML=`<h1>${$t('Mon personnage')}</h1><p>${$t('{0} Il apparaît dans tous les mouvements {1}.',d==='artistique'?$t('Tenue de compétition et patins artistiques à pointes. La bottine tient la cheville : la flexion vient du genou et de la hanche.'):$t('Sweat, pantalon large et patins de hockey.'),d==='artistique'?$t('du patinage artistique'):$t('du freestyle'))}</p>
    <div class="seg" role="group" aria-label="${$t('Femme ou homme')}">${COUL.sexe.map(([v,n])=>`<button data-c="sexe" data-v="${v}" aria-pressed="${P.sexe===v}">${n}</button>`).join('')}</div>
    <h2>${$t('Tenue')}</h2>${pastille('tenue',cherT(),$t('Tenue'))}<h2>${$t('Teint')}</h2>${pastille('teint',COUL.teint,$t('Teint'))}<h2>${$t('Cheveux')}</h2>${pastille('cheveux',COUL.cheveux,$t('Cheveux'))}
    <h2>${$t('Couleur des jambes')}</h2><p>${$t('En couleur, la gauche est bleue et la droite rouge, comme sur la vue des pieds : c\'est plus facile à suivre.')}</p><div class="seg" role="group" aria-label="${$t('Couleur des jambes')}"><button data-c="jambes" data-v="0" aria-pressed="${!P.jambes}">${$t('Tenue réelle')}</button><button data-c="jambes" data-v="1" aria-pressed="${!!P.jambes}">${$t('Jambes en couleur')}</button></div>
    <p class="credit">${$t('Corps réalisés à partir de MakeHuman, modèles libres (CC0).')}</p>`;
    $('#opt').querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{const k=b.dataset.c,v=b.dataset.v;P[k]=k==='sexe'?v:+v;mem.corps[d]={...P};garde();options();$(`[data-c="${k}"][data-v="${v}"]`).focus();montre()})};
  const montre=async()=>{const k=++tour,cv=$('.cadre canvas'),neuf=cv.cloneNode();const x=await monte3(neuf,m,false,{seul:1});if(!vivant||k!==tour){x&&x.fin();return}
    if(v3)v3.fin();cv.replaceWith(neuf);v3=x;$('#quoi').textContent=x?'':$t('La 3D ne marche pas sur cet appareil.');$('#quoi').hidden=!!x;if(x)x.dessine(t)};
  options();montre();if(!reduit)anime(x=>{const dt=Math.min(.05,(x-last)/1000);last=x;t=(t+dt*.45)%m.steps.length;if(v3)v3.dessine(t)});
  return{fin(){vivant=false;cancelAnimationFrame(raf);if(v3)v3.fin()}}};
const MOTS=[[$t('Carre'),$t('Le bord de la lame. Chaque lame a une carre de chaque côté, avec un creux au milieu.')],[$t('Carre extérieure, ou dehors'),$t('Le bord tourné vers l\'extérieur du pied, côté petit orteil.')],[$t('Carre intérieure, ou dedans'),$t('Le bord tourné vers l\'autre pied, côté gros orteil.')],[$t('À plat'),$t('Les deux carres touchent la glace : tu vas tout droit.')],[$t('Pied d\'appui'),$t('Celui qui porte ton poids.')],[$t('Trace'),$t('Ce que la lame dessine sur la glace. En courbe, une seule carre touche : un trait. À plat, les deux carres touchent : deux fines rayures.')],[$t('Pied libre'),$t('Celui qui est en l\'air ou qui ne porte presque rien.')],[$t('Déraper'),$t('Faire glisser la lame en travers pour racler la glace et ralentir.')],[$t('Trois'),$t('Demi-tour sur un seul pied. La trace ressemble au chiffre 3.')],[$t('Mohawk'),$t('Passer d\'avant en arrière en changeant de pied, sans changer de courbe.')],[$t('Croisé'),$t('Un pied passe devant l\'autre dans un virage.')],[$t('Pointes'),$t('Les dents à l\'avant de la lame de patinage artistique. Elles servent à piquer certains sauts.')],[$t('Piqué'),$t('Saut où la pointe du pied libre se plante dans la glace pour aider à monter.')],[$t('Réception'),$t('L\'atterrissage d\'un saut, le plus souvent en arrière sur une carre extérieure.')],[$t('Footwork'),$t('Suite de pas et de virages rapides des pieds, au ras de la glace.')],[$t('Hydroblading'),$t('Glisser très bas, le corps presque couché, sur une carre très inclinée.')],[$t('Lame'),$t('Dans les tests français, un échelon : de la 1re à la 8e Lame.')]];
const lexique=()=>{app.className='fiche';app.innerHTML=`<nav class="top">${Retour()}</nav><div class="pad"><h1>${$t('Les mots du patinage')}</h1><dl class="mots">${MOTS.map(([a,b])=>`<dt>${a}</dt><dd>${b}</dd>`).join('')}</dl></div>`};
let touche=null,redim=null;
addEventListener('keydown',e=>ecran&&ecran.touche?ecran.touche(e):touche&&touche(e));addEventListener('resize',()=>redim&&redim());
/* d'où l'on vient : les pages ouvertes depuis Réglages y reviennent, les autres reviennent au dernier onglet, là où on l'avait laissé */
const ONG={accueil:$t('‹ Mouvements'),carnet:$t('‹ Entraînement')},NOMO={...ONG,disciplines:`‹ ${$t('Retour')}`},haut={};let onglet='accueil',ici=null,parent='';
window.Retour=(reg,o=onglet)=>!reg&&parent==='reglages'?`<a href="#reglages">${$t('‹ Réglages')}</a>`:`<a href="#${mem.disc?o:'disciplines'}">${NOMO[mem.disc?o:'disciplines']}</a>`;
addEventListener('scroll',()=>{if(ONG[ici]&&ici===(location.hash.slice(1)||'accueil')){haut[ici]=scrollY;haut.disc=mem.disc}},{passive:true});
const route=()=>{cancelAnimationFrame(raf);ferme();Voix.stop();ferme3();delete app.dataset.vue;delete app.dataset.mode;oublie();touche=redim=null;if(location.hash==='#parcours')return location.replace('#carnet');const h=location.hash.slice(1),pas=/-(etapes|complet|patinoire|comparer|erreur|signaler)(?:-(\d+))?$/.exec(h),m=T.find(x=>x.id===(pas?h.slice(0,pas.index):h));if(m)ouvre(m.disc);else if(h==='disciplines')return choix(),scrollTo(0,0);else if(h==='sauvegarde')return carnet.sauvegarde(),scrollTo(0,0);else if(h==='signalements')return signaler.page(),scrollTo(0,0);else if(h==='installer'&&Installer.actif())return Installer.page(app),scrollTo(0,0);else if(!mem.disc&&h!=='reglages'&&h!=='lexique')return choix();else if(mem.disc)document.documentElement.dataset.disc=mem.disc;if(!m&&(h==='reglages'||h==='lexique'))return(h==='lexique'?lexique:reglages)(),scrollTo(0,0);if(h==='personnage'){ecran=personnage();return scrollTo(0,0)}if(m&&pas&&pas[1]==='patinoire'){ecran=patinoire(m,+pas[2]);return scrollTo(0,0)}if(m&&pas&&pas[1]==='signaler'){signaler.formulaire(m,pas[2]?+pas[2]-1:undefined);return scrollTo(0,0)}if(m&&pas&&pas[1]==='erreur'){ecran=erreurs.ecran(m,+pas[2]);if(ecran)return scrollTo(0,0);return location.replace('#'+m.id)}if(m&&pas&&pas[1]==='comparer'){ecran=comparer(m,+pas[2]||undefined);return scrollTo(0,0)}
  if(mem.disc&&h==='enchainements'){enchainer.page();return scrollTo(0,0)}const en=/^enchainement-(\d+)$/.exec(h);if(en){for(const d in mem.ench||{})if(mem.ench[d].some(e=>e.id===+en[1]))ouvre(d);ecran=enchainer.editeur(+en[1]);return scrollTo(0,0)}
  m?(pas?lecteur(m,pas[1]==='complet',+pas[2]):fiche(m)):(carnet.route(h,ouvre)||accueil());scrollTo(0,0)};
const va=()=>{const h=location.hash.slice(1)||'accueil';if(h!==ici){const o=ici,garde=haut[h],d=haut.disc;ici=h;parent=o||'';if(NOMO[h])onglet=h;route();if(ONG[h]&&o&&!ONG[o]&&garde&&d===mem.disc)scrollTo(0,garde)}else route()};
addEventListener('hashchange',va);va();
Installer.lance(()=>{if(app.className==='home'&&document.activeElement!==$('#q')&&scrollY<80||location.hash==='#installer')route()});
}
