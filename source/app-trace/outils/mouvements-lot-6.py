"""Écrit les sauts freestyle (fiches du lot 6) dans www/moves.js."""
import os,sys,json
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from pas import poses,Lot,STD
R=ICI+'/../../fiches-mouvements/'
F=Lot([R+'lots/fiches-lot-6.json'],json.load(open(R+'liste-freestylepedia.json'))['mouvements'])
m=F.mouv;_=None
AV='Vers l’avant';AR='Vers l’arrière';AIR='En l’air'
TG=['Tourne à gauche','Tourne à droite'];HOR=(88,0,88,0,6);SER=(20,-20,20,-20,95);OUV=(76,-30,76,-30,18);ARM=(12,-34,115,-38,12);HAUT=(62,56,62,56,18);DER=(122,-42,122,-42,8)
S1="La vidéo n'a pas d'explication orale : tout est lu sur les images."
f=lambda **k:{**STD,**k}

GTd=dict(H=50,b=72,w=1,c=(-7,4),flip=(0,-14),d=(0,3,0),yd=0,td=0,g=(-92,-8,-6),yg=52,tg=-30,md=(1,20,22,12),nez=-14,bras=(95,5,60,-20,8))
m('groundtouch-180',['Départ sur le pied droit','Départ sur le pied gauche'],"Tu sautes d'un Groundtouch avant à un Groundtouch arrière.","Sache tenir les deux Groundtouch et sauter un 180. Commence par changer de pied sans sauter, puis sans toucher la glace.",
 [("Tiens le Groundtouch avant","Glisse sur le pied [d], main [d] sur la glace.",("Tendu derrière",_,0,"À hauteur de bassin."),(AV,'ext',3,"Genou très plié."),"Buste en avant, courbe vers la [de]."),
  ("Fais tout en même temps","Tends la jambe [de], monte le genou [g] et tire les bras vers le haut.",("Passe à côté, genou monté",_,0,"Aide à monter."),("Se tend et pousse",_,3,"Quitte la glace en dernier."),"Le buste se redresse."),
  ("Tourne en l'air","Laisse tourner le corps d'un demi-tour vers la [de].",("Descend vers la glace",_,0,"Prêt à recevoir."),("Remonte derrière",_,0,"Fait contrepoids."),"Regarde la zone d'arrivée.","Le sens du demi-tour est déduit de la courbe."),
  ("Reçois sur le pied [g]","Pose le pied [g] vers l'arrière et plie aussitôt le genou.",(AR,_,3,"Genou qui plie."),("Tendu derrière",_,0,"Contrepoids."),"Le buste redescend."),
  ("Pose la main","Descends en Groundtouch arrière, main [g] sur la glace.",(AR,_,3,"Genou très plié."),("Tendu derrière",_,0,"À hauteur de bassin."),"Main [g] à côté du pied [g]."),
  ("Remonte","Relève le buste et tends la jambe.",(AR,_,3,"Se tend."),("Redescend",_,0,"Revient à côté."),"Une petite rotation au choix pour finir.")],
 poses(6,[(0,f(**GTd)),(1,{}),(1.3,dict(H=64,b=48,md=(0,22,22,14),g=(-66,-10,0),yg=34,flip=(0,-6))),(1.75,dict(H=96,b=14,flip=(0,0),c=(2,4),g=(10,-12,0),yg=34,tg=0,bras=HAUT,nez=0,d=(-2,3,0))),
  (2,dict(H=102,b=8,saut=0,td=-34,d=(-6,4,0))),(2.12,dict(saut=10,d=(-8,5,0),yd=4)),(2.55,dict(saut=30,H=94,b=20,g=(2,-6,0),yg=16,d=(-30,8,0),yd=26,td=-30,bras=HOR,w=.5)),(3,dict(saut=0,H=92,b=24,w=0,c=(-3,-3),g=(0,-3,0),yg=0,d=(-52,8,0),yd=30)),
  (3.4,dict(H=66,b=46,c=(-9,-4),d=(-78,8,4),yd=38)),(4,dict(H=56,b=64,d=(-88,8,6),yd=48)),(4.3,dict(H=50,b=72,c=(-7,-4),flip=(0,14),yd=52,mg=(1,20,-22,12),bras=(60,-20,95,5,8),nez=-14)),(5,{}),
  (5.4,dict(H=68,b=40,mg=(0,22,-24,14),flip=(0,4),d=(-70,9,6),yd=34,nez=0)),(6,dict(H=88,b=14,c=(-2,-4),flip=(0,0),d=(-20,12,4),yd=9,td=-12,bras=OUV))],
  [[0,0],[1,24],[1.9,44],[2.4,110],[3,196],[4,212],[5,232],[6,250]],[[0,130],[6,110]],psi=[[0,0],[1,24],[2,40],[3,42],[4,46],[5,60],[6,74]],vue=330),
 "Très bonne : deux tutoriels parlés qui concordent.",pre=['saut-180','groundtouch-avant'],
 erreurs=["Tu tentes le saut sans tenir les deux Groundtouch.","Ta jambe est raide à la réception."])

