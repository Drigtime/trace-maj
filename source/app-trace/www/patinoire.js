/* Mode patinoire : gros boutons, écran allumé, consignes lues à voix haute. Et la voix, partagée avec les autres écrans. */
window.Voix=(()=>{
let fin=null,garde=null,n=0;
const tel=()=>window.Telephone&&window.Telephone.parle?window.Telephone:null;
window.voixFinie=k=>{if(+k===n&&fin){const f=fin;fin=null;f()}};
const stop=()=>{n++;fin=null;garde=null;if(tel())tel().tais();else if(window.speechSynthesis)speechSynthesis.cancel()};
/* dit un texte, puis appelle `apres`. Renvoie false si l'appareil n'a pas de voix. */
const dis=(texte,vitesse,apres)=>{stop();fin=apres||null;const k=n,t=texte.replace(/[‹›«»]/g,'').replace(/\u00a0/g,' ');
  if(tel())return tel().parle(t,vitesse,String(k));
  if(!window.speechSynthesis||!window.SpeechSynthesisUtterance)return false;
  const u=garde=new SpeechSynthesisUtterance(t),v=speechSynthesis.getVoices().filter(v=>/^fr/i.test(v.lang));
  u.lang='fr-FR';u.rate=vitesse;if(v.length)u.voice=v.find(x=>x.localService)||v[0];u.onend=()=>window.voixFinie(k);speechSynthesis.speak(u);return true};
/* iPhone : la voix ne part que si une première lecture suit un geste ; on la débloque, sans son, au premier toucher */
if(window.Installer&&Installer.ios&&window.speechSynthesis)addEventListener('click',()=>{try{const u=new SpeechSynthesisUtterance(' ');u.volume=0;speechSynthesis.speak(u)}catch(e){}},{once:true,capture:true});
return{dis,stop};
})();
window.Eveil=(()=>{
let on=false,verrou=null;
const prend=async()=>{if(!on||document.hidden||!navigator.wakeLock)return;try{verrou=await navigator.wakeLock.request('screen');if(!on){verrou.release();verrou=null}}catch(e){}};
document.addEventListener('visibilitychange',prend);
return{met(v){on=v;if(window.Telephone&&window.Telephone.eveil){window.Telephone.eveil(v);return}if(v)prend();else if(verrou){verrou.release().catch(()=>{});verrou=null}}};
})();

window.Patinoire=({mem,garde,dit,app,carnet,monte3,anime,dessinePieds})=>(m,depart)=>{
  const $=s=>document.querySelector(s),mir=mem.cote[m.id]===1,n=m.steps.length;let i=Math.min(n-1,Math.max(0,(depart||1)-1)),t0=0,minuteur=0,vivant=true;
  if(mem.voix===undefined)mem.voix=true;
  app.className='patinoire';
  app.innerHTML=`<nav><a href="#${m.id}">Quitter</a><b>${m.nom}<small>${m.cotes[mir?1:0]}</small></b><button id="son" aria-pressed="${mem.voix}">Voix</button></nav>
  <button class="scene" id="scene" aria-label="Rejouer et réécouter l'étape"><svg class="ice" aria-hidden="true"></svg><canvas aria-hidden="true"></canvas></button>
  <div class="consigne" aria-live="polite"><p class="ou"></p><h1></h1><p class="quoi"></p></div>
  <div class="gros"><button id="prec">Retour</button><button id="auto" aria-pressed="${!!mem.auto}">Auto</button><button id="suiv" class="n">Suivant</button></div>`;
  const son=()=>$('#son').setAttribute('aria-pressed',mem.voix),svg=app.querySelector('svg'),cv=app.querySelector('canvas');let v3=null;
  monte3(cv,m,mir).then(v=>{if(!vivant){v&&v.fin();return}v3=v;app.dataset.vue=v?'perso':'pieds'});
  const suite=()=>{clearTimeout(minuteur);if(vivant&&mem.auto)minuteur=setTimeout(()=>{if(i<n-1)va(i+1);else bilan()},2600)};
  const parle=()=>{clearTimeout(minuteur);const s=m.steps[i],txt=`Étape ${i+1}. ${dit(s.t,mir)}. ${dit(s.d1,mir)}`;
    if(mem.voix){if(!Voix.dis(txt,mem.debit||1,suite)){$('.ou').textContent=`Étape ${i+1} sur ${n}. Pas de voix française sur cet appareil.`;minuteur=setTimeout(suite,txt.length*60)}}
    else{Voix.stop();minuteur=setTimeout(suite,Math.max(3500,txt.length*60))}};
  const va=k=>{i=k;const s=m.steps[i];$('.ou').textContent=`Étape ${i+1} sur ${n}`;$('.consigne h1').textContent=dit(s.t,mir);$('.quoi').textContent=dit(s.d1,mir);
    $('#prec').disabled=i===0;$('#suiv').textContent=i===n-1?'Fini':'Suivant';t0=0;parle()};
  /* l'étape tourne en boucle : 2,8 s de mouvement, 1,2 s d'arrêt */
  anime(x=>{t0=t0||x;const t=i+Math.min(1,((x-t0)/1000%4)/2.8);if(v3)v3.dessine(t);else if(app.dataset.vue==='pieds')dessinePieds(svg,m,mir,t)});
  const bilan=()=>{clearTimeout(minuteur);Voix.stop();vivant=false;anime(null);if(v3)v3.fin();v3=null;
    app.innerHTML=`<nav><a href="#${m.id}">Quitter</a><b>${m.nom}</b></nav><div class="consigne"><h1>Alors, sur la glace ?</h1><p class="quoi">Ta réponse est ajoutée à la séance du jour.</p></div>
    <div class="res">${['Bloqué','Ça vient','Réussi'].map((x,k)=>`<button data-r="${k}">${x}</button>`).join('')}</div><div class="gros deux"><button id="encore">Recommencer</button></div>`;
    app.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>{const ok=carnet.ajoute(m.id,+b.dataset.r,mir?1:0);app.querySelectorAll('[data-r]').forEach(x=>x.setAttribute('aria-pressed',x===b));$('.quoi').textContent=ok?'Noté. Pense à enregistrer ta séance dans Entraînement.':"Le stockage est bloqué : ce résultat n'a pas pu être noté."});
    $('#encore').onclick=()=>window.Patinoire.relance(m)};
  $('#prec').onclick=()=>va(Math.max(0,i-1));$('#suiv').onclick=()=>i<n-1?va(i+1):bilan();$('#scene').onclick=()=>{t0=0;parle()};
  $('#son').onclick=()=>{mem.voix=!mem.voix;garde();son();parle()};
  $('#auto').onclick=()=>{mem.auto=!mem.auto;garde();$('#auto').setAttribute('aria-pressed',mem.auto);parle()};
  Eveil.met(true);va(i);
  return{fin(){vivant=false;clearTimeout(minuteur);Voix.stop();Eveil.met(false);if(v3)v3.fin();v3=null},touche(e){if(!$('#suiv')||e.target.closest&&e.target.closest('button,a')&&(e.key===' '||e.key==='Enter'))return;if(e.key==='ArrowRight')$('#suiv').click();if(e.key==='ArrowLeft')$('#prec').click()}};
};
