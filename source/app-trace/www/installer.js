/* APPLICATION WEB (PWA) : installation sur l'écran d'accueil, iPhone et Android, et passage à la version suivante.
   Rien ici ne sert dans une page encadrée. sw.js garde l'app hors connexion. */
window.Installer=(()=>{
const ua=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(ua)||/Macintosh/.test(ua)&&navigator.maxTouchPoints>1,android=/Android/.test(ua);
const actif=()=>window.self===window.top&&'serviceWorker' in navigator&&(location.protocol==='https:'||location.hostname==='localhost');
const installee=()=>navigator.standalone===true||matchMedia('(display-mode:standalone)').matches;
/* page ouverte depuis Instagram, Messenger, etc. : l'installation n'y est pas proposée */
const encastre=()=>ios?!/Safari\//.test(ua)&&!installee():/; wv\)|FBAN|FBAV|Instagram/.test(ua);
const CLE='trace-installer';let tait=false,invite=null,reg=null,neuve=null,change=()=>{};
try{tait=localStorage.getItem(CLE)==='non'}catch(e){}
addEventListener('beforeinstallprompt',e=>{e.preventDefault();invite=e;change()});
addEventListener('appinstalled',()=>{invite=null;change()});
const etapes=()=>encastre()?`<ol><li>${$t('Cette page est ouverte dans une autre app. Touche son menu, puis « Ouvrir dans {0} ».',ios?'Safari':'Chrome')}</li><li>${$t('Reviens ensuite sur cet écran pour installer Tracé.')}</li></ol>`
  :ios?`<ol><li>${$t('Touche le bouton Partager')} <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7.5 7L12 2.8 16.5 7M8 10.5H5.5v10h13v-10H16" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>${$t('. Selon ton iPhone, il est en bas de l\'écran ou dans le menu ⋯.')}</li><li>${$t('Choisis « Sur l\'écran d\'accueil ». S\'il n\'apparaît pas, fais défiler la liste.')}</li><li>${$t('Laisse « Ouvrir comme app web » activé si on te le propose, puis touche « Ajouter ».')}</li><li>${$t('Ouvre Tracé avec sa nouvelle icône.')}</li></ol>`
  :invite?$t('<button class="main" id="inst">Installer Tracé</button>')
  :`<ol><li>${$t('Ouvre le menu ⋮ de Chrome.')}</li><li>${$t('Choisis « Ajouter à l\'écran d\'accueil », puis « Installer ».')}</li><li>${$t('Ouvre Tracé avec sa nouvelle icône.')}</li></ol>`;
const demande=async()=>{const e=invite;if(!e)return;invite=null;e.prompt();try{await e.userChoice}catch(x){}change()};
const bandeau=()=>!actif()?'':neuve?`<section class="maj" aria-label="${$t('Mise à jour')}"><h2>${$t('Nouvelle version prête')}</h2><p>${$t('Tes séances restent en place.')}</p><button class="main" id="neuve">${$t('Passer à la nouvelle version')}</button></section>`
  :installee()||tait||!ios&&!android&&!invite?'':`<section class="maj" aria-label="${$t('Installation')}"><h2>${$t('Installe Tracé sur ton téléphone')}</h2><p>${$t('C\'est gratuit, sans magasin d\'applications, et l\'app marche ensuite sans connexion à la patinoire.')}</p>${invite?etapes():$t('<a class="main" href="#installer">Voir comment faire</a>')}<button class="lien" id="inst-non">${$t('Plus tard')}</button></section>`;
const branche=z=>{const f=(s,g)=>{const b=z.querySelector(s);if(b)b.onclick=g};f('#inst',demande);f('#neuve',bascule);f('#inst-non',()=>{tait=true;try{localStorage.setItem(CLE,'non')}catch(e){}z.querySelector('#inst-non').closest('.maj').remove()})};
const page=app=>{app.className='fiche';const prete=!!(navigator.serviceWorker&&navigator.serviceWorker.controller);
  app.innerHTML=`<nav class="top"><a href="#accueil">${$t('‹ Mouvements')}</a></nav><div class="pad"><h1>${$t('Installer Tracé')}</h1><p class="r">${installee()?$t('Tracé est installée sur cet appareil.'):$t('La même app pour iPhone et Android, gratuite et sans magasin.')}</p>
  ${installee()?'':`<section class="inst"><h2>${ios?$t('Sur ton iPhone ou ton iPad'):android?$t('Sur ton téléphone Android'):$t('Sur cet appareil')}</h2>${etapes()}</section>`}
  <section><h2>${$t('Sans connexion')}</h2><p>${prete?$t('Tout est déjà téléchargé : les mouvements, le personnage 3D et ton carnet marchent sans réseau. Seules les vidéos YouTube demandent une connexion.'):$t('L\'app se télécharge en ce moment. Garde cette page ouverte avec du réseau une minute, puis rouvre-la.')}</p></section>
  <section><h2>${$t('Tes séances')}</h2><p>${$t('Elles restent sur ton téléphone, dans l\'app installée. {0}Fais une copie de temps en temps.',ios&&!installee()?$t('Installe d\'abord Tracé, puis note tes séances dedans : ce que tu notes dans Safari reste dans Safari, et l\'iPhone peut l\'effacer après sept jours sans visite. '):'')}</p><a class="main second" href="#sauvegarde">${$t('Sauvegarder ou restaurer')}</a></section>
  <section class="inst"><h2>${$t('Tu avais déjà l\'app Android ?')}</h2><p>${$t('Tes séances ne passent pas toutes seules de l\'ancienne app à celle-ci.')}</p><ol><li>${$t('Dans l\'ancienne app, ouvre Sauvegarde et enregistre une copie.')}</li><li>${$t('Ici, ouvre Sauvegarde et choisis ce fichier.')}</li><li>${$t('Ajoute de nouveau tes vidéos : elles ne sont pas dans la copie.')}</li><li>${$t('Vérifie que tout est là avant de désinstaller l\'ancienne app.')}</li></ol></section></div>`;branche(app)};
/* nouvelle version : elle attend un accord, sinon la page ouverte mélangerait anciens et nouveaux fichiers */
let voulu=false;const bascule=()=>{if(!neuve)return;voulu=true;neuve.postMessage('passe')};
const lance=async f=>{change=f;if(!actif())return;try{const sw=navigator.serviceWorker,debut=Date.now();let geste=false;addEventListener('pointerdown',()=>geste=true,{once:true,capture:true});
  sw.addEventListener('controllerchange',()=>{if(voulu)location.reload()});
  reg=await sw.register('sw.js',{updateViaCache:'none'});
  const voit=w=>{if(!w||!sw.controller)return;neuve=w;/* au démarrage, avant tout geste : on y passe sans rien demander */if(!geste&&Date.now()-debut<4000)bascule();else change()};
  if(reg.waiting)voit(reg.waiting);
  reg.addEventListener('updatefound',()=>{const w=reg.installing;if(w)w.addEventListener('statechange',()=>{if(w.state==='installed')voit(w)})});
  let vu=Date.now();document.addEventListener('visibilitychange',()=>{if(!document.hidden&&Date.now()-vu>36e5){vu=Date.now();reg.update().catch(()=>{})}})}catch(e){}};
/* demande au navigateur de ne pas effacer les données ; sans effet s'il refuse */
const garde=()=>{try{if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(()=>{})}catch(e){}};
return{ios,actif,installee,bandeau,branche,page,lance,garde}})();