m('splitjump-180',TG,"Un demi-tour en l'air avec les jambes ouvertes en ciseaux.","Sache sauter un 180 et retomber en arrière sur un pied.",
 [("Glisse et plie","Glisse sur deux pieds, plie les genoux, bras vers l'arrière.",(AV,_,2,"À plat."),(AV,_,2,"À plat."),"Buste un peu en avant."),
  ("Pousse","Pousse sur le pied [d] et lance l'autre jambe devant.",("Part devant",_,0,"Se tend."),("Pousse",_,3,"Sur l'avant de la lame.",'avant'),"Les bras montent.","Le pied de poussée et le sens se voient mal."),
  ("Ouvre les jambes","Écarte tout de suite, pendant la montée.",("Tendu devant",_,0,"Jambe tendue, presque à l'horizontale."),("Tendu derrière",_,0,"Genou un peu plié."),"Buste droit, bras ouverts."),
  ("Tourne et referme","Les épaules amènent le demi-tour vers la [ge] et les jambes se referment.",("Redescend",_,0,"Prêt à recevoir."),("Revient",_,0,"Se rapproche."),"Regarde la zone d'arrivée."),
  ("Reçois en arrière","Pose le pied [g] en arrière et plie le genou.",(AR,_,3,"Genou plié."),("Se pose juste après",_,1,"Ou reste derrière."),"Bras ouverts.")],
 poses(5,[(0,f()),(.8,dict(H=70,b=24,c=(-8,0),bras=DER)),(1.2,dict(w=.7)),(1.6,dict(H=92,b=10,w=.95,c=(4,3),g=(34,-10,0),yg=20,bras=(80,20,80,20,10),d=(-4,6,0))),(1.9,dict(H=101,b=6,td=-34,g=(62,-10,0),yg=42)),(2.05,dict(saut=9,d=(-14,7,0),yd=5)),
  (2.55,dict(saut=40,H=96,g=(82,-9,0),yg=76,tg=16,d=(-58,9,0),yd=40,td=-34,bras=HOR,w=.5,b=8)),(3.1,dict(saut=37,H=96,g=(60,-9,0),yg=36,d=(-40,9,0),yd=26,tg=0)),(3.6,dict(saut=14,H=96,b=10,g=(4,-7,0),yg=6,d=(-14,9,0),yd=9,td=-10)),
  (3.95,dict(saut=0,H=94,b=16,g=(0,-6,0),yg=0,w=.1)),(4.35,dict(H=70,b=24,c=(-8,-3),d=(-26,10,0),yd=8)),(5,dict(H=86,b=16,c=(-4,-3),d=(-10,11,0),yd=4,td=-6))],
  [[0,0],[1,0],[2,-20],[2.6,-62],[3.2,-126],[3.9,-180],[5,-180]],[[0,120],[5,100]],psi=[[0,0],[5,0]],vue=300),
 "Moyenne : une vidéo muette, relue au ralenti.",pre=['saut-180'],erreurs=["Tu écartes les jambes trop tard, pendant la descente."])

