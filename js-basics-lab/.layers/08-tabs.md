---
title: "08 - Un système d'onglets"
description: "Créer onglets.html, puis écrire onglets.js : un écouteur par onglet, l'attribut data-panel lu avec dataset, la règle « tout éteindre, puis rallumer un seul », le premier onglet ouvert au chargement, et aucun style dans le JavaScript"
---

Au bit [Les événements : réagir aux actions du visiteur](https://byte-layers.com/fr/bits/dom-events), l'exercice des onglets vous donnait la boucle des écouteurs, et vous n'écriviez que la fonction qui ouvre un onglet. Ici, vous écrivez le composant **en entier**, sur votre machine : les deux sélections, la fonction, les écouteurs, et l'état de la page au chargement. C'est le premier cas du lab où plusieurs éléments partagent un même état : **un seul** onglet ouvert à la fois.

## 08.1 - Créer la page des onglets

Cette section est un **support**. Créez `onglets.html` dans le dossier du lab, avec ce contenu, puis enregistrez. La page est celle d'une médiathèque, avec trois onglets : le catalogue, les emprunts, les retards.

```html
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Médiathèque</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 600px; margin: 2rem auto; }
    .tabs { display: flex; border-bottom: 1px solid #cbd5e1; }
    .tab { flex: 1; padding: 0.6rem 1rem; border: none; background: none; font-size: 1rem; cursor: pointer; }
    .tab.tab-active { font-weight: bold; color: #1d4ed8; border-bottom: 3px solid #1d4ed8; }
    .tab-content { display: none; padding: 1rem; }
    .tab-content.active { display: block; }
  </style>
  <script src="onglets.js" defer></script>
</head>
<body>
  <h1>Médiathèque</h1>
  <div class="tabs">
    <button class="tab" data-panel="catalogue">Catalogue</button>
    <button class="tab" data-panel="emprunts">Emprunts</button>
    <button class="tab" data-panel="retards">Retards</button>
  </div>
  <div id="catalogue" class="tab-content">Dune, Fondation, Les Fourmis : trois livres en rayon.</div>
  <div id="emprunts" class="tab-content">Cinq livres sont empruntés en ce moment.</div>
  <div id="retards" class="tab-content">Deux emprunts sont en retard.</div>
</body>
</html>
```

Trois choses à repérer dans cette page, parce que votre script s'en sert :

| Dans la page | Ce que ça veut dire |
|---|---|
| `data-panel="retards"` sur un bouton | l'identifiant du panneau que ce bouton ouvre ; `retards` est aussi l'`id` d'un panneau |
| `.tab-content { display: none; }` et `.tab-content.active { display: block; }` | le CSS cache tous les panneaux, sauf celui qui porte la classe `active` |
| `.tab.tab-active` | l'onglet ouvert, souligné en bleu |

Créez aussi `onglets.js`, vide pour l'instant. Ouvrez `onglets.html` dans le navigateur : les trois boutons sont là, mais **aucun panneau** n'est visible. Le CSS les cache tous, et aucune classe n'est encore posée : c'est votre script qui décidera lequel montrer.

```gallery
- src: assets/08-onglets-sans-js.png
  caption: "onglets.html avec un onglets.js vide : trois boutons, aucun panneau"
```

```verify
D=~/byte-layers/web/js
for f in onglets.html onglets.js; do
  [ -f "$D/$f" ] || { echo "Il manque $f dans ~/byte-layers/web/js."; exit 1; }
done
[ "$(grep -c 'data-panel=' "$D/onglets.html")" -ge 3 ] || { echo "onglets.html n'a pas ses trois boutons data-panel : recopiez la page entière."; exit 1; }
grep -q 'src="onglets.js"' "$D/onglets.html" || { echo "onglets.html ne charge pas onglets.js : gardez la balise <script src=\"onglets.js\" defer>."; exit 1; }
echo "La page des onglets et son script sont en place."
```

## 08.2 - Ouvrir un onglet au clic

<!-- goal: implement, observe -->

Des onglets tiennent en une phrase : **tout éteindre, puis rallumer un seul**. Si l'on se contente d'allumer le nouvel onglet, l'ancien reste allumé, et deux panneaux s'affichent. Voici ce que doit faire chaque clic :

```scene
lesson: assets/lab.scene.json
step: onglets
```

Pour savoir quel panneau rallumer, le script lit l'attribut `data-panel` du bouton cliqué. Un attribut qui commence par **`data-`** est un attribut que l'on invente soi-même, et JavaScript le lit dans la propriété **`dataset`** de l'élément, sous le nom qui suit `data-` :

| Dans le HTML | En JavaScript | Vaut |
|---|---|---|
| `<button data-panel="retards">` | `onglet.dataset.panel` | `"retards"` |
| `<button data-content-id="content2">` | `onglet.dataset.contentId` | `"content2"` : le tiret disparaît, la lettre qui le suit passe en majuscule |

`onglet.getAttribute("data-panel")`, que le bit utilisait, rend la même valeur : les deux écritures sont justes.

À vous : écrivez `onglets.js` pour que la page respecte ces critères.

- Le script sélectionne les trois onglets (classe `tab`) et les trois panneaux (classe `tab-content`) avec `querySelectorAll`.
- Une fonction `ouvrir(onglet)` **éteint tout** (retire `tab-active` de tous les onglets, `active` de tous les panneaux), puis **rallume** l'onglet reçu (`tab-active`) et le panneau dont l'`id` est son `data-panel` (`active`).
- Chaque onglet a son écouteur de clic, posé dans une boucle, qui appelle `ouvrir` avec cet onglet.
- **Au chargement**, sans aucun clic, le premier onglet est ouvert : la même fonction `ouvrir` sert aux clics et au départ.
- À chaque ouverture, la console affiche `Onglet ouvert :` suivi de l'identifiant du panneau.
- Aucun style dans le JavaScript, ni `style`, ni couleur, ni `display` : le script pose et retire des classes, le CSS fait le reste.

Copiez ce squelette dans `onglets.js`, puis remplacez chaque `TODO` par le code qu'il décrit. Chaque `TODO` donne le but et les mots-clés à employer, pas la ligne : à vous de les assembler, avec la doc ci-dessous.

```javascript
const onglets = document.querySelectorAll(".tab");
// TODO : les panneaux, querySelectorAll et la classe tab-content

function ouvrir(onglet) {
  // TODO : éteindre chaque onglet et chaque panneau : for…of, classList
  // TODO : rallumer l'onglet reçu : classList, classe tab-active
  // TODO : rallumer son panneau : dataset, querySelector, classe active
  console.log("Onglet ouvert :", onglet.dataset.panel);
}

// TODO : un écouteur de clic par onglet : for…of, addEventListener

// TODO : au chargement, ouvrir le premier onglet de la liste
```

Enregistrez, rechargez la page, console ouverte. Le catalogue est ouvert sans que vous ayez cliqué ; cliquez sur « Retards », puis sur les onglets dans n'importe quel ordre : il n'y a jamais deux panneaux visibles, ni deux onglets soulignés.

```gallery
- src: assets/08-onglets-catalogue.png
  caption: "Au chargement, sans clic : le catalogue est ouvert, son onglet souligné"
- src: assets/08-onglets-retards.png
  caption: "Après un clic sur « Retards » : un seul panneau, un seul onglet souligné"
```

> 📖 [HTMLElement.dataset (MDN)](https://developer.mozilla.org/fr/docs/Web/API/HTMLElement/dataset) · [Document.querySelectorAll (MDN)](https://developer.mozilla.org/fr/docs/Web/API/Document/querySelectorAll) · [Element.classList (MDN)](https://developer.mozilla.org/fr/docs/Web/API/Element/classList)

```hint
Éteindre, c'est deux boucles, l'une sur `onglets`, l'autre sur `panneaux` : dans chacune, `element.classList.remove(…)` avec la classe à retirer. Rallumer vient **après** les deux boucles.
```

```hint
`querySelectorAll` rend une liste qui se lit comme un tableau : `onglets[0]` est le premier onglet. La dernière ligne du fichier est donc `ouvrir(onglets[0]);`, appelée une fois, au chargement.
```

```verify
F=~/byte-layers/web/js/onglets.js
[ -f "$F" ] || { echo "Il n'y a pas de onglets.js dans ~/byte-layers/web/js."; exit 1; }
if command -v node >/dev/null 2>&1 && ! node --check "$F" 2>/dev/null; then
  echo "onglets.js contient une erreur de syntaxe :"; node --check "$F" 2>&1 | grep -m1 Error; exit 1
fi
# Les commentaires (le squelette) ne comptent pas : on ne relit que le code.
C=$(sed -E 's#//.*$##' "$F")
has() { printf '%s\n' "$C" | grep -Eq "$1"; }
[ "$(printf '%s\n' "$C" | grep -c 'querySelectorAll')" -ge 2 ] || { echo "onglets.js doit sélectionner les onglets et les panneaux, chacun avec querySelectorAll."; exit 1; }
has "addEventListener\(\s*[\"']click[\"']" || { echo "Les onglets n'écoutent pas encore le clic : onglet.addEventListener(\"click\", …), dans une boucle."; exit 1; }
if has "addEventListener\(\s*[\"']click[\"']\s*,\s*ouvrir\("; then
  echo "ouvrir est appelée au chargement : confiez au navigateur une fonction sans nom qui l'appelle, function () { ouvrir(onglet); }."
  exit 1
fi
has "remove\([^)]*[\"']tab-active[\"']" || { echo "Les onglets ne sont jamais éteints : retirez tab-active de chacun avec classList.remove."; exit 1; }
has "remove\([^)]*[\"']active[\"']" || { echo "Les panneaux ne sont jamais éteints : retirez active de chacun avec classList.remove, sinon deux panneaux restent visibles."; exit 1; }
has "add\(\s*[\"']tab-active[\"']" || { echo "L'onglet cliqué n'est jamais rallumé : onglet.classList.add(\"tab-active\")."; exit 1; }
has "add\(\s*[\"']active[\"']" || { echo "Le panneau n'est jamais rallumé : classList.add(\"active\") sur le panneau trouvé avec querySelector."; exit 1; }
has "dataset\.panel|getAttribute\(\s*[\"']data-panel[\"']" || { echo "Le panneau à rallumer se lit dans l'attribut data-panel du bouton : onglet.dataset.panel."; exit 1; }
has '^[A-Za-z_]+\(\s*[A-Za-z_]+\[0\]\s*\);?\s*$' || { echo "Au chargement, aucun onglet n'est ouvert : terminez le fichier par ouvrir(onglets[0]);."; exit 1; }
has '\.style\b' && { echo "onglets.js écrit un style : posez et retirez les classes active et tab-active, le CSS montre ou cache."; exit 1; }
echo "Les onglets s'éteignent tous, puis un seul se rallume."
```

> 🔍 **Comprendre la vérification.** Elle relit le code de `onglets.js`, commentaires retirés (le squelette seul ne passe donc pas) : la syntaxe, les deux `querySelectorAll`, l'écouteur de clic, les deux classes retirées puis rallumées, la lecture de `data-panel`, l'appel avec `[0]` au chargement, et l'absence de `style`. Le comportement de la page, c'est vous qui le regardez.

````solution
`onglets.js` :

```javascript
const onglets = document.querySelectorAll(".tab");
const panneaux = document.querySelectorAll(".tab-content");

function ouvrir(onglet) {
  for (const autre of onglets) {
    autre.classList.remove("tab-active");
  }
  for (const panneau of panneaux) {
    panneau.classList.remove("active");
  }
  onglet.classList.add("tab-active");
  const id = onglet.dataset.panel;
  document.querySelector("#" + id).classList.add("active");
  console.log("Onglet ouvert :", id);
}

for (const onglet of onglets) {
  onglet.addEventListener("click", function () {
    ouvrir(onglet);
  });
}

ouvrir(onglets[0]);
```
````

> **🧪 Manip : allumer sans éteindre**
>
> 1. Dans `ouvrir`, mettez en commentaire la boucle qui éteint les panneaux (un `//` devant chacune de ses trois lignes), puis enregistrez.
> 2. Rechargez, cliquez sur « Emprunts », puis sur « Retards ».
> 3. Regardez les panneaux.
>
> *Observé : les trois panneaux sont visibles, alors qu'un seul onglet est souligné. Chaque clic a allumé son panneau, et personne n'a éteint les précédents.* Retirez les `//`.

```gallery
- src: assets/08-onglets-sans-eteindre.png
  caption: "Sans la boucle qui éteint les panneaux, après « Emprunts » puis « Retards » : trois panneaux visibles"
```

> ⚖️ **Remarque.** Beaucoup de tutoriels écrivent `panneau.style.display = "none"`. Le lab garde sa règle : le JavaScript décide de **l'état** (quel onglet est ouvert), le CSS décide de **l'apparence**. Pour changer l'animation ou la couleur de l'onglet ouvert, vous ne toucherez qu'au CSS.

## 08.3 - Pour aller plus loin : des onglets accessibles

Cette section est **facultative**, sans vérification. Un lecteur d'écran annonce vos onglets comme trois simples boutons : rien ne dit qu'ils forment un groupe, ni lequel est ouvert. Les attributs **ARIA** le disent : `role="tablist"` sur le `<div class="tabs">`, `role="tab"` sur chaque bouton, `role="tabpanel"` sur chaque panneau, et `aria-selected="true"` sur l'onglet ouvert, `"false"` sur les autres. Dans `ouvrir`, `element.setAttribute("aria-selected", "true")` tient cet attribut à jour, au même endroit que la classe. Le modèle complet ajoute le clavier : les flèches gauche et droite passent d'un onglet à l'autre.

Le bit [L'accessibilité web : une page lisible par tous](https://byte-layers.com/fr/bits/web-accessibility) explique qui navigue avec un lecteur d'écran ou au clavier, et ce qu'une page leur doit ; la page MDN ci-dessous donne le modèle complet des onglets.

> 📖 [Le rôle tab (MDN)](https://developer.mozilla.org/fr/docs/Web/Accessibility/ARIA/Reference/Roles/tab_role)
