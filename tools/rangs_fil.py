# -*- coding: utf-8 -*-
"""Rangs A et B au fil du texte : une pastille en fin de phrase ou de ligne de tableau.

unites(cid)        liste les éléments à classer (paragraphes, puces, lignes de tableau)
poser(cid, 'AB…')  pose une pastille par élément, dans l'ordre ; '-' = pas de pastille
On ne pose jamais de pastille sur un titre, une légende, l'encadré d'introduction
ou le fil conducteur. Le mémo final garde les siennes (tools/rangs.py).
"""
import re
R = '/home/user/s2-2a-medecine/'
TA = "Rang A : objectif de connaissance exigible de tout médecin"
TB = "Rang B : objectif de connaissance plus spécialisé"
TOK = re.compile(r'<(/?)(div|p|li|tr|ul|table)\b([^>]*)>', re.S)

def _places(s):
    """Renvoie [(position d'insertion, page, texte)]."""
    fin = s.rindex('<div class="pf"')
    out, pile = [], []
    for m in TOK.finditer(s):
        if m.start() >= fin:
            break
        ferme, tag, att = m.groups()
        if not ferme:
            c = re.search(r'class="([^"]*)"', att)
            pile.append((tag, c.group(1) if c else '', m.end()))
            continue
        while pile and pile[-1][0] != tag:
            pile.pop()
        if not pile:
            continue
        t, c, a = pile.pop()
        if t not in ('p', 'li', 'tr'):
            continue
        cl = ' '.join(x[1] for x in pile) + ' ' + c
        if re.search(r'\b(train|fil|ft|cap|sub|phc|plan|lien)\b', cl):
            continue
        bloc = s[a:m.start()]
        if '<th' in bloc or 'class="rg' in bloc:
            continue
        if t == 'li' and '<ul' in bloc:
            continue
        pos = m.start()
        if t == 'tr':
            k = bloc.rfind('</td>')
            if k < 0:
                continue
            pos = a + k
        txt = re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', bloc)).strip()
        if len(txt) < 12:
            continue
        out.append((pos, s.count('<div class="pf"', 0, a), t, txt))
    return out

def unites(cid):
    return _places(open(R + 'c/%s.html' % cid, encoding='utf8').read())

def poser(cid, rangs):
    p = R + 'c/%s.html' % cid
    s = open(p, encoding='utf8').read()
    U = _places(s)
    rangs = re.sub(r'\s', '', rangs)
    assert len(U) == len(rangs), '%s : %d éléments pour %d rangs' % (cid, len(U), len(rangs))
    for (pos, *_), r in reversed(list(zip(U, rangs))):
        if r in 'AB':
            s = s[:pos] + '<span class="rg%s" title="%s">%s</span>' % (r, TA if r == 'A' else TB, r) + s[pos:]
    open(p, 'w', encoding='utf8').write(s)
    return rangs.count('A'), rangs.count('B')
