/* Fabrique www/langue-en.js, langue-es.js et langue-de.js à partir de outils/langues/textes.json.
   textes.json : une ligne par texte, [français, anglais, espagnol, allemand] ; une ligne avec le français seul = texte gardé tel quel dans toutes les langues.
   Usage : node outils/langues.js   (liste les textes de l'app sans traduction, et les traductions devenues inutiles) */
const fs=require('fs'),D=__dirname+'/langues/',W=__dirname+'/../www/';
const T=JSON.parse(fs.readFileSync(D+'textes.json','utf8')),cles=require(D+'extrait.js').map(x=>x[0]);
const empreinte=s=>{let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619);return(h>>>0).toString(36)};
const vus=new Map(),connus=new Set(),err=[];
const bords=(fr,t)=>/^\s*/.exec(fr)[0]+t.trim()+/\s*$/.exec(fr)[0];
const tous=s=>new Set([...s.matchAll(/\{(\d)/g)].map(m=>m[1])),utiles=s=>[...s.matchAll(/(^|[^a-zà-ÿ])\{(\d)\}/g)].map(m=>m[2]); /* {n} collé à un mot = marque du pluriel français, facultative ailleurs */
const O=[{},{},{}];
for(const [fr,...t] of T){connus.add(fr);const e=empreinte(fr);if(vus.has(e)&&vus.get(e)!==fr)err.push('même empreinte : '+fr+' / '+vus.get(e));if(vus.get(e)===fr)err.push('en double : '+fr);vus.set(e,fr);
  if(!t.length)continue;if(t.length!==3)err.push('il faut trois langues : '+fr);
  t.forEach((x,i)=>{if(utiles(fr).some(n=>!tous(x).has(n))||[...tous(x)].some(n=>!tous(fr).has(n)))err.push('valeurs {…} différentes : '+x);if(x!==fr)O[i][e]=bords(fr,x)})}
const manque=cles.filter(c=>!connus.has(c)),trop=[...connus].filter(c=>!cles.includes(c));
['en','es','de'].forEach((l,i)=>fs.writeFileSync(W+'langue-'+l+'.js','/* fabriqué par outils/langues.js, ne pas modifier ici */\nwindow.DICO='+JSON.stringify(O[i])+';\n'));
console.log(T.length+' textes, '+manque.length+' sans traduction, '+trop.length+' en trop');manque.forEach(x=>console.log('  manque : '+JSON.stringify(x)));trop.forEach(x=>console.log('  en trop : '+JSON.stringify(x)));
if(err.length){console.log(err.join('\n'));process.exit(1)}
