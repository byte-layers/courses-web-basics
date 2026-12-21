---
title: "Les bases de JavaScript, sur votre machine"
description: "Lab débutant en dix étapes, dans ~/byte-layers/web/js : la console du navigateur et ses boîtes de dialogue, un script branché sur une page, le jeu de devinette avec ses conditions puis sa boucle, des fonctions, des objets et une classe, une liste construite avec le DOM, un bouton et un formulaire qui réagissent, un système d'onglets, un tableau rempli depuis un fichier JSON avec fetch, puis un registre qui réagit : ajouter, filtrer, supprimer."
tags:
  - lab
  - javascript
  - dom
  - web
difficulty: beginner
duration: 240
introTitle: "Présentation"
requires: "0.13.0"
options:
  allowManualProgress: true
  autoCompleteOnNext: unverifiable
contract:
  goal: "Mettre en pratique sur sa machine les bases de JavaScript dans une page : console, script, conditions, boucles, fonctions, DOM, événements, onglets, un tableau qui réagit et des données chargées avec fetch."
  goal_verbs: [create, implement, run, observe, debug]
  level: beginner
  profile: [learner]
  knows: ["écrire une page HTML et la lier à une feuille de style", "VS Code, son terminal intégré, et Node.js installé (lab « Votre poste de développeur »)", "les notions des huit bits de la stack, de la console à fetch, chacune vue dans un exercice en ligne"]
  subject: ["console du navigateur", "script dans la page et defer", "conditions et boucles", "fonctions, objets, classes", "DOM", "événements", "onglets : attribut data- et dataset", "fetch et serveur local", "les données d'abord, la page ensuite : afficher, push, filter, splice", "délégation d'événement"]
  scaffold: from-scratch
  scaffold_reason: "Le lab reprend sur la machine ce que les bits ont montré en ligne : l'apprenant crée chaque fichier lui-même dans un dossier vide. Les pages HTML et les données sont données en support, parce que le sujet est le JavaScript ; le code JavaScript est écrit par l'apprenant, avec des squelettes à TODO seulement pour ce qui est nouveau (dataset, filter), des critères, des indices et une solution."
  delivery: platform
  validated_by: boris
  validated_on: 2026-11-30
---

Les bits du cours vous ont fait rencontrer chaque notion dans un exercice court, en ligne. Ce lab les reprend une à une **sur votre machine** : la vraie console du navigateur, des fichiers que vous créez dans VS Code, des pages que vous ouvrez vous-même. Certains pièges n'existent que là : un fichier pas enregistré, un nom mal écrit dans `src`, une page ouverte sans serveur, une boucle qui fige l'onglet.

## Pour qui ?

**Niveau** : débutant en JavaScript. Le lab suppose :

- le lab [Votre poste de développeur](https://byte-layers.com/fr/labs/dev-setup-lab) : VS Code installé, son terminal intégré, et Node.js ;
- les huit bits du cours, de [La console JavaScript](https://byte-layers.com/fr/bits/js-console) à [Données JSON et fetch](https://byte-layers.com/fr/bits/json-fetch) : chacune des huit étapes qui les reprennent renvoie au bit qu'elle met en pratique ;
- savoir écrire une page HTML simple et la lier à une feuille de style.

Il ne suppose aucune autre expérience de la programmation.

## Comment ça se passe

Dix étapes, environ 4 h en tout : huit qui reprennent chacune un bit du cours, et deux cas pratiques qui assemblent ce que vous savez, un système d'onglets (08) et un registre qui réagit (10). Chaque étape se termine par une vérification. Les premières étapes vous donnent presque tout le code ; les dernières vous donnent un objectif et des critères, et le code est à vous.

| Étape | Ce que vous faites | Fichiers créés |
|---|---|---|
| 01 | parler au navigateur dans sa console, créer le dossier du lab | le dossier `~/byte-layers/web/js` |
| 02 | brancher un script sur une page, et le placer au bon endroit | `index.html`, `script.js` |
| 03 | le jeu de devinette, en un essai | `devinette.html`, `devinette.js` |
| 04 | la devinette qui redemande, et la liste des essais | `devinette.js`, modifié |
| 05 | des fonctions, des objets et une classe, lancés avec Node.js | `formes.js` |
| 06 | une liste de livres construite avec le DOM | `catalogue.html`, `catalogue.js` |
| 07 | une lampe qui s'allume au clic, un formulaire qui ne recharge pas | `lampe.html`, `lampe.js`, `contact.html`, `contact.js` |
| 08 | un système d'onglets : un seul panneau ouvert à la fois | `onglets.html`, `onglets.js` |
| 09 | un tableau rempli depuis un fichier JSON | `registre.html`, `emprunts.json`, `registre.js` |
| 10 | le registre qui réagit : ajouter, filtrer, supprimer | `registre.html` et `registre.js`, modifiés |

Tous vos fichiers vivent dans **`~/byte-layers/web/js`**, et le lab ne supprime rien : effacez le dossier quand vous n'en avez plus besoin.

Vous travaillez avec deux fenêtres : **VS Code**, ouvert sur ce dossier, pour écrire ; un **navigateur** (Chrome, Firefox, Edge ou Safari), pour ouvrir les pages et leur console. L'extension **Live Preview** de VS Code, éditée par Microsoft, est conseillée pour les étapes 09 et 10 : l'étape 09 dit comment l'installer, et propose une autre solution. Le bonus de l'étape 10 demande une connexion à Internet.

**Sous Windows**, les commandes se tapent dans **Git Bash**, comme au lab « Votre poste de développeur ».

> 💡 **Remarque.** Les boutons de vérification fonctionnent quand ce contenu est ouvert dans VS Code avec l'extension byte_layers, disponible pour macOS et Linux : la page [Comment ça marche](https://byte-layers.com/fr/comment-ca-marche) explique comment l'installer. Ils relisent vos fichiers, et pour les étapes 03 à 05, ils exécutent votre code avec Node.js. Sinon, comparez votre résultat à celui décrit à chaque étape.
