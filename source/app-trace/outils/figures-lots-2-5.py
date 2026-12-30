"""Écrit les figures des lots 2 à 5 (1re à 8e Lame) dans www/figures.js. Fiches : fiches-artistique/fiches-lot-N.json"""
import math,os,sys
ICI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ICI)
from art import anim as anim_,I
# hauteurs du bassin écrites avec 88 pour « debout » : l'app demande environ 100 pour une jambe presque tendue
def haut(h):return h if h<=80 else 80+(h-80)*2.4 if h<=88 else max(h,min(103.5,99.2+(h-88)*.62))
anim=lambda n,psi,v,P,corps,*a,**k:anim_(n,psi,v,P,[[c[0],round(haut(c[1]),1),*c[2:]] for c in corps],*a,**k)
from fiche import Fiches
PRE={'slalom-avant':['citron-avant','chasse-neige'],'citron-arriere':['citron-avant'],'fente-laterale-avant':['citron-avant','slalom-avant'],'fente-laterale-arriere':['fente-laterale-avant','citron-arriere'],
 'cigogne-arriere':['cigogne-avant','citron-arriere'],'chasse-avant':['fente-laterale-avant','cigogne-avant'],'retournement-deux-pieds':['slalom-avant','citron-arriere'],'saut-demi-tour':['petit-saut-sur-place','retournement-deux-pieds'],
 'pirouette-deux-pieds':['slalom-avant','citron-avant'],'chasse-arriere':['chasse-avant','cigogne-arriere','fente-laterale-arriere'],'pas-de-geant':['cigogne-avant','petit-saut-sur-place'],'balance':['chasse-avant','cigogne-avant'],
 'petit-aigle':['slalom-avant'],'demi-flip':['trois-dehors-avant','saut-de-valse','pas-de-geant'],'cross-roll-avant':['croise-avant','balance','trois-dehors-avant'],'cafetiere':['cigogne-avant'],
 'saut-de-trois':['trois-dehors-avant','saut-de-valse'],'pirouette-dehors-arriere':['pirouette-un-pied']}
F=Fiches([ICI+'/../../fiches-artistique/fiches-lot-%d.json'%k for k in(2,3,4,5)])
def fig(src,*a,**k):
    e=[x.replace('tu restes bloquée, jambes écartées','tu restes coincé, jambes écartées') for x in F.F[src]['erreurs']]
    F.fig(src,*a,pre=PRE.get(src,[]),erreurs=e,**k)
rad=math.pi/180
Z=lambda n,v=0:[[0,v],[n,v]]
add=lambda K,c:[[t,h+c] for t,h in K]
MIR=['Vue normale','Vue en miroir'];AV='Vers l’avant';AR='Vers l’arrière'
OUV=[84,-6,84,-6,8];DEV=[28,-22,28,-22,18];HAN=[96,-24,96,-24,146]
b=lambda t,B:[t]+B
def ecarte(v,H,l0,lm,l1,sens=1):
    """Les deux pieds s'écartent puis se rapprochent : la lame suit toujours sa trace. H : cap du pied droit, dont les valeurs sont mises à l'échelle."""
    n=H[-1][0];N=int(n*100)
    aire=lambda s:sum(max(0,s*math.tan(I(H,k/100)*rad)*sens)*I(v,k/100)/100 for k in range(N))
    a,c=(lm-l0)/aire(1),(lm-l1)/aire(-1)
    f=lambda t:math.tan(I(H,t)*rad)*(a if I(H,t)*sens>0 else c)
    L=[];C=[];l=l0
    for k in range(N+1):
        t=k/100
        if k%10==0:L.append([t,round(l,2)]);C.append([t,round(math.atan(f(t))/rad,2)])
        l+=sens*f(t)*I(v,t)/100
    neg=lambda K:[[t,-x] for t,x in K];un=[[0,1],[n,1]]
    return{'g':{'att':un,'cap':neg(C),'lat':neg(L)},'d':{'att':un,'cap':C,'lat':L}}

# ================================================================ 1re Lame
v=[[0,8],[1,34],[2,46],[3,46],[4,44],[5,42]]
fig('citron-avant',MIR,"Avancer sans lever les pieds : ils s'écartent, puis se referment, et dessinent un citron sur la glace.",
 "Sache glisser debout sur deux pieds, genoux souples.",
 [("Pars en V","Talons joints, pointes ouvertes, presque à l'arrêt.",(AV,"plat",2,"milieu","Pointe vers l'extérieur."),(AV,"plat",2,"milieu","Pointe vers l'extérieur."),"Buste droit, bras sur les côtés."),
  ("Plie et ouvre","Plie les genoux et laisse les deux pieds s'écarter en même temps.",("S’écarte","int",2,"milieu","Pousse sur la carre intérieure, sans quitter la glace."),("S’écarte","int",2,"milieu","Pousse en même temps que l'autre."),"Regarde devant toi."),
  ("Arrête l'écart","Arrête d'ouvrir quand les pieds sont un peu plus larges que les épaules.",(AV,"int",2,"milieu","Jambe presque tendue."),(AV,"int",2,"milieu","Jambe presque tendue."),"Reste droit au milieu.","La largeur exacte n'est pas donnée par les sources. Trop large, on reste coincé."),
  ("Rentre les pointes","Tourne les pointes l'une vers l'autre et rapproche les pieds.",("Se rapproche","int",2,"milieu","La pointe rentre, le pied suit."),("Se rapproche","int",2,"milieu","La pointe rentre, le pied suit."),"Buste droit, bras calmes."),
  ("Referme","Ramène les pieds joints et parallèles, puis recommence sans t'arrêter.",(AV,"plat",2,"milieu","À plat, prêt à repartir."),(AV,"plat",2,"milieu","À plat, prêt à repartir."),"Genoux souples.")],
 anim(5,Z(5),v,Z(5),[[0,87,8,.5,0,0,0],[.7,78,14,.5,0,-3,0],[1.4,76,14,.5,0,-3,0],[2.4,82,9,.5,0,0,0],[3.2,79,12,.5,0,-2,0],[4.2,85,8,.5,0,0,0],[5,86,8,.5,0,0,0]],
  ecarte(v,[[0,28],[.9,28],[1.6,20],[2.4,0],[3.1,-22],[3.9,-22],[4.5,-7],[5,0]],9,31,8),[b(0,OUV),b(5,OUV)],Z(5),{'g':[[0,5]],'d':[[0,5]]},{'g':0,'d':0},150))

v=[[0,52],[1,48],[2,38],[3,22],[4,7],[4.5,0],[5,0]]
H=[[0,0],[1.8,0],[2.5,-14],[3.2,-26],[3.8,-31],[5,-31]];L=[[0,8],[1.9,8],[3,17],[4,24],[4.5,25],[5,25]]
fig('chasse-neige',MIR,"Le premier freinage : les talons s'écartent et les lames raclent la glace.",
 "Sache glisser debout sur deux pieds. Fais d'abord le geste à la balustrade.",
 [("Glisse sur deux pieds","Avance tout droit, lentement, pieds parallèles.",(AV,"plat",2,"milieu","Sous la hanche."),(AV,"plat",2,"milieu","Sous la hanche."),"Buste droit, bras sur les côtés ou devant."),
  ("Plie les genoux","Descends sans casser à la taille.",(AV,"plat",2,"milieu","Poids au milieu de la lame."),(AV,"plat",2,"milieu","Poids au milieu de la lame."),"Le dos reste droit."),
  ("Pousse les talons dehors","Écarte les talons plus que les pointes : les pieds forment un V à l'envers.",("Le talon s’écarte","plat",2,"milieu","Presque à plat, à peine sur l'intérieur."),("Le talon s’écarte","plat",2,"milieu","Presque à plat, à peine sur l'intérieur."),"Regarde devant toi."),
  ("Racle la glace","Continue de pousser : les lames font un peu de neige de chaque côté.",("Racle","plat",2,"milieu","Pousse la neige vers l'extérieur."),("Racle","plat",2,"milieu","Pousse la neige vers l'extérieur."),"Genoux pliés, buste droit."),
  ("Arrête-toi","Reste dans cette position jusqu'à l'arrêt complet.",("Arrêté","plat",2,"milieu","Pointe vers l'intérieur."),("Arrêté","plat",2,"milieu","Pointe vers l'intérieur."),"Pieds écartés, buste droit.")],
 anim(5,Z(5),v,Z(5),[[0,87,8,.5,0,0,0],[1,85,9,.5,0,0,0],[1.9,76,14,.5,0,-4,0],[3,73,14,.5,0,-5,0],[4.2,73,14,.5,0,-5,0],[5,75,12,.5,0,-4,0]],
  {'g':{'att':Z(5,1),'cap':[[t,-h] for t,h in H],'lat':[[t,-l] for t,l in L]},'d':{'att':Z(5,1),'cap':H,'lat':L}},[[0,60,-16,60,-16,12],[5,60,-16,60,-16,12]],Z(5),{'g':[[0,5]],'d':[[0,5]]},{'g':0,'d':0},150,extra='derape:.94,'))