def rot(t0,t1,saut,**k):return k
m('360',TG,"Un tour complet en l'air, avec départ et arrivée vers l'avant.","Sache sauter un 180 des deux côtés et garder ton corps bien vertical.",
 [("Glisse sans tourner","Glisse tout droit sur deux pieds, corps droit.",(AV,_,2,"À plat."),(AV,_,2,"À plat."),"Pas d'inclinaison."),
  ("Plie et arme","Plie les genoux et arme les bras vers la [de] et vers le bas.",(AV,_,2,"Plié."),(AV,_,2,"Plié."),"Les épaules tournent un peu à l'opposé du saut."),
  ("Lance les bras et saute","Lance les bras vers le haut et vers la [ge], et quitte la glace en douceur.",("Quitte la glace",_,0,"Pousse vers le haut."),("Quitte la glace",_,0,"Pousse vers le haut."),"La tête et les épaules mènent."),
  ("Serre","Ramène les bras contre la poitrine et serre les jambes.",(AIR,_,0,"Contre l'autre."),(AIR,_,0,"Contre l'autre."),"Corps vertical."),
  ("Ouvre et repère la glace","Ouvre les bras pour freiner la rotation et regarde la glace.",("S'écarte",_,0,"Prêt à recevoir."),("S'écarte",_,0,"Prêt à recevoir."),"Bras qui s'ouvrent."),
  ("Reçois jambes écartées","Pose le pied [g] un peu devant, l'autre un peu derrière, et plie.",("Un peu devant",_,2,"Plié."),("Un peu derrière",_,2,"Plié."),"Bras ouverts, buste un peu en avant.")],
 poses(6,[(0,f()),(1,{}),(1.9,dict(H=68,b=24,c=(-8,0),bras=ARM,ep=26)),(2.25,dict(H=90,b=10,c=(-2,0),bras=(90,30,90,30,20),ep=-8)),(2.45,dict(H=102,b=4,tg=-30,td=-30,bras=HAUT,ep=-22)),(2.6,dict(saut=10,yg=3,yd=3)),
  (3.4,dict(saut=42,H=100,b=3,bras=SER,ep=-10,g=(0,-7,0),d=(0,7,0),yg=4,yd=4,tg=-20,td=-20)),(4.1,dict(saut=32)),(4.7,dict(saut=6,H=96,b=8,bras=HOR,ep=0,g=(9,-13,0),d=(-9,13,0),yg=3,yd=3,tg=0,td=0)),(4.85,dict(saut=0,H=94,yg=0,yd=0)),(5.25,dict(H=66,b=26,c=(-8,0),g=(12,-14,0),d=(-12,14,0))),(6,dict(H=88,b=14,c=(-3,0),g=(8,-11,0),d=(-8,11,0),bras=OUV))],
  [[0,0],[1,0],[2,10],[2.5,-28],[3.4,-170],[4.1,-300],[4.8,-352],[5,-360],[6,-360]],[[0,110],[6,90]],psi=[[0,0],[6,0]],vue=300),
 "Bonne : un tutoriel parlé. Freestylepedia ne donne pas de vidéo.",pre=['saut-180'],
 erreurs=["Tu penches ton axe avant de sauter.","Tu prends un gros élan de rotation sur la glace.","Tu retombes pieds collés."])

