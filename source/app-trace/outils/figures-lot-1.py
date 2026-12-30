"""Écrit les figures du lot 1 dans www/figures.js, entre les repères LOT 1. Fiches : fiches-artistique/fiches-lot-1.json"""
import json,os,sys
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from art import anim
FI={f['id']:f for f in json.load(open(ICI+'/../../fiches-artistique/fiches-lot-1.json'))['fiches']}
q=lambda s:json.dumps(s,ensure_ascii=False)
NOMS={'fr.wikipedia.org':'Wikipédia, liste des figures','en.wikipedia.org':'Wikipedia en anglais','theartoflivingandskating.blogspot.com':'The Art of Living and Skating','gofigureskating.com':'Go Figure Skating','adultsskatetoo.com':'Adults Skate Too','www.broadmoorworldarena.com':'Broadmoor World Arena (PDF)'}
OUT=[]
def fig(src,id,nom,cat,cotes,resume,avant,steps,an,pre=[],conf=None,cap_doute=True):
    f=FI[src];S=[]
    pied=lambda p:"{dir:%s,edge:%s,%spoids:%d,%sfait:%s}"%(q(p[0]),q(p[1]) if p[1] in('ext','int') else 'null','appui:1,' if p[1]=='change' else '',p[2],'part:%s,'%q(p[3]) if p[3] else '',q(p[4]))
    for t,d1,g,d,c,*dt in steps:S.append("    {t:%s, d1:%s,\n     g:%s,\n     d:%s,\n     corps:%s%s}"%(q(t),q(d1),pied(g),pied(d),q(c),', doute:'+q(dt[0]) if dt else ''))
    so=[[NOMS[u.split('/')[2]],u] for u in f['sources']]
    OUT.append("{\n  id:%s, nom:%s, niveau:'', cat:%s, disc:'artistique', lame:%s, en:%s,%s\n  resume:%s,\n  cotes:%s,\n  videos:%s,\n  avant:%s,\n  steps:[\n%s\n  ],\n  erreurs:%s,\n  confiance:%s,\n  sources:[REGL,...%s],\n  anim:{\n%s\n  }\n}"%(
      q(id),q(nom),q(cat),q(f['lame'].replace('Patin National','Patin national')),q(f['anglais']),' prerequis:%s,'%q(pre) if pre else '',q(resume),q(cotes),q([[nom+', tutoriel %d'%(i+1),u] for i,u in enumerate(f['videos'])]),q(avant),',\n'.join(S),q(f['erreurs']),
      q((conf or f['fiabilite'])+" Les angles et les distances du personnage sont estimés."),q(so),an))
Z=lambda n:[[0,0],[n,0]]
# ---------------------------------------------------------------- fente avant
fig('fente-avant','pa-fente-avant','Fente avant','Attitudes',['Appui pied gauche','Appui pied droit'],
 "Glisser très bas sur une jambe pliée, l'autre jambe tendue loin derrière.",
 "Tiens d'abord 3 secondes sur un pied, et sais glisser accroupi sur deux pieds.",
 [("Prends un peu d'élan","Glisse tout droit sur les deux pieds.",("Vers l’avant",None,2,None,"À plat, sous la hanche."),("Vers l’avant",None,2,None,"À côté, prêt à partir derrière."),"Buste droit, bras sur les côtés."),
  ("Passe sur le pied [g]","Mets tout le poids sur le pied [g] et tends la jambe [d] derrière toi.",("Vers l’avant",None,3,"milieu","Porte tout le poids, genou souple."),("Se tend derrière",None,0,None,"Juste au-dessus de la glace, pointe tournée vers l'extérieur."),"Buste droit et gainé."),
  ("Descends","Plie le genou [g] en contrôlant. L'intérieur de la bottine [de] se pose et traîne.",("Vers l’avant",None,3,"milieu","Le genou reste au-dessus du pied."),("Traîne sur la bottine",None,0,None,"Couché sur le côté : la lame ne touche pas la glace."),"Reste droit, comme si tu t'asseyais. Bras à hauteur d'épaules."),
  ("Tiens la fente","Garde la position, regard devant.",("Vers l’avant",None,3,"milieu","Cuisse proche de l'horizontale."),("Traîne loin derrière",None,0,None,"Jambe tendue, dans l'axe, bottine sur le côté."),"Dos droit, bras ouverts pour l'équilibre."),
  ("Remonte","Décolle la jambe [de] depuis la hanche, pousse dans le genou [g] et ramène le pied à côté.",("Vers l’avant",None,3,"milieu","Le genou se tend peu à peu."),("Se décolle et revient",None,0,None,"Quitte la glace d'abord, puis revient à côté."),"Penche-toi à peine le temps de remonter, puis redresse-toi.")],
 anim(5,Z(5),[[0,52],[5,40]],Z(5),
  [[0,88,8,.5,0,0,10],[.6,86,8,.5,0,0,9],[1.1,86,8,0,0,-2,0],[1.9,82,8,0,0,-4,0],[2.9,56,3,0,0,-34,0],[4,55,3,0,0,-35,0],[4.5,72,14,0,0,-16,0],[5,87,8,.1,0,0,8]],
  {'g':{'att':[[0,1],[5,1]],'cap':Z(5),'libre':[[0,0,-8,0]]},'d':{'libre':[[0,0,9,0],[.7,0,9,0],[1.2,-26,9,20],[1.9,-72,8,50],[2.4,-84,8,72],[3,-90,8,82],[4,-90,8,82],[4.4,-78,8,60],[4.8,-14,13,12],[5,0,13,0]]}},
  [[0,85,-8,85,-8,8],[2,88,-2,88,-2,6],[3,90,2,90,2,5],[4,90,2,90,2,5],[5,85,-8,85,-8,8]],Z(5),
  {'g':[[0,5]],'d':[[0,.8]]},{'g':0,'d':[[0,0],[.9,3],[1.4,10],[2,10],[2.6,5],[4,5],[4.5,14],[5,3]]},100,
  tangage={'d':[[0,0],[1,-6],[2,-14],[2.6,0],[4,0],[4.5,-12],[5,0]]},roulis={'d':[[0,0],[1.6,0],[2.7,-74],[4,-74],[4.5,0]]}))
