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
