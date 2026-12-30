/* Le corps du personnage 3D : squelette, peau, vêtements, cheveux et patins.
   perso.js calcule la scène et l'état du mouvement ; ici on en fait une personne. Unités : centimètres.
   Repère du corps au repos (corps.js) : x vers la gauche, y vers le haut, z vers l'avant. */
window.Patineur=(()=>{
const rad=Math.PI/180,V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),v3=a=>V(a[0],a[1],a[2]);
const borne=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),doux=x=>{x=borne(x);return x*x*(3-2*x)},pas=(a,b,x)=>doux((x-a)/(b-a));
const cap=h=>V(Math.sin(h*rad),0,-Math.cos(h*rad));
const lit=(b,T)=>{const s=atob(b),u=new Uint8Array(s.length);for(let i=0;i<u.length;i++)u[i]=s.charCodeAt(i);return new T(u.buffer)};
const inter=(k,x)=>{if(x<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++)if(x<=k[i][0]){const u=(x-k[i-1][0])/(k[i][0]-k[i-1][0]);return k[i-1][1]+(k[i][1]-k[i-1][1])*u}return k[k.length-1][1]};
/* courbe lisse passant par les points (Catmull-Rom monotone, suffisante ici) */
const courbe=k=>x=>{const n=k.length;if(x<=k[0][0])return k[0][1];if(x>=k[n-1][0])return k[n-1][1];let i=1;while(k[i][0]<x)i++;const[a,p]=k[i-1],[b,q]=k[i],h=b-a,u=(x-a)/h,m=j=>{if(j<=0||j>=n-1)return 0;const s=(k[j][1]-k[j-1][1])/(k[j][0]-k[j-1][0]),t=(k[j+1][1]-k[j][1])/(k[j+1][0]-k[j][0]);return s*t<=0?0:2*s*t/(s+t)};
  return p*(2*u*u*u-3*u*u+1)+q*(3*u*u-2*u*u*u)+h*(m(i-1)*(u*u*u-2*u*u+u)+m(i)*(u*u*u-u*u))};
/* repère : origine o, axe y donné, axe x au plus près de la direction donnée ; sy étire le long de y */
const X_=V(),Y_=V(),Z_=V();
const repere=(o,y,x,sy=1,M=new THREE.Matrix4())=>{Y_.copy(y).normalize();X_.copy(x).addScaledVector(Y_,-x.dot(Y_)).normalize();Z_.crossVectors(X_,Y_);return M.makeBasis(X_,Y_.multiplyScalar(sy),Z_).setPosition(o)};

