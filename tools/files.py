# -*- coding: utf-8 -*-
"""Construit files.json pour le service worker de l'application S2."""
import json,os,hashlib,sys
R='/home/user/s2-2a-medecine'
EXCL={'.git','tools'}
files={}
for dp,dn,fn in os.walk(R):
    dn[:]=[d for d in dn if d not in EXCL and not d.startswith('.')]
    for f in fn:
        if f in ('files.json',) or f.startswith('.'): continue
        p=os.path.join(dp,f); rel=os.path.relpath(p,R)
        files[rel]=hashlib.sha1(open(p,'rb').read()).hexdigest()[:10]
v=1
if os.path.exists(R+'/files.json'):
    try: v=json.load(open(R+'/files.json'))['v']+1
    except Exception: pass
json.dump({'v':v,'changed':'','files':files,'chg':{}}, open(R+'/files.json','w',encoding='utf8'), ensure_ascii=False)
print('version',v,'|',len(files),'fichiers')
