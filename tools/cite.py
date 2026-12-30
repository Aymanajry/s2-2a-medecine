# -*- coding: utf-8 -*-
"""Pour chaque item de QCM, retrouve la phrase de la fiche qui le prouve."""
import json, re, math, unicodedata, collections

R = '/home/user/s2-2a-medecine/'

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return s

STOP = set(norm(w) for w in """le la les un une des du de d a à au aux et ou en est sont ce cet cette ces
il elle ils elles on se sa son ses leur leurs que qui quoi dont où par pour sur sous dans avec sans
plus moins très peu tout tous toute toutes même aussi donc car mais ne pas n y l s c qu'
etre être avoir fait faire peut peuvent doit doivent sera seront au-dela entre vers chez lors
concernant propos quelles quelle quel quels proposition propositions exactes exacte suivant suivants""".split())

def mots(s):
    return [w for w in re.findall(r"[a-z0-9àâäéèêëîïôöùûüç\u207a-\u209f²³⁰¹⁴-⁹]{2,}", norm(s)) if w not in STOP]

def racines(s):
    # pluriels et accords ramenés à une même racine
    return [w if len(w) < 5 else re.sub(r'(?:aux|ales|ale|al|ees|ee|es|s|e)$', '', w)[:9] for w in mots(s)]

def phrases(txt):
    out = []
    for p in re.split(r'(?<=[.;:!?])\s+(?=[A-ZÀÉÈÊÎÔÛ0-9«])', txt):
        p = p.strip()
        if 25 <= len(p) <= 400:
            out.append(p)
    return out

def morceaux(cid):
    """Unités de sens lues dans la fiche : phrases des paragraphes et des puces,
    lignes de tableau entières (cellules séparées par « · »). Ni titres ni légendes."""
    import html as H
    s = open(R + 'c/%s.html' % cid, encoding='utf8').read()
    s = s[s.index('<div id="page-container">'):]
    s = re.sub(r'<img[^>]*>|<svg.*?</svg>', ' ', s, flags=re.S)
    s = re.sub(r'<span class="rg[AB]"[^>]*>[AB]</span>', '', s)
    s = re.sub(r'<p class="(?:cap|sub)">.*?</p>', '', s, flags=re.S)
    net = lambda x: re.sub(r'\s+([.,)])', r'\1', re.sub(r'\s+', ' ', H.unescape(re.sub('<[^>]+>', '', x)))).strip()
    for n, pg in enumerate(s.split('<div class="pf"')[1:], 1):
        pg = pg.split('<div class="ft">')[0]
        for tr in re.findall(r'<tr[^>]*>(.*?)</tr>', pg, re.S):
            if '<td' in tr:
                c = [net(x) for x in re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', tr, re.S)]
                yield n, ' · '.join(x for x in c if x)
        pg = re.sub(r'<table.*?</table>', '', pg, flags=re.S)
        for bl in re.findall(r'<(?:p|li)\b[^>]*>(.*?)(?=</p>|</li>|<ul)', pg, re.S):
            acc = ''
            for ph in re.split(r'(?<=[.;!?])\s+(?=[A-ZÀÉÈÊÎÔÛ0-9«])', net(bl)):
                acc = (acc + ' ' + ph).strip()
                if len(acc) >= 45:      # une phrase trop courte se lit avec la suivante
                    yield n, acc
                    acc = ''
            if acc:
                yield n, acc

def index_fiche(cid):
    """Renvoie (unités, idf, nb_pages)."""
    unites, vus = [], set()
    pages = 0
    for n, ph in morceaux(cid):
        pages = max(pages, n)
        if 18 <= len(ph) <= 420 and ph not in vus:
            vus.add(ph)
            unites.append((n, ph, set(racines(ph))))
    df = collections.Counter()
    for _, _, s in unites:
        df.update(s)
    N = max(1, len(unites))
    idf = {w: math.log(1 + N / (1 + c)) for w, c in df.items()}
    return unites, idf, pages

def meilleure(item, unites, idf, npages=0, expl=''):
    """Phrase qui couvre le mieux l'item ; l'explication sert à départager."""
    mi, me = set(racines(item)), set(racines(expl))
    if not mi:
        return None
    dfl = math.log(1 + len(unites))
    tot = sum(idf.get(w, dfl) for w in mi)
    toe = sum(idf.get(w, dfl) for w in me - mi) or 1
    best, bs = None, 0.0
    for n, ph, sp in unites:
        inter = mi & sp
        if not inter:
            continue
        a = sum(idf.get(w, 0) for w in inter) / tot
        b = sum(idf.get(w, 0) for w in (me - mi) & sp) / toe
        s = (0.65 * a + 0.35 * b) if me else a
        if len(inter) + len((me - mi) & sp) < 2:
            s *= 0.5
        s *= 1.0 if len(ph) < 240 else 0.9
        if npages and (n == npages or n == 1):
            s *= 0.85
        if s > bs:
            best, bs = (n, ph), s
    return (bs, best) if best else None
