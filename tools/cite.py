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

def phrases(txt):
    out = []
    for p in re.split(r'(?<=[.;:!?])\s+(?=[A-ZÀÉÈÊÎÔÛ0-9«])', txt):
        p = p.strip()
        if 25 <= len(p) <= 400:
            out.append(p)
    return out

def index_fiche(cid):
    """Renvoie (unités, idf, nb_pages)."""
    T = {x['id']: x['p'] for x in json.load(open(R + 'data/text.json', encoding='utf8'))}
    pages = T[cid]
    unites = []           # (numéro de page, phrase, ensemble de mots)
    for n, pg in enumerate(pages, 1):
        for ph in phrases(re.sub(r'\s+', ' ', pg)):
            unites.append((n, ph, set(mots(ph))))
    df = collections.Counter()
    for _, _, s in unites:
        df.update(s)
    N = max(1, len(unites))
    idf = {w: math.log(1 + N / (1 + c)) for w, c in df.items()}
    return unites, idf, len(pages)

def meilleure(item, unites, idf, npages=0):
    mi = set(mots(item))
    if not mi:
        return None
    tot = sum(idf.get(w, math.log(1 + len(unites))) for w in mi)
    best, bs = None, 0.0
    for n, ph, sp in unites:
        inter = mi & sp
        if not inter:
            continue
        s = sum(idf.get(w, 0) for w in inter) / tot
        # léger bonus si la phrase n'est pas trop longue
        s *= 1.0 if len(ph) < 240 else 0.9
        # on préfère le corps de la fiche au mémo final et à la page de garde
        if npages and (n == npages or n == 1):
            s *= 0.8
        if s > bs:
            bs, best = s, (n, ph)
    return (bs, best) if best else None
