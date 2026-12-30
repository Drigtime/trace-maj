"""Redresse le personnage dans des pas dessinés trop accroupis : sur les vidéos, le patineur est presque debout.
Écrit un bloc à la fin de www/moves.js, appliqué au chargement. À relancer après tout script qui écrit dans moves.js. Rien à faire pour les postures basses (sous 72)."""
import os
IDS="huit-arriere sweep-avant korean-spin korean-arriere scissors-moonwalk jumped-x shuffle-side-step sweep-spin double-brush triangle-twist brush brush-avant shuffle drunken-sailor scissors".split()
p=os.path.dirname(os.path.abspath(__file__))+'/../www/moves.js';t=open(p).read();A='/* redresse : écrit par outils/redresser.py */\n'
if A in t:t=t[:t.index(A)]
t=t.rstrip()+'\n'+A+"for(const id of %s){const c=window.MOVES.find(m=>m.id===id).anim.perso.corps;for(const k of c)if(k[1]>=72&&k[1]<92){k[1]=+(k[1]+(92-k[1])*.7).toFixed(1);k[2]=+(k[2]*.6).toFixed(1)}}\n"%str(IDS).replace(' ','')
open(p,'w').write(t);print(len(IDS),'mouvements redressés')
