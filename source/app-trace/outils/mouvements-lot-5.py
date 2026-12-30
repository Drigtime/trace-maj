"""Écrit les figures au sol (fiches du lot 5) dans www/moves.js."""
import os,sys,json
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from pas import poses,anim,Lot,STD
from art import I,rel
R=ICI+'/../../fiches-mouvements/'
F=Lot([R+'lots/fiches-lot-5.json'],json.load(open(R+'liste-freestylepedia.json'))['mouvements'])
m=F.mouv;_=None
AV='Vers l’avant';AR='Vers l’arrière';PL='Sur place'
GD=['Tourne à gauche','Tourne à droite'];HOR=(88,0,88,0,6);SER=(20,-20,20,-20,95);OUV=(76,-30,76,-30,18)
S1="La vidéo n'a pas d'explication orale : tout est lu sur les images."
f=lambda **k:{**STD,'mg':(0,40,-20,10),'md':(0,40,20,10),**k}
def autour(n,P,hf,hl):   # le bassin tourne autour de la main posée en (hf,hl)
    return [[i*n/200,*[-x for x in rel((0,0),I(P,i*n/200),hf,hl)]] for i in range(200*n//n+1)]

# main gauche au centre, corps couché vers elle, pieds sur le cercle
# contrôle vidéo : dos presque à l'horizontale, bassin haut, jambes longues, pieds loin de la main
D=dict(H=74,b=44,flip=(0,68),c=(0,0),w=.5,bras=(60,-10,96,-6,8),nez=-12,mg=(1,30,-72,10),rg=0,rd=0)
def loin(L,dl):   # écarte les pieds de la main
    return [(t,{k:((v[0],v[1]+dl,v[2]) if k in('g','d') else v) for k,v in q.items()}) for t,q in L]
PD=[[0,0],[1,-20],[2,-95],[3,-190],[4,-440],[5,-470]]
m('donut-avant',['Main gauche au centre','Main droite au centre'],"Une main posée au centre, tu tournes autour en croisant les pieds vers l'avant.","Mets des gants, et choisis un coin de glace propre.",
 [("Pose le genou et la main","Pose le genou [g], puis la main [g] à plat à côté de toi, bras tendu.",("Genou au sol",_,2,"Patin derrière."),("À plat devant",_,2,"Porte le poids."),"Bras [g] bien vertical, buste penché au-dessus."),
  ("Passe la jambe [ge] devant","Fais passer le pied [g] sous toi, vers l'avant et vers l'extérieur du cercle.",("Avance, au ras de la glace",_,1,"Passe sous le corps."),("Plié",_,2,"Porte le poids."),"L'essentiel du poids est sur le bras."),
  ("Croise le pied [d] par-dessus","Passe le pied [d] devant l'autre et pose-le près du corps.",("Glisse et pousse",_,2,"Repart dessous."),("Croise par-dessus",_,1,"Se pose tout près."),"Bras [d] libre, sur le côté."),
  ("Enchaîne les croisés","Repasse le pied [g] dessous et recommence : 4 à 6 petits croisés par tour.",("Passe dessous",_,2,"Petit pas régulier."),("Croise dessus",_,2,"Petit pas régulier."),"Dos à l'horizontale, bassin haut, jambes longues. Le bras reste tendu."),
  ("Relève-toi","Ramène les pieds sous toi et repousse la glace.",("Sous le bassin",_,2,"À plat."),("Sous le bassin",_,2,"À plat."),"Relève le buste en dernier.")],
 poses(5,[(0,f(H=50,b=36,flip=(0,22),c=(0,0),g=(-38,-4,0),yg=3,tg=-70,d=(20,14,0),mg=(0,24,-46,10),bras=(60,-10,80,-10,10))),
  (.6,dict(H=48,b=44,flip=(0,38),mg=(1,28,-54,10))),(1,{**D,'g':(-30,14,0),'d':(18,34,0)}),*loin([(1.3,dict(g=(-20,-4,0),yg=6,tg=-20,d=(12,18,0))),(1.7,dict(g=(16,0,0),yg=4,tg=0,d=(-4,22,0))),(2,dict(g=(20,2,0),yg=0,d=(-16,18,0))),
  *[x for k in range(3) for x in [(2.25+k*.6,dict(g=(-10,-2,0),yg=0,d=(30,20,0),yd=9)),(2.42+k*.6,dict(g=(-24,8,0),yg=0,d=(32,2,0),yd=0)),(2.6+k*.6,dict(g=(-30,-10,0),yg=6,tg=-14,d=(14,8,0),yd=0)),(2.8+k*.6,dict(g=(18,-14,0),yg=4,tg=0,d=(-8,16,0),yd=0))]]],36),
  (4.2,dict(g=(6,8,0),yg=0,d=(4,30,0))),(4.6,dict(H=72,b=34,flip=(0,20),mg=(0,30,-56,10),g=(2,-8,0),d=(2,14,0),nez=0)),(5,f())],
  PD,None,O=autour(5,PD,30,-72),vue=330),
 "Très bonne : deux tutoriels parlés et une vidéo.",
 erreurs=["Ton bras est plié : la main finit par glisser.","Tu poses le pied [d] trop loin du corps : il part."])

PB=[[0,0],[1,10],[2,55],[3,130],[4,360],[5,395]]
m('donut-arriere',['Main gauche au centre','Main droite au centre'],"Le même cercle autour d'une main posée, mais les pieds reculent.","Sache faire le Forward Donut. Mets des gants.",
 [("Place-toi","Plie les deux jambes et pose la main [g] à plat, bras tendu et vertical.",("Plié, côté main",_,2,"À plat."),("Plié, à l'extérieur",_,2,"À plat."),"Buste parallèle à la glace, poids sur le bras."),
  ("Croise en arrière","Recule le pied [d] et passe-le devant l'autre.",("Pousse vers l'extérieur",_,2,"Sous le corps."),("Recule et croise devant",_,1,"Se pose près du corps."),"Le poids reste sur le bras.","Quel pied croise devant en reculant se voit mal."),
  ("Décroise","Ramène le pied [g] près de la main pendant que l'autre pousse.",("Revient près de la main",_,1,"Petit pas."),("Pousse",_,2,"À l'extérieur."),"Petits pas, toujours près du corps."),
  ("Continue le cercle","Enchaîne les petits croisés arrière.",("Petits croisés",_,2,"Recule en courbe."),("Petits croisés",_,2,"Recule en courbe."),"Buste à plat, cercle d'environ 1,5 m."),
  ("Relève-toi","Ramène les pieds sous toi et repousse la glace.",("Sous le bassin",_,2,"À plat."),("Sous le bassin",_,2,"À plat."),"Relève le buste en dernier.")],
 poses(5,[(0,f(H=70,b=34,flip=(0,14),mg=(0,26,-50,10))),(.6,{**D,'H':91,'g':(4,42,0),'d':(2,62,0)}),(1,{}),
  *loin([x for k in range(5) for x in [(1.2+k*.6,dict(d=(20,18,0),yd=6,g=(-6,-3,0),yg=0)),(1.4+k*.6,dict(d=(30,-2,0),yd=0,g=(-14,6,0))),(1.6+k*.6,dict(d=(16,8,0),yd=0,g=(-14,-10,0),yg=4)),(1.78+k*.6,dict(d=(-4,18,0),g=(-6,-12,0),yg=0))]],54),
  (4.4,dict(g=(2,2,0),d=(2,26,0),yd=0,H=70,b=40,flip=(0,34),mg=(1,30,-60,10))),(4.6,dict(H=74,b=34,flip=(0,14),mg=(0,30,-56,10),g=(2,-9,0),d=(2,13,0),nez=0)),(5,f())],
  PB,None,O=autour(5,PB,30,-72),vue=150),
 "Bonne pour le principe : un tutoriel parlé. L'ordre des croisés arrière est déduit.",
 erreurs=["Ton bras est plié ou penché : il glisse.","Tu veux croiser trop tôt : garde d'abord un pied au sol et pompe avec l'autre."])

Z0=dict(H=36,b=44,c=(-12,0),g=(0,-9,-6),d=(0,9,6),w=.5,nez=-6)
def zulu(t0,n,dt):   # une demi-rotation par main
    r=[]
    for k in range(n):
        t=t0+k*dt;G=k%2==0
        r+=[(t,dict(mg=(1,14,-40,10) if G else (0,30,-46,26),md=(0,30,46,26) if G else (1,14,40,10),yg=0,yd=0,g=(0,-9,-6),d=(0,9,6),H=37)),
            (t+dt*.5,dict(H=41,yg=5 if G else 3,yd=3 if G else 5,g=(4,-9,-6),d=(4,9,6),mg=(1,20,-34,10) if G else (.6,20,-34,12),md=(.6,20,34,12) if G else (1,20,34,10)))]
    return r
m('zulu-spin',GD,"Accroupi et compact, tu tournes vite en passant d'une main à l'autre.","Sache faire le Forward Donut et le Backwards Donut. Mets des gants.",
 [("Fais une boule compacte","Accroupis-toi, une main au sol près des pieds, l'autre levée.",("Plié sous toi",_,2,"À plat."),("Plié sous toi",_,2,"À plat."),"Genoux et pieds serrés, près des mains."),
  ("Pose l'autre main juste à côté","Ton poids passe des pieds aux mains et tu commences à tourner vers la [ge].",("S'allège",_,1,"Prêt à passer."),("S'allège",_,1,"Prêt à pivoter."),"Mains collées l'une à l'autre."),
  ("Pivote sur la pointe","Pivote sur l'avant de la lame [de] pendant que l'autre pied passe devant.",("Passe dessous et devant",_,0,"Au ras de la glace."),("Pivote",_,3,"Talon levé.",'avant'),"La première main se lève."),
  ("Ramène l'autre jambe dessous","Pose les deux pieds sous toi, l'autre main vise déjà la place suivante.",("Se pose sous toi",_,2,"À plat."),("Se repose",_,2,"À plat."),"Le bras libre passe par-dessus."),
  ("Enchaîne","Répète main après main, sans t'ouvrir.",("Petit pas",_,2,"Toujours sous toi."),("Petit pas",_,2,"Toujours sous toi."),"Genoux serrés, corps compact.")],
 poses(5,[(0,f(**{**Z0,'md':(1,14,42,10),'mg':(0,40,-50,30),'bras':(80,-10,60,-10,20)})),(1,{}),(1.7,dict(H=41,b=54,mg=(1,40,-8,10),md=(1,40,14,10))),(2,dict(H=43,yg=2,yd=0)),
  (2.5,dict(H=40,b=48,md=(0,40,40,34),mg=(1,38,-14,10),g=(26,-14,0),yg=5,d=(-2,8,4),td=-22)),(3,dict(H=37,b=44,g=(4,-10,-4),yg=0,d=(0,9,6),td=0,md=(0,34,36,24))),
  *zulu(3.1,6,.3),(4.95,dict(H=37,mg=(1,14,-40,10),md=(0,30,40,20),yg=0,yd=0)),(5,{})],
  [[0,0],[1,-15],[2,-95],[3,-240],[5,-1080]],[[0,8],[2,8],[5,0]],vue=25),
 "Très bonne : un tutoriel parlé avec du texte à l'écran.",pre=['donut-avant','donut-arriere'],
 erreurs=["Tes mains sont trop loin l'une de l'autre.","Tes genoux s'ouvrent : la rotation meurt.","Tu enchaînes trop vite : travaille un tour, puis trois, dans les deux sens."])

HG=dict(H=47,b=62,c=(-14,-3),w=.1,g=(0,-6,0),mg=(1,44,-20,10),md=(1,44,20,10),nez=-10)
m('coffee-grinder',['Jambe droite qui balaie','Jambe gauche qui balaie'],"Penché sur un pied, mains au sol, tu fais tourner l'autre jambe tendue tout autour de toi.","Sache tenir accroupi sur un pied, mains au sol. Mets des gants.",
 [("Penche-toi, mains devant","Plie à moitié la jambe [ge], bassin à hauteur des épaules, et tends l'autre derrière toi.",("À moitié plié",_,3,"Porte le poids."),("Tendu derrière",_,0,"À 10 ou 20 cm de la glace."),"Deux mains à 40 cm devant le pied."),
  ("Balaie par la [de]","Fais tourner la jambe [de] de l'arrière vers le côté, bien tendue.",("Reste en place",_,3,"Plié."),("Passe sur le côté",_,0,"Au ras de la glace."),"La main [de] se lève pour laisser la place."),
  ("Passe devant, sous les mains","Lève les deux mains pendant que la jambe passe devant toi.",("Reste en place",_,3,"Porte tout le poids."),("Balaie devant",_,0,"Au ras de la glace."),"Bassin en arrière pour garder l'équilibre."),
  ("Saute par-dessus","Repose les mains et saute : la jambe [de] passe sous le pied [g].",("Petit saut",_,0,"Laisse passer l'autre jambe."),("Passe à [g], puis derrière",_,0,"Sous l'autre pied."),"Tout le poids est sur les bras."),
  ("Repose le pied et recommence","Repose le pied [g] et garde le rythme.",("Se repose",_,3,"Plié."),("Revient derrière",_,0,"Repart aussitôt."),"Mains devant.")],
 poses(5,[(0,f(**{**HG,'H':63,'b':88,'d':(-84,12,0),'yd':12,'td':-30})),(1,{}),(1.5,dict(d=(-66,62,0),yd=8,td=-10,H=62,b=80)),(2,dict(d=(2,80,0),yd=5,td=0,b=60,H=57,md=(0,44,44,40),bras=(60,-10,95,-10,8))),
  (2.35,dict(d=(44,46,0),mg=(0,60,-20,44),b=34,H=51,c=(-18,-3),bras=(20,-8,20,-8,10),nez=0)),(2.65,dict(d=(57,14,0),yd=5,b=36)),(2.95,dict(d=(52,-18,0),yd=4,b=56,H=62,yg=22,g=(12,-14,0),mg=(.3,46,-28,16),md=(.3,46,18,16))),
  (3.15,dict(d=(42,-36,0),yd=3,H=80,b=80,mg=(1,46,-30,10),md=(1,46,18,10),g=(14,-28,0),yg=47,nez=-10,c=(-10,-2))),(3.4,dict(d=(4,-48,0),yd=3,H=86,b=88,g=(14,-31,0),yg=49)),(3.65,dict(d=(-42,-36,0),yd=5,td=-14,H=78,b=80,g=(20,-24,0),yg=42)),
  (4,dict(d=(-92,-6,0),yd=9,td=-26,H=65,g=(0,-7,0),yg=0,b=82,c=(-14,-3))),(4.35,dict(d=(-98,12,0),yd=12,td=-30,H=63,b=88)),(5,{})],
  [[0,0],[1,6],[2,14],[2.6,0],[3.4,-24],[4,0],[5,0]],[[0,0],[5,0]],vue=30,cycles=0),
 "Bonne : une vidéo muette, mais de près. La jambe utilisée peut être l'autre.",
 erreurs=["Ta jambe est pliée : elle accroche le pied d'appui."])

m('point-freeze',['Pied droit au sol','Pied gauche au sol'],"Un demi-Zulu, un petit saut, puis un arrêt net en équilibre sur une seule pointe.","Sache faire le Backwards Donut et tenir sur l'avant de la lame.",
 [("Pars d'un Zulu","Accroupis-toi, une main au sol à côté des pieds.",("Plié",_,2,"À plat."),("Plié",_,2,"À plat."),"Corps compact."),
  ("Fais un demi-tour","Tourne vers la [ge] et finis sur le pied [g], dos à la marche.",("Sous le corps",_,3,"À côté de la main."),("S'allège",_,0,"Tendu derrière."),"Une main reste au sol.","Le sens du demi-tour se voit mal."),
  ("Saute et change de pied","Fais un petit saut et ramène le pied [d] sous toi.",("Part derrière",_,0,"En l'air."),("Vient sous le corps",_,0,"En l'air."),"La main quitte la glace."),
  ("Plante la pointe","Plante fort l'avant de la lame [de] pendant que l'autre jambe part derrière.",("Tendu derrière",_,0,"Fait contrepoids."),("Pointe plantée",_,3,"Talon levé, genou presque tendu.",'avant'),"Un bras part devant en même temps."),
  ("Tiens la pose","Reste presque debout, poitrine relevée, immobile une à deux secondes.",("Tendu derrière",_,0,"À hauteur de genou."),("Reste planté",_,3,"Au centre du corps.",'avant'),"Un bras tendu devant, l'autre derrière, regard devant.")],
 poses(5,[(0,f(**{**Z0,'md':(1,16,42,10),'bras':(70,-20,60,-10,14)})),(1,{}),(1.5,dict(H=43,b=52,w=.3,yd=4,d=(-20,12,4),td=-14,md=(.5,24,36,12),mg=(.6,26,-32,12))),(2,dict(H=48,b=56,w=.05,c=(-10,-4),g=(0,-6,0),d=(-60,12,4),yd=14,td=-28,md=(0,30,36,20),mg=(1,24,-30,10))),
  (2.3,dict(H=46,b=52)),(2.6,dict(H=66,b=46,yg=9,g=(-14,-9,0),d=(-18,8,0),yd=12,td=-30,mg=(0,24,-30,20),w=.5,c=(-6,0),bras=(60,-20,60,-20,10))),(3,dict(H=84,b=30,w=1,g=(-58,-9,0),yg=24,tg=-24,d=(0,4,0),yd=0,td=-46,c=(-5,3))),
  (3.3,dict(H=101,b=14,g=(-88,-8,0),yg=48,tg=-26,td=-50,c=(-4,3),bras=(8,4,150,-8,4),nez=-4)),(5,{})],
  [[0,0],[1,-20],[2,-180],[5,-180]],[[0,30],[2,40],[2.9,22],[3.1,0],[5,0]],psi=[[0,0],[5,0]],vue=250,pointe={'d':[[3,5]]}),
 "Bonne : un tutoriel avec les étapes écrites à l'écran.",pre=['donut-arriere'],
 erreurs=["Ta pointe est trop peu ou trop verticale : elle glisse, ou tu bascules.","Tu poses le pied [d] loin du centre du corps."])

m('handflip',['Main droite au sol','Main gauche au sol'],"Une roue sur une seule main, en glissant.","Sache faire la roue sur une main au sol, avec des tapis. Mets des gants.",
 [("Glisse sur une jambe","Glisse sur le pied [g], genou plié, l'autre jambe tendue derrière.",(AV,_,3,"Genou plié."),("Tendu derrière",_,0,"Prêt à monter."),"Bras [d] armé en haut, le buste descend.","Le pied d'appui et l'ordre d'arrivée se voient mal."),
  ("Plante la main","Pose la main [d] à environ 60 cm devant toi, bras tendu.",("Plié",_,3,"Encore sur la glace."),("Monte vite derrière",_,0,"Tendu."),"Buste sous l'horizontale."),
  ("Bascule sur la main","Pousse avec le pied [g] : les jambes, tendues et bien écartées, passent au-dessus de toi.",("Quitte la glace",_,0,"Suit l'autre."),("À la verticale",_,0,"Jambe tendue."),"Corps à l'envers, épaule au-dessus de la main."),
  ("Laisse passer les jambes","Laisse retomber les jambes de l'autre côté.",("Suit, tendu",_,0,"Encore en l'air."),("Retombe de l'autre côté",_,0,"Cherche la glace."),"Regarde tes pieds arriver."),
  ("Pose un pied puis l'autre","Reçois sur le pied [d], genou plié, puis pose le [g].",("Se pose ensuite",_,2,"Plié."),("Se pose en premier",_,2,"Plié."),"La main quitte la glace en dernier."),
  ("Relève-toi","Tends les jambes et laisse glisser.",(AR,_,2,"À plat."),(AR,_,2,"À plat."),"Bras devant pour l'équilibre.")],
 poses(6,[(0,f(H=84,b=24,w=.05,c=(-3,-3),g=(0,-3,0),d=(-36,10,0),yd=14,td=-20,bras=(76,-20,30,66,8))),(1,dict(H=78,b=44,d=(-60,10,0),yd=26,td=-26)),(1.6,dict(H=80,b=88,c=(4,-3),d=(-84,10,0),yd=80,td=-30,md=(1,66,10,10),bras=(80,-10,60,-10,8))),
  (2,dict(H=90,b=104,c=(14,-3),d=(-74,12,0),yd=122,td=-20,yg=0,md=(1,66,10,10))),(2.25,dict(rc=1,H=102,b=76,flip=(-62,0),c=(34,-2),g=(16,-12,0),yg=-6,tg=-10,d=(-88,12,0),yd=57,td=-30)),
  (2.65,dict(saut=36,H=76,b=20,flip=(-138,0),c=(58,0),g=(57,-13,0),yg=-13,tg=-10,d=(-65,12,0),yd=-7,td=-30)),(3,dict(H=74,b=-4,flip=(-184,0),c=(68,2),g=(52,-13,0),yg=-19,d=(-69,12,0),yd=-4,md=(1,68,8,10))),
  (3.4,dict(saut=0,H=92,b=-14,flip=(-244,0),c=(86,4),g=(44,-13,0),yg=-6,d=(-67,12,0),yd=11,tg=-10,td=-10)),(3.8,dict(H=66,b=4,flip=(-312,0),c=(104,6),g=(46,-14,0),yg=2,d=(-4,12,0),yd=-14,tg=0,td=0)),(4.05,dict(H=56,b=26,flip=(-346,0),c=(112,4),g=(34,-13,0),yg=16,d=(20,11,0),yd=2,md=(1,72,14,10))),
  (4.25,dict(rc=0,H=57,b=34,flip=(-360,0),c=(108,0),d=(122,11,0),yd=0,g=(132,-12,0),yg=6,md=(.4,86,30,14))),(4.6,dict(H=60,b=36,g=(124,-12,0),yg=0,md=(0,100,40,20),bras=(50,-10,60,-20,10))),(5,dict(H=66,b=30,bras=(60,-5,60,-5,10))),(6,dict(H=88,b=12,c=(118,0),g=(122,-10,0),d=(122,10,0),bras=OUV))],
  [[0,0],[6,0]],[[0,70],[1.4,55],[2,30],[4,24],[5,40],[6,40]],vue=60,monde=0),
 "Moyenne : une vidéo muette, relue au ralenti.",
 erreurs=["Ton bras plie au moment de la bascule."],alerte="Figure acrobatique : apprends-la d'abord au sol, avec des tapis et quelqu'un qui t'accompagne.")

m('one-leg-knee-spin',GD,"Une toupie sur un seul genou, l'autre jambe en l'air devant toi.","Sache faire le Knee Spin. Mets des genouillères.",
 [("Entre en fente","Avance sur le pied [d], genou plié, l'autre jambe derrière.",("Derrière, plié",_,1,"S'allège."),(AV,_,3,"Porte le poids."),"Bras armés du côté [d]."),
  ("Pose le genou [g]","Descends en douceur le genou [g] et tourne vers la [ge].",("Genou au sol",_,2,"Tibia à plat."),("À plat",_,2,"Donne l'élan."),"Buste droit."),
  ("Lève la jambe [de]","Décolle le pied [d] et garde la jambe tendue devant toi.",("Genou au sol",_,3,"Porte tout le poids."),("Quitte la glace",_,0,"Jambe tendue, presque à l'horizontale."),"Bras ouverts à l'horizontale."),
  ("Tourne","Garde la jambe [de] tendue devant toi et serre les bras pour accélérer.",("Genou au sol",_,3,"Reste sous le bassin."),("Reste en l'air",_,0,"Toujours tendu devant."),"Buste vertical.","Le nombre de tours ne se voit pas. Ici, un peu plus de deux."),
  ("Repose le pied et lève-toi","Pose le pied [d] à plat devant toi et pousse dessus.",("Se relève",_,1,"Quitte la glace en dernier."),("À plat devant",_,3,"Porte le poids."),"Appuie sur la cuisse [de] au besoin.")],
 poses(5,[(0,f(H=66,b=12,w=.8,c=(0,0),g=(-52,-9,0),yg=2,tg=-46,d=(24,9,0),bras=(60,-60,80,20,12))),(1,dict(H=58,bras=HOR)),(1.6,dict(H=53,b=6,g=(-44,-7,0),tg=-72,c=(-1,-3))),(2,dict(H=53,b=4,d=(28,12,0))),
  (2.35,dict(d=(76,14,0),yd=20,td=8,b=-2,c=(0,-5),w=0)),(3,dict(d=(90,12,0),yd=36,td=12,b=-6)),(3.4,dict(d=(90,9,0),yd=36,td=12,b=-4,bras=SER)),(3.9,{}),(4.25,dict(d=(52,12,0),yd=10,bras=HOR,b=4,c=(-1,-3))),(4.45,dict(d=(26,10,0),yd=0,td=0,b=14,w=.6)),(4.7,dict(H=64,b=24,g=(-26,-10,0),yg=5,tg=-40,w=.8,c=(4,2),bras=(40,-30,40,-30,20))),(5,f())],
  [[0,0],[1,-14],[2,-90],[3,-300],[4,-1060],[4.4,-1080],[5,-1080]],[[0,90],[1,70],[1.7,34],[2.4,0],[5,0]],vue=215),
 "Moyenne : une longue vidéo. "+S1,pre=['knee-spin'],erreurs=["Tu n'as pas de genouillère : le choc et le froid font mal."])

V=dict(bras=(60,-20,60,-20,60))
m('windmill',GD,"Comme en breakdance : tu roules d'une épaule à l'autre, jambes grandes ouvertes.","Sache faire la Windmill au sol, au sec. Mets un bonnet ou un casque, et des gants.",
 [("Penche-toi et pose les mains","Pose les deux mains devant toi, la jambe [de] part derrière.",("Plié",_,3,"Porte le poids."),("Part derrière",_,0,"Prêt à lancer."),"Buste en bas."),
  ("Lance les jambes et passe sur l'épaule","Balaie avec la jambe [de] et roule sur l'épaule [ge].",("Part en l'air",_,0,"Écarté."),("Balaie en l'air",_,0,"Écarté."),"Bras [g] replié sous toi.","L'ordre exact des mains et de l'épaule se voit mal."),
  ("Roule sur le haut du dos","Laisse passer le dos, jambes en V.",("Tendu en V",_,0,"Haut."),("Tendu en V",_,0,"Plus bas."),"Dos rond, menton rentré, bassin décollé."),
  ("Passe sur l'autre épaule","Continue jusqu'à revenir face à la glace et pose les mains.",("Tendu en V",_,0,"Passe au ras de la glace."),("Tendu en V",_,0,"Haut."),"Les mains relancent devant la poitrine."),
  ("Enchaîne","Repars sur l'épaule, puis sur le dos, sans fermer les jambes.",("Reste ouvert",_,0,"Garde l'élan."),("Reste ouvert",_,0,"Garde l'élan."),"Une épaule, le dos, l'autre épaule."),
  ("Sors","Replie les jambes sous toi, pousse sur les mains et relève-toi.",("Replié sous toi",_,2,"À plat."),("Replié sous toi",_,2,"À plat."),"Relève le buste en dernier.")],
 poses(6,[(0,f(H=84,b=30,c=(-3,-3),w=.1,g=(0,-4,0),d=(-30,12,0),yd=6,td=-20)),(.6,dict(H=56,b=80,c=(-8,-3),mg=(1,48,-20,10),md=(1,48,20,10),d=(-74,20,0),yd=14,td=-30)),(1,dict(H=58,b=84,d=(-70,40,0),yd=30)),
  (1.25,dict(rc=1,H=60,b=50,flip=(-50,10),g=(-20,-30,0),yg=20,d=(-52,58,0),yd=26,tg=-30,td=-30)),(1.6,dict(H=50,b=16,flip=(-94,44),g=(-6,-46,0),yg=-16,d=(-6,72,0),yd=0,bras=(6,20,60,-10,110),mg=(.3,40,-10,10),md=(1,44,26,10),nez=20)),
  (2,dict(H=40,b=14,flip=(-93,90),g=(10,-22,0),yg=-44,d=(10,84,0),yd=10,mg=(0,40,-10,10),md=(0,44,26,10),bras=(4,20,50,-10,120),nez=30)),
  (2.5,dict(H=38,b=22,flip=(-82,140),g=(26,-50,0),d=(26,72,0),yg=-26,yd=-14,bras=(20,10,40,-10,110))),(3,dict(H=33,b=24,flip=(-79,180),g=(30,-62,0),d=(30,62,0),yg=-22,yd=-22)),(3.5,dict(H=42,b=16,flip=(-90,240),g=(12,-84,0),d=(12,22,0),yg=8,yd=-40,bras=(50,-10,4,20,120))),
  (3.8,dict(H=44,b=8,flip=(-98,300),mg=(1,46,-18,10),md=(.6,46,18,10),nez=10,g=(0,-76,0),d=(0,40,0),yg=2,yd=-26)),(4,dict(H=50,g=(0,-58,0),d=(0,58,0),yg=-10,yd=-10,flip=(-104,350),md=(1,46,18,10))),
  (4.25,dict(H=42,b=12,flip=(-95,428),mg=(.1,40,-10,10),md=(.6,44,24,10),g=(4,-26,0),d=(4,80,0),yg=-40,yd=6,nez=25,bras=(4,20,50,-10,120))),(4.55,dict(H=37,b=22,flip=(-82,500),mg=(0,40,-10,10),md=(0,44,24,10),g=(26,-52,0),d=(26,70,0),yg=-26,yd=-16,bras=(20,10,40,-10,110))),(4.75,dict(H=33,b=24,flip=(-79,540),g=(30,-62,0),d=(30,62,0),yg=-22,yd=-22)),
  (5,dict(H=42,b=16,flip=(-90,606),g=(12,-74,0),d=(12,24,0),yg=6,yd=-34,bras=(50,-10,4,20,120))),(5.2,dict(H=48,b=10,bras=(60,-20,60,-20,60),flip=(-96,684),mg=(1,46,-18,10),md=(1,46,18,10),g=(6,-40,0),d=(6,40,0),yg=-14,yd=-14,nez=5)),(5.35,dict(H=50,b=36,flip=(-58,720),g=(10,-20,0),d=(10,20,0),yg=2,yd=2,tg=-20,td=-20)),
  (5.55,dict(rc=0,H=48,b=60,flip=(0,720),c=(-6,0),g=(0,-12,0),d=(0,12,0),yg=0,yd=0,tg=0,td=0,mg=(.7,46,-18,10),md=(.7,46,18,10))),(5.75,dict(H=66,b=40,mg=(0,46,-18,10),md=(0,46,18,10),nez=0)),(6,f(flip=(0,720)))],
  [[0,0],[1,-20],[2,-100],[3,-190],[4,-290],[5,-420],[6,-450]],[[0,40],[1,20],[2,0],[6,0]],vue=30,monde=0),
 "Moyenne : une vidéo muette, relue au ralenti.",erreurs=["Tes jambes se serrent : la rotation s'arrête.","Tu essaies directement sur la glace : apprends-la d'abord au sol, au sec."],
 alerte="Figure de breakdance : apprends-la d'abord au sol, avec un tapis. Sur la glace, garde un bonnet épais ou un casque.")

F.ecrire(ICI+'/../www/moves.js','LOT FREESTYLE 5','outils/mouvements-lot-5.py')