/* ---------- étoffes : couleur, grain et plis calculés depuis la position au repos */
const BRUIT=`
float ha(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
uniform float uSimple;float br(vec3 x){if(uSimple>.5)return .5;vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(ha(i),ha(i+vec3(1,0,0)),f.x),mix(ha(i+vec3(0,1,0)),ha(i+vec3(1,1,0)),f.x),f.y),mix(mix(ha(i+vec3(0,0,1)),ha(i+vec3(1,0,1)),f.x),mix(ha(i+vec3(0,1,1)),ha(i+vec3(1,1,1)),f.x),f.y),f.z);}
float ba(float a,float b,float x,float e){return smoothstep(a-e,a+e,x)*(1.-smoothstep(b-e,b+e,x));}`;
/* tissu : morceau de code qui reçoit r (position au repos), c (couleur), ru (rugosité), he (relief en cm) */
const SIMPLE={value:0}; // 1 : sans grain ni plis fins (reflet, téléphones lents)
const etoffe=(o,U,tissu,plie)=>{const m=new THREE.MeshStandardMaterial({roughness:.8,...o});
  m.onBeforeCompile=s=>{Object.assign(s.uniforms,U);s.uniforms.uSimple=SIMPLE;const u=Object.entries(U).map(([k,v])=>`uniform ${v.t||(v.value.isColor||v.value.isVector3?'vec3':'float')} ${k};`).join('\n');
    s.vertexShader='varying vec3 vR;varying vec2 vQ;\n'+(plie?'uniform vec2 uPlie;\n':'')+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvR=position;vQ=uv;'+(plie?PLIE('transformed',1):'')).replace('#include <uv_pars_vertex>','#include <uv_pars_vertex>\n#ifndef USE_UV\n#endif').replace('#include <beginnormal_vertex>','#include <beginnormal_vertex>'+(plie?PLIE('objectNormal',0):''));
    s.fragmentShader='varying vec3 vR;varying vec2 vQ;\n'+(plie?'uniform vec2 uPlie;\n':'')+u.replace(/uniform vec2 uPlie;/,'')+BRUIT+'\nvec3 cT;float rT,hT,eT;void tissu(vec3 r,vec2 q){vec3 c=cT;float ru=rT,he=0.,ec=0.;'+tissu+'\ncT=c;rT=ru;hT=he;eT=ec;}\n'+s.fragmentShader
      .replace('#include <color_fragment>','#include <color_fragment>\ncT=diffuseColor.rgb;rT=roughness;tissu(vR,vQ);diffuseColor.rgb=cT;')
      .replace('#include <roughnessmap_fragment>','float roughnessFactor=rT;')
      .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
      {vec3 sx=dFdx(vViewPosition),sy=dFdy(vViewPosition);float hx=dFdx(hT),hy=dFdy(hT);float gp=max(length(sx),length(sy));float lim=gp*.6;hx=clamp(hx,-lim,lim);hy=clamp(hy,-lim,lim);vec3 R1=cross(sy,normal),R2=cross(normal,sx);float de=dot(sx,R1)*faceDirection;de=abs(de)<1e-6?1e-6:de;vec3 gr=sign(de)*(hx*R1+hy*R2);normal=normalize(abs(de)*normal-gr);vec3 vd=normalize(vViewPosition);float nv_=dot(normal,vd);if(nv_<.06)normal=normalize(normal+vd*(.06-nv_));}`)
      .replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>\ntotalEmissiveRadiance+=vec3(eT);')};
  m.customProgramCacheKey=()=>tissu+(plie?'p':'');return m};
/* le haut de la bottine suit un peu le tibia, autour de la cheville */
const PLIE=(n,p)=>`
{float k=smoothstep(15.,23.,position.y);float a=uPlie.x*k,b=uPlie.y*k;vec3 q=${n}${p?'-vec3(0.,19.,6.)':''};q.yz=mat2(cos(a),sin(a),-sin(a),cos(a))*q.yz;q.xy=mat2(cos(b),sin(b),-sin(b),cos(b))*q.xy;${n}=q${p?'+vec3(0.,19.,6.)':''};}`;

/* ---------- patins : coque faite de tranches horizontales, y vers le haut, avant = -z */
const coque=(o,ma)=>{const{y0,y1,av,ar,la,monte=()=>0,n=46,k=2.4,toit}=o,N=44,p=[],ix=[],uv=[];
  for(let i=0;i<=n;i++){const y=y0+(y1-y0)*i/n,a=av(y),b=ar(y),w=la(y),m=(a+b)/2;for(let j=0;j<N;j++){const q=j/N*6.28319,c=Math.cos(q),s=Math.sin(q),e=2/k,f=m+(a-b)/2*Math.sign(c)*Math.pow(Math.abs(c),e);
      const lar=w*(1+.1*borne((f+2)/10)-.16*borne((-f-6)/8)*(y<17?1:0));p.push(Math.sign(s)*Math.pow(Math.abs(s),e)*lar+(o.cambre||0)*borne((f-2)/12)*(y<14?1:0),y+monte(f,y),-f);uv.push(j/N,i/n)}}
  for(let i=0;i<n;i++)for(let j=0;j<N;j++){const a=i*N+j,b=i*N+(j+1)%N;ix.push(a,a+N,b,b,a+N,b+N)}
  if(!toit){const c=p.length/3;p.push(0,y0+monte(0,y0),-(av(y0)+ar(y0))/2);uv.push(0,0);for(let j=0;j<N;j++)ix.push(c,j,(j+1)%N)}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();return new THREE.Mesh(g,ma)};
const extr=(pts,l,ma,biseau=.3)=>{const sh=new THREE.Shape();pts.forEach(([x,y],i)=>i?sh.lineTo(x,y):sh.moveTo(x,y));const g=new THREE.ExtrudeGeometry(sh,{depth:l,bevelEnabled:l>1.2,bevelSize:biseau,bevelThickness:biseau,bevelSegments:2,curveSegments:10});g.translate(0,0,-l/2);g.rotateY(Math.PI/2);return new THREE.Mesh(g,ma)};
const lisseP=(pts,n=5)=>{const c=new THREE.CatmullRomCurve3(pts.map(([x,y])=>V(x,y,0)),true,'centripetal');return c.getPoints(pts.length*n).map(p=>[p.x,p.y])};
const cordon=(pts,r,ma,n=24)=>new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),n,r,7),ma);

/* réunit les pièces de même matière : moins d'objets à dessiner */
const fusion=G=>{G.updateMatrixWorld(true);const L=new Map();G.traverse(m=>{if(m.isMesh){if(!L.has(m.material))L.set(m.material,[]);L.get(m.material).push(m)}});const R=new THREE.Group();
  for(const[ma,l]of L){let n=0,k=0;for(const m of l){n+=m.geometry.attributes.position.count;k+=m.geometry.index?m.geometry.index.count:m.geometry.attributes.position.count}
    const p=new Float32Array(n*3),no=new Float32Array(n*3),uv=new Float32Array(n*2),id=new Uint32Array(k);let a=0,b=0;for(const m of l){const g=m.geometry;g.applyMatrix4(m.matrixWorld);p.set(g.attributes.position.array,a*3);no.set(g.attributes.normal.array,a*3);if(g.attributes.uv)uv.set(g.attributes.uv.array,a*2);const c=g.attributes.position.count,q=g.index?g.index.array:null,z=q?q.length:c;for(let i=0;i<z;i++)id[b+i]=a+(q?q[i]:i);a+=c;b+=z;g.dispose()}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('normal',new THREE.BufferAttribute(no,3));g.setAttribute('uv',new THREE.BufferAttribute(uv,2));g.setIndex(new THREE.BufferAttribute(id,1));R.add(new THREE.Mesh(g,ma))}
  return R};
const patinArt=(sexe,coul,uPlie,M)=>{const i=new THREE.Group();
  const cuir=etoffe({color:sexe==='F'?0xf7f4ee:0x191a1e,roughness:.4},{uPlie:{value:uPlie,t:'vec2'},uC:{value:coul}},`
    float f=-r.z;float cou=ba(0.,.22,abs(r.y-16.6-(f+13.)*.0),.06)*step(f,-3.);
    he-=.12*ba(-.12,.12,r.y-(12.6-smoothstep(-2.,7.,f)*1.8+smoothstep(-8.,-13.,f)*3.6),.08);
    c*=1.-.1*ba(-.2,.2,r.y-(12.6-smoothstep(-2.,7.,f)*1.8+smoothstep(-8.,-13.,f)*3.6),.1);
    c=mix(c,uC,smoothstep(28.55,28.7,r.y));ru=mix(ru,.75,step(28.6,r.y));he+=.02*br(r*3.);`,true);
  const av=courbe([[7,13.4],[8.6,14.1],[10.2,13.4],[11.6,11],[13,7.6],[14.6,4.4],[16.4,2],[18.6,.7],[21,0],[25,-.2],[30.2,.3]]),ar=courbe([[7,-10.6],[9,-12.6],[11.5,-13.5],[14,-13.4],[17,-12.3],[20,-11.9],[24,-12.2],[30.2,-13.2]]),la=courbe([[7,3.7],[8.6,4.4],[11,4.5],[14,4.1],[17,3.75],[20,4],[24,4.6],[30.2,5.4]]);
  const monte=(f,y)=>pas(3,-9,f)*3*(1-pas(8,17,y));
  i.add(coque({y0:7,y1:30.2,av,ar,la,monte,cambre:0,toit:true},cuir));
  /* languette et lacets */
  const lan=etoffe({color:sexe==='F'?0xe9e4da:0x26272d,roughness:.55},{uPlie:{value:uPlie,t:'vec2'}},'he+=.03*br(r*2.);',true);
  i.add(coque({y0:14,y1:31.6,av:y=>av(y)+.35,ar:y=>av(y)-3,la:y=>1.9+.05*(y-14),toit:true,n:20,k:2.2},lan));
  const lac=etoffe({color:coul,roughness:.7},{uPlie:{value:uPlie,t:'vec2'}},'',true);
  const ys=[13.2,14.8,16.6,18.8,21.2,23.6,26,28];for(let k=0;k<ys.length;k++){const y=ys[k],w=1.5+k*.12,p=(x,q)=>V(x,q,-(av(q)+.62-Math.abs(x)*.22));
    i.add(cordon([p(-w-.5,y-.1),p(0,y+.12),p(w+.5,y-.1)],.23,lac,8));if(k<ys.length-1){const z=ys[k+1];i.add(cordon([p(-w-.4,y),p(0,(y+z)/2),p(w+.4,z)],.2,lac,8),cordon([p(w+.4,y),p(0,(y+z)/2),p(-w-.4,z)],.2,lac,8))}}
  /* semelle, talon, lame à pointes */
  i.add(coque({y0:6.1,y1:7.5,av:()=>13.9,ar:()=>-11.5,la:()=>4.35,monte,n:4,cambre:0},M.semelle));
  i.add(extr(lisseP([[-12.6,5.2],[-12.9,9.6],[-6,9.4],[-5.2,8],[-6,5.2]]),6.6,M.semelle));
  i.add(extr(lisseP([[2.2,3.2],[12.6,3.1],[13.6,5.4],[13,6.4],[1.6,6.4],[1.4,5.4]],3),1.5,M.acier),extr([[1,5.7],[13.6,5.7],[13.6,6.3],[1,6.3]],5.6,M.acier));
  i.add(extr(lisseP([[-12,3],[-6.2,3],[-5.6,4.8],[-12.3,4.8]],3),1.5,M.acier),extr([[-12.6,4.6],[-5.4,4.6],[-5.4,5.2],[-12.6,5.2]],5.4,M.acier));
  const lame=[[-17.4,2.6],[-17.2,1.1],[-15.4,.35],[-9,.02],[5,0],[10,.3],[11.6,.75],[12.4,.55],[12.7,1.3],[13.4,1.1],[13.6,1.95],[14.2,1.9],[14.3,2.7],[14.9,2.9],[14.6,4.2],[13.2,4.6],[11.4,3.5],[-6,3.3],[-12.5,3.4],[-15.5,3.2]];
  i.add(extr(lame,.42,M.acier));return i};

const patinHockey=(sexe,coul,uPlie,M)=>{const i=new THREE.Group();
  const cuir=etoffe({color:0x1b2026,roughness:.5},{uPlie:{value:uPlie,t:'vec2'},uC:{value:coul}},`
    float f=-r.z;float bout=smoothstep(7.4,7.6,f+(r.y-9.)*.35);
    float pan=ba(-11.6,2.6,f-(r.y-11.)*.42,.08)*ba(9.6,12.4,r.y-(f+4.)*-.05,.08);
    float p2=ba(-10.4,-5.6,f+(r.y-15.)*.5,.08)*ba(13.2,19.6,r.y,.08);
    c=mix(c,vec3(.93,.95,.96),ba(-12.8,4.2,f-(r.y-11.)*.42,.08)*ba(8.9,13.1,r.y-(f+4.)*-.05,.08));
    c=mix(c,uC,max(pan,p2));he+=.14*max(pan,p2);ru=mix(ru,.38,max(pan,p2));
    c=mix(c,vec3(.035,.04,.05),bout);ru=mix(ru,.24,bout);he+=.25*bout;
    he-=.14*ba(-.12,.12,r.y-20.6+f*.12,.08);c=mix(c,vec3(.075,.09,.11),smoothstep(24.1,24.3,r.y));he+=.02*br(r*vec3(9.,9.,9.))*(1.-bout);`,true);
  const av=courbe([[7,13.6],[8.4,14.8],[10.6,14.9],[12.4,13.6],[14,10],[15.6,6.2],[17.4,3.4],[19.6,1.7],[22,1],[26,1.2]]),ar=courbe([[7,-12.2],[9,-13.6],[12,-14.2],[15,-13.9],[18.5,-12.6],[21.5,-12.4],[26,-13.4]]),la=courbe([[7,4.1],[8.6,4.8],[11,5.05],[14,4.7],[17,4.3],[20,4.6],[23,5],[26,5.4]]);
  const monte=(f,y)=>pas(-6,-13,f)*pas(20,26,y)*3.8;
  i.add(coque({y0:7,y1:26,av,ar,la,monte,toit:true,cambre:0},cuir));
  const lan=etoffe({color:0xe9eef0,roughness:.8},{uPlie:{value:uPlie,t:'vec2'}},'he+=.06*br(r*4.);',true);
  i.add(coque({y0:15,y1:30,av:y=>av(Math.min(26,y))+.5+pas(24,30,y)*1.6,ar:y=>av(Math.min(26,y))-2.6+pas(24,30,y)*1.2,la:y=>2.5+pas(18,29,y)*1.5,toit:true,n:22,k:2.3},lan));
  const lac=etoffe({color:0xf6f8f8,roughness:.75},{uPlie:{value:uPlie,t:'vec2'}},'',true);
  const ys=[14.6,16,17.6,19.4,21.4,23.4,25.2];ys.forEach((y,k)=>{const w=2+k*.14,p=(x,q)=>V(x,q,-(av(q)+.75-Math.abs(x)*.24));i.add(cordon([p(-w-.6,y-.1),p(0,y+.1),p(w+.6,y-.1)],.3,lac,8));if(k<ys.length-1){const z=ys[k+1];i.add(cordon([p(-w-.4,y),p(0,(y+z)/2),p(w+.4,z)],.26,lac,8),cordon([p(w+.4,y),p(0,(y+z)/2),p(-w-.4,z)],.26,lac,8))}});
  /* semelle, porte-lame et lame */
  i.add(coque({y0:6.6,y1:7.6,av:()=>14.4,ar:()=>-13,la:()=>4.5,n:3},M.noir));
  i.add(extr(lisseP([[-14.6,3.1],[-14,5],[-12.6,7],[-4.4,7],[-3.4,5.4],[0,4.9],[2.8,5.4],[4,7],[12.6,7],[14.6,5],[15.6,3.2],[14,2.5],[0,2.7],[-13,2.5]],4),2.3,M.blanc,.45));
  i.add(extr([[-15,2.9],[-14.4,1.2],[-12.6,.3],[-8,0],[8.5,0],[13,.4],[15.2,1.4],[16,2.9]],.44,M.acier));return i};

/* ---------- tête : rayon du crâne dans une direction donnée */
const crane=(k)=>{const{o,la,n,r}=k,O=v3(o);return{O,r:d=>{const l=Math.asin(borne(d.y,-1,1)),a=(Math.atan2(d.x,d.z)/6.283185+1)%1*n,q=borne((l-la[0])/(la[1]-la[0]),0,la.length-1.001),i=Math.floor(q),j=Math.floor(a),u=q-i,v=a-j,g=(i,j)=>r[i*n+j%n];return(g(i,j)*(1-v)+g(i,j+1)*v)*(1-u)+(g(i+1,j)*(1-v)+g(i+1,j+1)*v)*u}}};
/* surface autour du crâne : pole = direction du pôle ; ep(d,p) = épaisseur ; uv.x suit les mèches */
const calotte=(C,pole,ep,ma,nu=132,nv=72,fin=Math.PI*.9)=>{const w=pole.clone().normalize(),a=V(1,0,0).addScaledVector(w,-w.x).normalize(),b=w.clone().cross(a),p=[],uv=[],ix=[],d=V(),q=V(),cache=[];
  for(let i=0;i<=nv;i++)for(let j=0;j<=nu;j++){const t=fin*i/nv,f=j/nu*6.283185;d.copy(w).multiplyScalar(Math.cos(t)).addScaledVector(a,Math.sin(t)*Math.cos(f)).addScaledVector(b,Math.sin(t)*Math.sin(f));const r=C.r(d);q.copy(C.O).addScaledVector(d,r);const e=ep(d,q,f,t);q.addScaledVector(d,e);cache.push(e<-.45);p.push(q.x,q.y,q.z);uv.push(j/nu,i/nv);if(i<nv&&j<nu){const k=i*(nu+1)+j;ix.push(k,k+nu+1,k+1,k+1,k+nu+1,k+nu+2)}}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();
  const vus=[];for(let i=0;i<ix.length;i+=3)if(!(cache[ix[i]]&&cache[ix[i+1]]&&cache[ix[i+2]]))vus.push(ix[i],ix[i+1],ix[i+2]);g.setIndex(vus); // rien sous la peau
  const N=g.attributes.normal;for(let i=0;i<=nv;i++){const u=i*(nu+1),v=u+nu,x=N.getX(u)+N.getX(v),y=N.getY(u)+N.getY(v),z=N.getZ(u)+N.getZ(v),l=Math.hypot(x,y,z)||1;N.setXYZ(u,x/l,y/l,z/l);N.setXYZ(v,x/l,y/l,z/l)}
  return new THREE.Mesh(g,ma)};

/* ---------- mains qui tiennent un patin. Repère du patin droit tenu par la main droite (x vers l'extérieur du corps, y vers le haut de la bottine, z vers le talon) ; l'autre côté est en miroir.
   c : point serré ; n : direction paume vers patin ; f : direction des doigts avant de se plier ; m : forme de la main ; p : épaisseur entre la paume et c */
const PRISES={
  talon:{c:[0,9,10.5],n:[0,0,-1],f:[-1,0,0],m:'coupe',p:3.4},
  verre:{c:[0,7,11.6],n:[0,0,-1],f:[0,-1,0],m:'coupe',p:3.7},
  lame:{c:[0,2.4,.5],n:[0,-1,0],f:[-.86,0,-.5],m:'pince',p:3.1}, // la main entre par le côté extérieur, entre la semelle et la lame, paume vers la lame
  poignet:{c:[-7,6.5,6],n:[-1,0,0],f:[0,-.75,-.66],m:'coupe',p:3}}; // l'autre main, qui serre le poignet de celle qui tient la lame
const TEINTS=[0xd99a74,0xc27e55,0x8c5b40,0x573727],CHEVEUX=[0x4a2c1c,0x2a1b15,0xa9793f,0x17120f];
/* ---------- le patineur */
const cree=({art,sexe,mir,sombre,col,teint=0,cheveux=0,tenue=0,jambes=0})=>{
  const K=window.CORPS,J={},OS=K.os,F=sexe==='F';for(const[k,v]of Object.entries(K.j[sexe]))J[k]=Array.isArray(v)?v3(v):v;
  const G=new THREE.Group(),lin=h=>({value:new THREE.Color(h)}),vec=v=>({value:v});
  const std=(c,o)=>new THREE.MeshStandardMaterial({color:c,roughness:.6,...o});
  const M={acier:std(0xdfe6ea,{roughness:.2,metalness:.6}),noir:std(0x14181c,{roughness:.55}),blanc:std(0xf4f7f8,{roughness:.4}),semelle:std(F?0x5a3826:0x101114,{roughness:.55})};
  /* squelette : une matrice par os, de la pose de repos à la pose du moment */
  const repos=OS.map(()=>new THREE.Matrix4()),pose_=OS.map(()=>new THREE.Matrix4()),ix={};OS.forEach((o,i)=>ix[o]=i);
  const X=V(1,0,0),Y=V(0,1,0);
  const charniere=(a,b,c)=>b.clone().sub(a).cross(c.clone().sub(b)).normalize();
  const bn={};
  for(const n of['bassin','dos1','dos2','thorax','cou','tete'])repere(n==='bassin'?J.hanches:J[n],Y,X,1,repos[ix[n]]);
  for(const c of['g','d']){const n=charniere(J['ep'+c],J['co'+c],J['po'+c]);bn[c]=n;const hb=J['co'+c].clone().sub(J['ep'+c]),av=J['po'+c].clone().sub(J['co'+c]);
    repere(J['clav'+c],Y,X,1,repos[ix['clav'+c]]);
    for(const b of['bra','brb'])repere(J['ep'+c],hb,n,1,repos[ix[b+c]]);for(const b of['ava','avb'])repere(J['co'+c],av,n,1,repos[ix[b+c]]);
    repere(J['po'+c],J['ma'+c].clone().sub(J['po'+c]),J['ix'+c].clone().sub(J['au'+c]),1,repos[ix['main'+c]]);
    for(const b of['cua','cub'])repere(J['ha'+c],J['ha'+c].clone().sub(J['ge'+c]),X,1,repos[ix[b+c]]);for(const b of['tia','tib'])repere(J['ge'+c],J['ge'+c].clone().sub(J['ch'+c]),X,1,repos[ix[b+c]]);
    repere(J['ch'+c],Y,X,1,repos[ix['pied'+c]])}
  const inv=repos.map(m=>m.clone().invert());
  const sk=new THREE.Skeleton(OS.map(()=>new THREE.Bone()));sk.computeBoneTexture();sk.update=()=>{};
  const lg=(a,b)=>J[a].distanceTo(J[b]),LB=lg('epg','cog'),LA=lg('cog','pog'),LC=lg('hag','geg'),LT=lg('geg','chg'),CU=45,TI=43,HA=9;
  /* mains : au repos dans le maillage ; `serre(côté, forme, 0..1)` les referme, sommets et normales */
  const formes=g=>{const p=g.attributes.position,no=g.attributes.normal,P0=p.array.slice(),N0=no.array.slice(),L={},etat={};
    for(const f in K.mains){const k=lit(K.mains[f].k,Uint16Array),d=lit(K.mains[f][sexe],Int16Array),h=g.clone(),q=h.attributes.position;for(let i=0;i<k.length;i++)for(let a=0;a<3;a++)q.array[k[i]*3+a]+=d[i*3+a]/100;h.computeVertexNormals();L[f]={k,d,n:h.attributes.normal.array}}
    return(c,f,x)=>{x=Math.round(x*50)/50;const cle=x?f+x:'';if((etat[c]||'')===cle)return;etat[c]=cle;const{k,d,n}=L[f];for(let i=0;i<k.length;i++){const j=k[i]*3;if((P0[j]>0)!==(c==='g'))continue;for(let a=0;a<3;a++){p.array[j+a]=P0[j+a]+d[i*3+a]/100*x;no.array[j+a]=N0[j+a]*(1-x)+n[j+a]*x}}p.needsUpdate=no.needsUpdate=true}};
  let mains=null;
  const peau=(nom,ma)=>{const m=K.m[nom],g=new THREE.BufferGeometry(),q=lit(m[sexe],Int16Array),p=new Float32Array(q.length);for(let i=0;i<p.length;i++)p[i]=q[i]/100;
    g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('uv',new THREE.BufferAttribute(new Float32Array(p.length/3*2),2));g.setIndex(new THREE.BufferAttribute(lit(m.i,Uint16Array),1));
    g.setAttribute('skinIndex',new THREE.BufferAttribute(lit(m.o,Uint8Array),4));g.setAttribute('skinWeight',new THREE.BufferAttribute(lit(m.w,Uint8Array),4,true));g.computeVertexNormals();
    if(nom==='peau')mains=formes(g);
    const s=new THREE.SkinnedMesh(g,ma);s.bindMode='detached';s.bind(sk,new THREE.Matrix4());s.frustumCulled=false;s.castShadow=s.receiveShadow=true;G.add(s);return s};
  const colle=(o0,os)=>{const o=fusion(o0);o.matrixAutoUpdate=false;o.userData.os=ix[os];G.add(o);o.traverse(x=>{if(x.isMesh)x.castShadow=x.receiveShadow=true});colles.push(o);return o},colles=[];
  const U={uHa:vec(J.hag),uGe:vec(J.geg),uCh:vec(J.chg),uEp:vec(J.epg),uCo:vec(J.cog),uPo:vec(J.pog),uCou:vec(J.cou),uOe:vec(J.co),uG:{value:col.g},uD:{value:col.d},uH:vec(J.hanches),uJ:{value:jambes?1:0}};
  const JAMBE=`float gd=step(0.,r.x);vec3 m=vec3(abs(r.x),r.y,r.z);vec3 cote=mix(uD,uG,gd);
    float hg=r.y>uGe.y?(uHa.y-r.y)/(uHa.y-uGe.y):1.+(uGe.y-r.y)/(uGe.y-uCh.y);vec3 axe=r.y>uGe.y?mix(uHa,uGe,hg):mix(uGe,uCh,hg-1.);vec3 dj=m-axe;float aj=atan(dj.z,dj.x);
    float tb=dot(m-uEp,uCo-uEp)/dot(uCo-uEp,uCo-uEp);float ta=dot(m-uCo,uPo-uCo)/dot(uPo-uCo,uPo-uCo);`;
  /* peau et visage */
  const pe=new THREE.Color(TEINTS[teint]),che=new THREE.Color(CHEVEUX[cheveux]);
  peau('peau',etoffe({color:pe,roughness:.58},{...U,uCh2:{value:che},uGa:lin(art?0:TEN(art,sexe,tenue,sombre).gant)},`
    vec3 v=r-uOe;float ax=abs(r.x),avant=step(uOe.z-5.,r.z);
    c*=1.-.05*br(r*.5);c=mix(c,c*vec3(1.08,.8,.76),avant*.5*exp(-pow((ax-uOe.x-1.)/2.,2.)-pow((v.y+3.6)/1.7,2.)));
    c=mix(c,c*vec3(1.05,.84,.8),avant*.45*exp(-pow(ax/1.3,2.)-pow((v.y+3.6)/1.4,2.)));
    float my=v.y+${F?'6.25':'6.8'};float larg=${F?'2.45':'2.6'};float arc=.75*sqrt(max(0.,1.-ax*ax/(larg*larg)))*(1.-.12*exp(-ax*ax*6.));
    float haut_=smoothstep(.12,-.12,my-arc*${F?'.95':'.6'}),bas=smoothstep(-.12,.12,my+arc*${F?'1.25':'1.'});float lev=haut_*bas*smoothstep(larg+.05,larg-.25,ax)*avant;
    c=mix(c,c*${F?'vec3(.84,.4,.47)':'vec3(.9,.62,.58)'},lev*${F?'.85':'.6'});ru=mix(ru,.36,lev);
    float sx=ax-uOe.x,ys=${F?'2.15':'1.85'}+.17*sx-.085*sx*sx-(sx>1.2?.2*(sx-1.2)*(sx-1.2):0.);float es=${F?'.24':'.36'}*(1.-smoothstep(1.2,2.7,sx)*.75);
    float so=(1.-smoothstep(es*.55,es*1.35,abs(v.y-ys)))*smoothstep(-2.,-1.4,sx)*(1.-smoothstep(2.2,2.75,sx))*step(uOe.z-3.,r.z);
    so*=.55+.6*br(vec3(sx*7.+v.y*4.,(v.y-ys)*2.5-sx*1.5,2.));c=mix(c,uCh2*.8,clamp(so,0.,1.)*.92);
    ${F?'float pa=exp(-pow((ax-uOe.x)/1.9,2.)-pow((v.y-.75)/.55,2.))*avant;c=mix(c,c*vec3(.72,.55,.58),pa*.7);':'float bb=avant*smoothstep(-5.4,-8.,v.y)*smoothstep(-15.,-11.5,v.y);c=mix(c,c*vec3(.86,.85,.87),bb*.5);'}
    ${art?'':'vec3 mm=vec3(ax,r.yz);float gn=smoothstep(.915,.925,dot(mm-uCo,uPo-uCo)/dot(uPo-uCo,uPo-uCo))*step(uCo.x-2.,ax)*(1.-step(uCou.y-3.,r.y));c=mix(c,uGa*(.85+.3*br(r*5.)),gn);ru=mix(ru,.95,gn);he+=.05*sin(r.y*9.+r.x*9.)*gn;'}
    c*=1.-.16*smoothstep(uOe.y-9.5,uOe.y-13.,r.y)*smoothstep(uCou.y-6.,uCou.y+2.,r.y);`));
  for(const s of[1,-1]){const o=new THREE.Group(),r=J.ro;const ma=etoffe({color:0xf6f3ef,roughness:.12},{uI:lin([0x4f7b86,0x5a3b22,0x5d7a52][(teint*2+cheveux)%3]),uCe:vec(V(J.co.x*s,J.co.y,J.co.z))},`r-=uCe;float d=length(r.xy)/${r.toFixed(3)};c*=1.-.35*smoothstep(.55,1.,d);c=mix(c,vec3(.05),smoothstep(.55,.52,d));c=mix(c,uI*(.7+.6*smoothstep(.2,.5,d))*(.85+.3*sin(atan(r.y,r.x)*24.)),smoothstep(.5,.47,d));c=mix(c,vec3(.01),smoothstep(.23,.2,d));float rf=length(r.xy/${r.toFixed(3)}-vec2(.17,.2));ec=.95*smoothstep(.1,.07,rf);`);
    const b=new THREE.Mesh(new THREE.SphereGeometry(r,28,20),ma);b.position.set(J.co.x*s,J.co.y,J.co.z);o.add(b);colle(o,'tete')}
  /* cheveux et bonnet */
  const C=crane(K.crane[sexe]),oe=J.co,meche=(ton)=>etoffe({color:che,roughness:.46,side:THREE.DoubleSide},{uOe:U.uOe},`float s=q.x*${ton}.;float a=br(vec3(s*2.,q.y*3.,1.)),b=br(vec3(s*7.,q.y*5.,4.));c*=.62+.5*a+.38*b;float fi=1.-smoothstep(.3,1.2,fwidth(s*4.));he+=(.05*a+.02*b)*fi;ru=.42+.3*b;`);
  const hLigne=courbe(F?[[0,6.5],[20,6.3],[38,5.2],[52,3.2],[62,.9],[69,-1.2],[74,-1.4],[79,.8],[86,2.5],[102,2.4],[112,-.6],[126,-5],[150,-8.4],[180,-9.2]]:[[0,6.9],[22,6.8],[36,5.9],[48,4.9],[57,2.6],[63,-.4],[69,-3],[74,-3],[79,.4],[85,2.4],[102,2.2],[111,-1],[124,-5.4],[150,-7.6],[180,-8]]);
  const ligneCheveux=(d,q)=>q.y-oe.y-hLigne(Math.abs(Math.atan2(d.x,d.z))/rad);
  if(art&&F){
    const po=V(0,.62,-1).normalize();colle(calotte(C,po,(d,q,f)=>-.7+1.5*pas(-.9,1.9,ligneCheveux(d,q))+.07*Math.sin(f*41)*pas(.5,2,ligneCheveux(d,q)),meche(60)),'tete');
    /* chignon tressé */
    const b=C.O.clone().addScaledVector(po,C.r(po)+2.4),g=new THREE.Group(),mm=meche(9);const pts=[];for(let i=0;i<=90;i++){const a=i/90*Math.PI*2*2.6,ra=4.1-i/90*3.2;pts.push(V(Math.cos(a)*ra,Math.sin(a)*ra,i/90*1.9))}
    g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),160,1.45,12),mm));const n=new THREE.Mesh(new THREE.SphereGeometry(3.6,24,16),mm);n.scale.z=.6;g.add(n);
    const ruban=new THREE.Mesh(new THREE.TorusGeometry(4.9,.55,10,40),std(0xffd35a,{roughness:.25,metalness:.4}));ruban.position.z=-1.2;g.add(ruban);
    g.position.copy(b);g.quaternion.setFromUnitVectors(V(0,0,1),po);const h=new THREE.Group();h.add(g);colle(h,'tete')}
  else{
    const bon=!art,dessous=d=>1;
    colle(calotte(C,V(.18,1,-.35),(d,q,f,t)=>{const l=ligneCheveux(d,q),y=q.y-oe.y,av=pas(.1,.9,d.z);let e=-.7+(F?1.6:1.25)*pas(-.9,1.7,l);if(!bon)e+=pas(1.5,5,l)*(1.1+1.5*av*pas(5,9,y))+.28*Math.sin(f*17+Math.sin(t*5)*2)*pas(1.5,4,l);else e=Math.min(e,.75);return e},meche(46)),'tete');
    if(bon){
      const bas=d=>{const a=Math.abs(Math.atan2(d.x,d.z))/rad;return inter([[0,4.5],[40,3.6],[75,.9],[110,-.4],[180,-2.2]],a)},P=[],uv=[],id=[],nu=128,nv=44,d=V(),tp=V(0,1,-.22).normalize(),ax=V(1,0,0),bz=ax.clone().cross(tp);
      /* profil : du haut vers le bord, puis revers replié vers l'extérieur */
      for(let j=0;j<=nu;j++){const f=j/nu*6.283185;let lim=0;const dir=t=>d.copy(tp).multiplyScalar(Math.cos(t)).addScaledVector(ax,Math.sin(t)*Math.cos(f)).addScaledVector(bz,Math.sin(t)*Math.sin(f));
        for(let t=.6;t<2.4;t+=.01){dir(t);const y=C.O.y+d.y*(C.r(d)+1)-oe.y;if(y<bas(d)){lim=t;break}}
        for(let i=0;i<=nv;i++){const s=i/nv;let t,e;if(s<.68){t=lim*s/.68;e=.95+2.1*Math.pow(1-s/.68,1.6)+.5*Math.sin(Math.min(1,s/.68)*3.1)}else if(s<.72){t=lim;e=.95+(s-.68)/.04*1.1}else{const u=(s-.72)/.28;t=lim-u*.5;e=2.05-.75*pas(.86,1,u)+.12*Math.sin(u*3.14)}
          dir(t);const r=C.r(d)+e;P.push(C.O.x+d.x*r,C.O.y+d.y*r,C.O.z+d.z*r);uv.push(j/nu,s);if(i<nv&&j<nu){const k=j*(nv+1)+i;id.push(k,k+1,k+nv+1,k+1,k+nv+2,k+nv+1)}}}
      const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(id);g.computeVertexNormals();const N=g.attributes.normal;for(let i=0;i<=nv;i++){const u=i,v=nu*(nv+1)+i,x=N.getX(u)+N.getX(v),y=N.getY(u)+N.getY(v),z=N.getZ(u)+N.getZ(v),l=Math.hypot(x,y,z)||1;N.setXYZ(u,x/l,y/l,z/l);N.setXYZ(v,x/l,y/l,z/l)}
      const bo=new THREE.Mesh(g,etoffe({color:TEN(art,sexe,tenue,sombre).bonnet,roughness:.95,side:THREE.DoubleSide},{},'float w=q.x*64.,k=mix(.64,abs(sin(w*3.14159)),1.-smoothstep(.25,.7,fwidth(w)));he+=.16*k;c*=.72+.34*k;c*=1.-.3*ba(.665,.735,q.y,.012);'));const h=new THREE.Group();h.add(bo);colle(h,'tete')}
    if(F&&bon){ /* cheveux longs sous le bonnet, ramenés devant l'épaule : deux masses souples */
      const mm=meche(16);for(const s of[1,-1]){const c=new THREE.CatmullRomCurve3([V(s*5.6,oe.y+1,C.O.z-2.5),V(s*6.9,oe.y-6,C.O.z-2.6),V(s*7.2,oe.y-12,C.O.z-1.2),V(s*7.6,oe.y-18,C.O.z+2.6),V(s*7.4,oe.y-25,C.O.z+5.4)]),g=new THREE.TubeGeometry(c,40,1,18),p=g.attributes.position,q=V(),o=V();
          for(let i=0;i<=40;i++){c.getPoint(i/40,o);const w=inter([[0,2.2],[.3,2.9],[.6,2.7],[.85,1.9],[1,.25]],i/40);for(let j=0;j<=18;j++){const k=i*19+j;q.fromBufferAttribute(p,k).sub(o);const a=j/18*6.283;q.multiplyScalar(w*(1+.1*Math.sin(a*5+i*.12)));q.z*=1.25;p.setXYZ(k,o.x+q.x,o.y+q.y,o.z+q.z)}}
          const uv=g.attributes.uv;for(let k=0;k<uv.count;k++)uv.setXY(k,uv.getY(k),uv.getX(k));g.computeVertexNormals();const h=new THREE.Group();h.add(new THREE.Mesh(g,mm));colle(h,'cou')}}
  }
  /* vêtements */
  const T=TEN(art,sexe,tenue,sombre);
  if(art&&F){
    peau('art',etoffe({color:T.a,roughness:.5,side:THREE.DoubleSide},{...U,uA:lin(T.a),uB:lin(T.b),uP:{value:pe},uO:lin(T.or)},JAMBE+`
      float corps_=step(ta,0.)*step(tb,.25);float yh=r.y-uH.y;
      float dec=uEp.y-3.4-(r.z>0.?6.*exp(-m.x*m.x/30.)-2.6*exp(-pow((m.x-7.5)/3.4,2.)):10.*exp(-m.x*m.x/44.));
      float bras_=smoothstep(.08,.16,tb)*step(uEp.x-2.5,m.x)*clamp(step(20.,m.x)+step(28.,yh),0.,1.);if(r.y<uCh.y+5.)discard;if(r.y>uCou.y-.6+.12*r.z)discard;
      vec3 colant=mix(mix(uP,vec3(.62,.36,.24),.28)*.96,cote,uJ*.85);float cul=-12.5+1.02*m.x;float jupe=smoothstep(cul-.1,cul+.1,yh);
      vec3 robe=mix(uB,uA,smoothstep(2.,34.,yh+6.*sin(r.x*.16+r.z*.1)));
      float lon=ta>0.?1.+ta:tb;vec3 ab=ta>0.?m-mix(uCo,uPo,ta):m-mix(uEp,uCo,tb);float ang=atan(ab.z,ab.y+ab.x*.8);
      float vo=sin(ang+lon*7.5),la_=mix(.55,-.72,smoothstep(.0,1.7,lon));float motif=smoothstep(-.03,.03,vo-1.+(1.+la_)*.95+.0)*(1.-0.)+smoothstep(1.9,1.905,lon);
      vec3 voi=mix(uP,uA,.10);float hors=max(bras_,smoothstep(-.03,.03,r.y-dec));vec3 vz=mix(voi,uA,clamp(motif,0.,1.)*bras_);robe=mix(robe,vz,hors);
      float gal=ba(-.4,0.,r.y-dec,.05)*(1.-bras_)+ba(uCou.y-1.7,uCou.y-1.2,r.y-.12*r.z,.05);robe=mix(robe,uO,clamp(gal,0.,1.));he+=.1*gal;float voile=hors;
      vec3 g3=floor(r*1.15);float gr=ha(g3);vec3 gf=fract(r*1.15)-.5;float st=step(.8,gr)*smoothstep(.2,.12,length(gf))*smoothstep(6.,38.,yh)*(1.-.75*hors);
      robe=mix(robe,vec3(1.,.93,.82),st);ec=.28*st;ru=mix(mix(.62,.42,1.-voile),.15,st);
      c=mix(colant,robe,jupe);ru=mix(.5,ru,jupe);he+=.1*ba(-.3,.0,yh-cul,.1);`));
  }else if(art){
    peau('art',etoffe({color:T.a,roughness:.6,side:THREE.DoubleSide},{...U,uA:lin(T.a),uB:lin(T.b),uO:lin(T.or)},JAMBE+`
      float yh=r.y-uH.y;if(r.y>uCou.y+1.2)discard;
      float pan=smoothstep(9.6,9.4,yh);float bras_=smoothstep(uEp.x-2.,uEp.x+1.,m.x);
      float dia=r.x*.62+yh-30.+3.*sin(r.x*.22);float av=mix(1.,.0,0.);
      vec3 haut=mix(uB,uA,smoothstep(-22.,14.,dia*-1.*(r.z>0.?1.:1.)+0.));haut=mix(haut,uA,bras_*.8);
      float li=0.;for(int i=0;i<3;i++){float e=float(i)*3.1;li=max(li,ba(-.22+.05*float(i),.22-.05*float(i),dia-e*1.2,.07));}li*=step(.0,r.z+3.)*(1.-bras_);
      haut=mix(haut,uO,li);he+=.08*li;ec=.05*li;
      float col_=smoothstep(uCou.y-2.6,uCou.y-2.4,r.y-.35*(-r.z)+1.);haut=mix(haut,uA*.8,0.);
      float poi=ba(.86,.89,ta,.004);haut=mix(haut,uO,poi*step(.2,ta));
      vec3 pant=vec3(.018,.02,.028);float pl=ba(-.05,.05,aj-1.35,.03)*step(.2,hg);float sa=ba(-.13,.13,aj+.02,.012)*step(.03,hg);he+=.12*pl+.1*(br(vec3(r.x*.2,r.y*.5,r.z*.2))-.5)*pan;pant+=.02*pl;
      float cei=ba(8.2,9.6,yh,.06);pant=mix(pant,vec3(.05,.05,.06),cei);
      pant=mix(pant,cote*.85,sa);pant=mix(pant,cote*.8,uJ*step(yh,8.2));
      c=mix(haut,pant,pan);ru=mix(.55,.72,pan);he+=.16*(br(vec3(r.x*.3,r.y*.55+r.x*.2,r.z*.3))-.5)*(1.-pan);`));
  }else{
    const U2={...U,uA:lin(T.a),uB:lin(T.b),uO:lin(T.or),uN:lin(T.pant)};
    peau('pantalon',etoffe({color:T.pant,roughness:.9,side:THREE.DoubleSide},U2,JAMBE+`
      c=uN*(.86+.28*br(r*vec3(1.1,.9,1.1)));float bs=.8,af=aj-.65;float ba_=max(ba(-bs,bs,af,.012),step(2.,hg))*step(.02,hg);
      c=mix(c,cote*(.86+.28*br(r*vec3(1.1,.9,1.1))),max(ba_,uJ));float lis=max((ba(-bs-.06,-bs,af,.01)+ba(bs,bs+.06,af,.01))*step(hg,2.),ba(1.988,2.,hg,.002));c=mix(c,vec3(.92),lis*step(.02,hg));
      he+=.9*(br(vec3(aj*2.2,r.y*.16+aj*.8,1.))-.5)*smoothstep(.1,.5,hg)+.45*(br(vec3(aj*3.,r.y*.42,3.))-.5)*smoothstep(1.3,1.8,hg);
      float po=ba(-.03,.03,(m.x-uHa.x-1.5)+(r.y-uHa.y+2.)*.35,.06)*step(0.,r.z)*ba(-9.,4.,r.y-uHa.y,.2);he-=.2*po;c*=1.-.3*po;
      float su=ba(-.05,.05,r.x,.05)*step(0.,r.z)*step(uHa.y-6.,r.y);he-=.2*su;`));
    peau('sweat',etoffe({color:T.a,roughness:.93,side:THREE.DoubleSide},U2,JAMBE+`
      float yh=r.y-uH.y;float br_=max(smoothstep(.12,.3,tb)*step(uEp.x-3.,m.x),step(.05,ta)*step(uCo.x-3.,m.x));
      c=uA*(.93+.14*br(r*2.6));float bas=smoothstep(4.6,4.4,yh)*(1.-br_);float poi=smoothstep(.845,.855,ta)*br_;
      float an=atan(r.z,r.x);float cote_=sin(an*110.)*bas+sin(atan(r.z-uPo.z,r.y-uPo.y)*26.)*poi;he+=.07*cote_;c*=1.-.09*(bas+poi)+.05*cote_;
      float emp=smoothstep(uEp.y-9.,uEp.y-8.85,r.y+0.*m.x)*(1.-0.*br_);c=mix(c,uB*(.93+.14*br(r*2.6)),emp*step(tb,.62));float lis=ba(-1.1,-.0,r.y-uEp.y+9.,.06)*step(tb,.62);c=mix(c,uO,lis);
      float kx=11.-max(0.,yh-10.)*.55;float pk=smoothstep(kx+.12,kx-.12,m.x)*ba(5.2,17.6,yh,.1)*step(2.,r.z)*(1.-br_);float cp=ba(-.35,.0,abs(m.x)-kx,.05)*ba(5.2,17.6,yh,.1)+ba(17.2,17.6,yh,.05)*step(m.x,kx);he+=.35*pk-.12*cp*step(2.,r.z);c*=1.-.12*cp*step(2.,r.z)*(1.-br_);
      he+=1.*(br(vec3(r.x*.13,r.y*.22+m.x*.1,r.z*.13))-.5)*(1.-bas)+.7*(br(vec3(tb*3.,ta*9.+r.x*.2,r.z*.3))-.5)*br_*(1.-poi);`));
    /* capuche posée sur les épaules, cordons */
    const cg=new THREE.Group(),nu=64,nv=18,P=[],id=[],o=J.cou.clone().add(V(0,F?-1.2:-1.4,.2)),R0=F?7.2:8.1;
    for(let i=0;i<=nu;i++){const a=i/nu*6.283185,ar=(1-Math.cos(a))/2,s=Math.sin(a),c=Math.cos(a),ec=1.25+3.9*Math.pow(ar,1.5),hh=1.5+3.5*Math.pow(ar,1.4);
      for(let j=0;j<=nv;j++){const q=j/nv*6.283185,e=Math.cos(q)*ec*(1+.1*Math.sin(a*5+1)*ar),h=Math.sin(q)*hh+.35*Math.sin(q*3+a*2)*ar;const rr=R0+1.2+ec*.55+e;const dv=Math.max(0,c);P.push(o.x+s*rr*(1.04-.1*dv),o.y+h*.85+ar*1.6-dv*dv*4.9-ar*Math.max(0,e)*.85,o.z+c*rr*(c>0?.8:.98)-ar*1.2+dv*3)}
      if(i<nu)for(let j=0;j<nv;j++){const k=i*(nv+1)+j;id.push(k,k+1,k+nv+1,k+1,k+nv+2,k+nv+1)}}
    const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(P,3));g.setAttribute('uv',new THREE.BufferAttribute(new Float32Array(P.length/3*2),2));g.setIndex(id);g.computeVertexNormals();
    cg.add(new THREE.Mesh(g,etoffe({color:T.b,roughness:.94,side:THREE.DoubleSide},{},'c*=.93+.14*br(r*2.6);he+=1.*(br(r*.32)-.5);')));
    const zc=o.z+R0*.86+3.4;for(const s of[1,-1]){const y=o.y-4.6;cg.add(cordon([V(s*2.2,y+.6,zc+.3),V(s*2.6,y-3,zc+1.7),V(s*2.7,y-8,zc+(F?2.6:2.2)),V(s*2.5,y-13.5,zc+(F?3.2:2.4))],.3,std(T.or,{roughness:.7}),20));const b=new THREE.Mesh(new THREE.CylinderGeometry(.36,.36,1.5,10),M.acier);b.position.set(s*2.5,y-14.1,zc+(F?3.2:2.4));cg.add(b)}
    colle(cg,'thorax');
  }
  /* jupe de la robe : recalculée à chaque image, elle tombe, vole et passe sur les cuisses */
  let jupe=null;if(art&&F){const nu=96,nv=13,g=new THREE.BufferGeometry(),p=new Float32Array((nu+1)*(nv+1)*3),uv=[],id=[];for(let i=0;i<=nu;i++)for(let j=0;j<=nv;j++){uv.push(i/nu,j/nv);if(i<nu&&j<nv){const k=i*(nv+1)+j;id.push(k,k+1,k+nv+1,k+1,k+nv+2,k+nv+1)}}
    g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setAttribute('normal',new THREE.BufferAttribute(new Float32Array(p.length),3));g.setIndex(id);
    const me=new THREE.Mesh(g,etoffe({color:T.b,roughness:.55,side:THREE.DoubleSide},{uA:lin(T.a),uB:lin(T.b),uO:lin(T.or)},`c=mix(uB,mix(uB,vec3(1.),.42),smoothstep(.35,1.,q.y));float l=ba(.965,1.,q.y,.006);c=mix(c,uO,l*.8);vec2 z=floor(q*vec2(150.,33.));float s=step(.93,ha(vec3(z,2.)))*smoothstep(.35,.2,length(fract(q*vec2(150.,33.))-.5))*(1.-q.y);c=mix(c,vec3(1.,.95,.86),s);ec=.25*s;c*=gl_FrontFacing?1.:.62;`));me.frustumCulled=false;me.castShadow=me.receiveShadow=true;G.add(me);
    /* tour de taille au repos, lu sur le corps */
    const m=K.m.art,q=lit(m.F,Int16Array),sec=(h,ec)=>{const r=new Float32Array(nu).fill(0);for(let i=0;i<q.length;i+=3){const y=q[i+1]/100-J.hanches.y;if(Math.abs(y-h)>ec||Math.abs(q[i]/100)>22)continue;const x=q[i]/100,z=q[i+2]/100-J.hanches.z,k=Math.round((Math.atan2(x,z)/6.283185+1)*nu)%nu;r[k]=Math.max(r[k],Math.hypot(x,z))}
      for(let k=0;k<4*nu;k++){const a=k%nu;if(!r[a])r[a]=(r[(a+1)%nu]+r[(a+nu-1)%nu])/2||r[(a+1)%nu]||r[(a+nu-1)%nu]}for(let n=0;n<4;n++){const c=r.slice();for(let a=0;a<nu;a++)r[a]=(c[a]*2+c[(a+1)%nu]+c[(a+nu-1)%nu])/4}return r};
    const hs=[7,3,-1],rs=hs.map(h=>sec(h,1.6));jupe={g,p,nu,nv,hs,rs,me}}
  /* patins */
  const pied={};for(const c of['g','d']){const f=new THREE.Group(),plie=new THREE.Vector2(),i=fusion((art?patinArt:patinHockey)(sexe,col[c],plie,M));i.traverse(o=>{if(o.isMesh)o.castShadow=true});f.add(i);G.add(f);pied[c]={f,i,plie}}
  const os={},t4=new THREE.Matrix4();let tq=V();
  const met=(n,m)=>pose_[ix[n]].copy(m);
  const RAY=courbe([[0,7],[.06,9.3],[.14,9.6],[.3,8.4],[.45,7],[.52,6.5],[.6,6.4],[.84,5.9],[1,6.5]]);
  const PM=art?20:26; // flexion permise dans la bottine, en degrés
  /* `cor` : correction du bassin et des genoux, lissée dans le temps par perso.js ; sans elle, pose() la calcule et la rend */
  const pose=(e,vit,cor)=>{
    /* corps basculé : M passe du repère du corps (toujours calculé debout) au monde, Mi fait l'inverse */
    const bas=!!(e.flip||e.rou),Q=new THREE.Quaternion(),M=new THREE.Matrix4(),Mi=new THREE.Matrix4(),kb=1-pas(0,25,Math.max(Math.abs(e.flip||0),Math.abs(e.rou||0)));let Qi=null;
    if(bas)Q.setFromAxisAngle(cap(e.hb),(e.rou||0)*-rad).multiply(new THREE.Quaternion().setFromAxisAngle(cap(e.hb+90),(e.flip||0)*rad));
    const pivote=b=>{const q=b.clone().setY(b.y+4);M.makeRotationFromQuaternion(Q).setPosition(q.clone().sub(q.clone().applyQuaternion(Q)));Mi.copy(M).invert();Qi=Q.clone().invert();G.matrixAutoUpdate=false;G.matrix.copy(M);G.matrixWorldNeedsUpdate=true};
    pivote(cor?e.bassin.clone().add(V(cor.x,cor.y,cor.z)):e.bassin);const monde=bas&&e.monde,versCorps=v=>monde?v.applyQuaternion(Qi):v;
    const maj=f=>{f.matrixAutoUpdate=false;f.updateMatrix();if(monde)f.matrix.premultiply(Mi)};
    const fd=cap(e.hb),dr=cap(e.hb+90),ga=dr.clone().negate(),ch={},cote=['g','d'],av_={g:versCorps(cap(e.O.g.h)),d:versCorps(cap(e.O.d.h))};
    /* patin posé d'après la trajectoire ; roule = inclinaison sur la carre, bascule = pied en l'air qui suit le tibia */
    const chausse=(c,roule=0,bascule=0)=>{const o=e.O[c],p=pied[c];p.f.position.set(o.x,o.y+Math.abs(Math.sin(o.tb*rad))*13,o.z);p.f.rotation.y=-o.h*rad;p.i.position.set(0,0,0);p.i.rotation.set(o.ta*rad,0,-(o.roll+roule)*rad);
      if(bascule){const q=V(0,19,6).applyEuler(p.i.rotation);p.i.rotation.x+=bascule*rad;p.i.position.copy(q.sub(V(0,19,6).applyEuler(p.i.rotation)))}
      maj(p.f);p.i.updateMatrix();p.m=p.f.matrix.clone().multiply(p.i.matrix);ch[c]=V(0,19,6).applyMatrix4(p.m)};
    cote.forEach(c=>chausse(c));
    const b=e.bassin.clone(),hp=c=>b.clone().addScaledVector(dr,c==='g'?-HA:HA).setY(b.y-3),L=CU+TI-1;
    const ecart={g:0,d:0};
    const jambe=c=>{const h=hp(c),a=ch[c].clone(),d=a.clone().sub(h);let l=d.length();const u=d.clone().divideScalar(l);if(l>L){a.copy(h).addScaledVector(u,L);l=L}
      const x=(CU*CU-TI*TI+l*l)/(2*l),y=Math.sqrt(Math.max(0,CU*CU-x*x)),v=av_[c].clone().multiplyScalar(.8).addScaledVector(fd,.35).addScaledVector(dr,c==='g'?-.12:.12);const pr=e.prise?e.prise[c][1]:0;if(pr<0){v.normalize().multiplyScalar(1+pr).addScaledVector(Y,-pr).addScaledVector(fd,-.5*pr)}else if(pr){v.normalize().multiplyScalar(1-pr).addScaledVector(fd,-u.y*pr);v.y+=u.dot(fd)*pr}v.addScaledVector(u,-v.dot(u)).normalize();if(ecart[c])v.applyAxisAngle(u,ecart[c]);
      const ge=h.clone().addScaledVector(u,x).addScaledVector(v,y),tib=ge.clone().sub(a).normalize(),pl=tib.clone().transformDirection(pied[c].m.clone().invert());
      return{h,a,l,u,v,ge,av:Math.atan2(-pl.z,pl.y)/rad,la:Math.atan2(pl.x,pl.y)/rad}};
    /* la cheville est tenue par la bottine : le tibia ne s'avance que de quelques degrés. La flexion vient donc du genou et de la
       hanche : le bassin remonte un peu, recule, et le buste s'avance pour garder l'équilibre au-dessus du pied. */
    const b0=b.clone(),FM=art?17:23,haut_=c=>Math.max(0,e.O[c].y-e.saut);
    /* jambe d'appui trop courte : le bassin descend ; la contrainte se relâche quand le pied quitte la glace */
    const tient=()=>{for(const c of cote){const o=e.O[c];if(!o.on&&(haut_(c)>6||e.saut>1))continue;const h=hp(c),a=ch[c],p=Math.hypot(h.x-a.x,h.z-a.z),y=a.y+Math.sqrt(Math.max(400,L*L-p*p))+pas(0,6,haut_(c))*25;if(h.y>y)b.y-=(h.y-y)*kb}};
    if(cor){b.x+=cor.x;b.y+=cor.y;b.z+=cor.z;ecart.g=cor.g+(e.gen?e.gen.g:0);ecart.d=cor.d+(e.gen?e.gen.d:0);tient()}
    else{
      const wd=e.w??.5,sol=c=>(1-pas(0,5,haut_(c)))*(1-(e.libre||0)),ap={g:sol('g')*pas(.02,.45,1-wd),d:sol('d')*pas(.02,.45,wd)},st=ap.g+ap.d||1;let creux=0;for(const c of cote)creux+=(CU+TI-hp(c).distanceTo(ch[c]))*ap[c]/st;
      for(const c of cote)ap[c]*=pas(12,27,jambe(c).ge.y);
      creux=Math.max(0,creux);const profond=pas(30,52,creux),fm=FM+16*profond;b.y+=.4*Math.min(creux,26)*(1-profond)*Math.min(1,ap.g+ap.d);const b1=b.clone();
      for(let n=0;n<18;n++){let s=0;const S=V(),Sp=V();for(const c of cote){if(!ap[c])continue;const j=jambe(c),x=j.av>fm?j.av-fm:j.av<-3?j.av+3:0;S.addScaledVector(av_[c],-x*ap[c]);if(x>0){s+=x*ap[c];Sp.addScaledVector(av_[c],-x*ap[c])}}
        b.addScaledVector(S,.3);b.y+=Math.max(0,s-Sp.length())*.14+s*.014;const r=b.clone().sub(b1).setY(0);if(r.length()>24)b.addScaledVector(r,24/r.length()-1)}
      tient()}
    const recul=-b.clone().sub(b0).dot(fd),penche=borne(recul,-10,24)*(art?.8:.95);
    /* les cuisses ne se traversent pas : les genoux s'écartent l'un de l'autre en tournant autour de l'axe hanche-cheville */
    const separe=()=>{const JL=88,cu=CU/JL,pt=(j,s)=>s<cu?j.h.clone().lerp(j.ge,s/cu):j.ge.clone().lerp(j.a,(s-cu)/(1-cu));
      for(let n=0;n<14;n++){const j={g:jambe('g'),d:jambe('d')};let pire=0,A=null,B=null,sa=0,sb=0;const P={g:[],d:[]};for(const c of cote)for(let k=2;k<=20;k++)P[c].push(pt(j[c],k/20));
        for(let a=0;a<19;a++)for(let b=0;b<19;b++){const x=(a+2)/20,z=(b+2)/20;if(x<.3&&z<.3)continue;const p=RAY(x)+RAY(z)+.6-P.g[a].distanceTo(P.d[b]);if(p>pire){pire=p;A=P.g[a];B=P.d[b];sa=x;sb=z}}
        if(!A)break;const nn=A.clone().sub(B).normalize();for(const[c,s,sg]of[['g',sa,1],['d',sb,-1]]){const q=j[c],mil=q.h.clone().addScaledVector(q.u,q.ge.clone().sub(q.h).dot(q.u)),ro=Math.max(6,q.ge.distanceTo(mil)),e=q.u.clone().cross(q.v),k=e.dot(nn)*sg,inf=s<cu?s/cu:(1-s)/(1-cu);ecart[c]=borne(ecart[c]+pire*.55*k/(ro*Math.max(.35,inf)),-.75,.75)}}};
    if(!cor){separe();return{x:b.x-b0.x,y:b.y-b0.y,z:b.z-b0.z,g:ecart.g,d:ecart.d}}
    const J2={},LM=art?5:7;
    for(const c of cote){const o=e.O[c],s=c==='g'?1:-1;let j=jambe(c),ro=0,ba=0;const air=pas(0,7,o.y);
      /* la bottine s'incline avec le tibia, sans jamais passer sur la carre opposée à celle de l'étape */
      for(let n=0;n<3;n++){const ex=j.la>LM?j.la-LM:j.la<-LM?j.la+LM:0;ro+=ex*.8;let t=o.roll+ro;t=borne(t,-34,34);const tv=o.roll>0?Math.max(Math.min(5,o.roll),t):Math.min(Math.max(-5,o.roll),t);ro=t+(tv-t)*(1-air)*pas(.5,4,Math.abs(o.roll))-o.roll;
        const eb=j.av>FM?j.av-FM:j.av<-14?j.av+14:0;ba=borne(ba-eb*air,-95,95);chausse(c,ro,ba);j=jambe(c)}
      let{h,a,u,v,ge,l}=j;const dz=a.clone().sub(ch[c]);if(dz.lengthSq()>1e-4){pied[c].f.position.add(monde?dz.applyQuaternion(Q):dz);maj(pied[c].f);pied[c].m=pied[c].f.matrix.clone().multiply(pied[c].i.matrix)}
      const co=u.clone().negate().cross(v).normalize(),pm=pied[c].m;pied[c].plie.set(-borne(j.av,-10,PM)*rad,-borne(j.la,-9,9)*rad);
      os[c]={h,ge,fin:V(0,20.5,6.2).applyMatrix4(pm),p:[-13,-7,0,7,13].flatMap(z=>[4,11].map(y=>V(0,y,-z).applyMatrix4(pm))),cap:o.h,hb:e.hb,l:ch[c].distanceTo(h),L,av:j.av,la:j.la,recul};
      const px=V(-1,0,0).transformDirection(pm),cm=co.clone().lerp(ga,.5),ct=co.clone().lerp(px,.55);J2[c]={h,ge,a,co};
      repere(h,h.clone().sub(ge),cm,CU/LC,pose_[ix['cua'+c]]);repere(h,h.clone().sub(ge),co,CU/LC,pose_[ix['cub'+c]]);repere(ge,ge.clone().sub(a),co,TI/LT,pose_[ix['tia'+c]]);repere(ge,ge.clone().sub(a),ct,TI/LT,pose_[ix['tib'+c]]);
      repere(a,V(0,1,0).transformDirection(pm),px,1,pose_[ix['pied'+c]])}
    /* buste : le bassin bascule d'abord, puis le dos */
    const avt=cap((e.hb+e.he)/2),up=Y.clone().addScaledVector(avt,Math.tan(Math.min(art?86:72,e.buste+penche)*rad)).addScaledVector(e.l,e.pen*.7).normalize();
    const pch=borne((e.buste+penche)/60),part=[.42+.3*pch,.62+.2*pch,.86+.08*pch,1],haut=k=>Y.clone().multiplyScalar(1-k).addScaledVector(up,k).normalize(),ang=k=>e.hb+(e.he-e.hb)*k;
    const lat=h=>cap(h-90),H0=b.clone().setY(b.y-3);
    repere(H0,haut(part[0]),lat(e.hb),1,pose_[ix.bassin]);
    const suite=(n,par,o,u,x)=>{const m=t4.multiplyMatrices(pose_[ix[par]],inv[ix[par]]);tq.copy(o).applyMatrix4(m);return repere(tq,u,x,1,pose_[ix[n]])};
    suite('dos1','bassin',J.dos1,haut(part[1]),lat(ang(.3)));suite('dos2','dos1',J.dos2,haut(part[2]),lat(ang(.7)));suite('thorax','dos2',J.thorax,haut(part[3]),lat(e.he));
    const regard=cap(e.he*.7+e.hb*.3+e.tete),ht=Y.clone().multiplyScalar(.74).addScaledVector(up,.26).normalize(),nz_=e.nez?ht.multiplyScalar(Math.cos(e.nez*rad)).addScaledVector(regard,Math.sin(e.nez*rad)):0,tx=ht.clone().cross(regard).normalize(),lt=lat(e.he);
    suite('cou','thorax',J.cou,ht.clone().multiplyScalar(.55).addScaledVector(up,.45).normalize(),tx.clone().lerp(lt,.5));suite('tete','cou',J.tete,ht,tx);
    /* bras */
    const Tm=pose_[ix.thorax],Tr=new THREE.Matrix4().multiplyMatrices(Tm,inv[ix.thorax]),[gc,gh,dc,dh,cd]=e.bras,tl=V().setFromMatrixColumn(Tm,0),tu=V().setFromMatrixColumn(Tm,1),tf=V().setFromMatrixColumn(Tm,2);
    for(const[c,a,h]of[['g',-gc,gh],['d',dc,dh]]){const s=c==='g'?-1:1,dir=(z,k)=>cap(e.he+z).multiplyScalar(Math.cos(k*rad)).setY(Math.sin(k*rad));
      const d1=dir(a+s*cd*.3,h-cd*.25),d2=dir(a-s*cd*.75,h+cd*.06),mv=art?0:0;
      /* l'épaule monte et avance avec le bras */
      const el=Math.asin(borne(d1.dot(tu),-1,1))/rad,fr=d1.dot(tf),mo=(4+26*pas(-10,95,el)-7*pas(-20,-80,el)+(e.hausse||0))*rad,q=new THREE.Quaternion().setFromAxisAngle(tf,-s*mo).premultiply(new THREE.Quaternion().setFromAxisAngle(tu,s*fr*13*rad));
      const cu=tl.clone().applyQuaternion(q),cy=tu.clone().applyQuaternion(q);suite('clav'+c,'thorax',J['clav'+c],cy,cu);
      let sh=J['ep'+c].clone().applyMatrix4(t4.multiplyMatrices(pose_[ix['clav'+c]],inv[ix['clav'+c]])),tenu=e.prise?e.prise[c][0]:0,mn=e.mains?e.mains[c]:[0],pose_m=mn[0];
      let pr=null;if(e.prise){const q=e.prise[c],o=PRISES[q[3]]||PRISES.talon,m=pied[q[2]>.5?(c==='g'?'d':'g'):c].m,v=(a,w)=>V(a[0]*s,a[1],a[2]);
        if(tenu>0){pr={n:v(o.n).transformDirection(m),f:v(o.f).transformDirection(m)};pr.n.addScaledVector(pr.f,-pr.n.dot(pr.f)).normalize();pr.w=v(o.c).applyMatrix4(m).addScaledVector(pr.f,-9.4).addScaledVector(pr.n,-o.p)}
        mains(c,o.m,pas(.35,1,tenu))}
      /* bras un peu court : l'épaule s'avance vers le patin */
      if(tenu>0){const k0=J['clav'+c].clone().applyMatrix4(t4.multiplyMatrices(pose_[ix['clav'+c]],inv[ix['clav'+c]])),r=sh.clone().sub(k0),x=pr.w.distanceTo(sh)-LB-LA+1;
        if(x>0){const ax=r.clone().cross(pr.w.clone().sub(k0)).normalize(),a=Math.min(.5,x/r.length()*1.2)*tenu;q.premultiply(new THREE.Quaternion().setFromAxisAngle(ax,a));suite('clav'+c,'thorax',J['clav'+c],tu.clone().applyQuaternion(q),tl.clone().applyQuaternion(q));sh=J['ep'+c].clone().applyMatrix4(t4.multiplyMatrices(pose_[ix['clav'+c]],inv[ix['clav'+c]]))}}
      os[c].court=0;if(tenu>0){const w=pr.w.clone().sub(sh);os[c].court=tenu>.98?w.length()-LB-LA+.3:0;const l=borne(w.length(),8,LB+LA-.3),u=w.normalize(),x=(LB*LB-LA*LA+l*l)/(2*l),y=Math.sqrt(Math.max(0,LB*LB-x*x)),po=tl.clone().multiplyScalar(-s).addScaledVector(tf,.2);po.addScaledVector(u,-po.dot(u)).normalize();
        const a=u.clone().multiplyScalar(x).addScaledVector(po,y),z=u.clone().multiplyScalar(l).sub(a);d1.lerp(a.normalize(),tenu).normalize();d2.lerp(z.normalize(),tenu).normalize()}
      /* main posée sur la glace : le poignet va au point donné, coude plié vers l'extérieur et l'arrière */
      if(pose_m>0){const w=V(mn[1],mn[3],mn[2]).applyMatrix4(Mi).sub(sh),l=borne(w.length(),8,LB+LA-.3),u=w.normalize(),x=(LB*LB-LA*LA+l*l)/(2*l),y=Math.sqrt(Math.max(0,LB*LB-x*x)),po=tl.clone().multiplyScalar(-s*.8).addScaledVector(tf,-.6);po.addScaledVector(u,-po.dot(u)).normalize();
        const a=u.clone().multiplyScalar(x).addScaledVector(po,y),z=u.clone().multiplyScalar(l).sub(a);d1.lerp(a.normalize(),pose_m).normalize();d2.lerp(z.normalize(),pose_m).normalize()}
      const co=sh.clone().addScaledVector(d1,LB),ma=co.clone().addScaledVector(d2,LA);
      /* charnière du coude : celle du repos portée par le bras, puis celle du vrai pli */
      const a0=J['co'+c].clone().sub(J['ep'+c]).normalize().transformDirection(Tr),n0=bn[c].clone().transformDirection(Tr).applyQuaternion(new THREE.Quaternion().setFromUnitVectors(a0,d1));
      const n1=d1.clone().cross(d2),si=n1.length(),n=n0.clone();if(si>1e-4)n.lerp(n1.normalize(),pas(.08,.4,si)*(n1.dot(n0)>-.5?1:0)).normalize();
      repere(sh,d1,n0.clone().lerp(n,.5),1,pose_[ix['bra'+c]]);repere(sh,d1,n,1,pose_[ix['brb'+c]]);
      /* main : dos de la main vers le haut et l'extérieur, poignet souple */
      const ex=tl.clone().multiplyScalar(-s),dm=d2.clone().addScaledVector(Y,art?.2*pas(-80,-10,h)-.06:-.12).addScaledVector(ex,art?.12:0).normalize(),dos=Y.clone().multiplyScalar(art?.9:.6).addScaledVector(ex,art?.55:.9).addScaledVector(tf,.25);
      if(pose_m>0){const v=d2.clone().applyQuaternion(Q).setY(0),h=cap(e.hb).applyQuaternion(Q).setY(0);if(v.length()<.35)v.add(h);dm.lerp(v.normalize().setY(-.12).applyQuaternion(Qi),pose_m).normalize();dos.lerp(Y.clone().applyQuaternion(Qi),pose_m)}
      const po=s<0?dm.clone().cross(dos):dos.clone().cross(dm);if(po.lengthSq()<1e-4)po.copy(tf);if(pr){dm.lerp(pr.f,tenu).normalize();po.normalize().lerp(pr.n.clone().cross(pr.f).multiplyScalar(-s),tenu)}repere(ma,dm,po,1,pose_[ix['main'+c]]);
      const fr0=repere(co,d2,n),px=V().setFromMatrixColumn(fr0,0),pz=V().setFromMatrixColumn(fr0,2),t1=Math.atan2(po.dot(pz),po.dot(px));
      const f0=repos[ix['ava'+c]],bx=V().setFromMatrixColumn(f0,0),bz=V().setFromMatrixColumn(f0,2),pb=V().setFromMatrixColumn(repos[ix['main'+c]],0),t0=Math.atan2(pb.dot(bz),pb.dot(bx));
      let dt=t1-t0;dt=Math.atan2(Math.sin(dt),Math.cos(dt));const tw=k=>px.clone().multiplyScalar(Math.cos(dt*k)).addScaledVector(pz,Math.sin(dt*k));
      repere(co,d2,tw(.15),1,pose_[ix['ava'+c]]);repere(co,d2,tw(.62),1,pose_[ix['avb'+c]])}
    const bm=sk.boneMatrices;for(let i=0;i<OS.length;i++){t4.multiplyMatrices(pose_[i],inv[i]).toArray(bm,i*16)}sk.boneTexture.needsUpdate=true;
    for(const o of colles){o.matrix.multiplyMatrices(pose_[o.userData.os],inv[o.userData.os]);o.matrixWorldNeedsUpdate=true}
    if(jupe)drape(J2,vit||{w:0,v:V()});return b};
  /* tombé de la jupe : longueur fixe, pesanteur, vitesse de rotation, contact avec les cuisses */
  const drape=(j,vit)=>{const{g,p,nu,nv,hs,rs}=jupe,m=t4.multiplyMatrices(pose_[ix.bassin],inv[ix.bassin]).clone(),bas=V().setFromMatrixColumn(m,1).negate(),ev=.34+1.1*borne(Math.abs(vit.w)/620),ds=30/(nv-1);
    const cu=['g','d'].map(c=>({a:j[c].h,b:j[c].ge}));cu.push({a:cu[0].a.clone().lerp(cu[1].a,.5),b:cu[0].b.clone().lerp(cu[1].b,.5)});for(const c of cu){c.d=c.b.clone().sub(c.a);c.l2=c.d.lengthSq();c.n=c.d.clone().normalize()}const hb_=bas.clone().negate(),q=V(),dir=V(),o=V(),w=V(),pu=V(),ce=V(J.hanches.x,J.hanches.y,J.hanches.z).applyMatrix4(m);
    for(let i=0;i<=nu;i++){const a=i%nu,f=a/nu*6.283185,sx=Math.sin(f),cz=Math.cos(f);o.set(sx,0,cz).transformDirection(m);
      for(let k=0;k<=nv;k++){
        if(k<2){const r=rs[k][a]+.35+k*.3;q.set(sx*r,J.hanches.y+hs[k]+(k===0?-1.6*Math.pow(Math.max(0,cz),2):0),cz*r+J.hanches.z).applyMatrix4(m)}
        else{const s=(k-1)/(nv-1),on=Math.sin(f*11)*.34*s+Math.sin(f*5+1)*.1*s;dir.copy(bas).multiplyScalar(.55*(1-s)).addScaledVector(Y,-(.45+.55*s)).addScaledVector(o,ev*(1.25-.45*s)+on).addScaledVector(vit.v,-.0022*s);dir.normalize();q.addScaledVector(dir,ds)}
        if(k>0)for(let n=0;n<5;n++)for(const c of cu){w.copy(q).sub(c.a);const t=borne(w.dot(c.d)/c.l2,-.05,1.05);w.addScaledVector(c.d,-t);const d=w.length(),R=13.4-5.4*borne(t);if(d<R){pu.copy(o).addScaledVector(hb_,.45).addScaledVector(c.n,0);pu.addScaledVector(c.n,-.9*pu.dot(c.n)).normalize();if(c!==cu[2]&&w.dot(pu)<0)continue;q.addScaledVector(pu,(R-d)*.8+.05)}}
        const z=(i*(nv+1)+k)*3;p[z]=q.x;p[z+1]=q.y;p[z+2]=q.z}}
    g.attributes.position.needsUpdate=true;g.computeVertexNormals();const N=g.attributes.normal;for(let k=0;k<=nv;k++){const u=k,v=nu*(nv+1)+k,x=N.getX(u)+N.getX(v),y=N.getY(u)+N.getY(v),z=N.getZ(u)+N.getZ(v),l=Math.hypot(x,y,z)||1;N.setXYZ(u,x/l,y/l,z/l);N.setXYZ(v,x/l,y/l,z/l)}};
  const oeil=new THREE.Vector3(0,J.co.y,J.co.z);
  /* peau sous la glace : points les plus bas du corps, pour les vérifications */
    return{G,pose,plusBas(saute=5){const o=[],v=V(),w=V(),m=new THREE.Matrix4(),bm=sk.boneMatrices;G.traverse(x=>{if(!x.isSkinnedMesh)return;const p=x.geometry.attributes.position,si=x.geometry.attributes.skinIndex,sw=x.geometry.attributes.skinWeight;for(let i=0;i<p.count;i+=saute){v.fromBufferAttribute(p,i);w.set(0,0,0);let f=-1,fo=0;for(let k=0;k<4;k++){const q=sw.getComponent(i,k);if(!q)continue;const b=si.getComponent(i,k);if(q>f){f=q;fo=b}m.fromArray(bm,b*16);w.addScaledVector(v.clone().applyMatrix4(m),q)}w.applyMatrix4(G.matrix);o.push([w.y,OS[fo]])}});return o.sort((a,b)=>a[0]-b[0])},correction:e=>pose(e),os,tete:()=>oeil.clone().applyMatrix4(new THREE.Matrix4().multiplyMatrices(pose_[ix.tete],inv[ix.tete])),jupe:!!jupe,
    /* un endroit du corps, pour le montrer du doigt */
    point(n){const[a,c]=n.split(' '),b=k=>V().setFromMatrixPosition(pose_[ix[k]]),mi=(x,y)=>x.clone().lerp(y,.5);return a==='tete'?this.tete():a==='buste'?b('thorax'):a==='epaules'?mi(b('brag'),b('brad')):a==='bassin'?mi(os.g.h,os.d.h):a==='genou'?os[c].ge.clone():a==='genoux'?mi(os.g.ge,os.d.ge):a==='pied'?mi(os[c].fin,os[c].p[4]):mi(os.g.p[4],os.d.p[4])}}};
/* tenues : a = couleur principale, b = seconde, or = garniture */
const TEN=(art,sexe,n,sombre)=>{const L=art?(sexe==='F'?[{a:0x7d1743,b:0xd8416f,or:0xffd98a},{a:0x1f3f8f,b:0x4aa3d8,or:0xe8f4ff},{a:0x4a1f6e,b:0xa06ad0,or:0xffe2a8}]:[{a:0x23265e,b:0x5a63c8,or:0xe9d59a},{a:0x5c1230,b:0xb4305a,or:0xf2d7a0},{a:0x0f4a4a,b:0x2f9a8f,or:0xe8f4ff}]):[{a:0xe09a1f,b:0x17394a,or:0xf4efe2,pant:0x2e3339,bonnet:0x17394a,gant:0x1b2127},{a:0x2f6f66,b:0xe9e2cf,or:0xe58a3c,pant:0x5a4a38,bonnet:0xe58a3c,gant:0x2a2520},{a:0x8d7cc2,b:0x2c2f45,or:0xf3c74f,pant:0x2c2f36,bonnet:0xf3c74f,gant:0x22242c}];return L[n%L.length]};
return{cree,SIMPLE,TEINTS,CHEVEUX,TEN}})();
