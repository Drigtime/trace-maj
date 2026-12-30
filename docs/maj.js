/* VERSION : à changer à chaque version, ici seulement (signaler.js et outils/site_pwa.py la lisent). La mise à jour elle-même est dans installer.js et sw.js. */
window.Maj=(()=>{
const VERSION='0.37';
const reglage=()=>`<section class="majr"><h2>Mises à jour</h2><p>Version ${VERSION}. L'app se met à jour toute seule quand elle a du réseau.</p></section>`;
return{VERSION,reglage}})();
