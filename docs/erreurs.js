/* ERREURS FRÉQUENTES : le mauvais geste joué à côté du bon.
   FAUTES[id][i] correspond à erreurs[i] de la fiche : [correction, début, fin, endroit montré, déformation, caméra (facultatif)]
     correction : texte, ou 0 si elle est déjà dans la fiche après « : ». Sans déformation, l'erreur reste en texte seul.
     déformation (cm et degrés, côté décrit dans la fiche), appliquée peu à peu à l'état du personnage entre début et fin :
       b buste vers l'avant ; h hauteur du bassin ; f / l bassin vers l'avant / la droite ; p inclinaison ; r / e cap du bassin / des épaules en plus
       E cap des épaules par rapport au bassin ; nez tête baissée ; hausse épaules montées ; bras [comme dans moves.js] ; gen {g,d} genoux tournés
       ec écart des pieds multiplié ; po bassin porté sur 'g', 'd' ou 'm' (milieu) ; saut hauteur du saut multipliée
       tour [pied, degrés] tout le corps continue de tourner autour de ce pied ; va [x, z] tout le corps se déplace ; fixe:1 reste sur place
       g / d un pied : f avant, l droite, y haut, h cap, H cap par rapport au bassin, r carre, t bascule (- sur l'avant), on 0 | 1
     caméra : v 'face' | 'cote' | 'dos' | 'gauche' par rapport au bassin, z zoom (plus petit = plus près, centré sur l'endroit montré), el hauteur
   Les gestes sont construits à partir du texte de l'erreur et un peu exagérés pour se voir. */