fig('petit-saut-sur-place',MIR,"Quitter la glace des deux pieds en même temps, sans avancer ni tourner.",
 "Tiens debout à l'arrêt, genoux souples. Commence près de la balustrade.",
 [("Place-toi","À l'arrêt, pieds parallèles sous les hanches.",("Reste en place","plat",2,"milieu","À plat."),("Reste en place","plat",2,"milieu","À plat."),"Buste droit, mains devant toi à hauteur de taille."),
  ("Plie","Plie les deux genoux.",("Reste en place","plat",2,"milieu","Poids au milieu de la lame."),("Reste en place","plat",2,"milieu","Poids au milieu de la lame."),"Le buste ne se penche pas."),
  ("Saute","Pousse des deux pieds vers le haut, de quelques centimètres.",("En l’air",None,0,None,"Quitte la glace en même temps que l'autre."),("En l’air",None,0,None,"Quitte la glace en même temps que l'autre."),"Regarde devant toi.","Le mouvement des bras est déduit."),
  ("Reçois-toi","La pointe touche d'abord, puis toute la lame.",("Se pose","plat",2,"avant","De la pointe vers la lame."),("Se pose","plat",2,"avant","De la pointe vers la lame."),"Plie dès que tu touches."),
  ("Amortis","Descends encore un peu dans les genoux, puis stabilise-toi.",("Reste en place","plat",2,"milieu","À plat."),("Reste en place","plat",2,"milieu","À plat."),"Buste droit, mains devant.")],
 anim(5,Z(5),Z(5),Z(5),[[0,87,8,.5,0,0,0],[1,85,9,.5,0,0,0],[1.8,72,18,.5,0,-6,0],[2.25,93,6,.5,0,0,0],[2.6,91,6,.5,0,0,0],[2.95,90,7,.5,0,0,0],[3.5,72,18,.5,0,-6,0],[4.2,74,16,.5,0,-5,0],[5,86,8,.5,0,0,0]],
  {'g':{'att':Z(5,1),'cap':Z(5,-3),'lat':Z(5,-9)},'d':{'att':Z(5,1),'cap':Z(5,3),'lat':Z(5,9)}},[b(0,DEV),b(1.8,DEV),[2.4,28,2,28,2,18],b(3,DEV),b(5,DEV)],Z(5),{'g':[[0,2.25],[2.95,5]],'d':[[0,2.25],[2.95,5]]},{'g':0,'d':0},45,
  saut=[[0,0],[2.25,0],[2.6,8],[2.95,0],[5,0]],tangage={c:[[0,0],[1.9,0],[2.25,-16],[2.6,-26],[2.95,-16],[3.2,0],[5,0]] for c in'gd'}))

# ================================================================ 2e Lame
C=[[0,0],[1,0],[1.5,-22],[2,-30],[2.6,-14],[3,0],[3.5,22],[4,30],[4.6,14],[5,0]]
fig('slalom-avant',['Commence à gauche','Commence à droite'],"Dessiner des courbes sur deux pieds serrés, en tournant seulement les hanches.",
 "Sache faire le citron avant et le chasse-neige.",
 [("Prends de l'élan","Avance tout droit, pieds parallèles et serrés.",(AV,"plat",2,"milieu","À plat."),(AV,"plat",2,"milieu","À plat."),"Mains sur les hanches, épaules face à la marche."),
  ("Plie et tourne à [ge]","Plie les genoux : les deux pieds tournent ensemble vers la [ge].",("Tourne vers la [ge]","ext",2,"milieu","Carre extérieure."),("Tourne vers la [ge]","int",2,"milieu","Carre intérieure."),"Les épaules restent face à la marche."),
  ("Remonte au centre","Tends les jambes en revenant vers la ligne.",(AV,"plat",2,"milieu","À plat, le temps de changer."),(AV,"plat",2,"milieu","À plat, le temps de changer."),"Seules les hanches ont tourné."),
  ("Plie et tourne à [de]","Plie de nouveau : les deux pieds tournent ensemble vers la [de].",("Tourne vers la [de]","int",2,"milieu","Carre intérieure."),("Tourne vers la [de]","ext",2,"milieu","Carre extérieure."),"Épaules toujours face à la marche."),
  ("Reviens et enchaîne","Remonte vers la ligne et repars de l'autre côté.",(AV,"plat",2,"milieu","À plat."),(AV,"plat",2,"milieu","À plat."),"Mains sur les hanches. Une entraîneuse les garde devant ; le test les demande sur les hanches.")],
 anim(5,C,Z(5,64),C,[[0,87,8,.5,0,0,0],[1,86,8,.5,0,0,0],[1.6,75,15,.5,5,-4,0],[2.1,76,15,.5,4,-4,0],[2.9,87,8,.5,0,0,0],[3.6,75,15,.5,-5,-4,0],[4.1,76,15,.5,-4,-4,0],[4.9,87,8,.5,0,0,0]],
  {'g':{'att':Z(5,1),'cap':C,'lat':Z(5,-7)},'d':{'att':Z(5,1),'cap':C,'lat':Z(5,7)}},[b(0,HAN),b(5,HAN)],Z(5),{'g':[[0,5]],'d':[[0,5]]},{'g':0,'d':0},25))

v=[[0,8],[1,32],[2,42],[3,42],[4,40],[5,38]]
fig('citron-arriere',MIR,"Reculer sans lever les pieds : les talons s'écartent, puis se rapprochent.",
 "Sache faire le citron avant et reculer en levant les pieds.",
 [("Pointes jointes","Pointes proches, talons ouverts, presque à l'arrêt.",(AR,"plat",2,"milieu","Talon vers l'extérieur."),(AR,"plat",2,"milieu","Talon vers l'extérieur."),"Regarde derrière toi avant de partir."),
  ("Plie et pousse","Plie les genoux et pousse les deux talons vers l'extérieur.",("S’écarte en reculant","int",2,"avant","Sur l'avant de la lame, sans les dents."),("S’écarte en reculant","int",2,"avant","Pousse en même temps que l'autre."),"Buste droit."),
  ("Arrête l'écart","Pieds plus larges que les épaules, cesse d'ouvrir.",(AR,"int",2,"milieu","Jambe presque tendue."),(AR,"int",2,"milieu","Jambe presque tendue."),"Reste droit au milieu."),
  ("Remonte et serre","Rapproche les talons pendant que les jambes se tendent.",("Se rapproche","int",2,"milieu","Le talon rentre, le pied suit."),("Se rapproche","int",2,"milieu","Le talon rentre, le pied suit."),"Bras calmes sur les côtés."),
  ("Remets les pieds parallèles","Pieds proches et parallèles, puis recommence.",(AR,"plat",2,"milieu","À plat."),(AR,"plat",2,"milieu","À plat, sans cogner l'autre."),"Genoux souples.")],
 anim(5,Z(5,180),v,Z(5),[[0,87,8,.5,0,0,0],[.7,79,11,.5,0,-2,0],[1.4,77,11,.5,0,-2,0],[2.4,82,8,.5,0,0,0],[3.2,80,10,.5,0,-1,0],[4.2,85,9,.5,0,0,0],[5,86,9,.5,0,0,0]],
  ecarte(v,[[0,-28],[.9,-28],[1.6,-20],[2.4,0],[3.1,22],[3.9,22],[4.5,7],[5,0]],10.5,32,9,-1),[b(0,OUV),b(5,OUV)],Z(5),{'g':[[0,5]],'d':[[0,5]]},{'g':0,'d':0},205))

C=[[0,0],[1,-10],[2,-25],[4,-45],[5,-60]]
CO=[[0,87,9,.5,3,0,0],[.7,84,10,.5,3,0,0],[1.4,75,16,.4,4,-4,-1],[2.4,64,22,.05,6,-10,-7],[3,62,22,0,6,-11,-8],[3.8,62,22,0,6,-11,-8],[4.5,76,14,.3,4,-4,-3],[5,86,9,.5,3,0,0]]
fig('fente-laterale-avant',['Cercle à gauche','Cercle à droite'],"Sur un cercle, pousser de côté et rester bas sur le pied intérieur, l'autre jambe tendue sur le côté.",
 "Sache faire le citron avant et le slalom avant.",
 [("Pieds joints","Avance sur un cercle vers la [ge], pieds proches et parallèles.",(AV,"ext",2,"milieu","Côté centre, carre extérieure (dehors)."),(AV,"int",2,"milieu","Carre intérieure."),"Tout le corps penche un peu vers le centre.","La carre du pied [d] est déduite."),
  ("Plie","Plie les deux genoux.",(AV,"ext",2,"milieu","Garde la courbe."),(AV,"int",2,"milieu","Prêt à pousser."),"Buste droit."),
  ("Pousse sur le côté","Le pied [d] pousse vers l'extérieur du cercle et s'écarte.",(AV,"ext",3,"milieu","Prend le poids, genou plié."),("Pousse de côté","int",1,"milieu","Avec toute la lame, pas avec la pointe."),"Bras ouverts sur les côtés."),
  ("Tiens la fente","Reste bas sur le pied [g], jambe [d] tendue sur le côté.",(AV,"ext",3,"milieu","Genou bien plié, carre tenue."),("Tendu sur le côté",None,0,None,"Au ras de la glace, un peu en arrière."),"Buste droit, tout le corps penche vers le centre.","Sur les images, le patin tendu paraît encore toucher la glace. Aucun texte ne le précise."),
  ("Ramène","Ramène le pied [d] à côté de l'autre pendant que les jambes se tendent.",(AV,"ext",2,"milieu","Garde le cercle."),("Revient à côté","int",1,"milieu","Se repose, pieds joints."),"Reviens pieds joints avant de recommencer.")],
 anim(5,C,Z(5,78),C,CO,{'g':{'att':Z(5,1),'cap':C,'lat':Z(5,-7)},'d':{'att':Z(5,1),'cap':[[0,0],[1,-10],[1.7,-14],[2.3,-14],[3,-26],[4,-36],[4.6,-62],[5,-60]],'av':[[0,0],[1.5,0],[2.6,-12],[4,-12],[4.7,0]],'lat':[[0,7],[1.4,7],[2,28],[2.7,57],[3.1,61],[3.8,61],[4.4,34],[4.8,10],[5,7]]}},
  [b(0,OUV),[3,88,-2,88,-2,6],b(5,OUV)],C,{'g':[[0,5]],'d':[[0,2.75],[4.05,5]]},{'g':0,'d':2.5},20))

