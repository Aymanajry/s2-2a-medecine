# -*- coding: utf-8 -*-
"""Insère une page de figure dans une fiche, puis renumérote les pages."""
import re, base64, json
R = '/home/user/s2-2a-medecine/'

def pages(s):
    """Découpe le corps en blocs <div class="pf" …>…</div>."""
    i = s.index('<div id="page-container">') + len('<div id="page-container">')
    j = s.rindex('</div><script')
    corps = s[i:j]
    parts = re.split(r'(?=<div class="pf" id="pf\d+">)', corps)
    parts = [p for p in parts if p.strip()]
    return s[:i], parts, s[j:]

def page_figure(num, pied, titre, intro, png, legende):
    b64 = base64.b64encode(open(png, 'rb').read()).decode()
    corps = ('<h2>%s</h2>%s<div class="phc">'
             '<img style="width:100%%;max-width:720px" alt="%s" src="data:image/png;base64,%s">'
             '<p class="cap">%s</p></div>') % (titre, intro, re.sub('<[^>]+>', '', titre), b64, legende)
    return ('<div class="pf" id="pf%d"><div class="in">%s</div>'
            '<div class="ft"><span>%s</span><span>page %d / %d</span></div></div>') % (num, corps, pied, num, 0)

def inserer(cid, apres, titre, intro, png, legende):
    p = R + 'c/%s.html' % cid
    s = open(p, encoding='utf8').read()
    tete, parts, queue = pages(s)
    pied = re.search(r'<div class="ft"><span>(.*?)</span>', parts[0]).group(1)
    parts.insert(apres, page_figure(0, pied, titre, intro, png, legende))
    tot = len(parts)
    out = []
    for n, pg in enumerate(parts, 1):
        pg = re.sub(r'<div class="pf" id="pf\d+">', '<div class="pf" id="pf%d">' % n, pg, count=1)
        pg = re.sub(r'<span>page \d+ / \d+</span>', '<span>page %d / %d</span>' % (n, tot), pg, count=1)
        out.append(pg)
    open(p, 'w', encoding='utf8').write(tete + ''.join(out) + queue)
    return tot

def maj_texte(cid):
    """Réaligne data/text.json et data/courses.json sur la fiche."""
    s = open(R + 'c/%s.html' % cid, encoding='utf8').read()
    _, parts, _ = pages(s)
    txt = []
    for pg in parts:
        inn = re.search(r'<div class="in">(.*?)</div><div class="ft">', pg, re.S)
        body = inn.group(1) if inn else pg
        body = re.sub(r'<img[^>]*>', ' ', body)
        body = re.sub(r'<span class="rg[AB]"[^>]*>[AB]</span>', '', body)
        body = re.sub(r'<span class="src">.*?</span>', '', body)
        txt.append(re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', body)).strip())
    T = json.load(open(R + 'data/text.json', encoding='utf8'))
    for x in T:
        if x['id'] == cid:
            x['p'] = txt
    json.dump(T, open(R + 'data/text.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    C = json.load(open(R + 'data/courses.json', encoding='utf8'))
    for c in C:
        if c['id'] == cid:
            c['n'] = len(parts); c['ph'] = [1123] * (len(parts) - 1)
    json.dump(C, open(R + 'data/courses.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    return len(parts)