# ---------------------------------------------------------------- arabesque avant
fig('arabesque-avant','pa-arabesque-avant','Arabesque avant','Attitudes',['Appui pied gauche','Appui pied droit'],
 "Glisser sur un pied, buste presque à l'horizontale, l'autre jambe tendue derrière à hauteur de hanche.",
 "Tiens une carre dehors avant au moins 3 secondes. Apprends d'abord en ligne droite, puis en courbe.",
 [("Glisse sur le pied [g]","Pars sur une grande courbe vers la [ge], jambe [d] tendue derrière.",("Vers l’avant","ext",3,"milieu","Genou souple, carre extérieure (dehors)."),("Tendu derrière",None,0,None,"Bas, pointe tournée vers l'extérieur."),"Dos droit, omoplates serrées, bras sur les côtés."),
  ("Bascule depuis les hanches","La jambe [de] monte d'abord derrière toi, puis le buste descend pour l'équilibrer.",("Vers l’avant","ext",3,"talon","Appuie vers l'arrière de la lame, pas sur la pointe."),("Monte derrière",None,0,None,"Presque à l'horizontale quand le buste n'est encore qu'à mi-chemin."),"Garde le dos tenu et la tête haute."),
  ("Tiens 3 secondes","Buste presque parallèle à la glace, poitrine un peu relevée, genou et pied [d] au moins à hauteur de hanche.",("Vers l’avant","ext",3,"talon","Jambe tendue."),("À hauteur de hanche",None,0,None,"Jambe tendue, au-dessus de ta trace."),"Hanches face à la glace, dos un peu cambré, regard devant. Bras sur les côtés, un peu plus bas que les épaules."),
  ("Reviens","Redresse le buste pendant que la jambe [de] redescend.",("Vers l’avant","ext",3,"milieu","Garde la courbe, genou souple."),("Redescend",None,0,None,"Descend en contrôlant et revient à côté."),"Buste et jambe bougent ensemble.")],
 anim(4,[[0,0],[1,-10],[2,-26],[3,-52],[4,-70]],[[0,62],[4,58]],[[0,0],[1,-10],[2,-26],[3,-52],[4,-70]],
  [[0,88,10,0,5,-3,0],[1,90,14,0,5,-3,0],[1.5,96,26,0,5,-1,0],[2,103,46,0,4,0,0],[2.45,104,71,0,4,0,0],[3,104,71,0,4,0,0],[3.5,98,42,0,5,-1,0],[4,89,10,0,5,-2,0]],
  {'g':{'att':[[0,1],[4,1]],'cap':[[0,0],[1,-10],[2,-26],[3,-52],[4,-70]],'libre':[[0,0,0,0]]},'d':{'libre':[[0,-76,9,28],[1,-80,9,26],[1.45,-94,8,22],[1.95,-108,7,14],[3,-108,7,14],[3.5,-92,8,22],[3.8,-34,14,14],[4,-8,17,8]]}},
  [[0,84,-12,84,-12,6],[2,88,-8,88,-8,4],[3,88,-8,88,-8,4],[4,84,-12,84,-12,6]],[[0,0],[1,-10],[2,-26],[3,-52],[4,-70]],
  {'g':[[0,4]],'d':[]},{'g':0,'d':[[0,12],[1,22],[1.45,64],[1.95,98],[2.4,106],[3,106],[3.5,62],[4,9]]},100,
  tangage={'d':[[0,-10],[1,-20],[1.45,-54],[1.95,-80],[3,-80],[3.5,-52],[4,0]]}) )