LE='libre'
fig('cigogne-avant',['Appui pied gauche','Appui pied droit'],"Glisser tout droit sur un seul pied, l'autre levé à côté.",
 "Sache glisser sur deux pieds pendant 3 ou 4 secondes.",
 [("Prends de l'élan","Avance tout droit, pieds parallèles.",(AV,"plat",2,"milieu","À plat."),(AV,"plat",2,"milieu","À plat."),"Buste droit, bras ouverts sur les côtés."),
  ("Glisse pieds serrés","Rapproche les pieds et reste ainsi 2 secondes.",(AV,"plat",2,"milieu","Genou souple."),(AV,"plat",2,"milieu","Genou souple."),"Ventre serré, regard devant."),
  ("Passe sur le pied [g]","Mets tout le poids sur le pied [g], puis lève à peine le pied [d].",(AV,"plat",3,"milieu","Tête, hanche et genou au-dessus de lui."),("Se lève",None,0,None,"Quitte à peine la glace."),"Les épaules restent de niveau.","L'alignement de la tête, de la hanche et du genou vient d'une autre leçon de glisse sur un pied."),
  ("Tiens 3 secondes","Laisse glisser sans bouger.",(AV,"plat",3,"milieu","Genou souple."),("Levé à côté",None,0,None,"Près de la jambe d'appui."),"Bras immobiles, regard devant.","La hauteur du pied levé est estimée d'après des images."),
  ("Repose","Repose le pied [d] à côté de l'autre.",(AV,"plat",2,"milieu","À plat."),("Revient à côté","plat",2,"milieu","Se pose en douceur."),"Reste droit.")],
 anim(5,Z(5),Z(5,62),Z(5),[[0,86,9,.5,0,0,0],[1.4,85,9,.5,0,0,0],[2,84,10,.05,0,0,0],[3,84,10,0,0,0,0],[4,84,10,0,0,0,0],[4.6,84,10,.3,0,0,0],[5,86,9,.5,0,0,0]],
  {'g':{'att':Z(5,1),'cap':Z(5),'lat':[[0,-9],[.8,-6],[1.4,-6],[2.1,0],[4.1,0],[4.7,-6],[5,-6]]},'d':{'att':[[0,1],[1.95,1],[2.3,0],[4.1,0],[4.5,1]],'cap':Z(5),'lat':[[0,9],[.8,6],[1.4,6],[2.1,12],[4.1,12],[4.7,7],[5,7]],LE:[[0,0,12,0],[2.3,-3,13,2],[3,-8,13,3],[4,-6,13,2],[4.5,0,11,0]]}},
  [b(0,OUV),b(5,OUV)],Z(5),{'g':[[0,5]],'d':[[0,2.02],[4.45,5]]},{'g':0,'d':[[0,0],[2.2,6],[3,17],[3.9,17],[4.4,3]]},30))

# ================================================================ 3e Lame
P=[[0,0],[1,-10],[2,-25],[4,-45],[5,-60]];C=add(P,180)
fig('fente-laterale-arriere',['Centre à ta droite','Centre à ta gauche'],"La même fente en reculant : le pied intérieur porte, l'autre jambe se tend sur le côté.",
 "Sache faire la fente latérale avant et le citron arrière.",
 [("Recule pieds joints","Recule sur un cercle, pieds proches et parallèles. Le centre est à ta [de].",(AR,"int",2,"milieu","Côté extérieur du cercle."),(AR,"ext",2,"milieu","Côté centre, carre extérieure (dehors)."),"Tout le corps penche un peu vers le centre. Regarde derrière toi.","Les carres sont déduites du sens de la courbe."),
  ("Plie","Plie les deux genoux.",(AR,"int",2,"milieu","Prêt à pousser."),(AR,"ext",2,"milieu","Garde la courbe."),"Buste droit."),
  ("Pousse sur le côté","Le pied [g] pousse vers l'extérieur du cercle et s'écarte.",("Pousse de côté","int",1,"milieu","Avec toute la lame, pas avec la pointe."),(AR,"ext",3,"milieu","Prend le poids, genou plié."),"Bras ouverts sur les côtés."),
  ("Tiens la fente","Reste bas sur le pied [d], jambe [g] tendue sur le côté.",("Tendu sur le côté",None,0,None,"Au ras de la glace."),(AR,"ext",3,"milieu","Genou bien plié, carre tenue."),"Buste droit, tout le corps penche vers le centre.","Sur les images, le patin tendu paraît encore toucher la glace."),
  ("Ramène","Ramène le pied [g] à côté de l'autre pendant que les jambes se tendent.",("Revient à côté","int",1,"milieu","Se repose, pieds joints."),(AR,"ext",2,"milieu","Garde le cercle."),"Reviens pieds joints avant de recommencer.")],
 anim(5,C,Z(5,74),P,[[k[0],k[1],k[2],1-k[3],-k[4],k[5],-k[6]] for k in CO],{'d':{'att':Z(5,1),'cap':P,'lat':Z(5,7)},'g':{'att':Z(5,1),'cap':[[0,0],[1,-10],[1.7,2],[2.3,2],[3,-20],[4,-38],[4.6,-62],[5,-60]],'av':[[0,0],[1.5,0],[2.6,8],[4,8],[4.7,0]],'lat':[[0,-7],[1.4,-7],[2,-28],[2.7,-57],[3.1,-61],[3.8,-61],[4.4,-34],[4.8,-10],[5,-7]]}},
  [b(0,OUV),[3,88,-2,88,-2,6],b(5,OUV)],add(P,6),{'d':[[0,5]],'g':[[0,2.75],[4.05,5]]},{'d':0,'g':2.5},195))

fig('cigogne-arriere',['Appui pied gauche','Appui pied droit'],"Reculer tout droit sur un seul pied, l'autre levé contre la jambe.",
 "Sache faire la cigogne avant et le citron arrière.",
 [("Prends de l'élan en reculant","Regarde derrière toi, puis recule tout droit sur les deux pieds.",(AR,"plat",2,"milieu","À plat."),(AR,"plat",2,"milieu","À plat."),"Buste droit, bras bas, devant toi ou sur les côtés."),
  ("Glisse pieds serrés","Rapproche les pieds, genoux souples.",(AR,"plat",2,"milieu","Genou souple."),(AR,"plat",2,"milieu","Genou souple."),"Mains à hauteur du nombril."),
  ("Monte le pied [d]","Fais glisser le pied [d] le long de la jambe d'appui.",(AR,"plat",3,"avant","Prend tout le poids."),("Monte contre la jambe",None,0,None,"Glisse le long du mollet."),"Buste à peine penché en avant, menton haut."),
  ("Tiens 3 secondes","Laisse glisser, jambes serrées.",(AR,"plat",3,"avant","Sur l'avant de la lame, sans les dents."),("Contre la jambe",None,0,None,"Reste serré contre l'autre."),"Bras ouverts et immobiles, regard devant."),
  ("Repose","Repose le pied [d] à côté de l'autre.",(AR,"plat",2,"milieu","À plat."),("Revient à côté","plat",2,"milieu","Se pose en douceur."),"Reste droit, bras ouverts.")],
 anim(5,Z(5,180),Z(5,56),Z(5),[[0,86,9,.5,0,0,0],[1.4,84,11,.5,0,0,0],[2,83,14,.05,0,1,0],[3,83,12,0,0,1,0],[4,83,11,0,0,1,0],[4.6,84,10,.3,0,0,0],[5,86,9,.5,0,0,0]],
  {'g':{'att':Z(5,1),'cap':Z(5),'lat':[[0,-9],[.8,-6],[1.4,-6],[2.1,0],[4.1,0],[4.7,-6],[5,-6]]},'d':{'att':[[0,1],[1.95,1],[2.3,0],[4.1,0],[4.5,1]],'cap':Z(5),'lat':[[0,9],[.8,6],[1.4,6],[2.1,12],[4.1,12],[4.7,7],[5,7]],LE:[[0,0,12,0],[2.3,0,13,2],[3,4,12,4],[4,4,12,4],[4.5,0,11,0]]}},
  [[0,50,-26,50,-26,16],[2.2,40,-22,40,-22,20],[3,84,-8,84,-8,8],[5,84,-8,84,-8,8]],Z(5),{'g':[[0,5]],'d':[[0,2.02],[4.45,5]]},{'g':0,'d':[[0,0],[2.2,6],[3,27],[3.8,27],[4.4,4]]},205))