m('540',TG,"Un tour et demi en l'air : départ en avant, arrivée en arrière.","Sache sauter un 360 bien droit et retomber en arrière.",
 [("Glisse et arme","Plie les genoux et arme les bras vers la [de].",(AV,_,2,"Plié."),(AV,_,2,"Plié."),"Buste un peu en avant."),
  ("Incline un peu l'axe","Monte tôt et haut le genou [g], l'autre pousse juste après.",("Monte tôt",_,0,"Genou haut."),("Pousse",_,3,"En retard sur l'autre."),"Le corps s'incline un peu vers l'arrière et vers la [ge].","Il existe une autre façon : séparer les jambes. Une seule est montrée ici."),
  ("Saute et serre","Ramène les bras contre la poitrine et serre.",("Genou haut",_,0,"Puis rejoint l'autre."),("Rejoint",_,0,"Contre l'autre."),"Bras serrés."),
  ("Finis la rotation","Ouvre les bras et cherche la glace.",("Se tend",_,0,"Prêt à recevoir."),("Se tend",_,0,"Prêt à recevoir."),"Regarde la glace.","Les angles exacts en l'air sont estimés."),
  ("Reçois en arrière","Pose les deux pieds écartés et plie beaucoup.",(AR,_,2,"Plié."),(AR,_,2,"Plié."),"Buste en avant, bras ouverts.")],
 poses(5,[(0,f()),(.85,dict(H=66,b=26,c=(-8,0),bras=ARM,ep=26)),(1.4,dict(H=88,b=6,w=.9,c=(0,2),g=(22,-11,0),yg=26,bras=(90,30,90,30,20),ep=-10)),(1.75,dict(H=102,b=0,flip=(6,4),g=(24,-10,0),yg=44,td=-32,bras=HAUT)),(1.9,dict(saut=11,yd=4)),
  (2.6,dict(saut=52,H=100,flip=(12,6),g=(12,-8,0),yg=22,d=(0,7,0),yd=6,bras=SER,ep=0,w=.5)),(3.2,dict(saut=46,flip=(8,3),g=(3,-7,0),yg=8,yd=4,td=-20)),(3.75,dict(saut=14,H=97,flip=(0,0),b=8,bras=HOR,g=(2,-12,0),d=(2,12,0),yg=3,yd=3,td=0)),(3.95,dict(saut=0,H=94,yg=0,yd=0,b=14)),
  (4.35,dict(H=60,b=34,c=(-10,0),g=(0,-15,0),d=(0,15,0))),(5,dict(H=88,b=14,c=(-3,0),g=(0,-11,0),d=(0,11,0),bras=OUV))],
  [[0,0],[.85,10],[1.4,-26],[1.8,-90],[2.6,-300],[3.2,-442],[3.9,-532],[4.2,-540],[5,-540]],[[0,115],[5,95]],psi=[[0,0],[5,0]],vue=300),
 "Bonne pour les conseils, moyenne pour les angles : un tutoriel parlé.",pre=['360'],erreurs=["Tu inclines l'axe et tu sépares les jambes en même temps : choisis une seule façon de faire."])

m('720',TG,"Deux tours en l'air, corps groupé.","Sache sauter un 540 avec une réception solide.",
 [("Entre bas en courbe","Glisse sur le pied [d], genou très plié, bras derrière.",("Suit derrière",_,0,"Au ras de la glace."),("Carre glissée",_,3,"Genou très plié."),"Buste très penché."),
  ("Pivote pour lancer","Pose l'autre pied, redresse-toi et balance les bras vers le haut.",("Se pose à côté",_,2,"Prêt à pousser."),("Pivote",_,2,"S'allège."),"Toute la rotation part d'ici.","Une partie de la rotation se fait encore sur la glace."),
  ("Décolle","Pousse sur l'avant de la lame [ge].",("Pousse",_,3,"Avant de la lame.",'avant'),("Quitte la glace",_,0,"Monte."),"Bras vers le haut, puis vers la poitrine."),
  ("Groupe","Monte les genoux et serre les coudes.",("Genou plié",_,0,"Sous le bassin."),("Croisé contre l'autre",_,0,"Genou plié."),"Genoux vers la poitrine."),
  ("Ouvre","Tends les jambes et ouvre les bras.",("Se tend",_,0,"Cherche la glace."),("Se tend",_,0,"Cherche la glace."),"Regarde la zone d'arrivée."),
  ("Reçois","Pose les deux pieds, plie beaucoup, puis recule sur un pied.",(AR,_,2,"Plié."),(AR,_,2,"Plié."),"Buste en avant, bras ouverts.")],
 poses(6,[(0,f(H=70,b=40,w=.97,c=(-10,3),d=(0,3,0),g=(-46,-10,0),yg=6,tg=-20,bras=DER)),(.8,dict(H=62,b=46)),(1.3,dict(H=68,b=36,g=(-14,-14,0),yg=3,tg=0,d=(0,6,0),bras=(60,10,60,10,8))),(1.6,dict(H=72,b=28,w=.5,g=(2,-9,0),yg=0,d=(0,9,0),c=(-6,0))),(2,dict(H=84,b=16,w=.3,bras=(90,30,90,30,16))),
  (2.35,dict(H=101,b=4,w=.1,c=(0,-3),tg=-34,d=(10,6,0),yd=14,bras=HAUT)),(2.55,dict(saut=16,yg=4)),(3.3,dict(saut=70,H=94,b=16,w=.5,g=(12,-8,0),yg=34,d=(16,7,0),yd=38,tg=-10,bras=SER,c=(0,0))),(4,dict(saut=66,H=96,b=10,yg=28,yd=30)),(4.65,dict(saut=26,H=98,b=6,g=(2,-10,0),d=(2,10,0),yg=6,yd=6,bras=HOR,tg=0)),
  (5.05,dict(saut=0,H=94,b=14,yg=0,yd=0)),(5.4,dict(H=58,b=36,c=(-10,0),g=(0,-14,0),d=(0,14,0))),(6,dict(H=86,b=18,c=(-4,0),g=(0,-11,0),d=(0,11,0),bras=OUV))],
  [[0,0],[1,-40],[2,-140],[2.4,-230],[3.3,-500],[4,-740],[4.7,-880],[5.1,-900],[6,-900]],[[0,130],[2,90],[6,80]],psi=[[0,0],[1,-40],[2,-70],[2.4,-76],[6,-76]],vue=300,zoom=1.12),
 "Moyenne : une vidéo nette, relue au ralenti. "+S1,pre=['540'])