# ---------------------------------------------------------------- croisé arrière
CA=[[0,0],[5,-85]]
fig('croise-arriere','pa-croise-arriere','Croisé arrière','Pas et virages',['Centre à ta droite','Centre à ta gauche'],
 "En reculant sur un cercle, un pied passe devant l'autre pour prendre de la vitesse.",
 "Sache faire le croisé avant et glisser en arrière sur un pied.",
 [("Installe-toi sur le cercle","Recule sur un cercle, genoux pliés. Le centre est à ta [de].",("Vers l’arrière","int",1,"milieu","À côté, côté extérieur du cercle."),("Vers l’arrière","ext",3,"milieu","Porte le poids, côté centre."),"Tout le corps penche vers le centre, sans plier la taille. Regarde derrière, par-dessus l'épaule [de]. Bras [g] devant, bras [d] derrière."),
  ("Pousse avec le pied [g]","Écarte le pied [g] vers l'extérieur du cercle sans quitter la glace.",("Vers l’extérieur","int",1,"milieu","Pousse avec toute la lame, pas avec la pointe."),("Vers l’arrière","ext",3,"milieu","Garde le genou plié et la courbe."),"Le buste ne bouge pas."),
  ("Croise le pied [g] devant","Ramène le pied [g] au ras de la glace et passe-le devant la pointe du pied [d], vers le centre.",("Se croise devant","int",1,None,"Son talon passe devant la pointe de l'autre pied, puis il prend le poids."),("Vers l’arrière","ext",3,"milieu","Continue dessous, genou plié."),"Hanches basses et bras immobiles.","Les sources ne sont pas d'accord : une vidéo lève un peu le pied, d'autres le gardent sur la glace."),
  ("Pousse par-dessous","Le poids est sur le pied [g]. Le pied [d] pousse sous toi, vers l'extérieur du cercle.",("Vers l’arrière","int",3,"milieu","Porte tout le poids, genou plié."),("Vers l’extérieur","ext",1,"milieu","Pousse sous le corps jusqu'à allonger la jambe."),"Garde l'inclinaison vers le centre."),
  ("Ramène le pied [d]","Ramène le pied [d] à l'intérieur du cercle, à côté de l'autre, et recommence.",("Vers l’arrière","int",2,"milieu","Glisse en attendant le changement d'appui."),("Revient à côté","ext",1,None,"Près de la glace, puis il se repose et reprend le poids."),"Tu es revenu à la position de départ.")],
 anim(5,[[0,180],[5,95]],[[0,46],[5,46]],CA,
  [[0,80,20,.8,-9,0,0],[1,78,22,.85,-10,0,0],[2,76,22,.95,-10,0,0],[2.8,77,22,.8,-10,2,1],[3.3,77,22,.2,-10,4,2],[4,78,22,.05,-10,4,2],[4.6,80,21,.3,-9,2,0],[5,80,20,.8,-9,0,0]],
  {'g':{'libre':[[0,0,-14,0],[1,2,-22,-4],[1.7,6,-44,-12],[2.1,22,-38,-10],[2.5,35,-10,-4],[2.85,34,10,0],[3.3,27,10,0],[4,20,4,0],[4.6,10,-8,0],[5,0,-14,0]]},
   'd':{'libre':[[0,-2,10,0],[1,-2,8,0],[2,-6,6,0],[2.85,-14,-2,0],[3.3,-28,-12,4],[3.8,-42,-26,10],[4.1,-44,-22,8],[4.5,-30,8,4],[4.8,-10,14,0],[5,-2,10,0]]}},
  [[0,50,-14,110,-14,10],[5,50,-14,110,-14,10]],[[0,22],[5,-63]],
  {'g':[[0,1.8],[2.85,5]],'d':[[0,3.85],[4.8,5]]},{'g':4,'d':5},200))