# ================================================================ 4e Lame
C=[[0,8],[1,0],[2,-20],[3,-40],[4,-56],[5,-82],[6,-125]]
fig('chasse-avant',['Cercle à gauche','Cercle à droite'],"Un pas de danse sur un cercle : pousser, rassembler les pieds, lever, puis repousser.",
 "Sache faire la fente latérale avant et la cigogne avant.",
 [("Prépare la poussée","Glisse sur le pied [d], genou plié, l'autre pied tout près.",("Prêt à partir",None,0,None,"À côté, au ras de la glace."),(AV,"int",3,"milieu","Porte le poids."),"Buste tourné vers le centre du cercle, bras ouverts."),
  ("Pousse sur le pied [g]","Pousse avec le pied [d] et glisse sur le pied [g].",(AV,"ext",3,"milieu","Genou plié, carre extérieure (dehors)."),("Se tend derrière",None,0,None,"En arrière et sur le côté."),"Buste droit, bras le long du cercle."),
  ("Rassemble","Le pied [d] revient à côté pendant que tu montes, puis se pose.",(AV,"ext",2,"milieu","Le genou se tend."),("Revient et se pose","int",2,"milieu","Tout près de l'autre."),"Garde les bras calmes."),
  ("Lève le pied [g]","Le poids passe sur le pied [d], le pied [g] quitte la glace.",("Se lève à côté",None,0,None,"Près de la cheville, lame parallèle à la glace."),(AV,"int",3,"milieu","Porte le poids."),"Buste droit, bras ouverts."),
  ("Plie, puis repousse","Plie le genou [d], repose le pied [g] et pousse de nouveau.",("Se repose","ext",2,"milieu","Reprend le poids."),("Plie et pousse","int",2,"milieu","Pousse avec la lame, pas la pointe."),"Tourne un peu le buste vers le centre."),
  ("Termine sur le dehors","Tiens la courbe 3 secondes.",(AV,"ext",3,"milieu","Carre bien tenue."),("Tendu derrière",None,0,None,"Reste au-dessus de la trace."),"Bras ouverts, regard loin sur le cercle.","Le règlement demande cette sortie.")],
 anim(6,C,[[0,62],[6,72]],C,[[0,79,14,1,3,-3,5],[.7,75,16,1,4,-4,4],[1.2,76,15,.2,6,-4,-3],[2,81,11,0,6,-2,-5],[2.6,86,9,.4,4,0,-1],[3.2,85,9,1,4,0,5],[4.1,80,12,1,4,-2,5],[4.65,75,16,.9,5,-4,3],[5.2,76,14,.1,6,-3,-4],[6,81,12,0,6,-3,-5]],
  {'g':{'att':[[0,0],[.7,0],[1,1],[3.08,1],[3.35,0],[4.4,0],[4.7,1]],'cap':C,'lat':Z(6,-7),LE:[[0,2,-12,0],[.7,6,-12,-4],[3.35,0,-13,0],[4.4,2,-13,0]]},
   'd':{'att':[[0,1],[1.1,1],[1.4,0],[2.3,0],[2.6,1],[4.9,1],[5.2,0]],'cap':C,'lat':Z(6,7),LE:[[1.1,-12,14,16],[1.65,-46,32,32],[2.05,-32,24,20],[2.6,0,11,0],[4.9,-8,14,12],[5.4,-54,22,26],[6,-64,12,24]]}},
  [b(0,OUV),b(6,OUV)],[[0,0],[1,-14],[2,-28],[3,-48],[4,-66],[5,-94],[6,-135]],{'g':[[.97,3.12],[4.67,6]],'d':[[0,1.18],[2.57,4.95]]},{'g':[[0,4],[.8,2],[3.3,9],[4,11],[4.6,2]],'d':[[1.2,2],[1.65,13],[2.2,7],[2.5,2],[5,2],[5.5,15],[6,19]]},40,
  tangage={'d':[[0,0],[1.1,0],[1.6,-12],[2.4,0],[4.9,0],[5.5,-14],[6,-14]]}))

C=[[0,0],[1,-20],[2,-40],[3,-52],[4,-64]];P=[[0,0],[1,-20],[2,-42],[2.25,-62],[2.5,-130],[2.75,-198],[3,-218],[4,-240]]
K=[[0,0],[1,-20],[2,-42],[2.25,-60],[2.5,-140],[2.75,-218],[3,-231],[4,-244]]
fig('retournement-deux-pieds',['Courbe à gauche','Courbe à droite'],"Passer d'avant en arrière en gardant les deux pieds sur la glace.",
 "Sache faire le slalom avant et le citron arrière.",
 [("Place les pieds","Pousse, puis glisse sur une courbe vers la [ge], le pied [d] un peu devant.",(AV,"ext",2,"milieu","Presque à plat."),(AV,"int",2,"milieu","Un peu devant l'autre."),"Main [de] devant, main [ge] derrière : le buste se tourne avec elles."),
  ("Plie","Plie les genoux sans changer les bras.",(AV,"ext",2,"milieu","Genou souple."),(AV,"int",2,"milieu","Reste un peu devant."),"Le buste attend."),
  ("Monte et tourne","Remonte en allégeant les talons : les deux pieds font demi-tour ensemble.",("Pivote d’un demi-tour","change",2,"avant","Sur l'avant de la lame."),("Pivote d’un demi-tour","change",2,"avant","En même temps que l'autre."),"Les bras échangent leurs places."),
  ("Replie et bloque","Replie les genoux et arrête la rotation.",(AR,"int",2,"milieu","Presque à plat."),(AR,"ext",2,"milieu","Presque à plat."),"Main [ge] devant, main [de] derrière, buste bien tenu.")],
 anim(4,C,Z(4,66),P,[[0,86,9,.5,3,0,0],[1,84,10,.5,3,0,0],[1.85,75,16,.5,4,-4,0],[2.45,91,6,.5,1,0,0],[2.8,86,9,.5,-2,0,0],[3.2,76,16,.5,-3,-4,0],[4,82,12,.5,-3,-2,0]],
  {'g':{'att':Z(4,1),'cap':K,'lat':Z(4,-8),'av':[[0,-4],[2,-5],[2.25,-8],[2.75,-3],[3.05,5],[4,5]]},'d':{'att':Z(4,1),'cap':K,'lat':Z(4,8),'av':[[0,6],[2,6],[2.25,0],[2.75,-10],[3.05,-6],[4,-6]]}},
  [[0,110,-8,30,-6,10],[2,110,-8,30,-6,10],[2.5,80,-6,80,-6,10],[3,30,-6,105,-8,10],[4,30,-6,105,-8,10]],[[0,-22],[1,-42],[2,-66],[2.5,-122],[3,-190],[4,-210]],{'g':[[0,4]],'d':[[0,4]]},{'g':0,'d':0},40),
 conf="Bonne : une entraîneuse l'explique en détail. Pour revenir d'arrière en avant, elle fait alléger les pointes et tourner sur l'arrière de la lame.")

P=[[0,0],[2.1,0],[2.3,-18],[2.65,-90],[3,-172],[3.3,-180],[5,-180]]
fig('saut-demi-tour',['Tourne à gauche','Tourne à droite'],"Sauter des deux pieds, faire un demi-tour en l'air et repartir en arrière.",
 "Sache faire le petit saut sur place et le retournement sur deux pieds.",
 [("Glisse sur deux pieds","Avance tout droit, pieds parallèles à la largeur des hanches.",(AV,"plat",2,"milieu","À plat."),(AV,"plat",2,"milieu","À plat."),"Buste droit, bras ouverts sur les côtés."),
  ("Plie","Plie les deux genoux.",(AV,"plat",2,"milieu","Reste dans l'axe."),(AV,"plat",2,"milieu","Reste dans l'axe."),"Tourne un peu les épaules vers la [de] pour prendre l'élan.","La source se contredit sur le sens de l'élan. L'app arme du côté opposé à la rotation."),
  ("Saute et tourne","Saute d'abord vers le haut, puis laisse le corps tourner vers la [ge].",("En l’air",None,0,None,"Quitte la glace en même temps que l'autre."),("En l’air",None,0,None,"Reste près de l'autre."),"Épaules et tête mènent la rotation, bras près du corps.","La position des bras est lue sur des images sombres."),
  ("Reçois-toi en arrière","La pointe touche d'abord, puis toute la lame.",(AR,"plat",2,"milieu","Se pose en même temps que l'autre."),(AR,"plat",2,"milieu","Se pose en même temps que l'autre."),"Bloque les épaules et ouvre les bras."),
  ("Tiens","Recule tout droit, genoux pliés.",(AR,"plat",2,"milieu","À plat."),(AR,"plat",2,"milieu","À plat."),"Buste droit, bras ouverts.")],
 anim(5,Z(5),[[0,60],[3,56],[5,46]],P,[[0,86,9,.5,0,0,0],[1,84,10,.5,0,0,0],[1.85,71,19,.5,0,-6,0],[2.25,94,6,.5,0,0,0],[2.65,92,5,.5,0,0,0],[3,90,8,.5,0,0,0],[3.5,71,19,.5,0,-6,0],[4.3,74,17,.5,0,-5,0],[5,80,13,.5,0,-2,0]],
  {'g':{'att':Z(5,1),'cap':P,'lat':[[0,-9],[2.2,-9],[2.6,-7],[3,-9],[5,-9]]},'d':{'att':Z(5,1),'cap':P,'lat':[[0,9],[2.2,9],[2.6,7],[3,9],[5,9]]}},
  [b(0,OUV),[1.8,70,-14,70,-14,14],[2.4,30,-14,30,-14,60],[2.8,40,-12,40,-12,50],[3.3,84,-4,84,-4,8],[5,84,-4,84,-4,8]],[[0,0],[1,0],[1.8,18],[2.2,0],[2.5,-70],[3,-176],[3.4,-182],[5,-180]],{'g':[[0,2.25],[3,5]],'d':[[0,2.25],[3,5]]},{'g':0,'d':0},45,
  saut=[[0,0],[2.25,0],[2.62,16],[3,0],[5,0]],tangage={c:[[0,0],[1.95,0],[2.25,-20],[2.6,-28],[3,-18],[3.25,0],[5,0]] for c in'gd'}))