m('tornado-kick',TG,"Un coup de pied sauté en tournant : une jambe monte d'abord, l'autre saute et frappe.","Sache sauter un 360. Apprends le geste au sol, sans patins.",
 [("Glisse et arme","Avance, pied [d] devant, bras armés vers la [de].",("Derrière",_,2,"Prêt à passer."),("Devant, plié",_,2,"À plat."),"Buste un peu en avant."),
  ("Fais un pas du pied [d]","Pose le pied [d] à côté de l'autre ou un peu plus loin, en tournant vers la [ge].",("S'allège",_,0,"Prêt à monter."),("Se pose, plié",_,3,"Porte le poids."),"Les bras balancent vers le bas, puis vers le haut."),
  ("Tire le genou [g] et saute","Monte le genou [g] et saute avec l'autre pied, tout en même temps.",("Genou tiré vers le haut",_,0,"Il t'aide à monter."),("Saute",_,0,"Quitte la glace."),"Les bras montent, le corps part un peu en arrière."),
  ("Tourne les hanches et frappe","Replie la jambe [ge] et lance l'autre en arc.",("Se replie et redescend",_,0,"Prêt à recevoir."),("Frappe en arc",_,0,"Jambe tendue, à hauteur de hanche ou plus."),"Corps incliné en arrière, hanches de profil."),
  ("Reçois sur le pied [g]","Pose le pied [g] et plie le genou.",("Se pose",_,3,"Genou plié."),("Redescend devant",_,0,"Reste en l'air un instant."),"Bras ouverts.","Le pied de réception se voit mal, il est repris d'un autre tutoriel.")],
 poses(5,[(0,f(g=(-16,-10,0),d=(14,10,0),H=80,b=18,bras=ARM,ep=18)),(.8,dict(H=72,b=22)),(1.2,dict(g=(-18,-12,0),yg=6,tg=-12,w=.9,c=(-4,4),d=(6,8,0),H=74,bras=(30,-20,30,-20,10),ep=0)),(1.7,dict(H=70,b=18,w=1,g=(-8,-14,0),yg=8,d=(0,5,0),c=(-6,3))),
  (2.1,dict(H=92,b=4,g=(26,-12,0),yg=40,tg=0,bras=(90,30,90,30,16),c=(0,3))),(2.35,dict(H=102,b=0,flip=(4,0),g=(30,-11,0),yg=62,td=-34,bras=HAUT)),(2.5,dict(saut=10,yd=5)),
  (2.95,dict(saut=40,H=98,flip=(16,0),g=(24,-10,0),yg=36,d=(26,16,0),yd=26,td=0,bras=HOR,w=.5)),(3.3,dict(saut=40,flip=(28,0),d=(92,24,0),yd=90,td=24,g=(4,-10,0),yg=18)),(3.6,dict(saut=22,flip=(20,0),d=(90,-4,0),yd=78,g=(0,-9,0),yg=8)),
  (3.95,dict(saut=0,H=95,b=8,flip=(2,0),w=.05,c=(-2,-4),g=(0,-5,0),yg=0,d=(60,2,0),yd=34,td=10)),(4.35,dict(H=70,b=24,flip=(0,0),c=(-8,-4),d=(32,9,0),yd=10,td=0)),(5,dict(H=86,b=14,c=(-3,-3),d=(8,11,0),yd=3,w=.2,bras=OUV))],
  [[0,0],[1,-50],[2,-150],[2.5,-210],[3.3,-310],[3.95,-360],[5,-360]],[[0,110],[1,90],[5,80]],psi=[[0,0],[5,0]],vue=130),
 "Bonne : le principe est dit dans un tutoriel, le geste est vu sur une vidéo.",pre=['360'],
 erreurs=["Tu tournes sans sauter vers le haut.","Le pas du pied [d] est trop court.","Tes bras et tes jambes partent l'un après l'autre."])

