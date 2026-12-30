/* Comparer sa vidéo avec le personnage : la vidéo mène, le personnage suit grâce aux repères posés par la personne.
   Repères : {0:secondes, 1:…, n:fin}, gardés avec la vidéo dans le téléphone. */
window.Comparer=({mem,garde,dit,app,bdd,monte3})=>(m,cle)=>{
  const $=s=>document.querySelector(s),n=m.steps.length;let vivant=true,url=null,v3=null,V=null,R={},ou=0,raf=0,mir=mem.cote[m.id]===1,tours=0;
  const libere=()=>{cancelAnimationFrame(raf);if(v3){v3.fin();v3=null}if(url){URL.revokeObjectURL(url);url=null}};
  const cales=()=>Object.keys(R).map(Number).sort((a,b)=>a-b);
  /* temps de la vidéo → position dans le mouvement, et l'inverse */
  const vers=(x,A,B)=>{const l=cales().map(k=>A==='v'?[R[k],k]:[k,R[k]]);if(l.length<2)return null;if(x<=l[0][0])return l[0][1];for(let i=1;i<l.length;i++)if(x<=l[i][0])return l[i-1][1]+(l[i][1]-l[i-1][1])*(x-l[i-1][0])/((l[i][0]-l[i-1][0])||1);return l[l.length-1][1]};
  const liste=async()=>{let l=[];try{l=await bdd('readonly',o=>o.index('m').getAll(m.id))}catch(e){}if(!vivant)return;
    if(l.length&&cle!==0)return ouvre(l.find(v=>v.id===cle)||l[l.length-1]);
    app.className='fiche';app.innerHTML=`<nav class="top"><a href="#${m.id}">‹ ${m.nom}</a></nav><div class="pad"><h1>${$t('Comparer avec ta vidéo')}</h1><p class="r">${$t('Filme-toi, puis regarde ta vidéo au ralenti à côté du personnage, sur la même étape.')}</p>
    ${l.length?`<ul class="yt">${l.map(v=>`<li><button class="lien" data-v="${v.id}">${v.nom.replace(/[<&]/g,c=>c==='<'?'&lt;':'&amp;')}</button></li>`).join('')}</ul>`:''}<p id="msg" role="status"></p><label class="ajout" for="cv">${$t('Choisir une vidéo')}<input id="cv" type="file" accept="video/*"></label>
    <section><h2>${$t('Pour bien te voir')}</h2><ul><li>${$t('Pose le téléphone à hauteur de hanche, à cinq mètres environ.')}</li><li>${$t('Garde tout ton corps dans l\'image, patins compris.')}</li><li>${$t('Filme-toi de face ou de côté : tu pourras tourner le personnage pour avoir le même angle.')}</li></ul></section></div>`;
    app.querySelectorAll('[data-v]').forEach(b=>b.onclick=()=>ouvre(l.find(v=>v.id===+b.dataset.v)));
    $('#cv').onchange=async e=>{const f=e.target.files[0];if(!f)return;$('#msg').textContent=$t('Enregistrement de la vidéo…');try{Installer.garde();const id=await bdd('readwrite',o=>o.add({m:m.id,nom:f.name,blob:f,le:Date.now()}));cle=id;liste()}catch(x){$('#msg').textContent=$t('La vidéo n’a pas pu être enregistrée. Il manque peut-être de la place sur le téléphone.')}}};
  const ouvre=v=>{libere();V=v;R={...(v.reperes||{})};if(v.cote!==undefined)mir=v.cote===1;ou=0;
    app.className='comparer';app.innerHTML=`<nav class="top"><a href="#${m.id}">‹ ${m.nom}</a><button id="autres">${$t('Autre vidéo')}</button></nav>
    <div class="duo"><div class="gauche"><video playsinline muted preload="auto"></video><p>${$t('Toi')}</p></div><div class="droite"><canvas aria-label="${$t('Personnage animé en 3D. Glisse le doigt pour tourner autour.')}"></canvas><p id="lequel"></p></div></div>
    <div class="bas"><div class="temps"><button data-pas="-1" aria-label="${$t('Image précédente')}">‹</button><input type="range" id="curseur" min="0" max="1000" value="0" step="1" aria-label="${$t('Position dans la vidéo')}"><button data-pas="1" aria-label="${$t('Image suivante')}">›</button></div>
    <div class="actions"><button id="jeu" class="n">${$t('Lire')}</button><button id="vit" aria-label="${$t('Vitesse')}"></button><button id="flip" aria-pressed="${!!v.flip}">${$t('Inverser')}</button><button id="cote">${$t('Côté')}</button></div>
    <div class="cales" role="group" aria-label="${$t('Étapes')}">${[...m.steps.map((_,i)=>i),n].map(i=>`<button data-e="${i}">${i===n?$t('Fin'):i+1}</button>`).join('')}</div>
    <p class="nom" id="nom"></p><button class="main" id="cale"></button><p class="aide" id="aide" role="status"></p></div>`;
    const vd=$('video'),cur=$('#curseur');vd.src=url=URL.createObjectURL(v.blob);vd.onerror=()=>{$('#aide').textContent=$t('Ce téléphone ne sait pas lire cette vidéo. Essaie de la réenregistrer en MP4.')};
    const VT=[1,.5,.25,.1];if(mem.vitesseV===undefined)mem.vitesseV=1;
    const vit=()=>{vd.playbackRate=VT[mem.vitesseV]||.5;$('#vit').textContent=Langue.nombre(VT[mem.vitesseV])+'×'};
    const sauve=()=>{v.reperes=R;v.cote=mir?1:0;bdd('readwrite',o=>o.put(v)).catch(()=>{$('#aide').textContent=$t('Les repères n\'ont pas pu être gardés.')})};
    const peint=()=>{const a=vers(vd.currentTime,'v'),t=a===null?ou:a;if(v3)v3.dessine(t);if(vd.duration&&!cur.matches(':active'))cur.value=vd.currentTime/vd.duration*1000;
      if(a!==null&&!vd.paused){const k=Math.min(n-1,Math.floor(t));if(k!==ou&&ou!==n)choisit(k)}};
    const choisit=i=>{ou=i;app.querySelectorAll('[data-e]').forEach(b=>{b.setAttribute('aria-pressed',+b.dataset.e===i);b.classList.toggle('pose',R[b.dataset.e]!==undefined)});
      $('#nom').textContent=i===n?$t('Fin du mouvement'):`${i+1}. ${dit(m.steps[i].t,mir)}`;$('#cale').textContent=i===n?$t('Le mouvement finit ici'):`${$t('L\'étape {0} commence ici',i+1)}`;
      const c=cales();$('#aide').textContent=c.length<2?(c.length?$t('Bien. Va maintenant à la fin du mouvement dans la vidéo, touche « Fin », puis le bouton.'):$t('Avance la vidéo jusqu’au début du mouvement, puis touche le bouton. Tu feras pareil pour la fin.')):c.length<n+1?$t('Le personnage suit ta vidéo. Cale les autres étapes pour être plus précis.'):$t('Toutes les étapes sont calées.')};
    const image=()=>{peint();if(!vd.paused&&vivant)raf=requestAnimationFrame(image)};
    vd.onplay=()=>{$('#jeu').textContent=$t('Pause');cancelAnimationFrame(raf);image()};vd.onpause=()=>{$('#jeu').textContent=$t('Lire');peint()};vd.onseeked=peint;vd.onloadedmetadata=()=>{vit();if(R[0]!==undefined)vd.currentTime=R[0];peint()};
    /* une fois calée, la lecture tourne en boucle sur le mouvement */
    vd.ontimeupdate=()=>{const c=cales();if(!vd.paused&&R[n]!==undefined&&R[0]!==undefined&&vd.currentTime>R[n]+.35)vd.currentTime=R[0]};
    $('#jeu').onclick=()=>{if(vd.paused){if(vd.ended||R[n]!==undefined&&vd.currentTime>=R[n])vd.currentTime=R[0]||0;vd.play().catch(()=>{})}else vd.pause()};
    $('#vit').onclick=()=>{mem.vitesseV=(mem.vitesseV+1)%VT.length;garde();vit()};
    const flip=()=>{vd.style.transform=v.flip?'scaleX(-1)':'';$('#flip').setAttribute('aria-pressed',!!v.flip)};flip();$('#flip').onclick=()=>{v.flip=!v.flip;flip();sauve()};
    app.querySelectorAll('[data-pas]').forEach(b=>b.onclick=()=>{vd.pause();vd.currentTime=Math.max(0,Math.min(vd.duration||0,vd.currentTime+ +b.dataset.pas/30))});
    cur.oninput=()=>{vd.pause();if(vd.duration)vd.currentTime=cur.value/1000*vd.duration};
    app.querySelectorAll('[data-e]').forEach(b=>b.onclick=()=>{vd.pause();const i=+b.dataset.e;choisit(i);const x=R[i]!==undefined?R[i]:vers(i,'m');if(x!==null&&x!==undefined)vd.currentTime=x;peint()});
    $('#cale').onclick=()=>{const x=vd.currentTime,c=cales();if(c.some(k=>k<ou&&R[k]>=x||k>ou&&R[k]<=x)){$('#aide').textContent=$t('Ce moment n’est pas dans l’ordre des étapes. Déplace la vidéo, ou recale les autres étapes d’abord.');return}
      R[ou]=x;sauve();const reste=c.length?[...m.steps.keys(),n].find(k=>k>ou&&R[k]===undefined):n;choisit(cales().length<2?(ou===0?n:0):reste===undefined?ou:reste);if(cales().length===2)$('#aide').textContent=$t('Le personnage suit maintenant ta vidéo. Lance la lecture.')};
    $('#autres').onclick=()=>{libere();cle=0;liste()};
    const tour=async()=>{const k=++tours,cv=$('.droite canvas'),neuf=cv.cloneNode();cv.replaceWith(neuf);if(v3){v3.fin();v3=null}$('#lequel').textContent=m.cotes[mir?1:0];const x=await monte3(neuf,m,mir);if(!vivant||k!==tours){x&&x.fin();return}v3=x;if(!x)$('#lequel').textContent=$t('La 3D ne marche pas sur cet appareil.');peint()};
    $('#cote').onclick=()=>{mir=!mir;sauve();choisit(ou);tour()};choisit(0);tour()};
  liste();
  return{fin(){vivant=false;libere()},touche(e){const k=e.key;if(e.target.closest('button,a,input')&&k===' ')return;if(!$('#jeu'))return;if(k===' '){e.preventDefault();$('#jeu').click()}if(k==='ArrowRight'&&e.target.type!=='range')$('[data-pas="1"]').click();if(k==='ArrowLeft'&&e.target.type!=='range')$('[data-pas="-1"]').click()}};
};