# ---------------------------------------------------------------- trois dedans avant
fig('trois-dedans-avant','pa-trois-dedans-avant','Trois dedans avant','Pas et virages',['Sur le pied droit','Sur le pied gauche'],
 "Passer d'avant en arrière sur un seul pied, de la carre dedans à la carre dehors.",
 "Sache faire le trois dehors avant, et tenir une carre dehors arrière.",
 [("Pousse sur le pied [d]","Glisse sur une courbe vers la [ge], genou plié.",("Tendu derrière",None,0,None,"Au ras de la glace, au-dessus de la trace."),("Vers l’avant","int",3,"milieu","Porte tout le poids, carre intérieure (dedans)."),"Buste droit. Bras [d] devant, bras [g] derrière."),
  ("Tourne les épaules vers le centre","Les épaules tournent vers le centre du cercle avant le bassin.",("Se rapproche",None,0,None,"Reste derrière, près du pied d'appui."),("Vers l’avant","int",3,"milieu","Garde la carre, le pied ne tourne pas encore."),"Le bras [d] vient pointer vers le centre."),
  ("Retourne le pied","En haut de la courbe, le genou se tend, le talon s'allège et le pied fait demi-tour.",("Suit la hanche",None,0,None,"Presque contre l'autre, il tourne avec toi sans balancer."),("Pivote d’un demi-tour","change",3,"avant","Carre dedans avant, puis dehors arrière."),"Reste droit au-dessus du pied, bras ouverts sur les côtés."),
  ("Bloque la sortie","Replie le genou et arrête la rotation avec les épaules.",("Tendu derrière",None,0,None,"Se tend dans le sens de la glisse, entre cheville et genou."),("Vers l’arrière","ext",3,"milieu","Tiens la courbe en arrière."),"Bras [g] devant, bras [d] derrière : les épaules reviennent à l'opposé de la rotation.")],
 anim(4,[[0,0],[1,-20],[2,-42],[3,-62],[4,-92]],[[0,68],[2,60],[2.5,46],[3,52],[4,54]],[[0,-4],[1,-20],[2,-56],[2.5,-128],[3,-206],[4,-242]],
  [[0,82,14,1,9,-3,0],[1,79,14,1,10,-3,0],[2,80,11,1,8,-1,0],[2.5,93,7,1,0,0,0],[3,81,12,1,-8,-2,0],[4,80,14,1,-9,-3,0]],
  {'d':{'att':[[0,1],[4,1]],'cap':[[0,0],[1,-20],[2,-42],[2.22,-56],[2.5,-140],[2.8,-228],[3,-242],[4,-272]],'av':[[0,0],[2,0],[2.25,-7],[2.75,-7],[3.05,0]],'libre':[[0,0,0,0]]},
   'g':{'libre':[[0,-64,-9,-26],[1,-40,-9,-24],[1.8,-16,-12,-14],[2.5,-15,-18,-10],[2.8,-18,-18,-12],[3,-22,-16,-14],[3.6,-66,-9,-22],[4,-74,-8,-22]]}},
  [[0,105,-10,30,-8,10],[1,100,-10,35,-8,10],[2,88,-8,30,-6,10],[2.5,84,-6,84,-6,8],[3,55,-8,90,-8,10],[4,35,-8,100,-8,10]],[[0,0],[1,-28],[2,-92],[2.5,-140],[3,-186],[4,-216]],
  {'d':[[0,4]],'g':[]},{'d':0,'g':[[0,6],[1,6],[2,7],[3,9],[3.6,18],[4,21]]},35,tangage={'g':[[0,-14],[1.5,-6],[3,-6],[4,-16]]}),pre=['pa-trois-dehors-avant'])