m('crescent-kick',TG,"Un saut en tournant avec une jambe tendue qui passe en arc, très haut.","Sache sauter un 360 et échauffe bien tes hanches.",
 [("Entre bas","Glisse sur le pied [d], buste penché, bras derrière.",("Suit",_,0,"Au ras de la glace."),(AV,_,3,"Genou plié."),"Prêt à te redresser d'un coup."),
  ("Pivote et monte","Pose le pied [g], pousse dessus et balance l'autre jambe.",("Pousse et se tend",_,3,"Porte le poids."),("Balance vers l'avant",_,0,"Commence à monter."),"Bras lancés vers le haut.","Le pied de poussée, le sens et le total de la rotation se voient mal."),
  ("Passe la jambe en arc","Fais passer la jambe [de] tendue de l'extérieur vers l'intérieur, très haut.",("Quitte la glace",_,0,"Tendu."),("En arc, tendu",_,0,"À hauteur de tête."),"Le buste penche à l'opposé, une main peut toucher le pied."),
  ("Ferme","Laisse redescendre la jambe et finis le tour.",("Rejoint l'autre",_,0,"Reste en l'air."),("Redescend",_,0,"Prêt à recevoir."),"Bras qui s'ouvrent."),
  ("Reçois en arrière","Pose le pied [d] en arrière, genou plié.",("Part derrière",_,0,"Tendu."),(AR,_,3,"Genou plié."),"Buste en avant, bras écartés.")],
 poses(5,[(0,f(H=70,b=36,w=.97,c=(-9,3),d=(0,3,0),g=(-44,-10,0),yg=6,tg=-20,bras=DER)),(.8,dict(H=64,b=42)),(1.15,dict(H=72,b=30,g=(-8,-15,0),yg=3,tg=0,d=(0,6,0))),(1.35,dict(w=.5,g=(2,-8,0),yg=0,d=(-8,10,0),c=(-5,0),H=76,b=22)),(1.7,dict(w=.05,H=92,b=6,d=(10,24,0),yd=12,bras=(90,30,90,30,16),g=(0,-5,0),c=(0,-4))),
  (2,dict(H=102,b=0,flip=(6,0),tg=-34,g=(-2,-10,0),d=(56,42,0),yd=84,bras=HAUT)),(2.12,dict(saut=9,yg=4,d=(62,42,0),yd=122)),(2.45,dict(saut=38,flip=(24,0),d=(60,8,0),yd=164,td=16,w=.5,yg=5,tg=-26,bras=(95,10,60,60,8))),(2.75,dict(saut=42,flip=(20,0),d=(60,-22,0),yd=140)),(3.2,dict(saut=30,flip=(8,0),d=(44,8,0),yd=50,td=0,g=(-10,-14,0),bras=HOR)),
  (3.65,dict(saut=10,flip=(0,0),H=97,b=8,d=(4,5,0),yd=8,g=(-18,-9,0),yg=10)),(3.95,dict(saut=0,H=94,b=14,w=.95,c=(-3,3),d=(0,4,0),yd=0,g=(-34,-9,0),yg=14)),(4.35,dict(H=70,b=30,c=(-9,3),g=(-52,-9,0),yg=16)),(5,dict(H=82,b=20,c=(-6,3),g=(-44,-9,0),yg=14))],
  [[0,0],[1,-90],[1.5,-160],[2,-220],[2.45,-290],[3.2,-420],[3.95,-532],[4.3,-540],[5,-548]],[[0,120],[1.2,80],[2,45],[5,75]],psi=[[0,0],[5,0]],vue=130,zoom=1.25),
 "Faible à moyenne : une courte vidéo de spectacle, sombre et ralentie. "+S1,pre=['360'])

