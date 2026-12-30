# -*- coding: utf-8 -*-
"""Construit files.json pour le service worker de l'application S2."""
import json,os,hashlib,sys
R='/home/user/s2-2a-medecine'
EXCL={'.git','tools','pdf'}  # les PDF sont lus directement, hors du cache
files={}
for dp,dn,fn in os.walk(R):
    dn[:]=[d for d in dn if d not in EXCL and not d.startswith('.')]
    for f in fn:
        if f=='files.json' or f.endswith('.md') or f.startswith('.'): continue
        p=os.path.join(dp,f); rel=os.path.relpath(p,R)
        files[rel]=hashlib.sha1(open(p,'rb').read()).hexdigest()[:10]
# chg : fichiers modifiés à chaque version, lus par sw.js pour rafraîchir l'application installée
v,chg=1,{}
if os.path.exists(R+'/files.json'):
    try:
        old=json.load(open(R+'/files.json',encoding='utf8'))
        v=old['v']+1; chg=old.get('chg') or {}
        chg[str(v)]=sorted(k for k,h in files.items() if old['files'].get(k)!=h)
    except Exception: pass
by=sum(os.path.getsize(os.path.join(R,k)) for k in files)
json.dump({'v':v,'bytes':by,'changed':'','files':files,'chg':chg}, open(R+'/files.json','w',encoding='utf8'), ensure_ascii=False)
print('version',v,'|',len(files),'fichiers |',len(chg.get(str(v),[])),'modifiés')
