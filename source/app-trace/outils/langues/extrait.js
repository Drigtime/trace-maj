// liste des textes à traduire : interface, puis fiches
const fs=require('fs'),W=process.argv[2]||__dirname+'/../../www';global.window=global;const K=new Map();const add=(k,g)=>{if(k&&/[A-Za-zÀ-ÿ]/.test(k)&&!K.has(k))K.set(k,g)};
for(const f of['app','carnet','comparer','enchainer','erreurs','installer','maj','parcours','patinoire','signaler']){const s=fs.readFileSync(`${W}/${f}.js`,'utf8');
 for(const m of s.matchAll(/(?:\$t|pl)\((?:[^'"()]{1,20},)?('(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*")/g))add(eval(m[1]),f==='erreurs'?'faute':'ui')}
const S=fs.readFileSync(W+'/signaler.js','utf8');for(const t of eval(/TYPES=(\[.*?\])/.exec(S)[1]))add(t,'ui');for(const x of['Hors tests officiels',"aujourd'hui",'hier','Pas','Canadienne'])add(x,'ui');
global.$t=s=>s;K.delete([...K.keys()].find(k=>k.startsWith('Tracé, signalement')));for(const f of['moves.js','figures.js','parcours.js'])(0,eval)(fs.readFileSync(W+'/'+f,'utf8'));
for(const m of MOVES){add(m.cat,'ui')}for(const m of MOVES)add(m.nom,'nom');
for(const c of['cotes'])for(const m of MOVES)m[c].forEach(x=>add(x,'cote'));
for(const k of['resume','avant','alerte'])for(const m of MOVES)add(m[k],k);
for(const m of MOVES)for(const s of m.steps)add(s.t,'t');
for(const m of MOVES)for(const s of m.steps)for(const c of['g','d'])add(s[c].dir,'dir');
for(const m of MOVES)for(const s of m.steps)for(const c of['g','d'])add(s[c].fait,'fait');
for(const m of MOVES)for(const s of m.steps)add(s.d1,'d1');
for(const m of MOVES)for(const s of m.steps)add(s.corps,'corps');
for(const m of MOVES)m.erreurs.forEach(x=>add(x,'erreurs'));
for(const m of MOVES)for(const s of m.steps)add(s.doute,'doute');
for(const m of MOVES)add(m.confiance,'confiance');
for(const m of MOVES)m.videos.forEach(x=>add(x[0],'video'));for(const m of MOVES)m.sources.forEach(x=>add(x[0],'source'));
module.exports=[...K];
if(require.main===module){const g={};for(const[k,v]of K){(g[v]=g[v]||[0,0]);g[v][0]++;g[v][1]+=k.length}console.log(g,K.size)}
