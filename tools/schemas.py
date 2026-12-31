# Schémas « à panneaux » en HTML, colorés selon le thème (style id="fig"). Usage : python3 tools/schemas.py c c
import re,sys,os
CSS='''<style id="fig">.fg{--t:#16130e;--g:#5f574a;--ln:#b8892b;--lf:#e7dabb;--rf:#f7edcf;--rh:#7a5a0f;--tb:rgba(110,79,12,.13);--bd:#c9b78f;
--a:#4a3a22;--af:#f8f3e5;--b:#1d7a52;--bf:#e2f0e4;--c:#b23f6d;--cf:#f8e3e6;--d:#a8761a;--df:#f9efd0;color:var(--t);font-size:12px;line-height:1.45;margin:4px 0 10px}
html[data-theme=dark] .fg{--t:#e9dfd0;--g:#c3b49e;--ln:#d3b071;--lf:#382d23;--rf:#43351f;--rh:#e6c684;--tb:rgba(211,176,113,.13);--bd:#6f5b44;--a:#cbb899;--af:#352a20;--b:#7fd8a8;--bf:#26382b;--c:#f0a0ba;--cf:#452a30;--d:#e2b964;--df:#40321c}
html[data-theme=royal] .fg{--t:#fbeedd;--g:#e0c4b4;--ln:#e0b85a;--lf:#4a1420;--rf:#5a3212;--rh:#f3d58c;--tb:rgba(240,212,138,.14);--bd:#8a4550;--a:#e8cdb8;--af:#431019;--b:#8fdcb0;--bf:#24382c;--c:#ffb0c4;--cf:#641a33;--d:#f0d48a;--df:#533011}
html[data-theme=vert] .fg{--t:#f6ead2;--g:#d3c6a8;--ln:#d9b24c;--lf:#153c2d;--rf:#3d2f10;--rh:#f0d48a;--tb:rgba(240,212,138,.13);--bd:#3d6b57;--a:#dccfae;--af:#143629;--b:#86dfb0;--bf:#17503a;--c:#f7afc3;--cf:#432b32;--d:#f0d48a;--df:#3d3212}
.fg .tt{font:700 15.5px/1.3 "DejaVu Serif",Georgia,serif;color:var(--rh);margin:0 0 9px}.fg .pn{display:grid;gap:9px;margin:0 0 10px}
.fg .p{border:2px solid var(--k);background:var(--f);border-radius:9px;padding:9px 10px;min-width:0}.fg .pa{--k:var(--a);--f:var(--af)}.fg .pb{--k:var(--b);--f:var(--bf)}.fg .pc{--k:var(--c);--f:var(--cf)}.fg .pd{--k:var(--d);--f:var(--df)}
.fg .hd{display:flex;align-items:center;gap:6px;font-weight:700;font-size:12.6px;line-height:1.25;color:var(--k);margin:0 0 6px}.fg .hd i{flex:none;width:19px;height:19px;border-radius:50%;background:var(--k);color:var(--f);font:700 11.5px/19px "DejaVu Sans",sans-serif;text-align:center}
.pf .fg p{margin:0 0 5px}.fg .g{color:var(--g)}.pf .fg ul{margin:0 0 5px;padding-left:14px}.pf .fg table{font-size:11.4px;margin:0 0 6px;table-layout:auto}.pf .fg td{border:1px solid var(--bd);padding:4px 6px;color:var(--t);background:none}.pf .fg td:first-child{background:var(--tb);font-weight:700}
.fg .li{border:2px dashed var(--ln);background:var(--lf);border-radius:9px;padding:9px 12px;margin:0 0 9px}.fg .li b:first-child,.fg .re b{color:var(--rh)}.fg .re{border-left:5px solid var(--ln);background:var(--rf);border-radius:0 8px 8px 0;padding:8px 12px}
.fg .w{border:1px solid var(--bd);border-radius:7px;overflow:hidden;font-size:10.2px;font-weight:700;margin:0 0 6px}.fg .w div{padding:0 7px;white-space:nowrap;display:flex;align-items:center;color:var(--t)}.fg .w .m{background:#8a6514;color:#fff}.fg .w .q{background:#6f624c;color:#fff}.fg .w .l{background:#a33661;color:#fff}.fg .w .s{background:var(--tb)}</style>'''
def P(k,n,t,b):return f'<div class="p p{k}"><div class="hd"><i>{n}</i><span>{t}</span></div>{b}</div>'
def F(t,cols,ps,li,re_):return f'<div class="fg"><div class="tt">{t}</div><div class="pn" style="grid-template-columns:{cols}">{"".join(ps)}</div><div class="li"><b>Le lien.</b> {li}</div><div class="re"><b>À retenir.</b> {re_}</div></div>'
def p(x):return f'<p>{x}</p>'
def g(x):return f'<p class="g">{x}</p>'
def ul(*x):return '<ul>'+''.join(f'<li>{i}</li>' for i in x)+'</ul>'
def T(*r):return '<table><tbody>'+''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in r)+'</tbody></table>'
def W(*r):return '<div class="w">'+''.join(f'<div class="{c}" style="height:{h}px">{t}</div>' for c,h,t in r)+'</div>'
E3='1fr 1fr 1fr'
D={
'endocrino':F("Lire un couple hormonal : où est la lésion ?",E3,[
 P('a',1,"Le principe",p("On ne dose jamais une hormone seule. On dose toujours <b>le couple</b> : l'hormone <b>périphérique</b> et la <b>stimuline</b> hypophysaire. C'est leur discordance qui localise la lésion.")+g("Et l'on choisit l'heure : un cortisol se prélève à 8 h, une progestérone au 22<sup>e</sup> jour.")),
 P('b',2,"Atteinte primaire",p("La <b>glande</b> est malade. Elle ne produit plus, donc l'hypophyse <b>crie plus fort</b>.")+p("Hormone périphérique <b>basse</b> + stimuline <b>haute</b>")+g("Exemples : TSH 18 avec T4 libre basse ; cortisol bas avec ACTH élevée ; testostérone basse avec LH et FSH élevées.")),
 P('c',3,"Atteinte centrale",p("L'<b>hypophyse</b> ou l'hypothalamus ne commande plus. La glande, elle, pourrait fonctionner.")+p("Hormone périphérique <b>basse</b> + stimuline <b>basse ou normale</b>")+g("Piège : une TSH « normale » devant une T4 libre effondrée est <b>anormale</b>."))],
 "La même logique sert dans les deux sens : hormone périphérique <b>haute</b> avec stimuline <b>freinée</b> = hyperfonctionnement primaire ; hormone haute avec stimuline <b>non freinée</b> = cause centrale ou sécrétion ectopique. Et pour explorer, on <b>freine</b> si l'on suspecte un excès, on <b>stimule</b> si l'on suspecte un déficit.",
 "Stimuline haute = atteinte primaire. Stimuline basse ou normale devant une hormone basse = atteinte centrale. Seule la <b>fraction libre</b> est active : on dose la T4 libre."),
'immuno':F("Activer un lymphocyte T naïf : trois signaux, et pas un de moins",'repeat(4,1fr)',[
 P('a',1,"Signal 1 — sélection",p("<b>TCR ↔ complexe CMH-peptide</b>, renforcé par le co-récepteur CD4 ou CD8.")+ul("Il choisit <b>le</b> lymphocyte spécifique","Transmission par le <b>CD3</b> (motifs ITAM)")+g("Seul, il ne suffit pas : il conduit à l'<b>anergie</b>, voire à l'apoptose.")),
 P('d',2,"Signal 2 — activation",p("<b>CD28</b> (LT) ↔ <b>CD80 / CD86</b> (cellule dendritique <b>mature</b>), renforcé par <b>CD40L ↔ CD40</b>.")+ul("Activation <b>réciproque</b> des deux cellules","CD80/86 n'existent qu'en contexte de danger : c'est la sécurité")),
 P('b',3,"Signal 3 — prolifération",p("<b>IL-2</b> : le LT acquiert la chaîne α, donc un récepteur <b>trimérique</b> de forte affinité, et produit lui-même l'IL-2.")+ul("Effet autocrine, puis paracrine sur le LT CD8","Les cytokines <b>polarisantes</b> décident Th1, Th2 ou Th17")),
 P('c',4,"Le frein",p("<b>CTLA-4</b> apparaît après l'activation. Plus affin que CD28 pour CD80/86, il prend sa place et délivre un signal <b>inhibiteur</b>.")+ul("PD-1 agit plus tard","L'<b>abatacept</b> est du CTLA-4 soluble"))],
 "Les mêmes molécules servent à activer puis à éteindre : <b>CD80/CD86</b> parlent à CD28 pour lancer la réponse, puis à CTLA-4 pour l'arrêter. Qui connaît ce couple comprend du même coup l'<b>abatacept</b> de la polyarthrite rhumatoïde, qui bloque la co-stimulation, et les <b>anti-CTLA-4</b> de l'immunothérapie des cancers, qui lèvent le frein.",
 "Signal 1 = sélection, signal 2 = activation, signal 3 = prolifération. <b>Signal 1 seul = anergie.</b>"),
'bacterio':F("La paroi bactérienne : ce que le Gram montre, et ce que l'antibiotique vise",E3,[
 P('a',1,"Gram positif",W(('s',17,'acides téichoïques'),('q',54,'peptidoglycane ÉPAIS'),('m',17,'membrane plasmique'),('',24,'cytoplasme'))+g("Le cristal violet reste piégé dans le peptidoglycane : la bactérie est <b>violette</b>.")+ul("PAMP : <b>peptidoglycane → TLR2</b>","Pas de membrane externe, pas de périplasme")),
 P('d',2,"Gram négatif",W(('l',17,'LPS (endotoxine)'),('m',17,'membrane externe + porines'),('q',17,'peptidoglycane FIN'),('s',20,'périplasme : bêta-lactamases'),('m',17,'membrane plasmique'),('',24,'cytoplasme'))+g("L'alcool dissout la membrane externe, le colorant fuit : la bactérie est <b>rose</b>.")+ul("PAMP : <b>LPS → TLR4</b>","Périplasme = atelier des bêta-lactamases")),
 P('b',3,"Les cibles",T(("Paroi","bêta-lactamines, glycopeptides"),("Ribosome 30 S","aminosides, cyclines"),("Ribosome 50 S","macrolides"),("ADN","fluoroquinolones, rifampicine, métronidazole"),("Folates","cotrimoxazole"))+g("Les glycopeptides ne franchissent pas la membrane externe : d'où leur <b>inefficacité naturelle</b> sur les Gram négatif."))],
 "La même structure explique trois choses à la fois : <b>la couleur</b> au microscope, <b>le motif</b> que l'immunité innée reconnaît (TLR2 ou TLR4), et <b>la résistance naturelle</b> — pas de membrane externe à franchir chez les Gram positif, un périplasme plein de bêta-lactamases chez les Gram négatif.",
 "Gram + = peptidoglycane épais, violet, TLR2. Gram − = membrane externe et LPS, rose, TLR4. L'étape décisive de la coloration est la <b>décoloration à l'alcool</b>."),
'cardio':F("Lire un ECG : ce que chaque onde raconte",E3,[
 P('a',1,"Les ondes",T(("P","dépolarisation <b>auriculaire</b>"),("PR","conduction par le nœud AV · <b>120 à 200 ms</b>"),("QRS","dépolarisation <b>ventriculaire</b> · <b>&lt; 120 ms</b>"),("ST et T","repolarisation ventriculaire"))+g("À 25 mm/s : un petit carreau = 0,04 s. Fréquence = 300 ÷ nombre de grands carreaux entre deux QRS.")),
 P('d',2,"Les territoires",T(("V1-V4","antérieur · interventriculaire antérieure"),("DI, aVL, V5-V6","latéral · circonflexe"),("DII, DIII, aVF","inférieur · coronaire droite"))+g("Un sus-décalage du ST dans un territoire, avec miroir en face, signe la <b>lésion transmurale</b>.")),
 P('b',3,"Le sens du décalage",ul("<b>Sus-décalage</b> du ST : lésion <b>transmurale</b> — occlusion complète","<b>Sous-décalage</b> : lésion <b>sous-endocardique</b> — la couche la plus loin des coronaires, donc la première à souffrir","Onde Q large et profonde : <b>nécrose</b> constituée","T amples et pointues puis QRS large : <b>hyperkaliémie</b>"))],
 "Les coronaires cheminent <b>à la surface</b> du cœur et se perfusent en <b>diastole</b>. Deux conséquences se lisent sur l'ECG : la couche <b>sous-endocardique</b>, la plus éloignée, souffre en premier (sous-décalage), et toute tachycardie, en raccourcissant la diastole, aggrave l'ischémie.",
 "PR 120-200 ms, QRS &lt; 120 ms. V1-V4 antérieur, DI-aVL-V5-V6 latéral, DII-DIII-aVF inférieur. Sus-décalage = transmural, sous-décalage = sous-endocardique."),
'locomoteur':F("Le remodelage osseux : pourquoi l'os se perd",E3,[
 P('c',1,"Résorber",p("L'<b>ostéoclaste</b>, géant et plurinucléé, d'origine <b>hématopoïétique</b>, creuse une lacune : pompe à protons pour le minéral, <b>cathepsine K</b> pour le collagène.")+g("Durée : <b>2 à 3 semaines</b>.")),
 P('b',2,"Former",p("L'<b>ostéoblaste</b>, d'origine <b>mésenchymateuse</b>, dépose la matrice ostéoïde puis la minéralise. L'<b>ostéocyte</b> emmuré devient le mécanorécepteur de l'os.")+g("Durée : <b>3 à 4 mois</b>.")),
 P('d',3,"Le trépied",ul("<b>RANKL</b> (ostéoblaste) → RANK : il <b>active</b> l'ostéoclaste","<b>Ostéoprotégérine</b> : récepteur leurre, elle <b>bloque</b>","Les <b>œstrogènes</b> montent l'OPG et baissent le RANKL","Le <b>dénosumab</b> est un anti-RANKL : il mime l'OPG"))],
 "Résorber prend trois semaines, reconstruire quatre mois. <b>Toute accélération du remodelage se solde donc par une perte nette</b>, puisque la reconstruction ne suit pas : c'est le mécanisme de l'ostéoporose post-ménopausique, de l'hyperthyroïdie, de l'hyperparathyroïdie, de l'inflammation chronique et de l'immobilisation.",
 "Ostéoblaste = mésenchymateux, ostéoclaste = hématopoïétique. Le rapport <b>RANKL / ostéoprotégérine</b> décide de la résorption. Ostéoporose = moins d'os, mais de l'os normal, avec un <b>bilan phosphocalcique normal</b>."),
'neurosc':F("La synapse : les cinq points d'attaque d'un médicament",'repeat(6,1fr)',[
 P('a',1,"Synthèse",p("Le neurone fabrique son transmetteur.")+g("<b>L-DOPA</b> : précurseur de la dopamine, qui franchit la barrière alors que la dopamine ne la franchit pas.")),
 P('b',2,"Stockage",p("Il est chargé dans les vésicules par un transporteur vésiculaire.")+g("<b>Réserpine</b> : elle vide les vésicules de leurs monoamines.")),
 P('d',3,"Libération",p("Le potentiel d'action ouvre les canaux calciques ; l'entrée de <b>Ca²⁺</b> déclenche l'exocytose par les protéines <b>SNARE</b>.")+g("<b>Toxine botulique</b> : elle clive les SNARE — paralysie flasque.")),
 P('c',4,"Récepteur",p("Ionotrope (millisecondes) ou métabotrope (modulation lente).")+g("<b>Benzodiazépines</b> sur le GABA-A, <b>neuroleptiques</b> sur le D2, <b>curares</b> sur le nicotinique.")),
 P('a',5,"Inactivation",p("Recapture, dégradation enzymatique ou diffusion.")+g("<b>Inhibiteurs de recapture</b> de la sérotonine ; <b>anticholinestérasiques</b> ; inhibiteurs de la <b>MAO</b> et de la <b>COMT</b>."))],
 "Devant n'importe quelle molécule qui agit sur le système nerveux, posez-vous une seule question : <b>à laquelle de ces cinq étapes agit-elle ?</b> La réponse donne l'effet recherché et, le plus souvent, les effets indésirables — et elle s'applique au glutamate comme au GABA, à l'acétylcholine, à la dopamine, à la noradrénaline et à la sérotonine.",
 "Synthèse, stockage, libération, récepteur, inactivation. Et un obstacle commun à toutes : la <b>barrière hémato-encéphalique</b>, qui ne laisse passer que les molécules liposolubles ou dotées d'un transporteur.")}
n=[0]
def sp(m):n[0]+=1;return m[0][:-1]+f' style="grid-column:span {2 if n[0]<4 else 3}">'
D['neurosc']=re.sub(r'<div class="p p\w">',sp,D['neurosc'])
if __name__=='__main__':
    a,b=sys.argv[1:]
    for f,h in D.items():
        s=open(f'{a}/pre-{f}.html').read()
        s,c=re.subn(r'<img style="width:100%[^>]*src="data:image/png;base64,[^"]+"[^>]*>',lambda m:h,s);assert c==1,(f,c)
        assert 'id="fig"' not in s;s=s.replace('</head>',CSS+'</head>',1);open(f'{b}/pre-{f}.html','w').write(s);print(f,len(s))
