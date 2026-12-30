# -*- coding: utf-8 -*-
"""Pose les pastilles de rang A et B sur les lignes du mémo de chaque fiche."""
import re, json, sys

R = '/home/user/s2-2a-medecine/'
TA = "Rang A : objectif de connaissance exigible de tout médecin"
TB = "Rang B : objectif de connaissance plus spécialisé"
LEGENDE = ('<div class="bx def"><div class="h">Les rangs A et B</div><p>Chaque ligne de ce mémo porte son '
           '<b>rang</b> : <span class="rgA" title="%s">A</span> pour ce que tout médecin doit savoir, '
           '<span class="rgB" title="%s">B</span> pour ce qui relève d\'une connaissance plus spécialisée. '
           'Ces pastilles ne remplacent jamais les étoiles « déjà tombé » : les deux coexistent.</p></div>' % (TA, TB))

def poser(cid, rangs):
    p = R + 'c/%s.html' % cid
    s = open(p, encoding='utf8').read()
    tete, queue = s.rsplit('<div class="pf"', 1)
    lis = list(re.finditer(r'<li>(.*?)</li>', queue, re.S))
    assert len(lis) == len(rangs), '%s : %d lignes pour %d rangs' % (cid, len(lis), len(rangs))
    out, pos = [], 0
    for m, r in zip(lis, rangs):
        titre = TA if r == 'A' else TB
        badge = '<span class="rg%s" title="%s">%s</span>' % (r, titre, r)
        out.append(queue[pos:m.end(1)] + badge)
        pos = m.end(1)
    queue = ''.join(out) + queue[pos:]
    # légende, juste après le titre de la page
    if 'Les rangs A et B' not in queue:
        queue = re.sub(r'(</h2>)', r'\1' + LEGENDE, queue, count=1)
    open(p, 'w', encoding='utf8').write(tete + '<div class="pf"' + queue)
    return rangs.count('A'), rangs.count('B')