m('axle-kick',TG,"Un départ en avant comme un Axel, avec un coup de pied en arrière à l'arrivée.","Sache faire le Tornadokick et retomber en arrière sur un pied.",
 [("Glisse sur le pied [g]","Glisse genou plié, l'autre jambe tendue loin derrière.",(AV,'ext',3,"Genou plié."),("Tendu loin derrière",_,0,"Prêt à balancer."),"Bras derrière, buste en avant."),
  ("Balance la jambe [de] devant","Lance la jambe [de] tendue devant toi, à hauteur de hanche, et pousse avec l'autre.",("Pousse",_,3,"Se tend."),("Passe devant",_,0,"Tendu, à hauteur de hanche."),"Bras lancés devant."),
  ("Saute et tourne","Tourne vers la [ge] et ouvre les bras.",("Suit, genou plié",_,0,"Prêt à frapper."),("Redescend vers la glace",_,0,"Prêt à recevoir."),"Les épaules mènent la rotation."),
  ("Coup de pied arrière","Reçois sur le pied [d] et frappe derrière avec la jambe [ge].",("Frappe derrière",_,0,"Tendu, à hauteur de hanche."),("Se pose, plié",_,3,"Vers l'arrière."),"Buste penché vers l'avant, à l'opposé de la jambe.","On ne voit pas si le coup part juste avant ou juste après la réception."),
  ("Glisse en arrière","Laisse redescendre la jambe [ge] et tiens la glisse.",("Redescend",_,0,"Balaie vers l'arrière."),(AR,'ext',3,"Genou plié."),"Bras ouverts.")],
 poses(5,[(0,f(H=80,b=24,w=.03,c=(-4,-3),g=(0,-3,0),d=(-80,9,0),yd=26,td=-30,bras=DER,flip=(0,5))),(.8,dict(H=72,b=30,c=(-7,-4))),(1.3,dict(H=84,b=16,d=(-4,13,0),yd=8,td=0,bras=(50,-10,50,-10,10))),(1.7,dict(H=95,b=2,c=(0,-3),d=(66,10,0),yd=50,bras=(90,30,90,30,14),flip=(0,0))),(2,dict(H=102,tg=-34,d=(84,8,0),yd=88,flip=(5,0))),(2.12,dict(saut=9,yg=4)),
  (2.55,dict(saut=38,H=98,flip=(4,0),b=6,w=.5,d=(46,8,0),yd=36,g=(4,-9,0),yg=30,tg=-12,bras=HOR)),(3.1,dict(saut=30,flip=(0,0),d=(2,6,0),yd=8,g=(-20,-9,0),yg=34,b=18)),(3.45,dict(saut=0,w=.98,c=(-3,3),H=93,b=30,d=(0,4,0),yd=0,g=(-78,-9,0),yg=56,tg=-34)),
  (3.8,dict(H=78,b=48,c=(-3,3),g=(-98,-8,0),yg=66,tg=-60)),(4.1,dict(H=76,b=52,yg=62)),(4.6,dict(H=76,b=30,c=(-6,3),g=(-78,-10,0),yg=32,tg=-30)),(5,dict(H=82,b=20,g=(-46,-10,0),yg=14))],
  [[0,0],[1,-24],[2,-56],[2.55,-240],[3.1,-450],[3.45,-520],[4,-540],[5,-560]],[[0,120],[5,85]],psi=[[0,0],[1,-24],[2,-36],[4,-30],[5,-48]],vue=290,zoom=1.12),
 "Moyenne : une vidéo muette, relue au ralenti. Les pieds sont déduits du départ d'un Axel.",pre=['tornado-kick'])