# ---------------------------------------------------------------- pirouette debout sur un pied
PS=[[0,0],[1,-60],[2,-180],[2.4,-205],[3.9,-205]]
fig('pirouette-un-pied','pa-pirouette-un-pied','Pirouette debout sur un pied','Pirouettes',['Tourne à gauche','Tourne à droite'],
 "Entrer sur une courbe qui se resserre, puis tourner sur place sur un seul pied.",
 "Sache faire la pirouette sur deux pieds et le trois dehors avant.",
 [("Entre sur une courbe serrée","Glisse sur le pied [g], genou bien plié, sur une courbe vers la [ge].",("Vers l’avant","ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Tendu derrière",None,0,None,"Au-dessus de la glace."),"Tout le corps penche vers le centre. Bras [g] devant, bras [d] derrière."),
  ("Tiens la courbe","Plie encore le genou et attends que ta pointe regarde le point de départ.",("Vers l’avant","ext",3,"milieu","La courbe se resserre."),("Reste derrière",None,0,None,"Attend : ne le lance pas trop tôt."),"Les épaules attendent aussi."),
  ("Accroche la rotation","Fais un petit trois. La jambe [de] tourne en large arc par le côté.",("Petit trois, puis tourne sur place","change",3,"avant","Carre dehors, puis dedans arrière."),("Grand arc par le côté",None,0,None,"Jambe presque tendue, à peu près à hauteur de genou."),"Redresse-toi au-dessus du pied [g], bras ouverts sur les côtés."),
  ("Tourne","Monte le genou [d] devant, puis ramène les bras une fois centré.",("Tourne sur place","int",3,"avant","Sur l'avant arrondi de la lame. La pointe frôle la glace sans s'y planter."),("Genou levé devant",None,0,None,"Genou presque à hauteur de hanche, pied près du genou [g]."),"Buste vertical, bras sur la poitrine. Vise 2 tours."),
  ("Sors","Pose le pied [d] en arrière et ouvre les bras.",("Pousse, puis se tend derrière",None,0,None,"Quitte la glace et s'allonge."),("Vers l’arrière","ext",3,"milieu","Genou plié, longue courbe."),"Dos tenu, bras sur les côtés.")],
 anim(5,PS+[[3.95,-985],[5,-1080]],[[0,86],[1,82],[1.9,66],[2.4,8],[2.6,0],[3.95,0],[4.3,46],[5,58]],[[0,0],[1,-58],[2,-176],[2.5,-300],[3,-470],[3.9,-1150],[4.3,-1185],[5,-1258]],
  [[0,78,16,0,10,-3,0],[1,75,16,0,11,-3,0],[2,74,12,0,9,-2,0],[2.6,94,5,0,0,0,0],[3,103,2,0,0,0,0],[3.8,102,2,0,0,0,0],[4.1,88,8,.6,0,0,8],[4.4,78,13,1,-7,-3,0],[5,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,1],[3.95,1],[4.25,0]],'cap':[[0,0],[1,-60],[2,-180],[2.5,-320],[3,-490],[3.9,-1160],[4.2,-1180]],'av':[[0,0],[2,0],[2.4,-5],[3.95,-5]],'libre':[[0,0,-8,0],[3.95,0,-8,0],[4.2,-16,-14,-6],[4.45,-50,-11,-20],[5,-70,-9,-22]]},
   'd':{'att':[[0,0],[3.85,0],[4.05,1]],'cap':[[0,-1165],[4,-1165],[5,-1260]],'libre':[[0,-64,9,24],[1,-68,10,24],[2,-64,14,26],[2.35,-24,66,30],[2.65,26,68,20],[3,30,26,10],[3.3,22,9,10],[3.6,22,9,10],[3.85,4,17,2],[4,0,16,0]],'lat':[[0,16],[4.1,16],[4.7,0]]}},
  [[0,25,-8,105,-10,10],[1,25,-8,105,-10,10],[2,30,-8,105,-8,10],[2.6,86,-2,70,-2,8],[3,80,-4,70,-4,14],[3.4,20,-20,20,-20,95],[3.75,20,-20,20,-20,95],[4.3,80,-4,80,-4,12],[5,86,-2,86,-2,6]],
  [[0,-4],[1,-62],[2,-172],[2.5,-310],[3,-476],[3.9,-1155],[4.3,-1180],[5,-1250]],
  {'g':[[0,4]],'d':[[4.05,5]]},{'g':[[0,0],[4,0],[4.5,12],[5,18]],'d':[[0,14],[2,16],[2.4,38],[2.7,46],[3,48],[3.3,46],[3.6,44],[3.9,6]]},35,
  tangage={'d':[[0,-14],[2,-14],[2.6,-8],[3.2,-30],[3.6,-30],[4,0]],'g':[[0,0],[4.1,0],[5,-16]]}),pre=['pa-pirouette-deux-pieds','pa-trois-dehors-avant'])
