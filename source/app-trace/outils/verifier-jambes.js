// distance entre les deux jambes, peau à peau, en cm (négatif = elles se traversent)
const {chromium}=require('playwright');(async()=>{const det=process.argv[2],b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://localhost:8123/');
const out=await p.evaluate(async det=>{await Perso.charge();const R=[];
const ray=s=>TRACE.interp([[0,7],[.06,9.3],[.14,9.6],[.3,8.4],[.45,7],[.52,6.5],[.6,6.4],[.84,5.9],[1,6.5]],s,1);
for(const m of MOVES){if(det&&m.id!==det)continue;const cv=document.createElement('canvas');document.body.append(cv);const A=Perso.monter(cv,m,false),n=m.steps.length;const L=[];
for(let i=0;i<=n*40;i++){const t=i/40;A.pose(t);const S={};for(const c of['g','d']){const o=A.os[c],q=[];for(let k=0;k<=40;k++){const s=k/40,cu=45/88;const v=s<cu?o.h.clone().lerp(o.ge,s/cu):o.ge.clone().lerp(o.fin,(s-cu)/(1-cu));q.push([v,ray(s),s<.12?'h':s<cu?'cuisse':'tibia',s])}for(const v of o.p)q.push([v,4.6,'pied',1]);S[c]=q}
let min=99,w='';for(const a of S.g)for(const z of S.d){if(a[3]<.3&&z[3]<.3)continue;const d=a[0].distanceTo(z[0])-a[1]-z[1];if(d<min){min=d;w=a[2]+'/'+z[2]}}
const an=c=>{let x=((A.os[c].cap-A.os[c].hb+540)%360+360)%360-180;return Math.round(c==='g'?-x:x)};
L.push([t,+min.toFixed(1),w,an('g'),an('d'),Math.round(Math.max(A.os.g.l,A.os.d.l)-A.os.g.L)])}
A.fin();R.push([m.id,L])}return R},det);
for(const[id,L]of out){const bad=L.filter(l=>l[1]<-1);console.log(id,'pire',Math.min(...L.map(l=>l[1])),'| images <-1cm',bad.length+'/'+L.length,'| ouverture G',Math.min(...L.map(l=>l[3])),Math.max(...L.map(l=>l[3])),'D',Math.min(...L.map(l=>l[4])),Math.max(...L.map(l=>l[4])));
if(det)console.log(L.filter((l,i)=>i%4===0||l[1]<-1).map(l=>l.join(' ')).join('\n'));else{let z=[];for(const l of bad){const q=z[z.length-1];if(q&&l[0]-q[1]<.04){q[1]=l[0];if(l[1]<q[2]){q[2]=l[1];q[3]=l[2]}}else z.push([l[0],l[0],l[1],l[2]])}z.forEach(q=>console.log('   ',q.join(' ')))}}
await b.close()})()
