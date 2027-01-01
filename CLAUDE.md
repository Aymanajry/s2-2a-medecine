# Consignes pour ce dépôt

Répondre en français. Application de révision du **second semestre de DFGSM2** (Lille, 2026/2027) : fiches dans `c/`, QCM dans `q/`, banque dans `data/qcm.json`, rappels dans `data/rappels.json`.

Les consignes permanentes du dépôt `s1-2a-medecine` s'appliquent ici à l'identique. Rappel des principales.

## Fiches de cours : ce qu'une fiche complète doit contenir

Toute fiche créée ou modifiée doit avoir :

1. **Les repères de rang A et B** : relier les notions aux items de l'EDN et préciser le rang (encadré « Repères EDN reliés », comme dans `c/synth-viro.html` du S1). Les pastilles de rang ne sont jamais remplacées par les étoiles d'annales : les deux coexistent.
2. **Des illustrations** quand la notion est visuelle (structure, cycle, comparaison) : de **vraies images médicales libres de droits**, citées (auteur, source, licence), au format
   `<div class="phc"><img style="width:NNNpx" alt="…" src="data:image/…;base64,…"><p class="cap">Légende. Source : …</p></div>`.
   Les schémas dessinés sont appréciés mais coûteux : n'en produire que sur demande explicite.
3. **Nommer l'agent** dès qu'une protéine, un gène, une toxine, une enzyme ou un mécanisme est cité.
4. **Les étoiles « déjà tombé »** une fois les annales du S2 entrées : ★ une année, ★★ deux, ★★★ trois ou plus, à la fin de la phrase interrogée, jamais à côté d'un titre.
5. Vérifier dans les **quatre thèmes** que rien ne déborde sur le pied de page.

## QCM : ce qu'une correction complète doit contenir

1. **Une explication par item**, vrai ou faux.
2. **Une preuve par le cours** : phrase exacte de la fiche, avec son titre et sa page.
3. **Les définitions des termes importants** (3 au plus).
4. **Un « Rappel de cours » après chaque QCM**.
5. Rien de tout cela n'est visible avant la correction. Même contenu dans la page `q/` et dans la banque.

## QCM : répartition des bonnes réponses (demande permanente, 1er janvier 2027)

Valable pour les **prochains QCM** du second semestre. Ne pas modifier les QCM déjà écrits sans demande.

- **2,5 bonnes réponses en moyenne** par QCM de 5 items, en variant le nombre d'un QCM à l'autre.
- **Varier la position des bonnes réponses** : A, B, C, D et E vraies à peu près aussi souvent, pas de « ABC » à répétition ni de vrai presque toujours en A.
- Avant de publier, compter sur le lot : moyenne de bonnes réponses, part de vrai par lettre, combinaisons les plus fréquentes.

## Où c'est dans le code

- Pages `q/*.html` : bloc entre `<!--plus-->` et `<!--/plus-->`. Le JSON `#plus` vaut `{"q":{clé: {"i":{clé d'item: html}, "b": html des définitions, "r":[ids de rappels]}}, "r":{id:[titre, html]}}`. Clé d'un item : empreinte **FNV-1a** du texte de `.item` sans `.corr`, `.L` ni `input` ; clé d'une question : empreinte des clés d'items **triées** et concaténées. Modifier le texte d'un item impose de recalculer ses clés — le script `tools/plus.js` les relit dans la page rendue.
- `data/qcm.json` : `e` explication, `c` citation, `d` définitions, `r` identifiants de rappels.
- À chaque publication : augmenter `v` dans `files.json` avec `chg`, `changed` et `bytes` (`tools/files.py`). `sw.js` compare `v` à l'ouverture et ne recharge que les fichiers listés.

## Structure des matières

Sept unités d'enseignement, inscrites d'après les programmes officiels : `cardio`, `locomoteur`, `immuno`, `bacterio`, `endocrino`, `anat`, `neurosc`. Une fiche `pre-<matière>` de prérequis par unité ; les séances du programme attendent leurs ronéos.

## Annales
- Un sujet d'examen = une fiche `an-<matière>-<année>` dans `data/courses.json` ; l'identifiant en `an-` la place dans le groupe « Annales ». Les fiches synthèse d'annales portent l'identifiant `fa-…` et ne sont jamais étoilées.

## Couleur des encadrés de clarification

