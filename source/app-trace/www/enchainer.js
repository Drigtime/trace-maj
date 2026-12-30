/* Enchaînements : plusieurs mouvements bout à bout. Chaque mouvement est tourné et déplacé pour partir dans la direction
   où finit le précédent, avec une courte transition calculée entre les deux. */
window.Enchainer=({mem,garde,app,anime,monte3,liste,T,DISC,nomNiv,dit})=>{
const $=s=>document.querySelector(s),rad=Math.PI/180,TR=.8,MAX=8,mv=id=>T.find(m=>m.id===id),esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const mix=(a,b,u)=>a+(b-a)*u,pres=(h,ref)=>h+360*Math.round((ref-h)/360),doux=u=>u*u*(3-2*u);
const mi=m=>[m[0],-m[1],m[2],m[3]],miroir=e=>{const f=o=>({...o,x:-o.x,h:-o.h,roll:-o.roll}),[a,b,c,d,k]=e.bras;return{...e,w:1-e.w,O:{g:f(e.O.d),d:f(e.O.g)},hb:-e.hb,he:-e.he,tete:-e.tete,l:new THREE.Vector3(-e.l.x,e.l.y,e.l.z),bassin:new THREE.Vector3(-e.bassin.x,e.bassin.y,e.bassin.z),bras:[c,d,a,b,k],prise:{g:e.prise.d,d:e.prise.g},rou:-(e.rou||0),...(e.mains?{mains:{g:mi(e.mains.d),d:mi(e.mains.g)}}:{})}};
const pose=(p,t)=>{const e=Perso.etat(p.m,t);return p.c?miroir(e):e};
/* tourne de r degrés (sens horaire) puis déplace */
const place=(e,P)=>{const c=Math.cos(P.r*rad),s=Math.sin(P.r*rad),q=v=>[v.x*c-v.z*s,v.x*s+v.z*c],f=o=>{const[x,z]=q(o);return{...o,x:x+P.x,z:z+P.z,h:o.h+P.r}},[bx,bz]=q(e.bassin),[lx,lz]=q(e.l),mm=v=>{const[x,z]=q({x:v[1],z:v[2]});return[v[0],x+P.x,z+P.z,v[3]]};
  return{...e,...(e.mains?{mains:{g:mm(e.mains.g),d:mm(e.mains.d)}}:{}),O:{g:f(e.O.g),d:f(e.O.d)},hb:e.hb+P.r,he:e.he+P.r,l:new THREE.Vector3(lx,e.l.y,lz),bassin:new THREE.Vector3(bx+P.x,e.bassin.y,bz+P.z)}};
const vitesse=(p,t0,t1)=>{const a=pose(p,t0).bassin,b=pose(p,t1).bassin,k=1/(t1-t0),x=(b.x-a.x)*k,z=(b.z-a.z)*k,v=Math.hypot(x,z);return{x,z,v,dir:Math.atan2(x,-z)/rad}};
const sens=(e,v)=>v.v<12?0:Math.cos((v.dir-e.hb)*rad)>0?1:-1; // 1 : vers l'avant, -1 : en arrière, 0 : sur place
const melange=(A,B,u)=>{const w=doux(u),O={};let fort=0;
  for(const c of['g','d']){const a=A.O[c],b=B.O[c],hb=pres(b.h,a.h),d=Math.hypot(a.x-b.x,a.z-b.z)+Math.abs(hb-a.h)*.25,pas=d>9,l=pas?Math.sin(Math.PI*u)*Math.min(9,d*.2):0,r={};for(const k of['x','z','y','roll','ta','tb'])r[k]=mix(a[k],b[k],w);
    O[c]={...r,y:r.y+l,h:mix(a.h,hb,w),on:pas?u<.04&&a.on||u>.96&&b.on:a.on&&b.on,pt:false,sk:0,ca:u<.5?a.ca:b.ca}}
  const hb=pres(B.hb,A.hb),he=pres(B.he,A.he),k=n=>mix(A[n],B[n],w);
  const N0=[0,0,0,3.5],mv_=c=>{const a=(A.mains||{})[c]||N0,b=(B.mains||{})[c]||N0,q=a[0]>b[0]?a:b;return[mix(a[0],b[0],w),q[1],q[2],q[3]]},fl=n=>mix(A[n]||0,pres(B[n]||0,A[n]||0),w);
  const mp=(a,b)=>[mix(a[0],b[0],w),mix(a[1],b[1],w),...(a[0]>=b[0]?a:b).slice(2)];
  return{O,flip:fl('flip'),rou:fl('rou'),monde:!!(A.monde||B.monde),mains:{g:mv_('g'),d:mv_('d')},w:k('w'),H:k('H'),buste:k('buste'),pen:k('pen'),tete:k('tete'),saut:k('saut'),nez:k('nez'),hb:mix(A.hb,hb,w),he:mix(A.he,he,w),l:A.l.clone().lerp(B.l,w),bassin:A.bassin.clone().lerp(B.bassin,w),bras:A.bras.map((v,i)=>mix(v,B.bras[i],w)),prise:{g:mp(A.prise.g,B.prise.g),d:mp(A.prise.d,B.prise.d)}}};
/* construit un « mouvement » que le personnage sait jouer ; `parts` dit quel mouvement est en cours */
const construit=l=>{const parts=[],liens=[];let t=0,P={x:0,z:0,r:0},av=null;
  l.forEach((p,i)=>{const n=p.m.steps.length,debut=pose(p,0),v0=vitesse(p,0,.1);
    if(av){const r=v0.v>8&&av.v.v>8?av.v.dir+av.P.r-v0.dir:av.fin.hb-debut.hb,vf=Math.min(av.v.v,70),d0=(av.v.dir+av.P.r)*rad,k=(vf+Math.min(v0.v,70))/2*TR,u=place(debut,{x:0,z:0,r});
      P={r,x:av.fin.bassin.x+Math.sin(d0)*k-u.bassin.x,z:av.fin.bassin.z-Math.cos(d0)*k-u.bassin.z};
      const a=sens(place(av.brut,{x:0,z:0,r:0}),av.v),b=sens(debut,v0);
      liens.push(a&&b&&a!==b?`${$t('Tu finis {0} et {1} part {2} : retourne-toi entre les deux.',a>0?$t('vers l’avant'):$t('en arrière'),p.m.nom,b>0?$t('vers l’avant'):$t('en arrière'))}`:!a&&b?`${$t('Tu finis presque sur place : reprends de l’élan avant {0}.',p.m.nom)}`:'');
      parts.push({tr:1,t0:t,t1:t+TR,A:av.fin,B:place(debut,P),va:{x:Math.sin(d0)*vf,z:-Math.cos(d0)*vf},vb:{x:Math.sin((v0.dir+r)*rad)*Math.min(v0.v,70),z:-Math.cos((v0.dir+r)*rad)*Math.min(v0.v,70)},vers:i});t+=TR}
    parts.push({t0:t,t1:t+n,p,P,i});const brut=pose(p,n);av={fin:place(brut,P),brut,v:vitesse(p,n-.1,n),P};t+=n});
  const glisse=(e,x,z)=>{const f=o=>({...o,x:o.x+x,z:o.z+z});return{...e,O:{g:f(e.O.g),d:f(e.O.d)},bassin:e.bassin.clone().add(new THREE.Vector3(x,0,z))}};
  const quand=x=>parts.find(q=>x<=q.t1+1e-6)||parts[parts.length-1];
  const compose=x=>{const q=quand(x);if(!q.tr)return place(pose(q.p,Math.max(0,x-q.t0)),q.P);const u=(x-q.t0)/TR,d=x-q.t0,r=q.t1-x;return melange(glisse(q.A,q.va.x*d,q.va.z*d),glisse(q.B,-q.vb.x*r,-q.vb.z*r),u)};
  return{liens,parts,quand,duree:t,m:{id:'enchainement',disc:l[0].m.disc,steps:Array.from({length:Math.ceil(t)},()=>({g:{},d:{}})),compose,anim:{perso:{vue:35}}}}};
const tous=()=>{mem.ench=mem.ench||{};return mem.ench[mem.disc]=mem.ench[mem.disc]||[]};
const resume=e=>e.l.map(([id])=>mv(id)&&mv(id).nom).filter(Boolean).join(', ')||$t('Vide');
const page=()=>{const l=tous(),D=DISC[mem.disc];app.className='fiche';
  app.innerHTML=`<nav class="top"><a href="#accueil">${$t('‹ Mouvements')}</a></nav><div class="pad"><h1>${$t('Enchaînements')}</h1><p class="r">${$t('Assemble jusqu\'à {0} mouvements. Le personnage les fait à la suite et l\'app te dit où il faudra te retourner.',MAX)}</p><button class="main" id="neuf">${$t('Créer un enchaînement')}</button>
  ${l.length?`<ul class="prog ench">${l.map(e=>`<li><a href="#enchainement-${e.id}"><span><b>${esc(e.nom)}</b><small>${resume(e)}</small></span></a></li>`).join('')}</ul>`:''}</div>`;
  $('#neuf').onclick=()=>{const e={id:Date.now(),nom:`${$t('Enchaînement {0}',l.length+1)}`,l:[]};l.push(e);garde();location.hash='enchainement-'+e.id}};
const editeur=id=>{let E=null;for(const d in mem.ench||{}){const e=mem.ench[d].find(e=>e.id===id);if(e)E=e}if(!E){location.replace('#enchainements');return null}
  let vivant=true,v3=null,C=null,t=0,joue=false,last=0,tour=0,dit0=-1;const AL=[1,.5,.25];
  app.className='fiche ench1';
  app.innerHTML=`<nav class="top"><a href="#enchainements">${$t('‹ Enchaînements')}</a></nav><div class="cadre"><canvas aria-label="${$t('Personnage animé en 3D. Glisse le doigt pour tourner autour.')}"></canvas><p id="quoi" role="status"></p></div><div class="kick"></div>
  <div class="lect"><input type="range" id="pos" min="0" max="1" step="0.01" value="0" aria-label="${$t('Position dans l\'enchaînement')}"><button id="annonce" aria-pressed="${!!mem.annonce}">${$t('Annoncer')}</button><button id="vite" aria-label="${$t('Vitesse')}"></button><button id="lire" class="n">${$t('Lire')}</button></div>
  <div class="pad"><label class="bloc">${$t('Nom')}<input id="nom" maxlength="60" value="${esc(E.nom)}"></label><ol class="suite" id="suite"></ol>
  <label class="bloc" id="zone">${$t('Ajouter un mouvement')}<select id="plus"></select></label><button class="main second" id="suppr">${$t('Supprimer l\'enchaînement')}</button></div>`;
  const etiquette=()=>{const q=C&&C.quand(t);$('#quoi').textContent=!C?'':q.tr?`${$t('Transition vers {0}',C.l[q.vers].m.nom)}`:`${q.i+1}. ${q.p.m.nom}`;app.querySelectorAll('#suite li').forEach((x,i)=>x.classList.toggle('ici',!!C&&!q.tr&&q.i===i));
    if(joue&&mem.annonce&&q){const k=q.tr?q.vers:q.i;if(k!==dit0){dit0=k;Voix.dis(C.l[k].m.nom,mem.debit||1)}}};
  const peint=()=>{if(v3)v3.dessine(t);$('#pos').value=t;etiquette()};
  const bout=()=>{$('#lire').textContent=joue?$t('Pause'):$t('Lire');$('#vite').textContent=Langue.nombre(AL[mem.allure|0])+'×'};
  const met=x=>{joue=x;last=0;if(x){if(t>=C.duree-.01){t=0}dit0=-1}else Voix.stop();bout()};
  anime(x=>{if(!joue||!C)return;const dt=last?Math.min(.05,(x-last)/1000):0;last=x;t=Math.min(C.duree,t+dt*AL[mem.allure|0]/1.05);peint();if(t>=C.duree){met(false);peint()}});
  const refait=async()=>{const k=++tour;joue=false;const l=E.l.map(([i,c])=>({m:mv(i),c})).filter(x=>x.m);
    $('#suite').innerHTML=l.map((p,i)=>`<li><span><b>${p.m.nom}</b><button data-c="${i}">${p.m.cotes[p.c]}</button><em></em></span><div><button data-h="${i}" aria-label="${$t('Monter {0}',p.m.nom)}"${i?'':' disabled'}>↑</button><button data-b="${i}" aria-label="${$t('Descendre {0}',p.m.nom)}"${i<l.length-1?'':' disabled'}>↓</button><button data-x="${i}" aria-label="${$t('Retirer {0}',p.m.nom)}">×</button></div></li>`).join('');
    $('#zone').hidden=l.length>=MAX;$('#plus').innerHTML=`<option value="">${$t('Choisir…')}</option>${liste().map(m=>`<option value="${m.id}">${m.nom} (${Langue.bas(nomNiv(m.niv))})</option>`).join('')}`;
    const ch=(q,f)=>app.querySelectorAll(`#suite [data-${q}]`).forEach(b=>b.onclick=()=>{f(+b.dataset[q]);garde();refait()});
    ch('c',i=>E.l[i][1]=1-E.l[i][1]);ch('x',i=>E.l.splice(i,1));ch('h',i=>E.l.splice(i-1,0,E.l.splice(i,1)[0]));ch('b',i=>E.l.splice(i+1,0,E.l.splice(i,1)[0]));
    app.querySelector('.lect').hidden=!l.length;t=0;C=null;const cv=app.querySelector('canvas'),neuf=cv.cloneNode();cv.replaceWith(neuf);if(v3){v3.fin();v3=null}
    if(!l.length){$('#quoi').textContent=$t('Ajoute un premier mouvement.');return}
    $('#quoi').textContent=$t('Chargement du personnage…');try{await Perso.charge()}catch(e){if(vivant)$('#quoi').textContent=$t('La 3D ne marche pas sur cet appareil.');return}
    if(!vivant||k!==tour)return;const c=construit(l);c.l=l;const x=await monte3(neuf,c.m,false);if(!vivant||k!==tour){x&&x.fin();return}
    if(!x){$('#quoi').textContent=$t('La 3D ne marche pas sur cet appareil.');return}C=c;v3=x;$('#pos').max=c.duree;c.liens.forEach((s,i)=>{app.querySelectorAll('#suite em')[i+1].textContent=s});peint();bout()};
  $('#plus').onchange=e=>{if(!e.target.value)return;E.l.push([e.target.value,mem.cote[e.target.value]===1?1:0]);garde();refait()};
  $('#nom').oninput=e=>{E.nom=e.target.value.trim()||$t('Enchaînement');garde()};$('#pos').oninput=e=>{met(false);t=+e.target.value;peint()};
  $('#lire').onclick=()=>C&&met(!joue);$('#vite').onclick=()=>{mem.allure=((mem.allure|0)+1)%AL.length;garde();bout()};
  $('#annonce').onclick=()=>{mem.annonce=!mem.annonce;garde();$('#annonce').setAttribute('aria-pressed',mem.annonce);if(!mem.annonce)Voix.stop()};
  $('#suppr').onclick=()=>{const b=$('#suppr');if(!b.dataset.sur){b.dataset.sur=1;b.textContent=$t('Confirmer la suppression');return}const l=tous();l.splice(l.indexOf(E),1);garde();location.hash='enchainements'};
  bout();refait();
  return{fin(){vivant=false;Voix.stop();if(v3){v3.fin();v3=null}},touche(e){if(e.key===' '&&!e.target.closest('button,a,input,select')){e.preventDefault();$('#lire').click()}},_etat:x=>C&&C.m.compose(x),_C:()=>C}};
return{page,editeur,construit,tous};
};
