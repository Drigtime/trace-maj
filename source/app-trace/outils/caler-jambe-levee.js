// cale la jambe levée : node cale.js  (cibles : t, longueur hanche-cheville, angle depuis le bas, avance en degrés, bascule)
const {chromium}=require('playwright'),fs=require('fs'),{execSync}=require('child_process');const [,,ID,PR,FI,CC]=process.argv,F=__dirname+'/'+FI;
const C=JSON.parse(CC);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(let n=0;n<5;n++){const p=await(await b.newContext({serviceWorkers:'block'})).newPage();await p.goto('http://localhost:8123/');
const R=await p.evaluate(async([C,ID])=>{await Perso.charge();const m=MOVES.find(x=>x.id===ID),A=Perso.monter(document.createElement('canvas'),m,false),r=Math.PI/180;return C.map(([t,l,th,az])=>{A.pose(t);const d=A.os.d,q=d.fin.clone().sub(d.h),k=(m.anim.perso.flip?TRACE.interp(m.anim.perso.flip,t,2):0)*r,hb=d.hb*r,qx=q.x*Math.cos(hb)+q.z*Math.sin(hb),qz=-q.x*Math.sin(hb)+q.z*Math.cos(hb),x=qx*Math.cos(k)-q.y*Math.sin(k),y=qx*Math.sin(k)+q.y*Math.cos(k);
 const X=l*Math.sin(th*r)*Math.cos(az*r),Y=-l*Math.cos(th*r),Z=-l*Math.sin(th*r)*Math.sin(az*r);return[-(Z-qz),X-x,Y-y,d.l]})},[C,ID]);await p.close();
let s=fs.readFileSync(F,'utf8');const g=k=>JSON.parse(s.match(new RegExp('^'+k+'=(.*)$','m'))[1].replace(/([\[,])\./g,'$10.'));const D=g(PR+'D'),H=g(PR+'H'),T=g(PR+'T');let e=0;
C.forEach(([t,,,,tb],i)=>{const o=a=>a.find(q=>q[0]===t);o(D)[1]=+(o(D)[1]+R[i][0]).toFixed(1);o(D)[2]=+(o(D)[2]+R[i][1]).toFixed(1);o(H)[1]=+(o(H)[1]+.8*R[i][2]).toFixed(1);o(T)[1]=tb;e=Math.max(e,Math.hypot(...R[i].slice(0,3)))});
for(const[k,v]of[[PR+'D',D],[PR+'H',H],[PR+'T',T]])s=s.replace(new RegExp('^'+k+'=.*$','m'),k+'='+JSON.stringify(v).replace(/([\[,])0\./g,'$1.'));fs.writeFileSync(F,s);execSync('python3 '+F);console.log(n,'écart max',e.toFixed(1),R.map(r=>r[3].toFixed(0)).join(' '))}
await b.close()})()
