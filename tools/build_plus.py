# -*- coding: utf-8 -*-
"""Construit le bloc de correction (#plus) d'une page de QCM et enrichit la banque.

Entrées : les clés relues par tools/plus.js, la liste de questions Python,
un fichier d'appoint {glossaire, rappels, partie→rappel}.
"""
import json, re, sys, html
sys.path.insert(0, '/home/user/s2-2a-medecine/tools')
import cite

R = '/home/user/s2-2a-medecine/'
SEUIL_SUR, SEUIL_LIE = 0.45, 0.36

def esc(s):
    return html.escape(s, quote=False)

def citation_html(sc, res, titre):
    n, ph = res
    ph = re.sub(r'\s+', ' ', ph).strip()
    if len(ph) > 300:
        ph = ph[:297].rsplit(' ', 1)[0] + '…'
    if sc >= SEUIL_SUR:
        tete = '<b>Dans le cours :</b> '
    else:
        tete = '<b>À relier au cours :</b> '
    return tete + '<q>' + esc(ph) + '</q><small>' + esc(titre) + ', p. ' + str(n) + '</small>'

def definitions_html(glos, textes):
    """Jusqu'à trois définitions, choisies parmi les termes qui apparaissent."""
    bas = cite.norm(' '.join(textes))
    trouves = []
    for terme, (motif, d) in glos.items():
        if re.search(motif, bas):
            trouves.append((terme, d))
    trouves = trouves[:3]
    if not trouves:
        return ''
    out = '<h4>Définitions</h4><dl>'
    for t, d in trouves:
        out += '<dt>' + esc(t) + '</dt><dd>' + d + '</dd>'
    return out + '</dl>'

def construire(cid, titre, Q, appoint, hashes, preuves=None):
    # preuves : {'question.item': extrait exact de la fiche}, choisi à la main ; '' = aucune citation
    preuves = preuves or {}
    glos = {k: (v[0], v[1]) for k, v in appoint['glossaire'].items()}
    rappels = appoint['rappels']
    par_partie = appoint['partie_rappel']
    unites, idf, npages = cite.index_fiche(cid)

    QJ, RJ = {}, {}
    banque = []
    assert len(hashes) == len(Q), '%s : %d clés pour %d questions' % (cid, len(hashes), len(Q))
    for n, (h, d) in enumerate(zip(hashes, Q)):
        items_src = d['i']
        assert len(h['items']) == len(items_src), 'items dépareillés en %s q%d' % (cid, n)
        I = {}
        bitems = []
        for ki, (hi, src) in enumerate(zip(h['items'], items_src)):
            txt, vrai, expl = src[0], src[1], src[2]
            r = cite.meilleure(txt, unites, idf, npages, expl)
            cle = '%d.%d' % (n, ki)
            if cle in preuves:
                m = preuves[cle]
                r = (1.0, next((a, b) for a, b, _ in unites if m in b)) if m else None
            c = ''
            if r and r[0] >= SEUIL_LIE:
                c = citation_html(r[0], r[1], titre)
                I[hi['h']] = c
            bitems.append({'t': txt, 'v': 1 if vrai in (1, True, 'V') else 0,
                           'e': expl, 'c': c, 'h': ''})
        b = definitions_html(glos, [d['q']] + [x[0] for x in items_src])
        rid = par_partie.get(d.get('part', ''), '')
        rl = [rid] if rid else []
        for x in rl:
            RJ[x] = rappels[x]
        QJ[h['qkey']] = {'i': I, 'b': b, 'r': rl}
        banque.append({'id': '%s~%d' % (cid, n), 'c': cid, 'p': d.get('part', ''), 'g': '',
                       'q': d['q'], 'i': bitems, 'd': b, 'r': rl})
    return {'q': QJ, 'r': RJ}, banque

def injecter(cid, plus):
    p = R + 'q/%s.html' % cid
    s = open(p, encoding='utf8').read()
    j = json.dumps(plus, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    s2, n = re.subn(r'(<script type="application/json" id="plus">).*?(</script>)',
                    lambda m: m.group(1) + j + m.group(2), s, count=1, flags=re.S)
    assert n == 1, 'bloc #plus introuvable dans ' + cid
    open(p, 'w', encoding='utf8').write(s2)
    return len(j)