# ---------------------------------------------------------------- pirouette assise
fig('pirouette-assise','pa-pirouette-assise','Pirouette assise','Pirouettes',['Tourne à gauche','Tourne à droite'],
 "Tourner sur un pied, très bas, l'autre jambe tendue devant.",
 "Sache faire la pirouette debout sur un pied. Le canon avant aide à trouver la position. L'effort est important pour le genou.",
 [("Entre sur une courbe serrée","Glisse sur le pied [g], genou déjà bien plié, sur une courbe qui se resserre vers la [ge].",("Vers l’avant","ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Tendu derrière",None,0,None,"Au-dessus de la glace."),"Tout le corps penche vers le centre. Bras [g] devant, bras [d] derrière."),
  ("Lance la jambe [de]","Fais un petit trois. La jambe [de] tourne par le côté jusque devant.",("Petit trois, puis tourne sur place","change",3,"avant","Carre dehors, puis dedans arrière."),("Tourne jusque devant",None,0,None,"Jambe tendue, à peu près à hauteur de hanche."),"Le bras [d] avance en même temps que la jambe [de]."),
  ("Assieds-toi","Une fois la jambe devant, descends : hanches vers le bas et l'arrière.",("Tourne sur place","int",3,"avant","Genou au-dessus de la pointe, cheville très pliée."),("Tendu devant",None,0,None,"Descend avec toi."),"Buste penché au-dessus du genou, dos tenu, bras devant."),
  ("Tiens la position","Reste en bas, cuisse [ge] à l'horizontale ou plus bas.",("Tourne sur place","int",3,"avant","Reste sur l'avant arrondi de la lame."),("Tendu devant, bas",None,0,None,"Talon juste au-dessus de la glace, pied un peu ouvert."),"Ventre vers la cuisse. Vise 3 tours assis."),
  ("Remonte et sors","Remonte en tournant, puis pose le pied [d] en arrière.",("Se tend derrière",None,0,None,"Quitte la glace après la remontée."),("Vers l’arrière","ext",3,"milieu","Se pose et prend le poids, longue courbe."),"Bras serrés, puis ouverts sur les côtés.")],
 anim(5,[[0,0],[.5,-70],[1,-178],[1.4,-205],[4.4,-205],[4.45,-1450],[5,-1520]],[[0,118],[.9,100],[1.35,8],[1.55,0],[4.4,0],[4.65,50],[5,70]],[[0,0],[.5,-68],[1,-176],[1.5,-290],[2,-420],[3,-740],[4,-1430],[4.4,-1610],[5,-1690]],
  [[0,76,16,0,10,-4,0],[1,72,14,0,10,-4,0],[1.6,82,18,0,0,-8,0],[2,82,24,0,0,-10,0],[2.7,49,50,0,0,-28,0],[4,48,52,0,0,-28,0],[4.35,90,8,0,0,-2,6],[4.6,80,12,1,-5,-3,0],[5,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,1],[4.4,1],[4.6,0]],'cap':[[0,0],[.5,-70],[1,-178],[1.5,-300],[2,-430],[3,-750],[4,-1440],[4.4,-1612]],'av':[[0,0],[1,0],[1.4,-5],[4.4,-5]],'libre':[[0,0,-8,0],[4.4,0,-8,0],[4.6,-14,-14,-6],[4.8,-46,-11,-20],[5,-66,-9,-22]]},
   'd':{'att':[[0,0],[4.25,0],[4.45,1]],'cap':[[0,-1630],[4.45,-1630],[5,-1700]],'libre':[[0,-64,9,24],[.9,-68,12,26],[1.25,-26,68,40],[1.55,44,72,24],[2,88,16,10],[2.7,84,12,14],[4,84,12,14],[4.2,30,18,4],[4.35,2,17,0]],'lat':[[0,16],[4.45,16],[4.9,0]]}},
  [[0,25,-8,105,-10,10],[1,30,-8,100,-8,10],[1.6,40,-6,40,-6,8],[2,12,-6,12,-6,8],[2.7,8,-14,8,-14,8],[4,8,-14,8,-14,8],[4.3,20,-18,20,-18,80],[4.7,84,-2,84,-2,8],[5,86,-2,86,-2,6]],
  [[0,-4],[.5,-72],[1,-174],[1.5,-290],[2,-420],[3,-740],[4,-1430],[4.4,-1610],[5,-1682]],
  {'g':[[0,4.4]],'d':[[4.45,5]]},{'g':[[0,0],[4.4,0],[5,18]],'d':[[0,14],[.9,18],[1.25,38],[1.6,50],[2,56],[2.7,26],[4,22],[4.2,20],[4.45,3]]},35,
  tangage={'d':[[0,-14],[1,-12],[1.6,30],[2,40],[2.7,24],[4,24],[4.3,0]],'g':[[0,0],[4.5,0],[5,-16]]}),pre=['pa-pirouette-un-pied'])
