/* Personnage 3D. Il lit les mêmes trajectoires que la vue des pieds (moves.js) :
   les deux vues montrent donc toujours la même chose. Unités : centimètres. */
window.Perso=(()=>{
const rad=Math.PI/180, V=(x,y,z)=>new THREE.Vector3(x,y,z);
const doux=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};
const css=n=>new THREE.Color(getComputedStyle(document.documentElement).getPropertyValue(n).trim());
const cap=h=>V(Math.sin(h*rad),0,-Math.cos(h*rad)); // 0 = vers le haut du schéma

/* état complet du corps au temps t, côté d'origine */
const etat=(m,t)=>{
  if(m.compose)return m.compose(t); // enchaînement : l'état est déjà calculé (enchainer.js)
  const {place,interp}=window.TRACE,A=m.anim,P=A.perso,N=m.steps.length,O={};
  const saut=P.saut?interp(P.saut,t,1):0;
  for(const c of['g','d']){
    const p=place(A[c],t),iv=A.glace[c],on=iv.some(([a,b])=>t>=a&&t<=b);let y=0;
    if(!on){let a=-9,b=99;for(const[u,v]of iv){if(v<t)a=Math.max(a,v);if(u>t)b=Math.min(b,u)}
      const l=Math.min(.45,(b-a)/2);y=(P.leve[c][0]?interp(P.leve[c],t,1):P.leve[c])*doux((t-a)/l)*doux((b-t)/l)}
    let roll=0;const RO=P.roulis&&P.roulis[c];for(let k=-3;k<=3;k++){const s=m.steps[Math.max(0,Math.min(N-1,Math.floor(t+k*.07)))][c];roll+=(s.edge==='ext'?-1:s.edge==='int'?1:0)*(s.poids||on?1:0)/7}
    const TG=P.tangage,tb=TG&&TG[c]?interp(TG[c],t,1):0,Y=y+saut;
    O[c]={ca:window.TRACE.carre(m,c,t),tb,ta:tb+(on?0:Math.min(18,Y)*(m.id==='canon-avant'?1:-.7)),pt:((A.pointe||{})[c]||[]).some(([u,v])=>t>=u&&t<=v),sk:A.derape===true?.6:A.derape||0,x:p.x,z:p.y,h:p.h,y:Y,roll:RO?interp(RO,t,1):roll*15*(c==='g'?1:-1),on};
  }
  const k=i=>interp(P.corps,t,i),w=k(3);
  let x=O.g.x+(O.d.x-O.g.x)*w,z=O.g.z+(O.d.z-O.g.z)*w;
  const C=A.epaules.c, abs=v=>C?v-Math.atan2(-(z-C[1]),x-C[0])/rad:P.suit?v+O.d.h:v;
  const hb=abs(k(4)),he=abs(interp(A.epaules.k,t,1)),H=k(1)+saut;
  let l=V(0,0,0);if(C)l=V(C[0]-x,0,C[1]-z).normalize();else if(P.vers)l=V(P.vers[0],0,P.vers[1]);
  /* main qui tient un patin : force de la prise, genou replié vers l'arrière (négatif : genou vers le haut), 1 si la main tient le patin opposé */
  const prise={g:[0,0,0],d:[0,0,0]};if(P.prise){const q=P.prise,b=q.croise?(q.c==='g'?'d':'g'):q.c;prise[b][0]=interp(q.k,t,1);prise[q.c][1]=interp(q.k,t,2);prise[b][2]=q.croise?1:0;prise[b][3]=q.main||'talon';if(q.k2){const a=b==='g'?'d':'g';prise[a][0]=interp(q.k2,t,1);prise[a][2]=q.croise?0:1;prise[a][3]=q.main2||q.main||'talon'}}
  /* tout le corps peut basculer autour des hanches (flip : vers l'arrière, rou : vers la gauche du corps), et une main se poser à un endroit
     précis de la glace : [force, x, z, hauteur]. Avec `monde`, les pieds suivent leur trajectoire même quand le corps est basculé. */
  const tilt={flip:P.flip?interp(P.flip,t,1):0,rou:P.flip&&P.flip[0].length>2?interp(P.flip,t,2):0,monde:!!P.monde,libre:P.libre?interp(P.libre,t,1):0,mains:{g:[0,0,0,0],d:[0,0,0,0]}};
  if(P.mains)for(const c in P.mains)tilt.mains[c]=[1,2,3,4].map(i=>P.mains[c][0].length>i?interp(P.mains[c],t,i):3.5);
  const pen=Math.tan(k(5)*rad),f=cap(hb);
  /* figures artistiques : le chemin du bassin est donné, l'inclinaison est vers la gauche du corps */
  if(P.centre)return{w,...tilt,tete:P.tete?interp(P.tete,t,1):0,saut,O,H,nez:P.nez?interp(P.nez,t,1):0,buste:k(2),hb,he,l:cap(hb-90),pen,bassin:V(interp(P.centre,t,1),H,interp(P.centre,t,2)),bras:[1,2,3,4,5].map(i=>interp(P.bras,t,i)),prise};
  return{w,...tilt,tete:P.tete?interp(P.tete,t,1):0,saut,O,H,nez:P.nez?interp(P.nez,t,1):0,buste:k(2),hb,he,l,pen,bassin:V(x,0,z).addScaledVector(l,pen*H).addScaledVector(f,k(6)).setY(H),bras:[1,2,3,4,5].map(i=>interp(P.bras,t,i)),prise};
};

const monter=(cv,m,mir,opt)=>{
  const R=new THREE.WebGLRenderer({canvas:cv,antialias:true});R.setPixelRatio(Math.min(2,devicePixelRatio||1));
  R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
  R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1.12;R.autoClear=false;
  const S=new THREE.Scene(),ice=css('--ice'),sombre=ice.getHSL({}).l<.5,fond=new THREE.Color(sombre?0x0e2028:0xf6fbfc);S.fog=new THREE.Fog(fond,420,900);R.setClearColor(fond);
  S.add(new THREE.HemisphereLight(0xffffff,sombre?0x4d7482:0xb9d3dc,sombre?1.7:2.1));
  const sun=new THREE.DirectionalLight(0xfff3e0,sombre?2.3:2.5);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);
  Object.assign(sun.shadow.camera,{left:-130,right:130,top:130,bottom:-130,near:10,far:600});sun.shadow.bias=-.0015;sun.shadow.normalBias=.7;sun.shadow.radius=5;S.add(sun,sun.target);
  const contre=new THREE.DirectionalLight(0xbfe4ff,1.5);S.add(contre,contre.target);
  const G=new THREE.Group();G.scale.x=mir?-1:1;S.add(G);
  const art=m.disc==='artistique';
  const brut=o=>new THREE.MeshBasicMaterial({toneMapped:false,...o});
  const col={g:css(mir?'--d':'--g'),d:css(mir?'--g':'--d')};
  /* patinoire : glace un peu transparente (les reflets passent dessous) et balustrade */
  const sols=new THREE.Group();S.add(sols);
  const gl=new THREE.Mesh(new THREE.PlaneGeometry(3000,3000).rotateX(-Math.PI/2),brut({color:ice,transparent:true,opacity:.8,depthWrite:false}));gl.renderOrder=-3;
  const sol=new THREE.Mesh(new THREE.PlaneGeometry(3000,3000).rotateX(-Math.PI/2),new THREE.ShadowMaterial({opacity:sombre?.42:.2,depthWrite:false}));sol.position.y=.04;sol.renderOrder=-2;sol.receiveShadow=true;sols.add(gl,sol);
  {let z=7;const r=()=>(z=z*16807%2147483647)/2147483647,p=[];for(let i=0;i<420;i++){const x=r()*1100-550,y=r()*1100-550,a=r()*6.28,l=8+r()*26;p.push(x,.06,y,x+Math.cos(a)*l,.06,y+Math.sin(a)*l)}
   const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));const l=new THREE.LineSegments(g,new THREE.LineBasicMaterial({color:css('--scr'),toneMapped:false,transparent:true,depthWrite:false}));l.renderOrder=-1;sols.add(l)}
  const bord=new THREE.Group();S.add(bord);
  for(const[y,h,c]of[[11,22,0xffcf1f],[62,80,sombre?0x24434f:0xffffff],[105,6,sombre?0x3a6474:0x1459d9]]){const w=new THREE.Mesh(new THREE.CylinderGeometry(620,620,h,72,1,true),brut({color:c,side:THREE.BackSide}));w.position.y=y;bord.add(w)}
  /* traces : construites une fois, dévoilées selon le temps ; une par pied et par carre, pour changer de couleur sans tout refaire.
     À plat, les deux carres touchent : deux fines rayures. Le bord sombre donne le creux du sillon. */
  const rub=[],lignes=[],teintes=[],releve=Array.from({length:m.steps.length*50+1},(_,i)=>etat(m,i/50));
  for(const c of['g','d']){
    const L={};let q=null;
    for(let i=0;i<=m.steps.length*50;i++){const t=i/50,a=releve[i].O[c],on=a.on&&!a.pt,p={x:a.x,z:a.z,d:cap(a.h),on,sk:a.sk};
      if(q&&q.on&&on){const dx=p.x-q.x,dz=p.z-q.z,l=Math.hypot(dx,dz);
        if(l>.02&&l<40){const sk=p.sk&&Math.abs(dx*p.d.x+dz*p.d.z)/l<p.sk,ca=a.ca||'nul',cle=ca+(sk?'-':''),T=L[cle]=L[cle]||{ca,sk,p:[],t:[]},nx=-dz/l,nz=dx/l;
          for(const[u,v]of sk?[[0,0]]:ca==='plat'?[[-1.7,-.6],[.6,1.7]]:[[-1.25,1.25]]){
            const o=sk?[-q.d.x*14,-q.d.z*14,q.d.x*14,q.d.z*14,-p.d.x*14,-p.d.z*14,p.d.x*14,p.d.z*14]:[nx*u,nz*u,nx*v,nz*v,nx*u,nz*u,nx*v,nz*v];
            const A=[q.x+o[0],q.z+o[1]],B=[q.x+o[2],q.z+o[3]],C=[p.x+o[4],p.z+o[5]],D=[p.x+o[6],p.z+o[7]];
            for(const w of[A,B,C,B,D,C])T.p.push(w[0],sk?.1:.2,w[1]);T.t.push(t)}}}
      q=p}
    for(const cle in L){const T=L[cle],op=T.sk?.4:1,g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(T.p,3));
      for(const f of[1,.22]){const me=new THREE.Mesh(f===1?g:g.clone(),new THREE.MeshBasicMaterial({toneMapped:false,side:THREE.DoubleSide,transparent:true,opacity:op*f,depthWrite:false}));me.frustumCulled=false;lignes.push(me);G.add(me);teintes.push([me.material,c,T.ca]);if(f===1)rub.push([me.geometry,T.t])}}
  }
  const teinte=()=>{for(const[x,c,ca]of teintes)x.color.copy(window.TRACE.parCarre()?css('--'+ca):col[c])};teinte();
  /* le corps, les vêtements et les patins : patineur.js */
  const choix={sexe:art?'F':'H',teint:0,cheveux:0,tenue:0,...(window.TRACE.patineur?window.TRACE.patineur(m.disc):{}),...(opt||{}).corps};
  const P=window.Patineur.cree({art,sexe:choix.sexe==='F'?'F':'M',mir,sombre,col,teint:choix.teint,cheveux:choix.cheveux,tenue:choix.tenue,jambes:choix.jambes});G.add(P.G);
  const ici=n=>P.point(n).applyMatrix4(P.G.matrix),ici_=()=>P.tete().applyMatrix4(P.G.matrix);
  let hauteur=0;const fin_=m.steps.length;
  /* corrections du corps (bassin, genoux) calculées tous les 1/20 d'étape quand on en a besoin, puis lissées */
  const NC=20,cors=[],corr=t=>{const r={x:0,y:0,z:0,g:0,d:0};let q=0;for(let i=Math.ceil((t-.32)*NC);i<=(t+.32)*NC;i++){const u=i/NC-t,k=Math.exp(-u*u/.0242)*Math.max(0,1-Math.abs(u)/.32),j=Math.max(0,Math.min(fin_*NC,i)),c=cors[j]||(cors[j]=P.correction(etat(m,j/NC)));q+=k;for(const n in r)r[n]+=c[n]*k}for(const n in r)r[n]/=q;const e=etat(m,t),k=1-doux(Math.max(Math.abs(e.flip||0),Math.abs(e.rou||0))/25);if(k<1){r.x*=k;r.y*=k;r.z*=k}return r};
  const pose=t=>{
    const e=etat(m,t);let vit=null;
    if(P.jupe){const a=Math.max(0,t-.06),b=Math.min(fin_,t+.06),x=etat(m,a),y=etat(m,b),d=Math.max(.02,b-a);let w=y.hb-x.hb;if(Math.abs(w)>180)w=0;vit={w:w/d,v:y.bassin.clone().sub(x.bassin).divideScalar(d)};if(vit.v.length()>400)vit.v.setLength(400)}
    const b=P.pose(e,vit,corr(t));
    for(const[g,T]of rub){let n=0,z=T.length;while(n<z){const k=(n+z)>>1;T[k]<=t?n=k+1:z=k}g.setDrawRange(0,n*6)}
    hauteur=e.saut;return b;
  };
  const cam=new THREE.PerspectiveCamera(32,1,24,1800);let az=(mir?-1:1)*((opt||{}).vue??m.anim.perso.vue??35),el=(opt||{}).el??17,zoom=(opt||{}).zoom??m.anim.perso.zoom??1,mire=(opt||{}).mire,cib=null,dernier=0,avant=0,moy=16,nb=0,leger=!!(opt||{}).leger,lent=16,nl=0,viseTete=false;
  const dessine=t=>{
    dernier=t;const b=pose(t),c=V((mir?-1:1)*b.x,0,b.z),j=hauteur;cib=c.setY(68+j*.75);if(mire){const p=ici(mire);if(mir)p.x*=-1;cib.lerp(p,.72)}
    const w=cv.clientWidth||1,h=cv.clientHeight||1;if(cv._w!==w||cv._h!==h){R.setSize(w,h,false);cv._w=w;cv._h=h;cam.aspect=w/h;cam.updateProjectionMatrix()}
    const d=(222/2/Math.tan(16*rad))/Math.min(1,w/h*1.3)*zoom,ce=Math.cos(el*rad);
    cam.position.set(cib.x+Math.sin(az*rad)*ce*d,cib.y+Math.sin(el*rad)*d,cib.z+Math.cos(az*rad)*ce*d);S.fog.near=d+260;S.fog.far=d+1250;if(viseTete){const h=ici_();if(mir)h.x*=-1;cam.position.add(h).sub(cib);cib.copy(h)}cam.lookAt(cib);
    const ca=az*rad;sun.position.set(cib.x+Math.sin(ca-.9)*130,250,cib.z+Math.cos(ca-.9)*130);sun.target.position.copy(cib);contre.position.set(cib.x+Math.sin(ca+2.6)*200,150,cib.z+Math.cos(ca+2.6)*200);contre.target.position.copy(cib);
    /* 1) reflet : la scène retournée sous la glace ; 2) la glace par-dessus, puis la scène */
    /* téléphone lent (moins de 30 images par seconde) : on retire le reflet et on baisse la définition */
    const now=performance.now(),dt=now-avant;avant=now;if(!leger&&dt<200){moy=moy*.95+dt*.05;if(++nb>40&&moy>33){leger=true;R.setPixelRatio(1);R.setSize(w,h,false)}}
    R.clear();const som=R.shadowMap,simple=window.Patineur.SIMPLE;if(leger){simple.value=1;if(sun.castShadow&&dt<400){lent=lent*.95+dt*.05;if(++nl>60&&lent>45)sun.castShadow=false}R.render(S,cam);return b}simple.value=1;
    sols.visible=false;lignes.forEach(l=>l.visible=false);G.scale.y=bord.scale.y=-1;som.enabled=false;R.render(S,cam);
    G.scale.y=bord.scale.y=1;simple.value=0;sols.visible=true;lignes.forEach(l=>l.visible=true);som.enabled=true;R.clearDepth();R.render(S,cam);
  };
  /* un doigt : tourner ; deux doigts : zoomer */
  const pts=new Map();let ec=0;const ecart=()=>{const[a,b]=[...pts.values()];return Math.hypot(a.x-b.x,a.y-b.y)};
  cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);pts.set(e.pointerId,{x:e.clientX,y:e.clientY});if(pts.size===2)ec=ecart()};
  cv.onpointermove=e=>{const p=pts.get(e.pointerId);if(!p)return;if(pts.size===1){az-=(e.clientX-p.x)*.5;el=Math.max(3,Math.min(88,el+(e.clientY-p.y)*.35))}p.x=e.clientX;p.y=e.clientY;if(pts.size===2){const n=ecart();zoom=Math.max(.35,Math.min(1.8,zoom*ec/n));ec=n}dessine(dernier);if((opt||{}).bouge)opt.bouge(az,el,zoom)};
  cv.onpointerup=cv.onpointercancel=e=>pts.delete(e.pointerId);
  cv.onwheel=e=>{e.preventDefault();zoom=Math.max(.35,Math.min(1.8,zoom*(1+e.deltaY*.001)));dessine(dernier)};
  let vue=0;const vues=[[35,17],[180,10],[90,8],[0,10],[0,80]];
  return{dessine,pose,os:P.os,brut:P,traces:teinte,
    vise(a,e,z,n=mire){az=a;el=e;zoom=z;mire=n},change(q){m=q;cors.length=0}, // autre version du même mouvement (les traces restent)
    /* où se trouve une partie du corps sur l'écran, en pixels */
    ou(n){const v=ici(n);if(mir)v.x*=-1;const w=cv.clientWidth,h=cv.clientHeight,d=v.distanceTo(cam.position);v.project(cam);return{x:(v.x+1)/2*w,y:(1-v.y)/2*h,r:(/pieds|genoux|bassin|buste|epaules/.test(n)?25:17)/d/Math.tan(16*rad)*h/2}},leger:()=>leger,gros(z,a,e,v){viseTete=v;zoom=z;az=a;el=e;dessine(dernier)},tourne(){vue=(vue+1)%vues.length;[az,el]=vues[vue];if(vue===0)az*=mir?-1:1;dessine(dernier)},
    fin(){S.traverse(o=>{o.geometry&&o.geometry.dispose();o.material&&o.material.dispose();o.skeleton&&o.skeleton.dispose()});R.dispose();R.forceContextLoss()}};
};
let pret=null;
const script=src=>new Promise((ok,ko)=>{const s=document.createElement('script');s.src=src;s.onload=ok;s.onerror=ko;document.head.append(s)});
const charge=()=>pret||(pret=Promise.all(['three-0.159.min.js','corps.js'].map(script)).then(()=>script('patineur.js')).catch(e=>{pret=null;throw e}));
return{charge,monter,etat};
})();