window.FAUTES=(()=>{
const croise=[
  [$t('Passe vraiment la cuisse [de] devant l\'autre, et pose le pied à l\'intérieur du cercle.'),2.5,3.3,'pied d',{d:{l:27,f:4}},{v:'face'}],
  [0,2.55,3.1,'pied d',{d:{h:42,l:3}},{v:'face',z:.62}],
  [0,1.3,2.6,'bassin',{r:34,e:18}],
  [0,2.15,2.65,'pied d',{d:{l:26,y:8,f:-4}},{v:'face'}],
  [$t('Repousse le pied [g] sous toi jusqu\'à tendre la jambe.'),3.3,4,'pied g',{g:{l:-24,f:-14,y:12,on:0}},{v:'face'}],
  [0,1.4,2,'pied d',{d:{t:-32,f:-8}},{z:.6}],
  [0,.5,3,'tete',{nez:48,b:8}]];
const trois=[
  [$t('Bloque la hanche et les épaules dès que tu es en arrière.'),3,4,'bassin',{tour:['g',-190]}],
  [$t('Tiens la sortie sur un seul pied avant de poser l\'autre.'),3.1,4,'pied d',{d:{on:1}},{z:.75}],
  [0,3,4,'genou g',{h:12},{v:'cote'}],
  [$t('Garde le pied libre près de l\'autre et ramène-le en douceur.'),2.7,3.6,'pied d',{d:{f:-30,y:16},b:12},{v:'cote'}]];
const mohawk=[
  [0,2.1,2.6,'pied g',{g:{f:-13,l:-6}},{z:.6}],
  [$t('Pose le talon contre la voûte de l\'autre pied, hanches ouvertes.'),2.1,2.6,'pied g',{g:{f:17}},{z:.6}],
  [$t('Tourne les épaules avant de poser le pied.'),1.5,2.7,'buste',{e:60}],
  [$t('Garde le bassin au-dessus du pied et la poitrine haute.'),2.8,4,'bassin',{f:-13,b:-14},{v:'cote'}],
  [$t('Pose-le tout près de la voûte de l\'autre pied.'),2.1,2.65,'pied g',{g:{f:-26}},{z:.6}]];
return{
'croise-avant':croise,'pa-croise-avant':[[$t('Le pied de dehors passe toujours devant, vers l\'intérieur du cercle.')],[$t('Pousse sur le côté avec toute la lame.'),...croise[5].slice(1)],...croise],
'trois-exterieur':trois,'pa-trois-dehors-avant':trois,'mohawk-interieur':mohawk,'pa-mohawk-dedans-avant':mohawk,
'snow-scoop':[
  [$t('Garde tout ton poids sur le pied [g] : l\'autre frôle seulement la glace.'),1.4,2.6,'pied d',{po:'d',h:-6,b:8}],
  [$t('Tiens d\'abord quelques secondes en arrière sur le pied [g].'),.6,1.6,'bassin',{l:11,p:-8,bras:[70,38,80,-42,12]}]],
'shuffle':[
  [0,.35,1,'pied g',{g:{f:34}},{v:'cote'}],
  [$t('Passe tout ton poids sur le pied avant pour libérer l\'autre.'),.3,1.3,'bassin',{f:-15,b:-12},{v:'cote'}]],
'insanity':[
  [$t('Avance le bassin au-dessus du pied de devant.'),.5,1.6,'bassin',{f:-19,b:-14},{v:'cote'}],
  [$t('Garde les épaules de face : seules les jambes bougent.'),.4,1.4,'buste',{e:48,r:26}],
  [$t('Ouvre les pieds entre chaque croisement.'),1.6,2.4,'pieds',{ec:.4}]],
'freinage-hockey':[
  [$t('Allège-toi, puis pivote les deux pieds en travers d\'un seul coup.'),1.4,3,'pieds',{r:52,e:30,g:{h:52},d:{h:52}}],
  [$t('Prends un peu plus de vitesse, puis pivote franchement.')],
  [0,2.3,3.6,'bassin',{p:-36}],[0]],
'penguin-stop':[
  [0,1.75,2.5,'pied g',{g:{h:-60},b:10},{v:'face',z:.7}],
  [0,2.1,2.9,'bassin',{r:-62,e:-50}]],
'knee-stop':[
  [$t('Descends d\'abord en fente, puis tourne.'),1.1,2.2,'bassin',{h:26}],
  [0,1.9,2.9,'pied g',{g:{f:30,l:-8}}],
  [$t('Garde ton poids sur le genou [d] et frotte à peine avec l\'autre pied.'),3.2,4,'bassin',{l:-22,b:22}]],
'outside-edge':[
  [$t('Incline-toi juste assez pour sentir la carre accrocher, puis reviens.'),2.3,4,'buste',{p:17,b:-14},{v:'face'}],
  [$t('C\'est la carre extérieure, côté petit orteil, qui freine.'),1.4,3,'pied d',{d:{r:-34},p:-8},{v:'cote',z:.6}],
  [$t('Apprends d\'abord le freinage en T, pied arrière posé.')]],
'eagle-stop':[
  [$t('Garde le bassin et les épaules face à ta direction.'),1.5,3,'bassin',{r:-52,e:-44}],
  [0,1.8,3,'genoux',{gen:{g:.75,d:-.75}},{v:'face'}]],
'v-stop':[
  [$t('Frotte doucement et n\'appuie davantage qu\'en ralentissant.'),2,3,'buste',{b:26,f:14}],
  [0,1.4,3,'pied d',{d:{H:-6}},{v:'face',z:.7}]],
'hawk-stop':[
  [$t('Monte franchement sur le pied [d], puis lève l\'autre.'),2.3,3.4,'bassin',{po:'g',g:{on:1}}],
  [$t('Penche davantage le buste vers l\'avant pour que la carre morde.'),2.4,4,'buste',{b:-32}],
  [$t('Change d\'appui d\'un seul coup, dès que le pied [d] est posé.')]],
'hawk-stop-inverse':[
  [$t('Tourne le buste de côté avant de poser le pied qui freine.'),1.4,2.8,'buste',{r:-46,e:-52}],[0]],
'toupie-deux-pieds':[
  [$t('Reste au milieu de la lame, chevilles serrées.'),2.4,4,'pieds',{g:{t:-15},d:{t:-15},f:10,b:10},{v:'cote',z:.75}],
  [$t('Partage ton poids entre les deux pieds dès que la rotation part.'),2,4,'bassin',{po:'d',l:5,g:{y:11,on:0,l:-8}}],
  [$t('Ramène les pieds sous les hanches.'),2.1,4,'pieds',{ec:2.3,h:-6}],
  [$t('Garde les épaules basses, le ventre serré et le dos droit.'),2.4,4,'epaules',{hausse:26,b:-18}],
  [$t('Regarde droit devant toi.'),2.2,4,'tete',{nez:50,b:12}]],
'korean-spin':[
  [0,.8,2.2,'buste',{b:26,l:9,e:-28}],
  [$t('Pose le pied [d] un peu plus loin, pour garder la place de tourner.'),3.5,4.4,'pied d',{ec:.45}]],
'crazy-legs':[
  [$t('Ouvre la pointe vers l\'extérieur avant de poser le pied.'),.1,1,'pied d',{d:{h:-38}},{v:'face',z:.7}],
  [0,.2,2,'bassin',{po:'m'}]],
'canon-avant':[
  [0,2.8,4,'buste',{b:-44,f:-13,bras:[60,30,60,30,10]}],
  [$t('Garde le genou [g] droit devant, au-dessus du pied.'),2.7,4,'genou g',{gen:{g:-.7},g:{h:-12}},{v:'face'}],
  [$t('Tends la jambe loin devant, juste au-dessus de la glace.'),2.8,4,'pied d',{d:{y:26,f:-8},b:-24,f:-8}],
  [$t('Remonte la pointe et serre la cuisse pour garder le pied au-dessus de la glace.'),3,4,'pied d',{d:{on:1,t:16}},{v:'cote',z:.75}],
  [$t('Regarde devant toi.'),2.6,4,'tete',{nez:46}]],
'saut-180':[
  [$t('Garde la poitrine haute et monte droit.'),1.8,2.5,'buste',{b:40,f:-6},{v:'cote'}],
  [$t('Décolle d\'abord, tourne ensuite.'),1.4,2,'pieds',{r:-48,e:-56,g:{h:-48},d:{h:-48}}],
  [$t('Arrête la rotation à un demi-tour exact, lames dans le sens de la glisse.'),2.6,4,'pieds',{tour:['m',68]}],
  [$t('Atterris pieds écartés à la largeur des hanches.'),2.7,4.4,'pieds',{ec:.25},{v:'face'}],
  [0,3.3,4.6,'buste',{b:-34,f:-15,bras:[80,45,80,45,8]}]],
'triangle':[
  [0,2.9,4.2,'bassin',{po:'m'},{v:'face'}],
  [$t('À chaque cycle, fais glisser le pied [d] jusque derrière le talon [g].'),.3,1.3,'pied d',{d:{f:42,l:16}},{v:'cote'}],[0]],
'compass':[
  [$t('Partage ton poids entre la pointe et le pied qui glisse.'),3.4,5,'bassin',{po:'g'}],
  [$t('Écarte un peu plus les pieds, genoux souples.'),3.3,5,'pieds',{ec:.5}],
  [$t('Rapproche les pieds jusqu\'à pouvoir rester assez haut.'),3.3,5,'pieds',{ec:1.4,h:-20}]],
'russian-twist':[[0,1,2.8,'pieds',{ec:1.7,h:-10}],[0]],
'brush':[
  [0,.5,1.5,'buste',{e:55},{v:'face'}],
  [0,1.9,3,'pieds',{ec:1.8,h:-8}]],
'compass-inverse':[
  [$t('Garde le bassin et l\'épaule au-dessus de la pointe plantée.'),1.4,3.4,'bassin',{po:'g',p:-6}],[0]],
'sweep':[
  [$t('Fais passer le pied devant l\'autre à la fin du balayage.'),1.4,2,'pied d',{d:{f:-46}}],
  [$t('Pose le pied à une longueur et demie de patin de l\'autre.'),.6,1.4,'pied d',{d:{l:-24}},{v:'face'}]],
'grapevine':[
  [$t('Pousse dans la direction du déplacement à chaque pas.'),.2,5,'pieds',{fixe:1},{el:48,z:1.25}],
  [0,1.1,2.6,'pied d',{d:{y:15,on:0}}],
  [$t('Termine chaque cycle par une vraie poussée du pied [g].')],
  [$t('Garde la tête haute, vers là où tu vas.'),.5,3.5,'tete',{nez:48,b:8}]],
/* pas et freinages freestyle, fiches 1 et 2 */
'huit-avant':[
  [$t('Garde le bassin au-dessus du pied [g] pendant qu\'il pivote.'),1.2,3,'bassin',{po:'d'},{v:'face'}],
  [$t('Tourne d\'abord les épaules, le pied [d] suit sans pousser.'),1,2.4,'epaules',{e:52,b:8}],
  [0,1,3,'buste',{b:20},{v:'cote'}]],
'huit-arriere':[
  [0,4,5.2,'pied g',{g:{l:22,f:8}}]],
'double-grapevine':[[0],[0],
  [0,.8,2.2,'epaules',{e:45}]],
'scissors':[
  [$t('Fais un pas d\'abord : l\'élan rend le balayage possible.'),0,3,'pieds',{fixe:1},{el:40,z:1.2}],
  [$t('Laisse la lame glisser à plat, sans enfoncer la pointe.'),1,2.2,'pied d',{d:{t:-26},h:-8},{v:'cote',z:.7}],
  [0,2.2,3.2,'pied g',{g:{y:-30,on:1}},{v:'cote'}]],
'drunken-sailor':[
  [0,1.2,2,'pied g',{g:{t:18}},{z:.6}]],
'triangle-inverse':[
  [$t('Ouvre bien les pieds à angle droit dans chaque V.'),0,3.4,'pieds',{g:{h:34},d:{h:-34}},{el:50,z:.8}],
  [$t('Reste sur un petit trajet et pivote sur l\'avant des lames.'),1,4,'pieds',{d:{f:24,l:14}},{el:50}],
  [$t('Garde les mains à hauteur de poitrine, un peu écartées.'),.5,4,'buste',{bras:[24,-58,24,-58,85]}]],
'donut-avant':[
  [$t('Garde le bras tendu et vertical, l\'épaule au-dessus de la main.'),1.4,3.4,'buste',{h:-8,b:10},{v:'gauche'}],
  [$t('Fais de petits pas, toujours près du corps.'),2.2,3.2,'pied d',{d:{l:24,f:-10}}]],
'donut-arriere':[
  [$t('Garde le bras tendu et vertical, l\'épaule au-dessus de la main.'),1.2,3.2,'buste',{h:-8,b:10},{v:'gauche'}],
  [$t('Garde un pied au sol et pousse avec l\'autre, puis croise quand le cercle tient.')]],
'zulu-spin':[
  [$t('Pose chaque main tout près de la précédente.')],
  [$t('Garde les genoux serrés et le corps en boule.')],
  [$t('Arrête-toi après chaque tour tant que ce n\'est pas propre.')]],
'coffee-grinder':[[$t('Garde la jambe [de] tendue, talon au ras de la glace.'),1.1,2.4,'pied d',{d:{l:-34,f:-6}}]],
'point-freeze':[
  [$t('Lève le talon à mi-hauteur : ni à plat, ni debout sur la pointe.'),3,4.6,'pied d',{d:{t:36}},{v:'cote',z:.7}],
  [$t('Plante la pointe juste sous ton bassin.'),2.7,4.4,'pied d',{d:{f:26,l:12}},{v:'cote'}]],
'handflip':[[$t('Verrouille le coude avant de basculer, épaule au-dessus de la main.')]],
'one-leg-knee-spin':[[$t('Mets une genouillère, même pour un seul essai.')]],
'windmill':[[$t('Garde les jambes grandes ouvertes du début à la fin.'),2,3.6,'genoux',{ec:.3}],[$t('Apprends le roulé d\'une épaule à l\'autre sur un tapis.')]],
'groundtouch-180':[[$t('Tiens chaque Groundtouch plusieurs secondes avant de sauter.')],
  [$t('Plie le genou dès que la lame touche la glace.'),2.9,4,'genou g',{h:22},{v:'cote'}]],
'splitjump-180':[[$t('Écarte dès que tu quittes la glace.'),2,2.7,'genoux',{g:{f:-52,y:-34},d:{f:40,y:-30}},{v:'cote'}]],
'360':[
  [$t('Saute droit vers le haut, tête au-dessus des pieds.'),1.7,2.7,'buste',{p:14},{v:'face'}],
  [$t('Glisse droit et laisse les bras lancer la rotation.')],
  [$t('Ouvre les jambes avant de toucher la glace.'),4.4,5.6,'pieds',{ec:.55},{v:'face'}]],
'540':[[$t('Commence avec l\'axe incliné, et garde les jambes serrées.')]],
'tornado-kick':[
  [$t('Pense d\'abord à monter, puis à tourner.'),2.2,3.6,'bassin',{saut:.25}],
  [$t('Pose le pied [d] franchement vers l\'avant pour avoir de l\'élan.')],
  [$t('Lance les bras et le genou [g] au même moment.')]],
'split-jump':[[$t('Répète le blocage seul, puis avec un petit saut droit.')],[$t('Prends un quart d\'heure pour t\'échauffer et t\'étirer.')]],
'handstand':[[$t('Pose les mains à une cinquantaine de centimètres de tes pieds.')],[$t('Choisis des gants avec une paume qui accroche.')]],
'kip-up':[
  [$t('Attends que le bassin commence à redescendre, puis lance les jambes vers l\'avant.')],
  [$t('Ramène les talons sous les fesses.')]],
'butterfly':[[$t('Passe à la glace seulement quand le geste est sûr au sol.')],[$t('Commence à mi-hauteur et augmente petit à petit.')],
  [$t('Garde la poitrine relevée et le regard vers l\'avant.')]],
'b-twist':[[$t('Garde un Butterfly propre à chaque essai avant d\'ajouter la vrille.')]],
'backflip':[[$t('Travaille-la en salle avec un entraîneur.')]],
'sliding-headstand':[[$t('Passe juste après la surfaceuse, et vérifie la zone à pied.')],[$t('Tiens dix secondes au sol avant d\'essayer en glissant.')],[$t('Garde du poids sur les deux mains et arrête à la première douleur.')]],
'plank':[[$t('Mets des coudières, des gants et des manches longues.')]],
'knee-spin':[[$t('Mets des genouillères, même pour un seul essai.')]],
'twizzle':[
  [0,2.2,4.8,'pied d',{fixe:1,d:{t:-34}},{z:.75}],
  [$t('Passe tout ton poids au-dessus de la jambe [de] avant de tourner.')]],
'pendulum':[
  [$t('Serre le cercle dès le départ, puis lance la jambe libre.')],
  [$t('Prends un élan moyen et garde la tête au-dessus du pied d\'appui.'),1.6,3.2,'buste',{p:-17},{v:'dos'}]],
'groundtouch-avant':[
  [$t('Prends un peu plus de vitesse, ou penche-toi moins.')],
  [$t('Penche le buste et monte la jambe libre derrière toi.'),1.9,3.6,'buste',{b:-44,d:{y:-34,f:10}},{v:'gauche'}]],
'cannon-arriere':[
  [$t('Desserre les derniers crochets pour laisser la cheville plier.')],
  [$t('Avance le buste et les bras vers la jambe tendue.'),2.3,3.8,'buste',{b:-46,f:-8},{v:'cote'}]],
'spiderman':[
  [$t('Plie le genou à fond et ramène le buste sur la cuisse.'),2.4,3.9,'bassin',{h:16,b:-22}],
  [$t('Garde la cuisse contre le ventre : le poids reste sur le patin.'),2.6,3.9,'genou d',{b:-24}],
  [0]],
'head-down':[
  [$t('Commence par le Groundtouch en arrière, sur le pied extérieur.')],
  [$t('Appuie un peu sur les deux mains avant de baisser la tête.')],
  [$t('Choisis une glace lisse, porte un casque et garde du poids sur les mains.')]],
'venom':[
  [$t('Garde le buste vers l\'avant et vers le centre du cercle.'),1.8,3.6,'buste',{b:-48},{v:'cote'}],
  [$t('Garde les deux lames posées : la jambe tendue te stabilise.'),1.6,3.4,'pied d',{d:{y:20,on:0}}]],
'cantilever':[
  [$t('Assieds-toi d\'abord, en ligne droite, puis tourne.')],
  [$t('Relâche les épaules et les hanches, garde seulement les genoux poussés devant.')],
  [$t('Arrête à la première douleur et reprends un autre jour.')]],
'x-stop':[
  [0,2.4,4.2,'genoux',{h:22,b:-6},{v:'face'}],
  [$t('Mets la moitié du poids sur chaque pied.'),2.9,4.2,'bassin',{po:'d'},{v:'face'}]],
'cross-acid':[[$t('Croise d\'un geste vif, dès que le pied [d] commence à racler.')],[0],
  [0,2.4,3.6,'pied g',{g:{f:-46}},{v:'cote'}]],
'inward-toe-stop':[
  [0,3.1,5,'pieds',{ec:.62},{v:'face'}]],
'eagle':[
  [$t('Ouvre seulement les hanches et garde le regard dans la direction.'),2.6,4,'bassin',{tour:['m',78]}],
  [$t('Garde les genoux un peu pliés : les jambes tendues viendront plus tard.'),2.4,4,'genoux',{h:9}],
  [$t('Ouvre d\'abord les hanches, puis pose le pied en douceur.')],
  [$t('Tourne davantage la pointe du pied avant vers l\'extérieur.'),2.6,4,'pied g',{g:{h:38}}],
  [$t('Ouvre depuis les hanches : les genoux restent au-dessus des pieds.'),2.4,4,'genoux',{gen:{g:.8,d:-.8},h:-6}]],
'pa-citron-avant':[
  [$t('Appuie sur l\'intérieur des deux lames.'),.5,2.2,'pieds',{ec:.45,g:{h:12},d:{h:-12}},{v:'face',z:.75}],
  [$t('Arrête d\'ouvrir quand les pieds dépassent un peu les épaules.'),1.6,3.4,'pieds',{ec:1.75,h:-9},{v:'face'}],
  [$t('Ramène les pieds joints et parallèles avant de repartir.'),4,5,'pieds',{ec:2.4},{v:'face'}],
  [$t('Garde la tête haute et regarde devant toi.'),.6,3.5,'tete',{nez:50,b:20},{v:'cote'}]],
'pa-chasse-neige':[
  [$t('Reste presque à plat, à peine sur l\'intérieur.'),2.2,4,'pieds',{g:{r:20},d:{r:-20},b:26,f:8},{v:'face',z:.8}],
  [$t('Tourne davantage les pointes l\'une vers l\'autre.'),2.2,5,'pieds',{g:{h:-26},d:{h:26}},{v:'face',z:.75}],
  [$t('Garde le dos droit et le regard devant toi.'),2,5,'buste',{b:38,nez:28},{v:'cote'}],
  [$t('Commence à la balustrade, puis très lentement.')]],
'pa-petit-saut-sur-place':[
  [0,3.1,4.6,'genoux',{h:20,b:-8},{v:'cote'}],
  [$t('Pose l\'avant de la lame en premier.'),2.7,3.7,'pieds',{g:{t:34},d:{t:34},b:-10,f:-6},{v:'cote',z:.7}],
  [$t('Regarde devant toi et garde le buste droit.'),1.4,3.2,'tete',{b:30,nez:40},{v:'cote'}],
  [$t('Pousse autant des deux pieds, au même moment.'),1.9,2.8,'pied d',{d:{y:16,f:-8}},{v:'face'}]],
'pa-slalom-avant':[
  [0,1.2,2.4,'epaules',{E:0},{v:'dos'}],
  [$t('Garde le dos droit et plie les genoux.'),1.2,2.4,'buste',{b:44,h:9},{v:'cote'}],
  [$t('Garde le poids au milieu de la lame.'),1.3,2.5,'pieds',{g:{t:-26},d:{t:-26},b:12},{z:.7}],
  [$t('Garde les pieds serrés et parallèles.'),1.2,4.4,'pieds',{ec:2.7},{v:'face',z:.8}]],
'pa-citron-arriere':[
  [0,.6,2.2,'pieds',{g:{t:-28},d:{t:-28},b:12},{v:'cote',z:.7}],
  [$t('Plie les genoux avant de pousser.'),.4,1.8,'genoux',{h:14,ec:.7},{v:'face'}],
  [0,4,5,'pieds',{g:{h:17,l:3},d:{h:-17,l:-3}},{v:'dos',z:.65}],
  [$t('Regarde derrière toi, buste droit.'),.6,3.5,'tete',{nez:50,b:24},{v:'cote'}]],
'pa-fente-laterale-avant':[
  [$t('Penche tout le corps vers le centre et tiens la carre extérieure.'),2.4,4,'buste',{p:-17,l:13,g:{r:24}},{v:'dos'}],
  [$t('Pousse avec toute la lame, droit sur le côté.'),1.7,3.2,'pied d',{d:{f:-40,l:-34,t:-34}},{v:'dos'}],
  [$t('Plie franchement le genou d\'appui.'),2.4,4,'genou g',{h:19,d:{l:-20}},{v:'face'}],
  [$t('Reviens pieds joints entre deux fentes.'),4.1,5,'pied d',{d:{l:34}},{v:'face'}]],
'pa-cigogne-avant':[
  [0,2.1,4,'epaules',{p:-9,bras:[84,26,84,-42,8]},{v:'face'}],
  [$t('Regarde loin devant toi.'),2.1,4,'tete',{nez:52,b:22,g:{t:-14}},{v:'cote'}],
  [$t('Garde le genou d\'appui souple.'),2.1,4,'genou g',{h:12,b:-8},{v:'cote'}],
  [$t('Garde les bras ouverts et immobiles.'),2.1,4,'buste',{bras:[60,48,70,-62,12]},{v:'face'}]],
'pa-fente-laterale-arriere':[
  [0,1.7,3.2,'pied g',{g:{t:-40,f:16}},{v:'face',z:.8}],
  [$t('Penche tout le corps vers le centre et tiens la carre extérieure.'),2.4,4,'buste',{p:17,l:-13,d:{r:-24}},{v:'face'}],
  [$t('Garde la poitrine haute.'),2.2,4,'buste',{b:36,nez:14},{v:'cote'}],
  [$t('Reviens pieds joints entre deux fentes.'),4.1,5,'pied g',{g:{l:-34}},{v:'face'}]],
'pa-cigogne-arriere':[
  [0,2.1,4,'pied g',{g:{t:-30},b:12},{v:'cote',z:.7}],
  [$t('Garde le menton haut et le buste presque droit.'),2.1,4,'buste',{b:40,nez:16},{v:'cote'}],
  [0,2.1,4,'pied d',{d:{l:30,f:-12},p:-6},{v:'face'}],
  [$t('Regarde derrière toi avant de partir, puis encore pendant que tu recules.')]],
'pa-chasse-avant':[
  [$t('Lève vraiment le pied [g], tout près de l\'autre.'),3.1,4.4,'pied g',{g:{y:-20}},{v:'dos',z:.65}],
  [$t('Tiens l\'inclinaison vers le centre jusqu\'au bout.'),5.1,6,'buste',{p:-20,l:12,g:{r:26}},{v:'dos'}],
  [$t('Replie le genou avant de repousser.'),4,5,'genou d',{h:13,b:12},{v:'cote'}],
  [0,3.1,4.4,'pied g',{g:{l:-24,y:8}},{v:'dos'}],
  [$t('Garde les hanches au-dessus du pied d\'appui.'),1,2.2,'bassin',{f:-24,b:34},{v:'cote'}]],
'pa-retournement-deux-pieds':[
  [$t('Avance le pied [d] avant de tourner.'),.6,2.4,'pied d',{d:{f:-22},g:{f:12}},{v:'cote',z:.75}],
  [0,1.2,3,'genoux',{h:15,b:-6},{v:'cote'}],
  [$t('Bloque le buste dès que tu pars en arrière.'),2.8,4,'epaules',{tour:['g',-150]}],
  [$t('Allège seulement les talons.'),2,2.9,'pieds',{g:{t:-40},d:{t:-40},h:6},{z:.7}]],
'pa-saut-demi-tour':[
  [0,1.5,2.4,'pieds',{r:-80,g:{h:-80},d:{h:-80},e:-60}],
  [$t('Prends de la hauteur, et laisse les épaules mener la rotation.'),2.7,3.8,'pieds',{r:85,e:80,g:{h:85},d:{h:85}}],
  [$t('Garde le buste droit au moment de pousser.'),1.6,2.5,'buste',{b:40,nez:18},{v:'cote'}],
  [0,3,4.3,'bassin',{f:-17,b:-24},{v:'cote'}]],
'pa-pirouette-deux-pieds':[
  [$t('Attends que la glisse s\'arrête sur la ligne de départ, puis pousse.'),2.4,3.9,'pieds',{va:[64,-40]}],
  [$t('Garde le ventre serré et les bras contre toi.'),3,3.9,'buste',{b:20,bras:[92,-24,92,-24,10]}],
  [$t('Monte sur l\'avant arrondi de la lame, talons à peine allégés.'),3,3.9,'pieds',{g:{t:16},d:{t:16},b:-6},{v:'cote',z:.65}],
  [$t('Tends la jambe en diagonale, un peu sur le côté.'),4.2,5,'pied g',{g:{l:22}},{v:'dos'}]],
'pa-chasse-arriere':[
  [$t('Lève vraiment le pied [d], tout près de l\'autre.'),2.1,3.2,'pied d',{d:{y:-20}},{v:'face',z:.65}],
  [$t('Garde tout le corps penché vers le centre.'),.4,2,'buste',{p:18,l:-12,d:{r:-24}},{v:'face'}],
  [$t('Reste sur le pied qui pousse jusqu\'au bout.'),3.2,4.2,'bassin',{l:17,h:5},{v:'face'}],
  [$t('Ramène-le tout contre l\'autre avant de le poser.'),1.4,2.6,'pied g',{g:{l:-24}},{v:'face'}],
  [$t('Relâche les épaules et garde le buste au-dessus des hanches.'),1.2,3,'buste',{p:-10,hausse:9,b:12},{v:'face'}]],
'pa-pas-de-geant':[
  [0,2.8,3.5,'pied d',{d:{t:46},h:-4},{v:'cote',z:.7}],
  [$t('Déroule le pied d\'appel jusqu\'à la pointe.'),1.6,2.3,'pied g',{g:{t:26},saut:.4},{v:'cote',z:.75}],
  [$t('Lance le genou haut devant toi.'),1.5,2.9,'pied d',{d:{y:-28,f:-16},saut:.4},{v:'cote'}],
  [$t('Garde le buste droit au-dessus de la pointe.'),2.8,3.7,'buste',{b:38,nez:14},{v:'cote'}]],
'pa-balance':[
  [$t('Attends le milieu du lobe pour passer la jambe.'),.6,2,'pied d',{d:{f:104,l:-10,y:14}},{v:'cote'}],
  [$t('Fais-la passer tout droit, près de la jambe d\'appui.'),2,3.3,'pied d',{d:{l:42,y:8}},{v:'face'}],
  [$t('Garde les hanches de niveau, bien au-dessus du pied.'),1,3.6,'bassin',{l:-20,p:-14},{v:'dos'}],
  [$t('Garde l\'inclinaison jusqu\'à la fin de la courbe.'),3.2,4.6,'buste',{p:-19,l:12,g:{r:26}},{v:'dos'}],
  [$t('Pousse avec le milieu de la lame, sur le côté.'),4.2,5,'pied g',{g:{t:-32},b:10},{v:'cote',z:.7}]],
'pa-petit-aigle':[
  [$t('Garde les jambes tendues, et travaille l\'ouverture à la balustrade.'),2.4,4,'genoux',{h:-37,b:12},{v:'face'}],
  [$t('Aligne les deux talons sur la même courbe.'),2.4,4,'pied g',{g:{f:-20,h:26}},{v:'face'}],
  [$t('Laisse le pied glisser sans appuyer, presque à plat.'),1.1,2.2,'pied g',{g:{r:34,h:46},b:16},{v:'dos',z:.8}],
  [$t('Garde les épaules au-dessus des hanches et le ventre vers le centre.'),2.4,4,'buste',{b:38,e:-26},{v:'cote'}]],
'pa-demi-flip':[
  [$t('Fais une entrée presque droite.')],
  [$t('Pique loin derrière toi, pointe vers le bas.'),2.2,2.9,'pied d',{d:{f:36,h:34}},{v:'cote'}],
  [$t('Accroche d\'abord la pointe [ge], puis pose l\'autre pied.'),4.7,5.7,'pied g',{g:{t:46}},{v:'cote',z:.7}],
  [$t('Garde la poitrine haute quand tu montes.'),3,4.3,'buste',{b:36,nez:12},{v:'cote'}],
  [$t('Tends la jambe en diagonale, et tiens les épaules.'),5.7,7,'pied g',{g:{l:24},e:-34},{v:'dos'}]],
'pa-cross-roll-avant':[
  [$t('Penche-toi dans la nouvelle courbe et pousse sur la carre extérieure.'),1.95,2.8,'pied g',{g:{r:30,l:-40,f:-6}},{v:'face',z:.8}],
  [$t('Pousse avec la lame, sous le corps, et relève la pointe à la fin.'),2,2.8,'pied g',{g:{t:-44}},{v:'cote',z:.7}],
  [$t('Étends la jambe jusqu\'au bout avant de la ramener.'),2.7,3.7,'pied g',{g:{f:40,y:-6}},{v:'cote'}]],
'pa-cafetiere':[
  [$t('Avance les épaules au-dessus du genou.'),2.6,4,'bassin',{f:-14,b:-22,g:{t:14}},{v:'cote'}],
  [$t('Ramène le poids au milieu de la lame.'),2.6,4,'bassin',{f:15,b:16,g:{t:-18}},{v:'cote'}],
  [0,2.6,4,'pied d',{d:{y:-15,t:-20}},{v:'cote',z:.75}],
  [$t('Descends jusqu\'à avoir les fesses juste au-dessus du talon.'),1.5,4,'bassin',{h:22},{v:'cote'}]],
'pa-saut-de-trois':[
  [$t('Pose le même pied que celui de l\'appel.'),2.5,3.8,'pied d',{d:{on:1,f:52,l:-10},g:{y:16,f:-44}},{v:'face'}],
  [$t('Saute d\'abord, et tourne ensuite en l\'air.'),1.3,2.2,'pied g',{r:-90,e:-60,g:{h:-90}}],
  [$t('Bloque les épaules à l\'opposé de la rotation.'),2.9,5,'epaules',{tour:['g',-190]}]],
'pa-pirouette-dehors-arriere':[
  [$t('Reste sur l\'avant arrondi de la lame, côté petit orteil.'),2.4,3.9,'pied d',{d:{t:16,r:-26},p:7},{z:.65}],
  [$t('Fais un demi-cercle complet avant le trois.')],
  [$t('Serre d\'abord la jambe, puis les bras.'),2,3.2,'buste',{bras:[20,-20,20,-20,95]}]],
'pa-fente-avant':[
  [0,2.6,4,'pied d',{d:{l:40,f:22}},{v:'dos',z:1.1}],
  [0,2.7,4,'pied d',{d:{r:74,t:-20}},{z:.7}],
  [$t('Garde le buste droit, le ventre serré et le regard devant.'),2.6,4,'buste',{b:42,nez:20}],
  [$t('Descends lentement, en retenant avec la cuisse.')]],
'pa-pas-de-valse':[
  [0,1.1,2.2,'bassin',{r:-38,e:30,p:-8},{v:'dos'}],
  [0,3,4.2,'buste',{p:24,l:6},{v:'dos'}]],
'pa-salchow':[
  [0,2.4,3.35,'pied d',{d:{H:0,t:-34}}],
  [0,2.9,3.7,'bassin',{saut:.25,h:-10,b:10,g:{t:24}},{v:'cote'}],
  [0,1.1,2.2,'bassin',{p:20,b:16},{v:'dos'}]],
'pa-boucle':[
  [0,2.2,3.3,'epaules',{e:-62}],
  [0,2.5,3.6,'bassin',{r:75,e:75}],
  [0,3.5,4.6,'pied g',{g:{l:-24,f:-24,on:1}},{v:'face'}]],
'pa-mohawk-dehors-avant':[
  [0,1.5,2.4,'pied g',{g:{f:12,l:12}},{z:.65}],
  [0,2.1,3.1,'pied g',{g:{h:62},r:40,e:40},{z:.8}]],
'pa-arabesque-pied-main':[
  [$t('Tiens le patin par le talon, pouce vers le haut, comme un verre.')],
  [0,2,4,'epaules',{bras:[150,-34,10,6,6],b:16},{v:'cote',z:1.1}],
  [0,2.4,4,'buste',{b:30,nez:30,d:{y:-34,f:-10}},{v:'cote',z:1.2}]],
'pa-trois-arriere':[
  [0,1.1,2.6,'epaules',{e:52,r:12}],
  [0,3,4,'bassin',{tour:['d',-150]}],
  [0,2.8,3.9,'buste',{p:18,b:30,l:7},{}],
  [0,2,3,'pied d',{d:{t:-26},f:8},{v:'cote',z:.65}]],
'pa-pirouette-debout-changee':[
  [0,1.1,2.8,'buste',{bras:[20,-20,20,-20,95],p:9}],
  [0,2,3,'bassin',{l:15,p:-8},{v:'dos'}],
  [0,1.4,2.4,'pieds',{g:{h:-46},d:{h:46}},{z:.65}]],
'pa-flip':[
  [0,2.3,3.2,'pied d',{d:{l:32,f:12}},{v:'dos'}],
  [0,2.4,3.4,'pied d',{d:{f:30}},{v:'cote'}],
  [0,2.9,4.3,'pied d',{saut:.2,d:{h:-70},g:{l:-16}},{z:.8}]],
'pa-lutz':[
  [0,2.2,3.3,'pied g',{p:-13,g:{r:26}},{v:'dos',z:.7}],
  [0,2.3,3.3,'pied d',{d:{l:36}},{v:'dos'}],
  [0,1.6,3.3,'buste',{b:30,nez:14},{v:'cote'}],
  [0,2.3,3.4,'pied d',{d:{f:30}},{v:'cote'}]],
'pa-double-trois-avant':[
  [0,2,3,'bassin',{r:-52,e:-10}],
  [0,1.2,3.6,'buste',{bras:[120,38,30,-40,10],b:10}]],
'pa-dedans-giletti':[
  [0,1.5,3.2,'buste',{b:48,nez:14},{v:'cote'}],
  [0,1.4,3.2,'genou g',{h:26},{v:'cote'}]],
'pa-pirouette-allongee':[
  [0,1.1,2.3,'buste',{b:-50},{v:'cote'}],
  [0,2.3,3.5,'pied g',{f:13,g:{t:-26}},{v:'cote'}],
  [0,2.5,3.6,'bassin',{r:44,d:{l:20,y:-8}},{v:'dos'}]],
'pa-double-trois-arriere':[
  [0,1.9,3,'buste',{p:17,b:28,l:-7},{}],
  [0,2.1,3.2,'bassin',{r:-44,p:8}]],
'pa-arabesque-royale':[
  [$t('Prends le patin avec la main opposée.')],
  [$t('Tiens le patin par le talon, pouce vers le haut.')],
  [0,1,2.2,'pied g',{f:16,b:22,g:{t:-26}},{v:'cote',z:1.1}]],
'pa-pirouette-assise-changee':[
  [0,2.5,3.8,'pied d',{d:{t:-34},h:6},{z:.7}],
  [0,2.6,3.8,'genoux',{g:{l:-46,f:-22}},{v:'face',z:1.05}]],
'pa-axel':[
  [0,2.3,3.1,'pied g',{g:{t:30},f:-7},{v:'cote',z:.7}],
  [0,2.4,3.5,'pied d',{d:{y:-36,f:-14},saut:.4},{v:'cote'}],
  [0,2.9,3.9,'bassin',{r:150,e:150,d:{h:150}}]],
'pa-accolade-avant':[
  [0,1,2.2,'bassin',{r:-110,e:-110,g:{h:-110}},{z:.9}],
  [0,1.1,2.2,'pied d',{d:{f:-46,l:16}}],
  [0,1.1,2.4,'epaules',{e:58}]],
'pa-accolade-arriere':[
  [0,.2,1.1,'pied d',{d:{r:26},p:-9},{v:'dos',z:.65}],
  [0,1,2,'pied d',{d:{t:-26},f:8},{v:'cote',z:.65}],
  [0,1.7,3,'bassin',{tour:['d',130]}]],
'pa-double-salchow':[
  [0,1.9,2.8,'pied d',{d:{t:-56},saut:.4},{v:'cote',z:.8}],
  [0,2.7,3.7,'buste',{bras:[88,0,88,0,8],g:{l:-30}}]],
'pa-pirouette-combinee':[
  [0,.7,1.8,'pied g',{va:[56,-34],p:7}],
  [$t('Compte quatre tours de chaque côté du changement.')]],
'pa-double-boucle-pique':[
  [0,1.7,2.6,'pied g',{g:{l:-34}},{v:'dos'}],
  [0,2.2,3,'bassin',{r:-95,e:-100}]],
'pa-pirouette-sautee':[
  [0,.2,1.8,'buste',{b:-48},{v:'cote'}],
  [0,.7,1.6,'pied g',{r:-80,e:-80,p:8}],
  [0,1.8,2.5,'pied g',{g:{y:52,f:-16}},{v:'cote'}]],
'pa-pirouette-cambree':[
  [0,1.4,2.8,'pied g',{p:12,g:{r:20},va:[36,-20]}],
  [0,2.4,3.6,'bassin',{f:-26},{v:'cote'}],
  [0,1.6,2.8,'tete',{nez:-52},{v:'cote',z:.8}]],
'pa-ina-bauer':[
  [0,1.9,3,'bassin',{l:32,p:-8},{v:'face'}],
  [0,1.9,3,'pieds',{g:{h:34},d:{h:-24}},{z:.8,el:40}],
  [0,1.9,3,'genou g',{gen:{g:-38},e:26},{v:'face'}]],
'pa-contre-rocking':[
  [0,1.8,3,'pied g',{g:{r:30},p:-14},{v:'dos',z:.75}],
  [0,.6,2.6,'pied g',{g:{r:15},p:-6},{v:'dos',z:.6}],
  [0,1.1,2,'pied g',{g:{t:20},f:-8},{v:'cote',z:.65}]],
'pa-double-boucle':[
  [0,1.2,2.3,'epaules',{e:-62}],
  [0,2.6,3.5,'buste',{bras:[88,0,88,0,8],g:{l:-30}}]],
'pa-thoren':[
  [0,2.9,4,'pied g',{g:{t:-28},f:6},{v:'cote',z:.65}],
  [0,2.9,4.2,'epaules',{e:-58,r:-16}]],
'pa-pirouette-attitude':[
  [0,2.6,3.6,'pied d',{d:{l:36,f:36}},{v:'dos'}],
  [0,2.6,3.6,'pied d',{d:{y:-36,t:50}},{v:'cote'}],
  [0,2.5,3.6,'buste',{bras:[20,-20,20,-20,95]}]],
'pa-demi-flip-ecarte':[
  [0,.4,1.4,'bassin',{r:-46,e:-46}],
  [0,1.3,2.2,'genou g',{h:20,b:-10},{v:'cote'}],
  [0,2.35,3.1,'pied d',{d:{l:-68,f:14,y:-26}},{v:'face'}]],
'pa-double-flip':[
  [0,1.1,1.9,'pied d',{d:{l:32,f:12}},{v:'dos'}],
  [0,2.7,3.5,'buste',{bras:[88,0,88,0,8],g:{l:-30}}]],
'pa-rocker':[
  [0,1.8,3,'pied g',{g:{r:30},p:-14},{v:'dos',z:.75}],
  [0,1,2,'epaules',{e:120,r:70,g:{h:70}}]],
'pa-walley':[
  [0,1.2,2.3,'pied d',{d:{r:28},p:-10},{v:'dos',z:.7}],
  [0,1.9,2.9,'bassin',{p:20,l:-10,b:12},{v:'dos'}]],
'pa-double-lutz':[
  [0,.9,1.7,'pied g',{p:-13,g:{r:26}},{v:'dos',z:.7}],
  [0,1,1.8,'pied d',{d:{l:36}},{v:'dos'}]],
'pa-choctaw':[
  [0,2.3,3.4,'pied d',{d:{r:32},p:12},{v:'dos',z:.75}],
  [0,2.3,3.6,'epaules',{e:66}]],
'pa-araignee':[
  [0,1.8,3,'buste',{b:-70,bras:[88,2,88,2,4]},{v:'cote'}],
  [0,2,3,'bassin',{f:20,b:8,bras:[24,-70,24,-70,6]},{v:'cote'}]],
'pa-grand-aigle':[
  [0,2,3,'bassin',{f:-18,b:40},{v:'cote'}],
  [$t('Ouvre à partir des hanches, jamais en forçant sur les genoux.')],
  [0,2,3,'genoux',{h:-26,b:10},{v:'face'}]],
'pa-y-avant':[
  [0,1.9,3.1,'genou g',{h:-22},{v:'face',z:1.2}],
  [0,1.9,3.1,'pied g',{g:{t:-26},f:9},{v:'cote',z:.8}],
  [$t('Assouplis d\'abord la hanche et l\'arrière de la cuisse au mur.')]],
'pa-pirouette-royale':[
  [$t('Prends le patin avec la main opposée.')],
  [0,.9,2.4,'pied g',{va:[56,-34],p:7}]],
'pa-course':[
  [0,1.9,2.9,'pied d',{d:{l:-34,f:8}},{v:'face',z:.75}],
  [0,.9,2,'pieds',{d:{l:24}},{v:'dos',z:.75}]],
'pa-pivot':[
  [0,1.7,3.2,'bassin',{l:20,b:-10},{v:'face'}],
  [0,1.4,2.6,'pieds',{g:{h:72}},{z:.8,el:40}],
  [$t('Pousse avec l\'arrière du bras et avance le talon planté.')]],
'pa-boucle-de-carre':[
  [$t('Commence par un grand cercle, puis resserre peu à peu.')],
  [0,1,2.4,'genou g',{h:16,p:-12,b:-8},{v:'face'}],
  [0,1.4,2.9,'genou g',{h:22,b:-10},{v:'cote'}]],
'pa-volte':[
  [0,1.9,2.9,'epaules',{e:52}],
  [$t('Avance sur la glace en tournant, sans rester sur place.')],
  [0,1.9,2.9,'pied g',{g:{t:-24},f:8},{v:'cote',z:.65}],
  [0,1.9,2.9,'bassin',{l:14,p:-12},{v:'face'}]],
'pa-demi-lutz':[
  [0,.6,1.7,'pied g',{p:-13,g:{r:26}},{v:'dos',z:.7}],
  [0,.6,1.5,'pied d',{d:{y:44,t:-30}},{v:'cote'}],
  [0,2.2,3.1,'buste',{bras:[-24,-10,-70,-10,90],r:-60,e:-60}]],
'pa-tour-jete':[
  [0,2.2,2.9,'genou g',{g:{f:-34,y:-4,t:-40}},{v:'cote'}],
  [0,1.2,2.3,'epaules',{e:-58}]],
'pa-saut-de-biche':[
  [0,2.4,3.1,'pied d',{d:{f:44,y:-6}},{v:'cote'}],
  [0,2.3,3.1,'pied g',{g:{y:-46,f:-14}},{v:'cote'}],
  [0,.6,1.6,'pieds',{d:{l:34}},{v:'dos'}]],
'pa-saut-ecarte':[
  [$t('Pousse avec la pointe droite seule, après avoir fermé les jambes.')],
  [$t('Étire-toi d\'abord hors glace, puis à la balustrade.')]],
'pa-biellmann':[
  [$t('Arrête si ça fait mal, et gagne la souplesse peu à peu, hors glace d\'abord.')],
  [$t('Garde la paume ouverte et le pouce vers l\'arrière.')],
  [$t('Porte des gants : la main est contre la lame.')]],
'pa-pirouette-biellmann':[
  [0,.5,1.8,'pied g',{va:[56,-34],p:7}],
  [0,2.6,3.6,'buste',{b:34,nez:34,d:{y:-26,f:-8}},{v:'cote',z:1.1}],
  [$t('Arrête si ça fait mal, et travaille d\'abord la position hors glace.')]],
'pa-echappee-de-la-mort':[
  [0,.2,1.5,'buste',{b:44},{v:'cote'}],
  [0,2.6,3.6,'buste',{b:-52},{v:'cote'}],
  [0,2.1,2.9,'pied g',{g:{y:-70,f:22}},{v:'cote'}],
  [$t('Finis d\'abord l\'appel, puis cherche la réception.')]],
'pa-salto-arriere':[
  [$t('Il faut d\'abord un geste sûr au trampoline, puis au sol, avec un entraîneur.')],
  [$t('Les premiers essais se font avec un harnais, deux aides et un casque.')],
  [$t('Une rotation qui s\'arrête en l\'air est la cause des chutes sur la tête.')],
  [$t('Pique légèrement, sans enfoncer la pointe.')]],
'pa-arabesque-avant':[
  [$t('Monte la jambe et descends le buste en même temps, comme une balance.'),1.3,2.2,'buste',{b:36,d:{y:-30,f:24}},{z:1.2}],
  [0,2.2,3,'bassin',{d:{l:34,f:8},r:30},{v:'dos',z:1.2}],
  [0,2.2,3,'pied d',{d:{f:42,y:4}},{z:1.2}],
  [0,1.6,3,'tete',{nez:55},{z:1.2}]],
'pa-croise-arriere':[
  [$t('Pousse avec le milieu de la lame, genou plié.'),1.2,2,'pied g',{g:{t:-32}},{z:.6}],
  [$t('Plie les genoux et garde la poitrine haute.'),.5,3,'buste',{b:32,h:9},{v:'cote'}],
  [$t('Garde les bras et les épaules calmes, tournés vers le cercle.'),1.4,3,'epaules',{e:-52}],
  [$t('Passe le pied au ras de la glace, lames parallèles.'),2.2,2.8,'pied g',{g:{y:20}}]],
'pa-trois-dedans-avant':[
  [$t('Tourne les épaules vers le centre, et seulement ensuite le pied.'),1.4,2.5,'epaules',{e:62}],
  [$t('Garde la jambe libre près de l\'autre pendant le demi-tour.'),2,3.2,'pied g',{g:{l:-34,y:14}}],
  [$t('Bloque les épaules dès que tu pars en arrière.'),3,4,'epaules',{tour:['d',-190]}],[0]],
'pa-pirouette-un-pied':[
  [0,2.7,3.9,'pied g',{va:[70,-45],p:6}],
  [0,2.7,3.8,'pied g',{g:{t:-24},f:5},{v:'cote',z:.65}],
  [0,2.6,3.6,'pied d',{d:{f:-46,l:4},b:8}],
  [$t('Attends que la rotation soit stable, puis serre doucement.'),1.4,2.7,'buste',{bras:[24,-16,24,-16,118]}]],
'pa-pirouette-assise':[
  [0,2.7,4,'bassin',{h:26,d:{y:10}},{v:'cote'}],
  [0,2.7,4,'bassin',{f:-15,b:-16},{v:'cote'}],
  [$t('Allonge le dos et regarde devant toi.'),2.7,4,'buste',{b:18,nez:52},{v:'cote'}],
  [$t('Passe d\'abord la jambe libre devant, puis assieds-toi.'),1.2,2.1,'bassin',{h:-27,b:18}]],
'pa-saut-de-valse':[
  [$t('Monte le genou libre et pousse vers le haut.'),1.8,3,'bassin',{saut:.25,b:14}],
  [$t('Fais passer la jambe tout droit devant toi.'),1.4,2.2,'pied d',{d:{l:36,f:-10}}],
  [$t('Reçois-toi genou plié, et descends encore après le contact.'),2.95,4,'genou d',{h:15,d:{r:-16}},{v:'cote'}],
  [$t('Monte plus haut et ramène-toi au-dessus du pied [d] pour finir la rotation.'),2.9,3.8,'pied g',{g:{on:1,f:26,l:-4},tour:['d',35]},{v:'cote'}]],
'pa-boucle-pique':[
  [$t('Décolle encore de dos, talon en premier.'),2.3,3,'bassin',{r:-75,e:-80}],
  [$t('Allonge la jambe loin derrière toi avant de piquer.'),1.7,2.5,'pied g',{g:{f:26}},{v:'cote'}],
  [$t('Pique droit derrière toi, dans l\'axe de ta trace.'),1.7,2.5,'pied g',{g:{l:26}},{v:'dos'}],
  [$t('Monte d\'abord, serre les bras ensuite.'),2.3,3.2,'epaules',{e:-46,bras:[95,8,-35,8,12]}]]
}})();