# ---------------------------------------------------------------- saut de valse
fig('saut-de-valse','pa-saut-de-valse','Saut de valse','Sauts',['Tourne à gauche','Tourne à droite'],
 "Partir en avant, faire un demi-tour en l'air et se recevoir en arrière sur l'autre pied.",
 "Sache faire un demi-tour sauté sur deux pieds et tenir une carre dehors arrière.",
 [("Glisse sur le pied [g]","Glisse sur une courbe vers la [ge], genou plié.",("Vers l’avant","ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Tendu derrière",None,0,None,"Prêt à passer devant."),"Buste droit, les deux bras tirés derrière les hanches."),
  ("Lance la jambe [de]","La jambe [de] passe près de l'autre et monte devant pendant que le genou [g] se tend.",("Déroule jusqu’à la pointe","ext",3,"avant","Pousse vers le haut. Ce n'est pas un saut piqué."),("Passe et monte devant",None,0,None,"Tout droit, pas par le côté."),"Les bras montent devant, pas plus haut que les épaules.","Une source dit de ne pas utiliser la pointe, deux autres disent que la lame déroule sur elle en quittant la glace."),
  ("Vole","Monte, et laisse le corps faire un demi-tour vers la [ge].",("En l’air",None,0,None,"Reste derrière la direction du saut."),("En l’air",None,0,None,"Devient la jambe de réception."),"Buste vertical, tête haute, bras devant, près du corps."),
  ("Reçois sur le pied [d]","Pose la pointe, puis toute la lame, et plie le genou.",("Se tend derrière",None,0,None,"Part derrière toi."),("Vers l’arrière","ext",3,"milieu","Pointe d'abord, puis la lame. Genou plié."),"Ouvre les bras sur les côtés, dos tenu."),
  ("Tiens la réception","Reste sur la courbe, sans bouger.",("Tendu derrière",None,0,None,"Loin, légèrement sur le côté."),("Vers l’arrière","ext",3,"milieu","Longue courbe, genou plié."),"Buste droit, regard loin.")],
 anim(5,[[0,0],[1,-20],[2,-36],[3,-42],[4,-62],[5,-88]],[[0,70],[2,66],[3,62],[4,56],[5,46]],[[0,-2],[1,-18],[2,-36],[2.4,-82],[2.8,-170],[3.1,-206],[4,-228],[5,-256]],
  [[0,80,14,0,7,-3,0],[1,74,16,0,7,-3,0],[1.6,76,12,0,5,-3,0],[2,103,4,0,0,1,0],[2.5,100,3,.5,0,0,0],[2.95,94,5,1,0,0,0],[3.3,74,16,1,-6,-4,0],[4,78,14,1,-8,-3,0],[5,80,14,1,-8,-3,0]],
  {'g':{'att':[[0,1],[2,1],[2.3,0]],'cap':[[0,0],[1,-20],[2,-40],[2.3,-60]],'libre':[[0,-10,-9,0],[2,-10,-9,0],[2.3,-22,-12,-14],[2.6,-4,-26,-14],[2.9,14,-22,-6],[3.2,0,-16,-10],[3.6,-38,-10,-20],[4,-77,-10,-24],[5,-77,-12,-24]]},
   'd':{'att':[[0,0],[2.75,0],[2.98,1]],'cap':[[0,-222],[3,-222],[4,-242],[5,-268]],'libre':[[0,-64,9,24],[1,-68,9,24],[1.45,-14,17,8],[1.75,26,14,2],[2,46,9,0],[2.3,34,12,2],[2.6,8,10,4],[2.98,0,8,0]]}},
  [[0,120,-32,120,-32,8],[1,128,-34,128,-34,8],[1.6,60,-30,60,-30,12],[2,20,-6,20,-6,18],[2.5,18,-10,18,-10,55],[3,40,-8,40,-8,40],[3.4,82,-3,82,-3,10],[5,86,-2,86,-2,6]],
  [[0,-2],[1,-18],[2,-38],[2.4,-86],[2.8,-172],[3.1,-204],[4,-222],[5,-248]],
  {'g':[[0,2]],'d':[[2.98,5]]},{'g':[[0,0],[2,2],[2.4,12],[2.9,20],[3.4,16],[4,18],[5,18]],'d':[[0,14],[1,14],[1.45,9],[1.75,24],[2,40],[2.3,34],[2.6,10],[3,2]]},60,
  saut=[[0,0],[2,0],[2.48,26],[2.98,0],[5,0]],tangage={'g':[[0,0],[1.75,0],[2,-24],[2.3,-30],[3.2,-18],[5,-16]],'d':[[0,-14],[1.4,-4],[2,8],[2.5,-16],[2.95,-20],[3.15,0],[5,0]]}),pre=['pa-saut-demi-tour'])
