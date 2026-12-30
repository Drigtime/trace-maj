"""Met une fiche JSON et une animation (art.py) au format de www/figures.js. Utilisé par figures-lots-2-5.py."""
import json
q=lambda s:json.dumps(s,ensure_ascii=False)
NOMS={'en.wikipedia.org':'Wikipédia en anglais','fr.wikipedia.org':'Wikipédia, liste des sauts','theartoflivingandskating.blogspot.com':'The Art of Living and Skating','knowt.com':'Knowt, note de cours','joomladev.skatecanada.ca':'Patinage Canada, définition','icoachskating.com':'iCoachSkating, Karen Olson'}
class Fiches:
    def __init__(s,chemins):
        s.F={f['id']:f for c in chemins for f in json.load(open(c))['fiches']};s.out=[]
    def fig(s,src,cotes,resume,avant,steps,an,nom=None,cat=None,pre=[],erreurs=None,conf=None):
        f=s.F[src];S=[]
        assert len(steps)==len(f['etapes']),src
        pied=lambda p:"{dir:%s,edge:%s,%spoids:%d,%sfait:%s}"%(q(p[0]),q(p[1]) if p[1] in('ext','int','plat') else 'null','appui:1,' if p[1]=='change' else '',p[2],'part:%s,'%q(p[3]) if p[3] else '',q(p[4]))
        for t,d1,g,d,c,*dt in steps:S.append("    {t:%s, d1:%s,\n     g:%s,\n     d:%s,\n     corps:%s%s}"%(q(t),q(d1),pied(g),pied(d),q(c),', doute:'+q(dt[0]) if dt else ''))
        so=[[next((n for k,n in(('Liste_des_attitudes','Wikipédia, liste des attitudes'),('Liste_des_pas','Wikipédia, liste des pas'),('Liste_des_pirouettes','Wikipédia, liste des pirouettes')) if k in u),0) or NOMS[u.split('/')[2]],u] for u in f['sources'] if 'csg-champigny' not in u]
        nm=nom or f['nom'];i=0;V=[]
        for u in f['videos']:
            if '60q6jVDdvbE' in u:V.append(['Vidéo des tests de lames',u])
            else:i+=1;V.append([nm+', tutoriel %d'%i,u])
        e=erreurs or f['erreurs']
        s.out.append("{\n  id:%s, nom:%s, niveau:'', cat:%s, disc:'artistique', lame:%s, en:%s,%s\n  resume:%s,\n  cotes:%s,\n  videos:%s,\n  avant:%s,\n  steps:[\n%s\n  ],\n  erreurs:%s,\n  confiance:%s,\n  sources:[REGL%s],\n  anim:{\n%s\n  }\n}"%(
          q('pa-'+src),q(nm),q(cat or {'Pas':'Pas et virages'}.get(f['categorie'],f['categorie'])),q(f['lame']),q(f['anglais'] or ''),' prerequis:%s,'%q(['pa-'+p for p in pre]) if pre else '',q(resume),q(cotes),q(V),q(avant),',\n'.join(S),q(e),
          q((conf or f['fiabilite'])+" Les angles et les distances du personnage sont estimés."),''.join(','+q(x) for x in so),an))
    def ecrire(s,p,nom,auteur):
        t=open(p).read();A='/* %s : écrit par %s */\n'%(nom,auteur);B='/* fin %s */\n'%nom
        if A not in t:
            i=t.rindex('})();');t=t[:i]+A+B+t[i:]
        i=t.index(A);j=t.index(B);open(p,'w').write(t[:i]+A+'window.MOVES.push(\n'+',\n'.join(s.out)+'\n);\n'+t[j:])
        print(len(s.out),'figures')