window.Erreurs=({mem,garde,app,dit,anime,monte3})=>{
const $=s=>document.querySelector(s),rad=Math.PI/180,doux=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)},RA=.4;
const maj=s=>s.replace(/^./,c=>c.toUpperCase());
/* {faute, fix, x} : le texte de l'erreur, sa correction, et de quoi la jouer */
const lit=(m,i,mir)=>{const x=(window.FAUTES[m.id]||[])[i]||[0],t=m.erreurs[i],k=(Langue.code==='fr'?/^(.*?)\u00a0: (.*)$/:/^(.*?): (.*)$/).exec(t);
  const o=x[0]?{faute:t,fix:Langue.code==='fr'?x[0].replace(/ ([:;?!])/g,'\u00a0$1'):x[0]}:k?{faute:k[1]+'.',fix:maj(k[2])}:{faute:t,fix:''};return{i,faute:dit(o.faute,mir),fix:dit(o.fix,mir),x:x[4]?x:null}};
const toutes=(m,mir)=>m.erreurs.map((_,i)=>lit(m,i,mir));
const montrables=m=>m.erreurs.map((_,i)=>i).filter(i=>((window.FAUTES[m.id]||[])[i]||[])[4]);
/* l'état du personnage avec l'erreur, au temps t */
const deforme=(m,x)=>{const[,A,B,,D]=x,base=t=>Perso.etat(m,t),ref=D.fixe&&base(0).bassin.clone();
  return t=>{const e=base(t),w=doux((t-A)/RA)*(t>B?doux(1-(t-B)/RA):1);if(!w&&!(D.tour&&t>A))return e;
    const F=[Math.sin(e.hb*rad),-Math.cos(e.hb*rad)],R=[-F[1],F[0]],mix=(a,b)=>a+(b-a)*w,b=e.bassin;
    const bouge=(o,f,l)=>{o.x+=(F[0]*f+R[0]*l)*w;o.z+=(F[1]*f+R[1]*l)*w};
    if(D.ec!==undefined){const X=(e.O.g.x+e.O.d.x)/2,Z=(e.O.g.z+e.O.d.z)/2,k=mix(1,D.ec);for(const c of['g','d']){e.O[c].x=X+(e.O[c].x-X)*k;e.O[c].z=Z+(e.O[c].z-Z)*k}}
    for(const c of['g','d']){const p=D[c],o=e.O[c];if(!p)continue;bouge(o,p.f||0,p.l||0);o.h+=(p.h||0)*w;if(p.H!==undefined){const h=e.hb+p.H,q=h+360*Math.round((o.h-h)/360);o.h=mix(o.h,q)}o.roll+=(p.r||0)*w;
      if(p.t){o.tb+=p.t*w;o.ta+=p.t*w}if(p.y)o.y=Math.max(0,o.y+p.y*w);if(p.on===1){o.y=mix(o.y,e.saut);if(w>.8&&!e.saut){o.on=true;o.ta=o.tb}else o.ta=mix(o.ta,o.tb)}if(p.on===0&&w>.15)o.on=false}
    if(D.po){const o=D.po==='m'?{x:(e.O.g.x+e.O.d.x)/2,z:(e.O.g.z+e.O.d.z)/2}:e.O[D.po];b.x=mix(b.x,o.x);b.z=mix(b.z,o.z);e.w=mix(e.w,D.po==='m'?.5:D.po==='d'?1:0)}
    if(D.p){const v=Math.tan(Math.atan(e.pen)+D.p*rad*w),l=e.l.lengthSq()>.01?e.l:new THREE.Vector3(R[0],0,R[1]);b.addScaledVector(l,(v-e.pen)*e.H);e.pen=v;e.l=l}
    bouge(b,D.f||0,D.l||0);if(D.h){e.H+=D.h*w;b.y+=D.h*w}if(D.saut!==undefined){const d=e.saut*(1-D.saut)*w;e.H-=d;b.y-=d;e.O.g.y=Math.max(0,e.O.g.y-d);e.O.d.y=Math.max(0,e.O.d.y-d);e.saut-=d}
    e.buste+=(D.b||0)*w;e.hb+=(D.r||0)*w;e.he+=(D.e||0)*w;if(D.E!==undefined)e.he=mix(e.he,e.hb+D.E);e.nez=(e.nez||0)+(D.nez||0)*w;e.hausse=(D.hausse||0)*w;if(D.gen)e.gen={g:(D.gen.g||0)*w,d:(D.gen.d||0)*w};
    if(D.bras)e.bras=e.bras.map((v,i)=>mix(v,D.bras[i]));
    let r=0,X=0,Z=0,o=null;if(D.tour){r=D.tour[1]*Math.min(1,Math.max(0,(t-A)/(B-A)));r=D.tour[1]*(D.tour[0]==='m'?w||(t>B?1:0):r/D.tour[1]);o=D.tour[0]==='m'?{x:(e.O.g.x+e.O.d.x)/2,z:(e.O.g.z+e.O.d.z)/2}:{x:e.O[D.tour[0]].x,z:e.O[D.tour[0]].z}}
    if(D.va){const k=Math.max(0,Math.min(1,(t-A)/(B-A)));X=D.va[0]*k;Z=D.va[1]*k}if(D.fixe){X=(ref.x-b.x)*w;Z=(ref.z-b.z)*w}
    if(r||X||Z){const C=Math.cos(r*rad),S=Math.sin(r*rad),q=v=>{if(o){const x=v.x-o.x,z=v.z-o.z;v.x=o.x+x*C-z*S;v.z=o.z+x*S+z*C}v.x+=X;v.z+=Z};q(e.O.g);q(e.O.d);q(b);if(e.mains)for(const c in e.mains){const n=e.mains[c],z={x:n[1],z:n[2]};q(z);n[1]=z.x;n[2]=z.z}e.O.g.h+=r;e.O.d.h+=r;e.hb+=r;e.he+=r;if(r){e.l=e.l.clone();const x=e.l.x,z=e.l.z;e.l.x=x*C-z*S;e.l.z=x*S+z*C}}
    return e}};