P=[[0,0],[.6,-22],[1,-52],[1.6,-120],[2,-178],[2.5,-240],[3,-312],[3.5,-640],[3.95,-985],[4.2,-1040],[5,-1108]]
fig('pirouette-deux-pieds',['Tourne à gauche','Tourne à droite'],"Entrer sur une courbe qui se resserre, puis tourner sur place, les deux lames sur la glace.",
 "Sache faire le slalom avant et le citron avant.",
 [("Pars en T","Place le pied [g] devant, son talon contre l'autre pied, et pousse avec le pied [d].",("Part devant","plat",2,"milieu","Pointe dans le sens du départ."),("Pousse","int",2,"milieu","Pousse avec toute la lame."),"Main [ge] devant, main [de] derrière."),
  ("Glisse en courbe","Suis une courbe vers la [ge] qui se resserre, comme un demi-cœur.",(AV,"ext",2,"milieu","Devant."),(AV,"int",2,"milieu","Derrière."),"Penche-toi vers le centre, bras inchangés."),
  ("Pousse autour","Le pied [d] pousse en demi-cercle, de l'arrière vers l'avant.",("Devient le pivot","ext",2,"avant","La glisse s'arrête."),("Pousse en demi-cercle","int",2,"milieu","Trace un arc autour de l'autre."),"Ventre serré. Le bras [g] tire en arrière, le bras [d] vient autour."),
  ("Tourne","Rapproche les pieds et serre les bras devant la poitrine.",("Tourne sur place","plat",2,"avant","Sur l'avant arrondi de la lame, talon à peine allégé."),("Tourne sur place","plat",2,"avant","Pointe tournée vers l'autre."),"Buste droit et gainé. Vise 2 tours."),
  ("Sors","Le pied [g] pousse, puis tu pars en arrière sur le pied [d].",("Pousse, puis se tend",None,0,None,"Se tend derrière, en diagonale."),(AR,"ext",3,"milieu","Longue courbe, genou plié."),"Bloque la rotation et ouvre les bras.")],
 anim(5,[[0,0],[.6,-24],[1,-55],[1.6,-125],[2,-185],[2.4,-230],[3.95,-230],[4,-840],[5,-925]],[[0,30],[.7,78],[1.5,76],[2,56],[2.5,10],[2.7,0],[3.95,0],[4.25,44],[5,56]],P,
  [[0,80,14,.7,2,-3,0],[.8,79,14,.5,6,-3,0],[1.6,77,14,.5,8,-3,0],[2.2,78,13,.4,4,-2,0],[2.7,82,9,.4,0,0,0],[3.2,87,6,.5,0,0,0],[3.85,87,6,.5,0,0,0],[4.25,78,14,.95,-5,-3,3],[5,80,14,1,-7,-3,0]],
  {'g':{'att':[[0,1],[4.05,1],[4.35,0]],'cap':[[0,0],[.6,-20],[1,-50],[1.6,-120],[2,-180],[2.5,-240],[3,-308],[3.5,-632],[3.95,-976],[4.3,-1040]],'av':[[0,19],[.6,16],[1,10],[2,5],[2.5,0],[5,0]],'lat':[[0,-3],[1,-7],[2.6,-6],[3.1,-9],[3.95,-9],[4.3,-12]],LE:[[4,0,-10,0],[4.35,-14,-24,-14],[4.7,-50,-18,-24],[5,-66,-14,-24]]},
   'd':{'att':Z(5,1),'cap':[[0,55],[.3,45],[.7,-14],[1,-54],[1.6,-122],[2,-184],[2.5,-254],[3,-322],[3.5,-648],[3.95,-994],[4.2,-1048],[5,-1104]],'av':[[0,-15],[.6,-13],[1,-9],[2,-8],[2.35,-10],[2.75,6],[3.05,0],[5,0]],'lat':[[0,4],[.5,9],[1,8],[2,9],[2.35,28],[2.75,24],[3.1,9],[3.95,9],[4.3,0],[5,0]]}},
  [[0,25,-8,105,-10,10],[2,25,-8,105,-10,10],[2.7,84,-4,60,-6,10],[3.2,20,-20,20,-20,95],[3.8,20,-20,20,-20,95],[4.25,84,-4,84,-4,10],[5,86,-2,86,-2,6]],
  [[0,-4],[1,-52],[2,-176],[2.5,-246],[3,-318],[3.5,-646],[3.95,-990],[4.2,-1038],[5,-1096]],{'g':[[0,4.15]],'d':[[0,5]]},{'g':[[0,0],[4.2,2],[4.7,14],[5,18]],'d':0},35,tangage={'g':[[0,0],[4.1,0],[4.7,-14],[5,-16]]}))

# ================================================================ 5e Lame
P=[[0,0],[1,-20],[2,-36],[3,-52],[4,-78],[5,-125]];C=add(P,180)
fig('chasse-arriere',['Centre à ta droite','Centre à ta gauche'],"Le chassé en reculant : pousser, rassembler les pieds, lever, puis repousser sur un long dehors.",
 "Sache faire le chassé avant, la cigogne arrière et la fente latérale arrière.",
 [("Glisse sur le pied [d]","Recule sur un cercle, genou [d] plié. Le centre est à ta [de].",("Tendu devant",None,0,None,"S'allonge après sa poussée."),(AR,"ext",3,"milieu","Porte le poids, carre extérieure (dehors)."),"Buste droit, un peu tourné vers le centre. Bras ouverts."),
  ("Rassemble","Ramène le pied [g] à côté pendant que le genou [d] se tend.",("Revient à côté",None,0,None,"Tout près de l'autre."),(AR,"ext",3,"milieu","Garde la courbe."),"Bras posés le long du cercle."),
  ("Passe sur le pied [g]","Pose le pied [g], puis lève le pied [d] tout près.",(AR,"int",3,"milieu","Prend le poids."),("Se lève à côté",None,0,None,"Lame parallèle à la glace."),"Buste droit, sans tomber vers le centre."),
  ("Plie et repousse","Plie le genou [g], pousse, puis repose le pied [d].",("Plie et pousse","int",2,"milieu","Pousse, puis se tend devant."),("Se repose","ext",2,"milieu","Reprend le poids."),"Buste droit."),
  ("Termine sur un long dehors","Tiens la courbe arrière.",("Tendu",None,0,None,"Au-dessus de la glace."),(AR,"ext",3,"milieu","Longue courbe, carre bien tenue."),"Bras ouverts sur les côtés.","Le règlement demande cette sortie.")],
 anim(5,C,[[0,62],[5,68]],P,[[0,77,15,1,-5,-3,4],[1,81,11,1,-5,-1,4],[1.6,86,9,.9,-4,0,3],[2.2,85,9,.3,-4,0,-3],[2.8,82,11,0,-4,-1,-5],[3.4,75,16,.1,-5,-4,-4],[3.9,76,15,.8,-6,-4,2],[4.4,78,14,1,-6,-3,4],[5,81,12,1,-6,-3,5]],
  {'d':{'att':[[0,1],[2.08,1],[2.35,0],[3.3,0],[3.6,1]],'cap':P,'lat':Z(5,7),LE:[[2.1,0,12,0],[2.6,0,13,0],[3.3,0,13,0]]},
   'g':{'att':[[0,0],[1.6,0],[1.9,1],[3.75,1],[4.05,0]],'cap':P,'lat':Z(5,-7),LE:[[0,54,-12,-10],[.5,50,-13,-10],[1.2,14,-13,-4],[1.6,0,-12,0],[3.7,4,-14,-6],[4.05,26,-22,-14],[4.4,54,-14,-12],[5,56,-11,-10]]}},
  [b(0,OUV),b(5,OUV)],add(P,16),{'d':[[0,2.12],[3.57,5]],'g':[[1.87,3.8]]},{'d':[[2.1,1],[2.6,10],[3.1,10],[3.5,2]],'g':[[0,15],[.5,13],[1.2,5],[1.7,2],[3.8,2],[4.4,15],[5,17]]},200,
  tangage={'g':[[0,16],[.6,14],[1.4,0],[3.8,0],[4.4,14],[5,16]]}))

fig('pas-de-geant',['Appel du pied gauche','Appel du pied droit'],"Le premier saut lancé : une jambe passe devant, et tu te reçois sur la pointe avant de repartir.",
 "Sache faire la cigogne avant et le petit saut sur place.",nom="Pas de géant",
 steps=[("Glisse sur le pied [g]","Avance tout droit, genou [g] plié, l'autre jambe derrière.",(AV,"plat",3,"milieu","Porte tout le poids."),("Derrière",None,0,None,"Prêt à passer devant."),"Bras [d] devant, bras [g] derrière."),
  ("Lance la jambe [de]","Le genou [d] passe devant et monte pendant que le pied [g] déroule jusqu'à la pointe.",("Déroule jusqu’à la pointe","plat",3,"avant","Pousse vers le haut."),("Passe et monte devant",None,0,None,"Genou vers le haut."),"Les bras accompagnent.","L'échange des bras est déduit."),
  ("Vole","Laisse-toi porter vers l'avant.",("En l’air",None,0,None,"Reste derrière."),("En l’air",None,0,None,"Descend pour se poser."),"Buste droit, bras ouverts."),
  ("Touche la pointe [de]","Pose la pointe du pied [d], sans t'y arrêter.",("Prêt à se poser",None,0,None,"Revient vers l'avant."),("Touche la pointe",None,1,"avant","Seulement la pointe."),"Reste droit, ne te penche pas."),
  ("Repars sur le pied [g]","Glisse sur le pied [g] pendant que le pied [d] pousse et part derrière.",(AV,"plat",3,"milieu","Genou plié."),("Pousse, puis derrière",None,0,None,"Reste au-dessus de la glace."),"Bras ouverts sur les côtés.")],
 an=anim(5,Z(5),[[0,64],[2,66],[3,58],[3.6,56],[5,60]],Z(5),[[0,79,14,0,0,-3,0],[1,75,17,0,0,-3,0],[1.6,80,11,0,0,-1,0],[2,96,6,0,0,1,0],[2.5,97,6,.5,0,0,0],[3,93,8,1,0,0,2],[3.45,90,8,.9,0,2,2],[3.9,78,15,.1,0,-3,0],[5,80,14,0,0,-3,0]],
  {'g':{'att':[[0,1],[2,1],[2.3,0],[3.35,0],[3.65,1]],'cap':Z(5),'lat':Z(5),LE:[[0,0,-9,0],[2,-6,-9,0],[2.4,-36,-9,-8],[2.8,-40,-9,-8],[3.1,-22,-9,-4],[3.5,8,-9,0],[3.7,8,-8,0]]},
   'd':{LE:[[0,-62,9,22],[1,-62,9,20],[1.4,-16,14,8],[1.75,22,12,2],[2,40,10,0],[2.4,38,10,0],[2.7,28,10,0],[3,12,9,0],[3.4,-8,9,0],[3.8,-40,12,16],[4.2,-60,10,22],[5,-62,9,22]],'plante':(3,3.4,13)}},
  [[0,100,-10,30,-8,10],[1,95,-10,35,-8,10],[2,40,-2,90,-6,10],[2.6,80,2,80,2,8],[5,86,-4,86,-4,8]],Z(5),{'g':[[0,2],[3.62,5]],'d':[[3,3.42]]},{'g':[[0,0],[2.1,2],[2.6,16],[3,14],[3.5,4]],'d':[[0,14],[1,13],[1.4,9],[1.75,22],[2,34],[2.4,28],[2.8,8],[3,0],[3.5,3],[4,14],[5,16]]},75,
  saut=[[0,0],[2,0],[2.5,17],[3,0],[5,0]],pointe={'d':[[3,3.42]]},tangage={'g':[[0,0],[1.7,0],[2,-26],[2.5,-28],[3.1,-14],[3.6,0],[5,0]],'d':[[0,-14],[1.3,-4],[2,-10],[2.6,-22],[3,-42],[3.4,-50],[3.9,-18],[5,-14]]}))