# ---------------------------------------------------------------- boucle piqué
fig('boucle-piquee','pa-boucle-pique','Boucle piqué','Sauts',['Tourne à gauche','Tourne à droite'],
 "Reculer sur un pied, piquer la pointe de l'autre derrière soi et faire un tour en l'air.",
 "Sache faire le trois dedans avant et le saut de valse, réception tenue.",
 [("Fais un trois dedans","Sur le pied [d], passe d'avant en arrière et bloque les épaules à la sortie.",("Reste derrière",None,0,None,"Près de la trace, sans balancer."),("Avant, puis arrière","change",3,"milieu","Carre dedans avant, puis dehors arrière."),"À la sortie : bras [g] devant, bras [d] derrière."),
  ("Recule et allonge la jambe [ge]","Glisse en arrière, genou [d] plié, et tends la jambe [ge] loin derrière.",("Tendu loin derrière",None,0,None,"Juste au-dessus de la glace, dans l'axe de sa hanche."),("Vers l’arrière","ext",3,"milieu","Porte tout le poids."),"Buste droit, au-dessus du pied [d]."),
  ("Pique et tire le pied [d]","Plante la pointe [ge] loin derrière. Le pied [d] recule vers elle, talon d'abord.",("Pique la pointe",None,1,"avant","Reste fixe : tu montes dessus."),("Recule vers la pointe","ext",2,"milieu","Talon en premier. Ne te tourne pas vers l'avant avant de décoller."),"Dos tenu, les bras se rapprochent de la poitrine.","Le corps commence à tourner sur la glace. L'angle exact est déduit."),
  ("Vole","Monte et tourne vers la [ge], jambes proches.",("En l’air",None,0,None,"Près de l'autre."),("En l’air",None,0,None,"Prêt pour la réception."),"Buste vertical, bras serrés devant la poitrine.","Les entraîneurs ne placent pas tous la jambe libre au même endroit."),
  ("Reçois sur le pied [d]","Pose la pointe, puis la lame, genou plié, et tiens la courbe.",("Se tend derrière",None,0,None,"S'allonge et stabilise."),("Vers l’arrière","ext",3,"milieu","Pointe d'abord, puis la lame."),"Dos tenu, bras ouverts sur les côtés.")],
 anim(5,[[0,0],[.5,-24],[1,-40],[2,-58],[3,-66],[4,-72],[5,-98]],[[0,92],[1,72],[2,72],[2.4,84],[2.9,46],[3,44],[4,48],[5,50]],[[0,-6],[.35,-30],[.6,-110],[1,-204],[2,-226],[2.4,-240],[2.95,-318],[3.5,-450],[3.95,-560],[4.3,-582],[5,-612]],
  [[0,80,13,1,8,-3,0],[.35,82,11,1,5,-1,0],[.6,92,7,1,0,0,0],[1,80,13,1,-7,-2,0],[2,76,14,1,-7,-3,0],[2.3,72,16,.9,-4,-6,0],[2.7,84,10,.4,0,0,0],[2.95,103,3,.2,0,0,0],[3.5,102,2,.6,0,0,0],[3.95,94,5,1,0,0,0],[4.3,74,16,1,-6,-4,0],[5,79,14,1,-8,-3,0]],
  {'d':{'att':[[0,1],[2.72,1],[2.95,0],[3.7,0],[3.95,1]],'cap':[[0,0],[.35,-22],[.6,-120],[.85,-212],[1,-220],[2,-238],[2.4,-244],[2.75,-268],[2.9,-300],[3.9,-574],[4,-576],[5,-638]],'av':[[0,0],[.3,0],[.45,-7],[.75,-7],[.95,0]],'libre':[[0,0,8,0],[3,2,9,0],[3.6,0,8,0],[4,0,8,0]]},
   'g':{'libre':[[0,-40,-9,-24],[.4,-16,-12,-14],[.8,-16,-12,-14],[1.3,-70,-9,-20],[2,-70,-9,-14],[2.3,-77,-9,-8],[2.95,4,-9,0],[3.3,8,-9,0],[3.8,10,-10,0],[4.15,-6,-14,-10],[4.5,-62,-10,-20],[5,-77,-10,-24]],'plante':(2.28,2.95,13)}},
  [[0,100,-10,35,-8,10],[.6,70,-8,50,-8,12],[1,40,-8,96,-8,10],[2,35,-8,100,-8,10],[2.5,40,-14,60,-14,25],[2.95,22,-14,22,-14,80],[3.5,18,-16,18,-16,100],[3.9,30,-12,30,-12,70],[4.3,82,-3,82,-3,10],[5,86,-2,86,-2,6]],
  [[0,-10],[.35,-60],[.6,-122],[1,-186],[2,-210],[2.4,-232],[2.95,-318],[3.5,-452],[3.95,-558],[4.3,-578],[5,-604]],
  {'d':[[0,2.75],[3.96,5]],'g':[[2.28,2.95]]},{'d':[[0,0],[2.8,2],[3.3,5],[3.9,2]],'g':[[0,14],[.5,9],[1,10],[2,9],[2.95,4],[3.4,8],[4,14],[4.5,17],[5,18]]},60,
  saut=[[0,0],[2.95,0],[3.45,32],[3.96,0],[5,0]],pointe={'g':[[2.28,2.95]]},
  tangage={'g':[[0,-10],[1.6,-14],[2.2,-34],[2.6,-38],[2.95,-52],[3.2,-34],[4,-18],[5,-16]],'d':[[0,0],[2.8,-8],[3.2,-28],[3.9,-24],[4.15,0],[5,0]]}),pre=['pa-trois-dedans-avant','pa-saut-de-valse'])
p=ICI+'/../www/figures.js';s=open(p).read();A='/* LOT 1 : écrit par outils/figures-lot-1.py */\n';B='/* fin LOT 1 */\n'
if A not in s:s=s.replace('})();\n',A+B+'})();\n')
i=s.index(A);j=s.index(B)
open(p,'w').write(s[:i]+A+'window.MOVES.push(\n'+',\n'.join(OUT)+'\n);\n'+s[j:])
print(len(OUT),'figures',os.path.getsize(p))