const faux=(m,x)=>({...m,_ca:undefined,compose:deforme(m,x)});

const camera=(m,x)=>{const c=x[5]||{},o={zoom:.8},h=c.v&&Perso.etat(m,Math.min(x[2],x[1]+RA)).hb;if(c.v)o.vue={face:180,cote:90,dos:0,gauche:-90}[c.v]-h+(c.v==='face'?-22:c.v==='dos'?20:0);if(c.el)o.el=c.el;if(c.z){o.zoom=c.z;if(c.z<1)o.mire=x[3]}return o};
/* sur la fiche */
const surFiche=(m,mir)=>`<ul class="fautes">${toutes(m,mir).map(f=>`<li><b>${f.faute}</b>${f.fix?`<span>${f.fix}</span>`:''}${f.x?`<a href="#${m.id}-erreur-${f.i+1}">${$t('Voir le geste')}</a>`:''}</li>`).join('')}</ul>`;
/* pendant une étape : les erreurs qu'on y fait */
const surEtape=(m,i,mir)=>{const l=toutes(m,mir).filter(f=>f.x&&Math.min(m.steps.length-1,Math.floor((f.x[1]+Math.min(f.x[2],f.x[1]+1))/2))===i).slice(0,2);return l.length?`<div class="evite"><b>${$t('À éviter')}</b>${l.map(f=>`<a href="#${m.id}-erreur-${f.i+1}">${f.faute}</a>`).join('')}</div>`:''};

