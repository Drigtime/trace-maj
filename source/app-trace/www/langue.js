/* LANGUES. Le français est écrit dans le code et dans moves.js, figures.js, erreurs.js ; les autres langues sont dans langue-XX.js,
   fabriqués par outils/langues.js : { empreinte du texte français : traduction }. Un texte sans traduction reste en français.
   $t(texte, valeurs…) : {0} est remplacé par la première valeur ; {1|un|plusieurs} choisit selon que la valeur 1 est vide ou non.
   Côtés, pour que le miroir marche : [g] [ge] [d] [de] en français ; dans les autres langues [g] et [d] donnent un mot (anglais) ou une racine à terminer (izquierd-, derech-, link-, recht-). */
(()=>{
const L={fr:'Français',en:'English',es:'Español',de:'Deutsch'},LOC={fr:'fr-FR',en:'en-GB',es:'es-ES',de:'de-DE'},CLE='trace-langue';
let l='';try{l=localStorage.getItem(CLE)}catch(e){}
if(!L[l]){l='';for(const x of navigator.languages||[navigator.language||'']){const k=String(x).slice(0,2).toLowerCase();if(L[k]){l=k;break}}l=l||'en'}
const empreinte=s=>{let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619);return(h>>>0).toString(36)};
window.DICO={};
window.$t=(s,...a)=>{const v=l==='fr'?s:window.DICO[empreinte(s)]||s;return a.length?v.replace(/\{(\d)(?:\|([^|}]*)\|([^}]*))?\}/g,(_,i,un,pl)=>un===undefined?a[i]:String(a[i])?pl:un):v};
const COTES={en:['left','right'],es:['izquierd','derech'],de:['link','recht']}[l];
window.Langue={code:l,liste:L,locale:LOC[l],
  choisit(k){if(L[k]&&k!==l){try{localStorage.setItem(CLE,k)}catch(e){}location.reload()}},
  /* « gauche » et « droite », échangés en miroir ; null en français (voir dit dans app.js) */
  cotes:COTES&&((s,mir)=>s.replace(/\[([gd])\]/g,(_,k)=>COTES[(k==='g')===!mir?0:1])),
  lettre:c=>({fr:'GD',en:'LR',es:'ID',de:'LR'})[l][c==='g'?0:1],
  /* marque du pluriel : le français met zéro au singulier, les autres au pluriel */
  s:n=>n>1||(n===0&&l!=='fr')?'s':'',
  bas:s=>l==='de'?s:s.toLowerCase(),
  nombre:n=>l==='en'?String(n):String(n).replace('.',','),
  /* traduit une fiche sur place ; m.fr garde ce qu'il faut pour les signalements et la recherche */
  fiche(m){if(l==='fr')return;m.fr={nom:m.nom,cotes:m.cotes,t:m.steps.map(s=>s.t)};
    for(const k of['nom','resume','avant','alerte','confiance'])if(m[k])m[k]=$t(m[k]);
    m.cotes=m.cotes.map(x=>$t(x));m.erreurs=m.erreurs.map(x=>$t(x));m.videos=m.videos.map(([t,u])=>[$t(t),u]);m.sources=m.sources.map(([t,u])=>[$t(t),u]);
    m.steps=m.steps.map(s=>{const p=x=>({...x,dir:x.dir&&$t(x.dir),fait:x.fait&&$t(x.fait)}),o={...s,g:p(s.g),d:p(s.d)};for(const k of['t','d1','corps','doute'])if(s[k])o[k]=$t(s[k]);return o})}};
document.documentElement.lang=l;
if(l!=='fr')document.write('<script src="langue-'+l+'.js"><\/script>');
})();