Les encadrés « clarification » (classe `.bx rose` : clarifications, pièges, précisions) sont en **bleu turquoise** dans tous les thèmes, jamais en rose. Le nom de classe `rose` est conservé pour ne pas toucher au contenu. Clair : fond `#d9efec`, filet `#1f9a94`, titre `#0f625e`. Sombre : fond `#173f40`, filet `#2ba8a2`, titre `#7fd6d0`.

## Rangs A et B au fil du texte

Comme les étoiles : une pastille `<span class="rgA">A</span>` ou `rgB` à la **fin de chaque notion** (phrase, puce, cellule ou ligne de tableau), jamais à côté d'un titre. `tools/rangs_fil.py` liste les éléments (`unites`) et pose les pastilles (`poser`) ; le mémo final est traité par `tools/rangs.py`. Le classement est indicatif et la fiche le dit en page 1.

## Images

Chaque fiche contient de **vraies images** (histologie, radiographie, IRM, scanner, photo clinique), surtout en neuroanatomie et pour les organes des sens. Pages « En images · … » placées juste après la partie concernée. Sources déjà utilisées : OpenStax (CC BY 4.0), articles en libre accès (licence **CC BY** vérifiée une par une ; écarter NC et ND), atlas ICBM 152. La source est écrite sous chaque image.

## Anatomie = neuroanatomie

Au S2, « Anatomie 2 » est la **neuroanatomie**, organes des sens compris. La fiche `pre-anat` et ses QCM portent là-dessus.

## Thèmes

- Clair : fond **beige** `#f0e8d7`, titres noirs `#171310` et dorés. Jamais de blanc pur ni de violet.
- Sombre : **marron doré mat** `#2c231b`, accent `#d3b071`.
- `royal` et `vert` sont inchangés. Accueil : vignettes à **anneau de progression**.
- Logo : **aucun texte, pas de couronnes**, fond **beige mat** `#e6dac5`, coupe frontale du **lobe temporal entier** (T1 à T5) avec l’hippocampe (corne d’Ammon, gyrus denté, alveus en filaments, fimbria), **insula entière** jusqu’au sillon circulaire supérieur, puis opercule frontal qui s’efface en dégradé, sans substance blanche colorée.

## Citations des QCM

`tools/cite.py` lit la fiche par phrases et lignes de tableau, et compare l'item **et** son explication. Relire le résultat ; pour corriger un renvoi hors sujet, passer `preuves={'question.item': extrait exact}` à `construire`.

## PDF téléchargeables

- `pdf/<id>.pdf` : un par fiche, thème clair ; `data/pdfs.json` = `{id: [taille en Mo, adresse de la copie sur Claude]}` ; boutons « ⤓ PDF » et « Tous les PDF » dans `pdf.js`.
- **Après toute modification de `c/<id>.html`, refaire son PDF** : `node tools/pdf.js $PWD pdf <id>`, l'envoyer sur l'artifact avec `upload_asset`, puis mettre à jour `data/pdfs.json`.

## Taille des pages

En mode livre et page simple, la lecture s'ouvre **en grand d'office** : en-tête masqué (`html[data-plein]`, bouton ☰ pour le revoir, choix retenu), marges de la feuille rognées (`body.bk .pf` dans `c/view.js`), page simple grossie jusqu'à 1,4 sur écran large. Boutons − / % / + : `.bzo` et `zoome`. L'utilisateur lit surtout sur **iPad, application installée** : tester en 1366 × 1000 et 1024 × 1342.

## Mise à jour de l'application installée

`sw.js` laisse passer les requêtes `no-store` ; au retour dans l'application, elle se recharge si `files.json` a changé de version (sauf pendant des QCM). Tout fichier de `SHELL` doit exister, sinon le service worker ne s'installe pas.

## Voix des prochaines vidéos

Choix de l'utilisateur (1er janvier 2027) : les **nouvelles** vidéos sont lues par la **voix d'homme `fr_FR-tom-medium`** (Piper, 44 100 Hz).
Les vidéos existantes gardent leur voix actuelle (`siwis`) : ne pas les refaire sans demande.

- Modèle : `https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/tom/medium/fr_FR-tom-medium.onnx` (et le même nom suivi de `.json`).
- Adapter la fréquence d'échantillonnage du montage (44 100 Hz, et non 22 050 Hz comme `siwis`).
- Voix environ 15 % plus lente que `siwis` ; vérifier la prononciation des noms latins et des sigles.