/* écran : à gauche l'erreur, à droite le bon geste, au même instant et sous le même angle */
const ecran=(m,k)=>{const L=montrables(m),mir=mem.cote[m.id]===1,i=L.includes(k-1)?k-1:L[0],f=lit(m,i,mir),n=m.steps.length;if(!f.x)return null;
  const[,A,B,ou]=f.x,t0=Math.max(0,A-.7),t1=Math.min(n,Math.max(B,A+RA+.3)),AL=[.6,.3],rang=L.indexOf(i),lien=j=>`#${m.id}-erreur-${L[j]+1}`;let vivant=true,va=null,vb=null,t=t0,last=0,arret=0,joue=!matchMedia('(prefers-reduced-motion:reduce)').matches;if(!joue)t=(Math.min(t1,A+RA)+t1)/2;
  app.className='comparer faute';
  app.innerHTML=`<nav class="top"><a href="#${m.id}">‹ ${m.nom}</a><b>${$t('Erreur {0} sur {1}',rang+1,L.length)}</b></nav>
  <div class="duo"><div class="non"><canvas aria-label="${$t('Le mauvais geste en 3D. Glisse le doigt pour tourner autour.')}"></canvas><i class="rond"></i><p>${$t('À éviter')}</p></div><div class="oui"><canvas aria-label="${$t('Le bon geste en 3D. Glisse le doigt pour tourner autour.')}"></canvas><i class="rond"></i><p>${$t('Bon geste')}</p></div></div>
  <div class="bas"><div class="actions"><button id="jeu" class="n"></button><button id="vit" aria-label="${$t('Vitesse')}"></button><button id="virer">${$t('Tourner')}</button></div>
  <div class="dit"><p class="ou" id="ou"></p><h1>${f.faute}</h1><p class="fix">${f.fix}</p><p class="petit">${$t('Geste exagéré pour qu\'il se voie, construit à partir du texte et non filmé.')}</p></div>
  <div class="suite2">${rang?`<a class="main second" href="${lien(rang-1)}">${$t('Précédente')}</a>`:''}${rang<L.length-1?`<a class="main second" href="${lien(rang+1)}">${$t('Suivante')}</a>`:`<a class="main second" href="#${m.id}-etapes">${$t('Revoir les étapes')}</a>`}</div></div>`;
  const bout=()=>{$('#jeu').textContent=joue?$t('Pause'):$t('Lire');$('#vit').textContent=mem.lentE?$t('Plus vite'):$t('Ralentir')};bout();
  const ronds=[...app.querySelectorAll('.rond')];
  const peint=()=>{[va,vb].forEach((v,j)=>{if(!v)return;v.dessine(t);const p=v.ou(ou),r=ronds[j];r.style.transform=`translate(${p.x}px,${p.y}px)`;r.style.opacity=t>A&&1?1:0;if(p.r)r.style.setProperty('--r',p.r+'px')});
    const s=Math.min(n-1,Math.max(0,Math.ceil(t-1e-6)-1)),x=`${$t('Étape {0} sur {1} : {2}',s+1,n,dit(m.steps[s].t,mir))}`.replace(' :','\u00a0:');if($('#ou').textContent!==x)$('#ou').textContent=x};
  const cvs=app.querySelectorAll('canvas');
  const cam=j=>(a,e,z)=>{const o=j?va:vb;if(o){o.vise(a,e,z);peint()}};
  (async()=>{$('#ou').textContent=$t('Chargement des personnages…');try{await Perso.charge()}catch(e){if(vivant)$('#ou').textContent=$t('La 3D ne marche pas sur cet appareil.');return}if(!vivant)return;
    const o={leger:1,...camera(m,f.x)};vb=await monte3(cvs[1],m,mir,{...o,bouge:cam(1)});if(!vivant){vb&&vb.fin();return}va=await monte3(cvs[0],faux(m,f.x),mir,{...o,bouge:cam(0)});if(!vivant){va&&va.fin();return}
    if(!va||!vb){$('#ou').textContent=$t('La 3D ne marche pas sur cet appareil.');return}peint()})();
  anime(x=>{const dt=last?Math.min(.05,(x-last)/1000):0;last=x;if(!joue||!va||!vb)return;if(t>=t1){arret+=dt;if(arret>1.1){arret=0;t=t0;peint()}return}t=Math.min(t1,t+dt*AL[mem.lentE?1:0]);peint()});
  $('#jeu').onclick=()=>{joue=!joue;bout()};$('#vit').onclick=()=>{mem.lentE=!mem.lentE;garde();bout()};$('#virer').onclick=()=>{if(va&&vb){va.tourne();vb.tourne();peint()}};
  return{fin(){vivant=false;anime(null);va&&va.fin();vb&&vb.fin()},touche(e){if(e.key===' '&&!e.target.closest('button,a')){e.preventDefault();$('#jeu').click()}},_va(x){joue=false;t=x;peint()}}};
return{surFiche,surEtape,ecran,montrables,faux,lit,camera};
};