m('split-jump',TG,"Une entrée en courbe, un blocage, puis un grand écart en l'air, mains vers les pointes.","Échauffe-toi et étire-toi longtemps. Travaille d'abord le blocage, puis un petit saut jambes serrées.",
 [("Arrive en courbe","Glisse sur le pied [d], buste penché, bras derrière.",("Suit derrière",_,0,"Au ras de la glace."),(AV,_,3,"Genou plié."),"Courbe vers la [ge]."),
  ("Tourne et bloque","Mets les deux pieds en travers d'un coup.",("En travers",_,2,"Freine."),("En travers",_,2,"Freine."),"Le corps se redresse d'un coup : c'est ce blocage qui t'envoie en l'air."),
  ("Décolle","Laisse le blocage te propulser vers le haut.",("Pousse",_,0,"Quitte la glace."),("Pousse",_,0,"Quitte la glace."),"Bras devant toi."),
  ("Écarte","Ouvre les deux jambes sur les côtés, mains vers les pointes.",("Tendu sur le côté",_,0,"À hauteur de bassin."),("Tendu sur le côté",_,0,"À hauteur de bassin."),"Buste penché vers l'avant."),
  ("Referme","Ramène les jambes et redresse le buste.",("Redescend",_,0,"Prêt à recevoir."),("Redescend",_,0,"Prêt à recevoir."),"Finis le tour doucement.","Le total de rotation après le blocage n'est pas sûr."),
  ("Reçois","Pose les deux pieds, genoux bien pliés, et repars en glisse.",("À plat, plié",_,2,"Amortit."),("À plat, plié",_,2,"Amortit."),"Bras ouverts.")],
 poses(6,[(0,f(H=72,b=36,w=.97,c=(-9,3),d=(0,3,0),g=(-44,-10,0),yg=6,tg=-20,bras=DER,flip=(0,6))),(.9,dict(H=66,b=40)),(1.25,dict(g=(-10,-16,0),yg=2,tg=0,d=(0,8,0),H=70,b=30)),(1.5,dict(w=.5,g=(4,-15,0),yg=0,d=(4,15,0),c=(-7,0),H=66,b=26,flip=(0,0))),(1.95,dict(H=74,b=18,c=(-10,0),bras=(50,-10,50,-10,10))),
  (2.25,dict(H=101,b=4,c=(0,0),tg=-30,td=-30,bras=(70,40,70,40,10))),(2.4,dict(saut=14,yg=4,yd=4)),(3,dict(saut=56,H=96,b=26,g=(24,-64,-14),d=(24,64,14),yg=62,yd=62,tg=0,td=0,bras=(52,-6,52,-6,4))),(3.35,dict(saut=64,H=94,b=42,g=(28,-78,-14),d=(28,78,14),yg=88,yd=88,tg=16,td=16,bras=(70,0,70,0,0))),(3.75,dict(saut=58)),
  (4.25,dict(saut=36,H=96,b=18,g=(8,-34,-4),d=(8,34,4),yg=24,yd=24,tg=0,td=0,bras=HOR)),(4.75,dict(saut=8,H=96,b=10,g=(1,-13,0),d=(1,13,0),yg=4,yd=4)),(4.95,dict(saut=0,H=94,yg=0,yd=0)),(5.35,dict(H=62,b=30,c=(-9,0),g=(0,-14,0),d=(0,14,0))),(6,dict(H=88,b=14,c=(-3,0),g=(0,-11,0),d=(0,11,0),bras=OUV))],
  [[0,0],[1,-44],[1.6,-120],[2,-166],[2.3,-190],[3.3,-236],[4.2,-306],[4.95,-356],[5.3,-360],[6,-360]],[[0,130],[1.4,95],[2.1,28],[3,34],[6,50]],psi=[[0,0],[1,-44],[1.6,-80],[2,-90],[4,-90],[6,-90]],vue=250,derape='true'),
 "Bonne : un tutoriel parlé et une vidéo relue au ralenti.",pre=['saut-180'],
 erreurs=["Tu écartes dès les premiers essais, avant de savoir bloquer.","Tu n'es ni échauffé ni étiré."])

F.ecrire(ICI+'/../www/moves.js','LOT FREESTYLE 6','outils/mouvements-lot-6.py')