# ================================================================ 6e Lame
C=[[0,-2],[1,-30],[2,-64],[3,-98],[4,-136],[5,-172]]
fig('balance',['Sur le pied gauche','Sur le pied droit'],"Tenir une longue courbe dehors pendant que la jambe libre se balance de l'arrière vers l'avant.",
 "Sache faire le chassé avant et la cigogne avant.",nom="Balancé (roulé swing)",
 steps=[("Pousse sur le dehors [g]","Pars sur le pied [g], genou bien plié, sur une courbe vers la [ge].",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Tendu derrière",None,0,None,"Un peu sur le côté, pointe ouverte."),"Buste tourné vers l'intérieur de la courbe, bras ouverts."),
  ("Tiens la carre","Reste plié et attends.",(AV,"ext",3,"milieu","Genou plié."),("Encore derrière",None,0,None,"Ne part pas trop tôt."),"Tout le corps penche vers l'intérieur."),
  ("Monte et passe la jambe","Au milieu du lobe, le genou [g] se tend et la jambe [d] passe tout près.",(AV,"ext",3,"milieu","Le genou se tend."),("Passe devant",None,0,None,"En ligne droite, tout près de l'autre."),"Le buste se tourne doucement dans l'autre sens."),
  ("Balance devant","La jambe [d] se tend devant toi, au-dessus de la trace.",(AV,"ext",3,"milieu","Jambe presque tendue."),("Tendu devant",None,0,None,"Au-dessus de la trace."),"Le dos regarde l'intérieur de la courbe."),
  ("Rassemble et change","Plie le genou [g] et ramène le pied [d] à côté, prêt à partir de l'autre côté.",("Plie et se prépare","change",3,"milieu","Passe sur l'intérieur pour pousser."),("Revient à côté",None,0,None,"Prêt à prendre le poids."),"Buste droit, bras ouverts.")],
 an=anim(5,C,[[0,74],[5,70]],C,[[0,75,17,0,6,-4,0],[1,75,16,0,7,-4,0],[1.9,76,15,0,7,-3,0],[2.6,87,9,0,6,0,0],[3.5,88,7,0,6,1,0],[4.2,87,8,0,5,1,0],[4.7,77,14,0,2,-3,0],[5,75,16,0,0,-4,0]],
  {'g':{'att':Z(5,1),'cap':C,LE:[[0,0,0,0]]},'d':{LE:[[0,-52,24,34],[.6,-62,18,32],[1.9,-62,15,30],[2.3,-34,15,16],[2.65,0,14,4],[3,34,12,2],[3.5,60,7,0],[4,60,8,0],[4.4,34,12,2],[4.8,6,14,8],[5,0,14,10]]}},
  [b(0,OUV),b(5,OUV)],[[0,-18],[1,-46],[2,-76],[3,-94],[4,-116],[5,-162]],{'g':[[0,5]],'d':[]},{'g':0,'d':[[0,10],[.6,17],[1.9,18],[2.3,11],[2.65,8],[3,16],[3.5,33],[4,32],[4.4,16],[4.8,5],[5,3]]},35,
  tangage={'d':[[0,-10],[1.9,-14],[2.6,0],[3.5,-14],[4,-14],[4.8,0]]}))

C=[[0,0],[1,-24],[2,-50],[3,-80],[4,-124],[5,-160]];P=[[0,0],[1,-26],[1.5,-70],[2,-118],[3,-166],[4,-212],[4.4,-204],[5,-166]]
fig('petit-aigle',['Courbe à gauche','Courbe à droite'],"Glisser de côté sur deux pieds, talons face à face, le ventre vers le centre du cercle.",
 "Sache faire le slalom avant. Travaille l'ouverture des hanches à la balustrade : si elle force sur tes genoux, arrête.",
 [("Glisse en courbe","Glisse sur deux pieds, sur une courbe vers la [ge], le pied [g] devant.",(AV,"ext",2,"milieu","Devant."),(AV,"int",2,"milieu","Derrière."),"Buste droit, penché vers le centre, bras ouverts."),
  ("Ouvre le pied [g]","Le pied [g] glisse sur la glace et s'ouvre derrière le pied [d].",("S’ouvre vers l’arrière","int",2,"milieu","Glisse sans appuyer sur la carre."),("Passe devant","int",2,"milieu","Garde la courbe."),"Le buste s'ouvre vers le centre.","L'angle est déduit."),
  ("Aligne les talons","Place les talons face à face sur la même courbe, pointes vers l'extérieur.",("Glisse talon en premier","int",2,"milieu","Derrière, pointe à l'opposé."),("Mène la courbe","int",2,"milieu","Devant."),"Épaules au-dessus des hanches."),
  ("Tiens l'aigle","Garde les jambes tendues et laisse glisser.",("Glisse talon en premier","int",2,"milieu","Sur la même courbe que l'autre."),("Mène la courbe","int",2,"milieu","Sur la même courbe que l'autre."),"Hanches poussées vers le centre, fesses serrées, bras ouverts."),
  ("Referme","Mets le poids sur le pied [d] et ramène l'autre parallèle.",("Se referme",None,0,None,"Se lève, puis revient à côté."),(AV,"int",3,"milieu","Porte le poids."),"Le buste revient face à la marche.","La sortie n'est décrite par aucune source : cette étape est entièrement déduite.")],
 anim(5,C,Z(5,86),P,[[0,82,11,.5,4,-1,0],[1,79,12,.5,5,-1,0],[1.8,80,8,.6,2,2,0],[2.6,102,3,.5,0,1,0],[3.2,107,0,.5,0,1,0],[4,107,0,.5,0,1,0],[4.5,80,8,.95,1,3,8],[5,81,11,1,4,-2,7]],
  {'d':{'att':Z(5,1),'cap':[[0,0],[1,-26],[2,-62],[3,-93],[4,-137],[4.5,-146],[5,-162]],'av':[[0,-9],[1,-7],[2,0],[5,0]],'lat':[[0,8],[1,9],[1.6,15],[2.2,18],[3,17.5],[4,17.5],[4.4,14],[5,7]]},
   'g':{'att':[[0,1],[4.08,1],[4.35,0]],'cap':[[0,0],[1,-28],[1.5,-104],[2,-180],[2.5,-228],[3,-247],[4,-291],[4.3,-288]],'av':[[0,10],[1,9],[1.6,0],[5,0]],'lat':[[0,-8],[1,-9],[1.6,-15],[2.2,-18],[3,-17.5],[4.1,-17.5],[4.4,-20]],LE:[[4.1,0,-19,-78],[4.4,-10,-24,-62],[4.75,-8,-14,-20],[5,0,-13,-2]]}},
  [b(0,OUV),[3,88,0,88,0,6],[4,88,0,88,0,6],b(5,OUV)],[[0,-6],[1,-36],[1.5,-80],[2,-122],[3,-166],[4,-212],[4.4,-202],[5,-166]],{'d':[[0,5]],'g':[[0,4.12]]},{'d':0,'g':[[4.1,1],[4.4,8],[5,3]]},55))

C=[[0,-2],[1,-14],[2,-24],[4,-30],[6,-40],[7,-62]]
P=[[0,-4],[1,-20],[1.3,-52],[1.55,-122],[2,-194],[2.5,-200],[3,-202],[3.5,-214],[3.92,-244],[4.4,-302],[5,-362],[5.5,-384],[6,-396],[7,-420]]
fig('demi-flip',['Tourne à gauche','Tourne à droite'],"Reculer sur un pied, piquer la pointe de l'autre derrière soi, faire un demi-tour en l'air et repartir en avant.",
 "Sache faire le trois dehors avant, le saut de valse et le pas de géant.",
 [("Entre sur le trois","Glisse sur le pied [g], genou plié, presque tout droit.",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Derrière",None,0,None,"Au-dessus de la glace."),"Bras [d] devant, bras [g] derrière."),
  ("Tourne et bloque","Fais demi-tour sur le pied [g], puis recule presque droit.",("Demi-tour, puis recule","change",3,"avant","Carre dehors, puis dedans arrière."),("S’étire loin derrière",None,0,None,"Dans l'axe."),"Bras [g] devant, bras [d] derrière, buste bien tenu."),
  ("Pique derrière","Plie le genou [g] et plante la pointe [de] loin derrière toi.",(AR,"int",3,"milieu","Genou plié."),("Pique la pointe",None,1,"avant","Pointe vers le bas, sans ouvrir le pied."),"Buste droit."),
  ("Ferme les ciseaux","Passe au-dessus de la pointe [de] et serre le pied [g] contre l'autre.",("Recule et se serre","int",2,"milieu","Vient contre l'autre jambe."),("Pousse sur la pointe",None,2,"avant","Reste fixe : tu montes dessus."),"Poitrine vers le haut. Le bras [g] tire en arrière, le bras [d] vient devant."),
  ("Vole","Monte et fais un demi-tour vers la [ge].",("En l’air",None,0,None,"Près de l'autre."),("En l’air",None,0,None,"Près de l'autre."),"Regarde vers l'épaule [ge]. Bras ouverts, sans les serrer."),
  ("Reçois sur la pointe [ge]","Touche la glace avec la pointe [ge], face à la marche.",("Touche la pointe",None,2,"avant","Accroche, puis repart."),("Se pose","int",1,"milieu","Prend le relais aussitôt."),"Buste droit, bras ouverts.","Wikipédia inverse les pieds de réception. L'app suit les deux tutoriels."),
  ("Glisse et tiens","Glisse sur le pied [d], genou plié.",("Tendu derrière",None,0,None,"En diagonale."),(AV,"int",3,"milieu","Porte tout le poids, carre intérieure (dedans)."),"Bras [g] devant, bras [d] sur le côté.")],
 anim(7,C,[[0,84],[1,72],[2,68],[2.45,60],[3,46],[3.9,40],[5,46],[5.6,50],[7,58]],P,[[0,80,13,0,5,-3,0],[.9,80,12,0,5,-2,0],[1.3,86,9,0,2,0,0],[1.6,92,7,0,0,0,0],[2,80,13,0,-2,-3,0],[2.4,71,18,.05,-2,-5,0],[2.8,74,16,.3,0,-4,0],[3.4,88,9,.7,0,0,0],[3.92,102,4,1,0,0,0],[4.4,101,3,.5,0,0,0],[5,95,6,0,0,0,0],[5.35,88,9,.3,1,2,0],[5.7,78,14,1,3,-3,3],[6.2,77,15,1,5,-3,1],[7,81,13,1,6,-3,0]],
  {'g':{'att':[[0,1],[3.1,1],[3.5,0]],'cap':[[0,-2],[1,-16],[1.25,-32],[1.55,-130],[1.85,-196],[2,-203],[3,-209],[3.5,-212]],'av':[[0,0],[1,0],[1.35,-7],[1.75,-7],[2,0]],'lat':[[0,0],[2.6,0],[3.1,-6],[7,-6]],LE:[[3.1,0,-11,0],[3.5,6,-13,0],[3.95,4,-11,0],[4.5,4,-10,0],[5,6,-10,0],[5.3,-6,-11,-4],[5.6,-30,-12,-16],[6,-62,-11,-26],[7,-66,-10,-26]],'plante':(5,5.4,13)},
   'd':{'att':[[0,0],[5.3,0],[5.6,1]],'cap':[[0,-392],[5.5,-388],[6,-400],[7,-422]],'lat':[[0,2],[5.6,10],[6.3,2],[7,0]],LE:[[0,-54,10,22],[.9,-40,12,18],[1.3,-18,14,8],[1.6,-18,14,2],[2,-54,11,6],[2.4,-68,9,4],[3.92,2,8,0],[4.4,0,9,0],[5,-6,12,2],[5.3,0,15,-2],[5.6,8,14,0]],'plante':(2.45,3.92,13)}},
  [[0,105,-10,30,-8,10],[1,100,-10,35,-8,10],[1.6,70,-8,70,-8,12],[2,32,-8,100,-8,10],[2.8,34,-8,98,-8,10],[3.5,60,-8,60,-8,20],[3.95,80,0,50,0,20],[4.5,80,2,80,2,10],[5.4,60,-4,84,-4,8],[6,32,-6,86,-4,8],[7,32,-6,86,-4,8]],
  [[0,-16],[1,-44],[1.3,-70],[1.6,-116],[2,-172],[2.5,-184],[3,-190],[3.5,-212],[3.92,-252],[4.4,-312],[5,-364],[5.5,-380],[6,-384],[7,-406]],
  {'g':[[0,3.35],[5,5.42]],'d':[[2.45,3.92],[5.57,7]]},{'g':[[0,0],[3.45,2],[3.9,5],[4.5,4],[5,0],[5.6,6],[6,15],[7,18]],'d':[[0,14],[.9,11],[1.4,8],[2,9],[2.4,3],[4,3],[5,6],[5.5,2]]},60,
  saut=[[0,0],[3.92,0],[4.46,22],[5,0],[7,0]],pointe={'g':[[5,5.42]],'d':[[2.45,3.92]]},
  tangage={'g':[[0,0],[3.3,0],[3.9,-26],[4.5,-30],[5,-40],[5.4,-48],[5.8,-22],[7,-16]],'d':[[0,-14],[1.6,-8],[2.2,-30],[2.8,-40],[3.5,-46],[3.92,-52],[4.4,-30],[5,-14],[5.5,0],[7,0]]}))

# ================================================================ 7e Lame
C=[[0,2],[1,-30],[2,-46],[2.6,-40],[3,-22],[4,26],[4.5,42],[5,30]]
fig('cross-roll-avant',['Commence pied gauche','Commence pied droit'],"Enchaîner des courbes dehors en croisant un pied devant l'autre à chaque changement.",
 "Sache faire le croisé avant, le balancé et le trois dehors avant.",
 [("Tiens le dehors [g]","Glisse sur le pied [g], genou plié, sur une courbe vers la [ge].",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Derrière",None,0,None,"Tendu après la poussée."),"Buste droit, bras ouverts sur les côtés."),
  ("Amène le pied [d]","Le pied [d] vient par le côté et passe devant l'autre.",(AV,"ext",3,"milieu","Tient la fin de la courbe."),("Vient croiser devant",None,0,None,"Au ras de la glace."),"Épaules tenues."),
  ("Croise et pousse","Pose le pied [d] croisé devant. Le pied [g] pousse sous toi, sur sa carre extérieure.",("Pousse par-dessous","ext",1,"milieu","Avec la lame, sous le corps."),("Prend le poids","ext",3,"milieu","Genou plié, carre extérieure (dehors)."),"L'inclinaison passe d'une courbe à l'autre."),
  ("Tiens le dehors [d]","Glisse sur le pied [d], sur une courbe vers la [de].",("Tendu derrière",None,0,None,"S'étend jusqu'au bout."),(AV,"ext",3,"milieu","Genou plié, carre bien tenue."),"Bras ouverts sur les côtés."),
  ("Recommence de l'autre côté","Le pied [g] passe à son tour devant l'autre.",("Croise devant","ext",2,"milieu","Se pose et prend le poids."),("Pousse par-dessous","ext",2,"milieu","Sur sa carre extérieure."),"Change d'inclinaison sans casser le buste.")],
 anim(5,C,Z(5,78),C,[[0,78,15,0,6,-3,0],[1,77,15,0,7,-3,0],[2,77,15,0,3,-3,0],[2.5,76,16,.6,-1,-3,0],[3,77,15,1,-6,-3,0],[4,77,15,1,-7,-3,0],[4.6,77,16,.7,-2,-3,0],[5,76,16,.2,2,-3,0]],
  {'g':{'att':[[0,1],[2.35,1],[2.75,0],[4.5,0],[4.8,1]],'cap':[[0,2],[1,-30],[2,-46],[2.7,-56],[4.5,22],[5,20]],'lat':[[0,0],[2,1],[2.6,5],[4.4,12],[5,9]],'av':[[0,0],[1.7,0],[2.1,-6],[2.6,-20],[4.7,22],[5,16]],LE:[[2.3,-8,-2,-6],[2.75,-34,14,-12],[3.1,-58,4,-24],[3.5,-60,-8,-26],[3.9,-26,-22,-10],[4.05,18,-22,8],[4.32,37,-8,6],[4.56,38,6,0],[4.8,30,13,0]]},
   'd':{'att':[[0,0],[1.9,0],[2.25,1],[4.85,1],[5,.8]],'cap':[[0,-30],[2,-30],[2.4,-24],[3,-16],[4,26],[4.6,46],[5,52]],'lat':[[0,-16],[2.3,-15],[3.1,0],[4.3,-1],[5,-5]],'av':[[0,26],[2.2,24],[2.95,0],[4.2,0],[4.6,-6],[5,-20]],LE:[[0,-60,6,24],[.7,-60,9,26],[1.2,-28,22,10],[1.45,20,22,-8],[1.72,37,8,-6],[1.98,38,-6,0],[2.2,30,-16,0],[5,-14,0,8]]}},
  [b(0,OUV),b(5,OUV)],[[0,-4],[1,-26],[2,-36],[3,-18],[4,20],[5,22]],{'g':[[0,2.6],[4.72,5]],'d':[[2.13,5]]},{'g':[[2.5,1],[3.1,14],[3.5,14],[4,7],[4.4,8],[4.7,2]],'d':[[0,14],[.7,14],[1.3,8],[1.8,8],[2.1,2]]},200,
  tangage={'d':[[0,-14],[.8,-12],[1.5,0],[5,0]],'g':[[0,0],[2.5,0],[3.1,-14],[3.6,-12],[4.2,0],[5,0]]}))

fig('cafetiere',['Appui pied gauche','Appui pied droit'],"Glisser accroupi sur un seul pied, l'autre jambe tendue devant.",
 "Sache glisser accroupi sur deux pieds et faire la cigogne avant. L'effort est important pour le genou.",
 [("Prends de la vitesse","Avance tout droit sur les deux pieds.",(AV,"plat",2,"milieu","À plat."),(AV,"plat",2,"milieu","À plat."),"Buste droit, bras devant toi."),
  ("Descends accroupi","Plie jusqu'en bas, hanches près des chevilles.",(AV,"plat",2,"milieu","Poids au milieu de la lame."),(AV,"plat",2,"milieu","Poids au milieu de la lame."),"Épaules au-dessus des genoux, bras devant."),
  ("Tends la jambe [de]","Mets le poids sur le pied [g] et avance l'autre pied devant toi.",(AV,"plat",3,"milieu","Genou très plié."),("S’avance devant",None,0,None,"Au-dessus de la glace, pied fléchi."),"La main [de] peut attraper le haut du patin, derrière la pointe."),
  ("Tiens la position","Laisse glisser, fesses juste au-dessus du talon.",(AV,"plat",3,"milieu","Épaules, genou et milieu de lame alignés."),("Tendu devant",None,0,None,"Ne touche pas la glace."),"Buste penché, bras devant toi."),
  ("Remonte","Ramène le pied [d] à côté de l'autre, puis remonte sur les deux jambes.",(AV,"plat",2,"milieu","Pousse dans la glace."),("Revient à côté","plat",2,"milieu","Aide à remonter."),"Le buste se redresse en dernier.","La remontée n'est pas décrite par la source : elle est déduite.")],
 anim(5,Z(5),[[0,70],[5,58]],Z(5),[[0,85,10,.5,0,0,0],[.7,82,14,.5,0,-3,0],[1.3,62,38,.5,0,-16,0],[1.9,48,52,.5,0,-24,0],[2.5,46,54,.05,0,-25,0],[3,45,54,0,0,-25,0],[4,45,54,0,0,-25,0],[4.35,50,52,.4,0,-24,0],[4.7,68,32,.5,0,-13,0],[5,84,11,.5,0,-1,0]],
  {'g':{'att':Z(5,1),'cap':Z(5),'lat':[[0,-8],[1.6,-7],[2.3,-1],[4,-1],[4.4,-7],[5,-8]]},'d':{'att':[[0,1],[2,1],[2.25,0],[4.05,0],[4.35,1]],'cap':Z(5),'lat':[[0,8],[2,8],[5,8]],LE:[[2,26,9,0],[2.25,40,11,4],[2.7,80,11,8],[4,80,11,8],[4.3,34,10,2]]}},
  [b(0,DEV),[1.8,12,-10,12,-10,8],[4,10,-14,10,-14,8],b(5,DEV)],Z(5),{'g':[[0,5]],'d':[[0,2.05],[4.32,5]]},{'g':0,'d':[[2,1],[2.4,9],[2.8,17],[3.9,17],[4.25,3]]},55,tangage={'d':[[0,0],[2.1,0],[2.7,20],[3.9,20],[4.3,0]]}))

C=[[0,0],[1,-28],[2,-46],[3,-58],[4,-80],[5,-104]]
P=[[0,-2],[1,-28],[1.6,-46],[2,-74],[2.3,-120],[2.65,-182],[3,-222],[4,-248],[5,-272]]
fig('saut-de-trois',['Sur le pied gauche','Sur le pied droit'],"Un trois dehors avant, mais sauté : tu pars en avant et tu arrives en arrière sur le même pied.",
 "Sache faire le trois dehors avant et le saut de valse. Au test, il se fait sur chaque pied.",
 [("Entre sur la courbe","Glisse sur le pied [g], genou plié, sur une courbe vers la [ge].",(AV,"ext",3,"milieu","Porte tout le poids, carre extérieure (dehors)."),("Derrière",None,0,None,"Au-dessus de la glace."),"Un bras devant, un bras derrière."),
  ("Pousse vers le haut","Le genou [g] se tend et le pied pousse vers le haut.",("Pousse vers le haut","ext",3,"avant","Déroule vers l'avant de la lame."),("Se rapproche",None,0,None,"Reste près de la jambe d'appui."),"Les épaules commencent à tourner vers la [ge], les bras se rapprochent.","Le geste de la jambe libre est lu sur peu d'images."),
  ("Vole","Fais un demi-tour vers la [ge], très bas au-dessus de la glace.",("En l’air",None,0,None,"Tourne avec toi."),("En l’air",None,0,None,"Derrière, tout près."),"Buste droit, bras près du corps."),
  ("Reçois sur le même pied","Pose le pied [g] en arrière et plie le genou.",(AR,"int",3,"milieu","La pointe d'abord, puis la lame. Carre intérieure (dedans)."),("Se tend derrière",None,0,None,"S'allonge et stabilise."),"Bloque les épaules et ouvre les bras."),
  ("Tiens la sortie","Reste sur la courbe arrière.",(AR,"int",3,"milieu","Longue courbe, genou plié."),("Tendu derrière",None,0,None,"Reste au-dessus de la trace."),"Bras ouverts sur les côtés.")],
 anim(5,C,[[0,72],[2,64],[3,54],[5,52]],P,[[0,79,14,0,6,-3,0],[1,74,17,0,6,-3,0],[1.6,80,11,0,4,-1,0],[2,97,5,0,0,0,0],[2.4,95,4,0,0,0,0],[2.8,91,6,0,0,0,0],[3.25,75,16,0,-4,-3,0],[4,78,14,0,-6,-3,0],[5,80,13,0,-6,-3,0]],
  {'g':{'att':Z(5,1),'cap':[[0,0],[1,-28],[1.7,-44],[2,-66],[2.3,-122],[2.6,-190],[2.85,-232],[3,-238],[4,-260],[5,-284]],'av':[[0,0],[1.8,0],[2.1,-6],[2.7,-6],[3.05,0]]},
   'd':{LE:[[0,-62,9,24],[1,-60,10,24],[1.6,-26,14,12],[2,-14,15,2],[2.5,-15,17,0],[2.85,-20,17,0],[3.3,-50,11,8],[4,-68,9,20],[5,-70,9,22]]}},
  [[0,105,-10,30,-8,10],[1,100,-14,40,-12,10],[1.8,50,-12,50,-12,30],[2.4,35,-14,35,-14,50],[2.85,45,-12,45,-12,40],[3.3,82,-4,82,-4,10],[5,86,-2,86,-2,6]],
  [[0,-14],[1,-40],[1.6,-66],[2,-98],[2.4,-150],[2.8,-196],[3.2,-218],[4,-236],[5,-258]],{'g':[[0,2],[2.85,5]],'d':[]},{'g':0,'d':[[0,14],[1,14],[1.6,8],[2,10],[2.8,9],[3.3,11],[4,18],[5,19]]},45,
  saut=[[0,0],[2,0],[2.42,12],[2.85,0],[5,0]],tangage={'g':[[0,0],[1.75,0],[2,-22],[2.4,-28],[2.85,-18],[3.1,0],[5,0]],'d':[[0,-14],[1.6,-6],[3,-8],[4,-16],[5,-16]]}))

# ================================================================ 8e Lame
P=[[0,0],[.5,-68],[1,-150],[1.35,-205],[1.6,-280],[2,-368],[2.5,-450],[3,-545],[3.5,-790],[3.95,-1070],[4.3,-1112],[5,-1168]]
fig('pirouette-dehors-arriere',['Tourne à gauche','Tourne à droite'],"Tourner debout sur la carre dehors arrière, l'autre jambe croisée devant.",
 "Sache faire la pirouette debout sur un pied et le trois dedans avant.",
 [("Entre sur un demi-cercle","Glisse sur le pied [d], genou plié, sur un demi-cercle complet vers la [ge].",("Derrière",None,0,None,"Au-dessus de la glace."),(AV,"int",3,"milieu","Porte tout le poids, carre intérieure (dedans)."),"Buste droit, bras ouverts sur les côtés."),
  ("Passe le trois","Fais demi-tour sur le pied [d] pendant que l'autre jambe passe devant.",("Passe devant",None,0,None,"Vient devant la jambe d'appui."),("Demi-tour, puis tourne","change",3,"avant","Carre dedans, puis dehors."),"Reste gainé au-dessus du pied [d]."),
  ("Trouve l'appui","Tourne sur l'avant arrondi de la lame, côté petit orteil.",("Croisé devant",None,0,None,"Jambe encore ouverte."),("Tourne sur place","ext",3,"avant","Carre extérieure (dehors)."),"Bras ouverts sur les côtés."),
  ("Serre","Rapproche d'abord la jambe [ge], puis les bras.",("Se serre devant",None,0,None,"Pied croisé contre l'autre jambe."),("Tourne sur place","ext",3,"avant","Reste sur le dehors."),"Buste droit et gainé. Vise 2 tours."),
  ("Sors","Bloque la rotation, ouvre la jambe [ge] derrière et recule.",("S’ouvre derrière",None,0,None,"Se tend au-dessus de la trace."),(AR,"ext",3,"milieu","Longue courbe, genou plié."),"Ouvre les bras.")],
 anim(5,[[0,0],[.5,-70],[1,-152],[1.4,-195],[3.95,-195],[4,-922],[5,-995]],[[0,104],[.9,90],[1.35,14],[1.6,0],[3.95,0],[4.25,44],[5,56]],P,
  [[0,78,15,1,9,-3,0],[.9,76,13,1,10,-3,0],[1.4,88,8,1,3,0,0],[2,95,5,1,0,0,0],[2.6,98,3,1,0,0,0],[3.9,99,3,1,0,0,0],[4.3,82,12,1,-5,-2,0],[5,80,14,1,-8,-3,0]],
  {'d':{'att':Z(5,1),'cap':[[0,0],[.5,-70],[1,-154],[1.35,-215],[1.6,-300],[2,-385],[2.5,-465],[3,-558],[3.5,-800],[3.95,-1082],[4.3,-1122],[5,-1180]],'av':[[0,0],[1,0],[1.35,-5],[3.95,-5],[4.2,0]]},
   'g':{LE:[[0,-62,-9,-24],[.8,-62,-12,-24],[1.15,-20,-34,-18],[1.5,24,-30,-4],[2,34,-6,8],[2.7,32,-1,10],[3.2,20,4,10],[3.75,19,4,10],[4,10,-14,0],[4.2,-12,-18,-8],[4.6,-54,-11,-20],[5,-68,-9,-22]]}},
  [b(0,OUV),[1.4,86,-2,86,-2,8],[3,82,-2,82,-2,8],[3.45,30,-20,30,-20,85],[3.85,20,-20,20,-20,95],[4.25,80,-4,80,-4,12],[5,86,-2,86,-2,6]],
  [[0,-4],[.5,-72],[1,-150],[1.35,-205],[1.6,-282],[2,-370],[2.5,-452],[3,-548],[3.5,-792],[3.95,-1072],[4.3,-1108],[5,-1160]],{'d':[[0,5]],'g':[]},{'d':0,'g':[[0,14],[.8,15],[1.2,20],[1.6,26],[2,27],[2.7,24],[3.2,17],[3.8,16],[4.05,10],[4.5,12],[5,18]]},35,
  tangage={'g':[[0,-14],[.9,-14],[1.6,-10],[3,-26],[3.8,-28],[4.2,-8],[5,-16]]}))
F.ecrire(ICI+'/../www/figures.js','LOTS 2 A 5','outils/figures-lots-2-5.py')
