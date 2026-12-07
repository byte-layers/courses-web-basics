---
title: "10 - Un registre qui réagit : ajouter, filtrer, supprimer"
description: "Reprendre le registre de l'étape 09 : garder les emprunts dans une variable et tout redessiner avec afficher(), ajouter un emprunt par un formulaire, filtrer avec une recherche et une case à cocher, supprimer une ligne avec un seul écouteur, puis constater qu'un rechargement efface tout ; en bonus, des données venues d'une API publique"
---

Le registre de l'étape 09 se remplit une fois, au chargement, puis ne bouge plus. Une vraie page de gestion réagit : on ajoute un emprunt, on cherche un lecteur, on supprime une ligne. Ce qui rend tout cela simple tient en une règle : **les données d'abord, la page ensuite**. Chaque action modifie le tableau d'emprunts, puis une seule fonction redessine la page à partir des données.

Vous repartez de `registre.js` et d'`emprunts.json`, tels que l'étape 09 les a laissés. Ouvrez la page par un serveur, Live Preview ou `python3 -m http.server 8000` dans le dossier du lab, comme à l'étape 09 : `fetch` en a toujours besoin.

## 10.1 - Ajouter le formulaire et les filtres à la page

Cette section est un **support**. Remplacez tout le contenu de `registre.html` par celui-ci, puis enregistrez.

```html
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Registre des emprunts</title>
  <style>
    body { font-family: system-ui, sans-serif; max-width: 700px; margin: 2rem auto; }
    form, .filtres { display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: end; margin: 1rem 0; }
    label { display: flex; flex-direction: column; font-size: 0.9rem; }
    label.case { flex-direction: row; gap: 0.4rem; align-items: center; }
    table { width: 100%; border-collapse: collapse; }
    th, td { border: 1px solid #cbd5e1; padding: 0.5rem; text-align: left; }
    tr.retard { background-color: #fee2e2; }
    #message { color: #166534; }
    #message.erreur { color: #b91c1c; }
  </style>
  <script src="registre.js" defer></script>
</head>
<body>
  <h1>Registre des emprunts</h1>
  <form id="ajout" novalidate>
    <label>Livre <input id="livre"></label>
    <label>Lecteur <input id="lecteur"></label>
    <label>Jours restants <input id="jours" type="number"></label>
    <button type="submit">Ajouter</button>
  </form>
  <p id="message"></p>
  <div class="filtres">
    <label>Rechercher <input id="recherche" type="search"></label>
    <label class="case"><input id="retards" type="checkbox"> En retard seulement</label>
  </div>
  <table>
    <thead>
      <tr><th>Livre</th><th>Lecteur</th><th>Jours restants</th><th>Statut</th><th></th></tr>
    </thead>
    <tbody id="lignes"></tbody>
  </table>
  <p id="resume"></p>
</body>
</html>
```

Le tableau est le même ; trois parties s'y ajoutent, que vos scripts vont utiliser :

| Élément | Ce qu'il porte |
|---|---|
| `<form id="ajout">` | les champs `#livre`, `#lecteur` et `#jours`, et le bouton d'envoi ; `novalidate` laisse la validation à votre script |
| `#message` | le message de l'ajout, rouge avec la classe `erreur` |
| `#recherche` et `#retards` | un champ de recherche, et une case à cocher « En retard seulement » |
| la cinquième colonne, sans titre | elle recevra un bouton « Supprimer » par ligne |

Rechargez la page : le tableau se remplit comme avant, puisque `registre.js` n'a pas changé. Le formulaire, lui, ne fait encore rien d'utile : envoyé, il recharge la page.

```verify
F=~/byte-layers/web/js/registre.html
[ -f "$F" ] || { echo "Il n'y a pas de registre.html dans ~/byte-layers/web/js."; exit 1; }
for id in ajout livre lecteur jours message recherche retards lignes resume; do
  grep -q "id=\"$id\"" "$F" || { echo "registre.html n'a pas d'élément id=\"$id\" : remplacez tout son contenu par la nouvelle page."; exit 1; }
done
echo "La page a son formulaire, sa recherche et sa case à cocher."
```

## 10.2 - Garder les données, et tout redessiner

<!-- goal: implement -->

Le formulaire, la recherche et les boutons « Supprimer » devront tous modifier les emprunts. Ils doivent donc vivre **hors du `.then`** : dans une variable `let emprunts = [];` déclarée en haut du fichier, que le `.then` remplit à l'arrivée des données. À l'étape 09, une telle variable restait vide parce qu'`afficher` était appelée trop tôt ; ici, `afficher` reste appelée dans le `.then`, et les autres actions viendront après, quand le visiteur cliquera.

Ensuite, `afficher` ne sera plus appelée une seule fois, mais **après chaque changement**. Elle doit donc commencer par **vider** le corps du tableau, avec `lignes.replaceChildren()` : sans argument, cette méthode retire tous les enfants de l'élément. Voici le chemin que suivra chaque action de cette étape :

```scene
lesson: assets/lab.scene.json
step: donnees
```

À vous : modifiez `registre.js` pour que la page respecte ces critères.

- Une variable **`let emprunts = [];`** est déclarée en haut du fichier, hors de toute fonction ; dans le `.then`, les données reçues y sont rangées, puis `afficher(emprunts)` est appelée.
- `afficher` reçoit **une liste** en paramètre (appelez-le `liste`) : elle vide `#lignes` avec `replaceChildren()`, puis crée une ligne par emprunt de cette liste, et le résumé compte cette liste.
- La page affiche toujours cinq lignes, et `5 emprunt(s) · 2 en retard`.

Pour tester, rechargez, puis tapez `afficher(emprunts)` dans la console du navigateur : le tableau garde **cinq** lignes, pas dix. La console voit la variable `emprunts`, parce qu'elle est déclarée hors de toute fonction.

```gallery
- src: assets/10-registre-afficher.png
  caption: "Le registre avec son formulaire : cinq lignes, même après un second afficher(emprunts) tapé dans la console"
```

> 📖 [Element.replaceChildren (MDN)](https://developer.mozilla.org/fr/docs/Web/API/Element/replaceChildren)

```hint
Dans le `.then`, renommez le paramètre pour ne pas le confondre avec la variable du haut : `.then((donnees) => { emprunts = donnees; afficher(emprunts); })`. Sans `let` devant : la variable existe déjà, on la remplit.
```

```hint
Dans `afficher`, remplacez `emprunts` par `liste` partout : la boucle `for (const emprunt of liste)` et `liste.length` dans le résumé. La première ligne de la fonction est `lignes.replaceChildren();`.
```

```verify
F=~/byte-layers/web/js/registre.js
[ -f "$F" ] || { echo "Il n'y a pas de registre.js dans ~/byte-layers/web/js."; exit 1; }
command -v node >/dev/null 2>&1 || { echo "La vérification utilise Node.js, introuvable ici."; exit 1; }
node --check "$F" 2>/dev/null || { echo "registre.js contient une erreur de syntaxe :"; node --check "$F" 2>&1 | grep -m1 Error; exit 1; }
grep -Eq '^let emprunts\s*=' "$F" || { echo "Il manque, en haut du fichier et hors de toute fonction, la ligne let emprunts = [];."; exit 1; }
grep -Eq '^\s+emprunts\s*=\s*[A-Za-z_]' "$F" || { echo "Le .then ne range pas encore les données dans la variable : emprunts = donnees;."; exit 1; }
grep -Eq 'function afficher\s*\(\s*[A-Za-z_]' "$F" || { echo "afficher doit recevoir la liste à dessiner : function afficher(liste)."; exit 1; }
grep -Eq 'replaceChildren\(\)|textContent\s*=\s*(""|'"''"')' "$F" || { echo "afficher ne vide pas encore le tableau : sa première ligne est lignes.replaceChildren();."; exit 1; }
grep -Eq '\.style\b|innerHTML' "$F" && { echo "registre.js écrit du style ou du HTML brut : des classes avec classList, des cellules avec createElement."; exit 1; }
echo "Les emprunts vivent dans une variable, et afficher vide le tableau avant de le redessiner."
```

````solution
`registre.js` :

```javascript
const lignes = document.querySelector("#lignes");
const resume = document.querySelector("#resume");

let emprunts = [];

function statut(jours) {
  if (jours < 0) {
    return "En retard";
  } else if (jours <= 7) {
    return "Bientôt dû";
  } else {
    return "En cours";
  }
}

function afficher(liste) {
  lignes.replaceChildren();
  let retards = 0;
  for (const emprunt of liste) {
    const tr = document.createElement("tr");
    for (const valeur of [emprunt.livre, emprunt.lecteur, emprunt.jours, statut(emprunt.jours)]) {
      const td = document.createElement("td");
      td.textContent = valeur;
      tr.append(td);
    }
    if (emprunt.jours < 0) {
      tr.classList.add("retard");
      retards = retards + 1;
    }
    lignes.append(tr);
  }
  resume.textContent = liste.length + " emprunt(s) · " + retards + " en retard";
}

fetch("emprunts.json")
  .then((reponse) => reponse.json())
  .then((donnees) => {
    emprunts = donnees;
    afficher(emprunts);
  });
```
````

> ⚖️ **Remarque.** Tout redessiner à chaque changement est simple et sûr : la page montre toujours exactement les données. Pour quelques dizaines de lignes, le coût ne se voit pas. Avec des milliers de lignes, refabriquer tout le tableau à chaque lettre tapée finirait par ralentir la page ; c'est l'une des raisons d'être des bibliothèques comme Vue ou React, qui comparent l'avant et l'après et ne touchent que ce qui a changé.

## 10.3 - Ajouter un emprunt depuis le formulaire

<!-- goal: implement, debug -->

Un formulaire qui ne recharge pas la page, vous en avez écrit un à l'étape 07 : `submit`, `preventDefault`, des champs lus avec `trim`. La nouveauté est **où va la saisie** : pas dans la page, mais **dans les données**, avec `push`, puis `afficher` redessine.

À vous : complétez `registre.js` pour que le formulaire respecte ces critères.

- L'écouteur se pose sur le formulaire `#ajout`, pour `submit`, et la page ne se recharge pas.
- Si l'un des trois champs est vide, ou ne contient que des espaces, le message affiche `Remplissez les trois champs.` avec la classe `erreur`, et rien n'est ajouté.
- Sinon, l'emprunt est ajouté **au tableau `emprunts`**, sous la forme `{ livre, lecteur, jours }`, avec des jours convertis en nombre par `Number` ; puis `afficher(emprunts)` redessine ; le message affiche `« Le Petit Prince » ajouté.` (avec le titre saisi), sans la classe `erreur`, et les champs sont vidés.
- L'écouteur ne crée **aucun** `<tr>` : seule `afficher` touche au tableau de la page.

Testez un refus, avec un livre fait d'espaces, puis l'ajout du livre « Le Petit Prince », pour le lecteur « Noé », à -2 jours : six lignes, dont trois rouges, et `6 emprunt(s) · 3 en retard`.

```gallery
- src: assets/10-registre-ajout-refuse.png
  caption: "Un champ fait d'espaces : le message rouge, rien n'est ajouté"
- src: assets/10-registre-ajout.png
  caption: "« Le Petit Prince » ajouté : six lignes, le résumé suit"
```

> 📖 [Array.prototype.push (MDN)](https://developer.mozilla.org/fr/docs/Web/JavaScript/Reference/Global_Objects/Array/push) · [HTMLFormElement.reset (MDN)](https://developer.mozilla.org/fr/docs/Web/API/HTMLFormElement/reset)

```hint
Dans le cas correct, deux lignes suffisent pour la page : `emprunts.push({ livre: livre, lecteur: lecteur, jours: Number(jours) });` puis `afficher(emprunts);`. Le champ `jours` rend du texte, comme tout champ : sans `Number`, vos données mélangeraient textes et nombres.
```

```verify
F=~/byte-layers/web/js/registre.js
[ -f "$F" ] || { echo "Il n'y a pas de registre.js dans ~/byte-layers/web/js."; exit 1; }
command -v node >/dev/null 2>&1 || { echo "La vérification utilise Node.js, introuvable ici."; exit 1; }
node --check "$F" 2>/dev/null || { echo "registre.js contient une erreur de syntaxe :"; node --check "$F" 2>&1 | grep -m1 Error; exit 1; }
grep -Eq "addEventListener\(\s*[\"']submit[\"']" "$F" || { echo "registre.js n'écoute pas encore l'envoi du formulaire : formulaire.addEventListener(\"submit\", …)."; exit 1; }
grep -q 'preventDefault()' "$F" || { echo "Sans evenement.preventDefault(), l'envoi recharge la page et efface l'ajout."; exit 1; }
grep -q 'trim()' "$F" || { echo "Un champ plein d'espaces passe encore pour rempli : lisez les champs avec .value.trim()."; exit 1; }
grep -Eq 'emprunts\.push\(' "$F" || { echo "La saisie doit aller dans les données : emprunts.push({ livre: …, lecteur: …, jours: … })."; exit 1; }
grep -q 'Number(' "$F" || { echo "Les jours saisis sont du texte : convertissez-les avec Number avant de les ranger."; exit 1; }
[ "$(grep -c 'createElement("tr")' "$F")" -le 1 ] || { echo "registre.js crée des <tr> à deux endroits : l'écouteur ajoute aux données, et seule afficher dessine les lignes."; exit 1; }
grep -Eq '\.style\b|innerHTML' "$F" && { echo "registre.js écrit du style ou du HTML brut : des classes avec classList, des cellules avec createElement."; exit 1; }
echo "Le formulaire ajoute aux données, puis la page est redessinée."
```

````solution
Les sélections vont en haut de `registre.js`, avec les autres, et l'écouteur à la fin :

```javascript
const formulaire = document.querySelector("#ajout");
const champLivre = document.querySelector("#livre");
const champLecteur = document.querySelector("#lecteur");
const champJours = document.querySelector("#jours");
const message = document.querySelector("#message");

// … statut, afficher et fetch ne changent pas …

formulaire.addEventListener("submit", function (evenement) {
  evenement.preventDefault();
  const livre = champLivre.value.trim();
  const lecteur = champLecteur.value.trim();
  const jours = champJours.value.trim();

  if (livre === "" || lecteur === "" || jours === "") {
    message.textContent = "Remplissez les trois champs.";
    message.classList.add("erreur");
  } else {
    emprunts.push({ livre: livre, lecteur: lecteur, jours: Number(jours) });
    afficher(emprunts);
    message.textContent = "« " + livre + " » ajouté.";
    message.classList.remove("erreur");
    formulaire.reset();
  }
});
```
````

> **🧪 Manip : redessiner sans vider**
>
> 1. Dans `afficher`, mettez `lignes.replaceChildren();` en commentaire, puis enregistrez et rechargez.
> 2. Ajoutez « Le Petit Prince ».
> 3. Comptez les lignes.
>
> *Observé : onze lignes. Les cinq de départ sont restées, et `afficher` a dessiné les six emprunts par-dessus. Le résumé, lui, dit 6.* Retirez le `//`.

Pourquoi passer par les données, au lieu de créer le `<tr>` directement dans l'écouteur ? Faites l'essai : dans le cas correct, remplacez les lignes `emprunts.push(…)` et `afficher(emprunts)` par la fabrication d'un `<tr>`, comme dans `afficher`, suivie de `lignes.append(tr)`. Ajoutez « Le Petit Prince » : la page montre six lignes, mais le résumé dit toujours `5 emprunt(s) · 2 en retard`, et `emprunts.length`, tapé dans la console, rend 5. Voici ce qui se passe, et ce qui arrivera au premier filtre :

```scene
lesson: assets/lab.scene.json
step: ajout-direct
```

Dans votre navigateur, l'essai donne ceci :

```gallery
- src: assets/10-registre-ajout-direct.png
  caption: "Une ligne ajoutée directement dans la page : six lignes, un résumé qui en compte cinq"
```

Remettez `push` et `afficher`.

## 10.4 - Filtrer avec une recherche et une case à cocher

<!-- goal: implement, observe -->

Filtrer ne retire rien des données. La méthode **`filter`** d'un tableau reçoit une fonction, l'appelle pour chaque élément, et rend un **nouveau** tableau avec ceux pour lesquels elle a rendu `true` ; c'est ce nouveau tableau qu'on donne à `afficher`. Comme pour `addEventListener`, on confie la fonction sans l'appeler : `emprunts.filter(correspond)`, sans parenthèses après `correspond`.

Trois outils de plus : **`toLowerCase()`** met un texte en minuscules, pour que « Léa » et « léa » se trouvent ; l'événement **`input`** se produit à chaque lettre tapée dans un champ, l'événement **`change`** quand on coche ou décoche une case ; la propriété **`checked`** d'une case vaut `true` quand elle est cochée.

À vous : complétez `registre.js` pour que la recherche et la case respectent ces critères.

- Une fonction `correspond(emprunt)` rend `true` si le texte du champ `#recherche`, sans espaces autour et en minuscules, se trouve dans le livre **ou** dans le lecteur, eux aussi en minuscules ; et, quand la case `#retards` est cochée, seulement si l'emprunt est en retard.
- Une fonction `filtrer()` affiche `emprunts.filter(correspond)`.
- `filtrer` est appelée à chaque lettre tapée dans la recherche, et à chaque changement de la case.
- Partout où vous redessiniez avec `afficher(emprunts)`, dans le `.then` et après un ajout, appelez maintenant `filtrer()` : un emprunt ajouté pendant une recherche respecte la recherche.
- La variable `emprunts` n'est **jamais** remplacée par le résultat d'un filtre.

Copiez ce squelette après la fonction `afficher`, puis remplacez chaque `TODO` :

```javascript
const recherche = document.querySelector("#recherche");
const caseRetards = document.querySelector("#retards");

function correspond(emprunt) {
  const texte = recherche.value.trim().toLowerCase();
  // TODO : si caseRetards.checked et que jours n'est pas négatif,
  //        return false
  // TODO : sinon, return true si texte est dans emprunt.livre ou dans
  //        emprunt.lecteur, en minuscules : toLowerCase() et includes()
}

function filtrer() {
  // TODO : afficher(…) le tableau que rend emprunts.filter(correspond)
}

// TODO : filtrer à chaque lettre, l'événement input sur recherche
// TODO : filtrer quand la case change, l'événement change sur caseRetards
```

Testez : tapez `léa` dans la recherche, deux lignes restent, Fondation et Chroniques martiennes, avec `2 emprunt(s) · 1 en retard` ; effacez la recherche, les cinq reviennent ; cochez « En retard seulement », il reste les deux lignes rouges.

```gallery
- src: assets/10-registre-recherche.png
  caption: "La recherche « léa » : deux lignes, le résumé compte ce qui est affiché"
- src: assets/10-registre-retards.png
  caption: "« En retard seulement » cochée : les deux lignes rouges"
```

> 📖 [Array.prototype.filter (MDN)](https://developer.mozilla.org/fr/docs/Web/JavaScript/Reference/Global_Objects/Array/filter) · [String.prototype.toLowerCase (MDN)](https://developer.mozilla.org/fr/docs/Web/JavaScript/Reference/Global_Objects/String/toLowerCase) · [L'événement input (MDN)](https://developer.mozilla.org/fr/docs/Web/API/Element/input_event) · [L'événement change (MDN)](https://developer.mozilla.org/fr/docs/Web/API/HTMLElement/change_event) · [HTMLInputElement.checked (MDN)](https://developer.mozilla.org/fr/docs/Web/API/HTMLInputElement/checked)

```hint
`correspond` en trois temps : d'abord le test de la case, `if (caseRetards.checked && emprunt.jours >= 0) { return false; }` ; puis deux constantes, `emprunt.livre.toLowerCase()` et `emprunt.lecteur.toLowerCase()` ; enfin `return livre.includes(texte) || lecteur.includes(texte);`. Un texte vide est contenu dans tous les textes : sans recherche, tout correspond.
```

```hint
Les deux écouteurs reçoivent `filtrer` elle-même, sans parenthèses : `recherche.addEventListener("input", filtrer);`.
```

```verify
F=~/byte-layers/web/js/registre.js
[ -f "$F" ] || { echo "Il n'y a pas de registre.js dans ~/byte-layers/web/js."; exit 1; }
command -v node >/dev/null 2>&1 || { echo "La vérification utilise Node.js, introuvable ici."; exit 1; }
node --check "$F" 2>/dev/null || { echo "registre.js contient une erreur de syntaxe :"; node --check "$F" 2>&1 | grep -m1 Error; exit 1; }
grep -q 'function correspond' "$F" || { echo "Il manque la fonction correspond(emprunt), qui dit si un emprunt doit s'afficher."; exit 1; }
grep -q 'toLowerCase()' "$F" || { echo "« Léa » et « léa » doivent se trouver : comparez les textes en minuscules, avec toLowerCase()."; exit 1; }
grep -q '\.checked' "$F" || { echo "La case « En retard seulement » n'est pas encore lue : caseRetards.checked."; exit 1; }
grep -Eq '\.filter\(\s*correspond\s*\)|\.filter\(' "$F" || { echo "filtrer doit afficher emprunts.filter(correspond)."; exit 1; }
grep -Eq "addEventListener\(\s*[\"']input[\"']" "$F" || { echo "La recherche n'écoute pas encore la frappe : recherche.addEventListener(\"input\", filtrer)."; exit 1; }
grep -Eq "addEventListener\(\s*[\"']change[\"']" "$F" || { echo "La case n'écoute pas encore ses changements : caseRetards.addEventListener(\"change\", filtrer)."; exit 1; }
grep -Eq 'emprunts\s*=\s*emprunts\.filter' "$F" && { echo "emprunts est remplacé par le résultat du filtre : les emprunts filtrés sont perdus. Affichez le résultat sans le ranger dans emprunts."; exit 1; }
grep -Eq 'function filtrer' "$F" || { echo "Il manque la fonction filtrer(), appelée par les deux écouteurs."; exit 1; }
node - "$F" <<'EOF'
const code = require("fs").readFileSync(process.argv[2], "utf8");
const debut = code.indexOf("function correspond");
let i = code.indexOf("{", debut), prof = 0, fin = i;
for (; fin < code.length; fin++) { if (code[fin] === "{") prof++; if (code[fin] === "}" && --prof === 0) break; }
const recherche = { value: "" }, caseRetards = { checked: false };
let correspond;
try { correspond = new Function("recherche", "caseRetards", code.slice(debut, fin + 1) + "\nreturn correspond;")(recherche, caseRetards); }
catch (e) { console.log("correspond ne se lit pas seule : " + e.message); process.exit(1); }
const lea = { livre: "Fondation", lecteur: "Léa", jours: 5 };
const retard = { livre: "Dune", lecteur: "Karim", jours: -3 };
const cas = [
  ["léa", false, lea, true, "« léa » doit trouver l'emprunt de Léa"],
  ["léa", false, retard, false, "« léa » ne doit pas trouver l'emprunt de Karim"],
  ["  LÉA  ", false, lea, true, "« LÉA » entouré d'espaces doit trouver Léa : trim() puis toLowerCase()"],
  ["dune", false, retard, true, "« dune » doit trouver le livre Dune : cherchez aussi dans emprunt.livre"],
  ["", false, lea, true, "sans recherche ni case, tout emprunt doit s'afficher"],
  ["", true, lea, false, "case cochée, un emprunt à l'heure ne doit pas s'afficher"],
  ["", true, retard, true, "case cochée, un emprunt en retard doit s'afficher"],
];
for (const [texte, coche, emprunt, attendu, message] of cas) {
  recherche.value = texte; caseRetards.checked = coche;
  let rendu;
  try { rendu = correspond(emprunt); } catch (e) { console.log("correspond plante : " + e.message); process.exit(1); }
  if (Boolean(rendu) !== attendu || typeof rendu !== "boolean") { console.log("correspond se trompe : " + message + "."); process.exit(1); }
}
EOF
[ $? -eq 0 ] || exit 1
echo "La recherche et la case filtrent l'affichage, sans toucher aux données."
```

> 🔍 **Comprendre la vérification.** Elle relit `registre.js`, puis Node en extrait la fonction `correspond` et l'appelle sur deux emprunts d'essai, avec un champ et une case factices : « léa », « LÉA » entouré d'espaces, « dune », texte vide, case cochée. Une fonction vide ou approximative est refusée ; le rendu dans la page, c'est vous qui le regardez.

````solution
Après la fonction `afficher`, dans `registre.js`, puis les deux appels qui changent :

```javascript
const recherche = document.querySelector("#recherche");
const caseRetards = document.querySelector("#retards");

function correspond(emprunt) {
  const texte = recherche.value.trim().toLowerCase();
  if (caseRetards.checked && emprunt.jours >= 0) {
    return false;
  }
  const livre = emprunt.livre.toLowerCase();
  const lecteur = emprunt.lecteur.toLowerCase();
  return livre.includes(texte) || lecteur.includes(texte);
}

function filtrer() {
  afficher(emprunts.filter(correspond));
}

recherche.addEventListener("input", filtrer);
caseRetards.addEventListener("change", filtrer);

// … dans le .then : emprunts = donnees; puis filtrer(); au lieu d'afficher(emprunts);
// … dans l'écouteur submit : filtrer(); au lieu d'afficher(emprunts);
```
````

> **🧪 Manip : filtrer les données elles-mêmes**
>
> 1. Dans `filtrer`, remplacez la ligne par `emprunts = emprunts.filter(correspond);` puis `afficher(emprunts);`, et enregistrez.
> 2. Rechargez, cochez « En retard seulement », puis décochez-la.
> 3. Comptez les lignes.
>
> *Observé : deux lignes, pour toujours. Le filtre a remplacé les données par une partie d'elles-mêmes ; décocher ne peut rien faire revenir, les trois autres emprunts n'existent plus.* Remettez votre version.

```gallery
- src: assets/10-registre-filtre-perdu.png
  caption: "La case cochée puis décochée, quand le filtre a remplacé les données : deux lignes restent"
```

## 10.5 - Supprimer une ligne avec un seul écouteur

<!-- goal: implement, debug -->

À l'étape 08, un écouteur par onglet, posé dans une boucle, suffisait : les trois boutons existaient dès le chargement et ne changeaient jamais. Ici, chaque ligne aura son bouton « Supprimer », mais `afficher` refabrique toutes les lignes, boutons compris, à chaque changement ; et au chargement, avant l'arrivée des données, il n'existe encore aucun bouton. Un écouteur posé sur chaque bouton serait donc à reposer sans cesse. On en pose **un seul**, sur `#lignes`, le corps du tableau, qui existe dès le départ : un clic sur un bouton **remonte** de parent en parent jusqu'à lui. C'est la **délégation** d'événement :

```scene
lesson: assets/lab.scene.json
step: delegation
```

Dans l'écouteur, **`evenement.target`** est l'élément cliqué ; **`closest("tr")`** remonte de lui jusqu'à la ligne qui le contient.

Pour savoir quel emprunt retirer, chaque ligne porte sa position dans le tableau `emprunts`, dans un attribut `data-index` : **`emprunts.indexOf(emprunt)`** donne cette position. La position dans la liste affichée ne suffirait pas : pendant un filtre, la première ligne affichée n'est pas `emprunts[0]`. Enfin, **`emprunts.splice(index, 1)`** retire un élément du tableau, à cette position.

À vous : complétez `registre.js` pour que la suppression respecte ces critères. C'est la partie la moins guidée du lab : tout ce qu'il faut est dans le paragraphe ci-dessus.

- `afficher` ajoute à chaque ligne une cinquième cellule, avec un bouton dont le texte est `Supprimer` et qui porte la classe `supprimer`.
- `afficher` pose sur chaque `<tr>` un `data-index` : la position de l'emprunt **dans `emprunts`** (`tr.dataset.index = …`).
- Un **seul** écouteur de clic, sur `#lignes` (`lignes.addEventListener`), posé une fois, à la fin du fichier, jamais dans `afficher`.
- Quand l'élément cliqué porte la classe `supprimer`, l'écouteur retrouve sa ligne, lit son `data-index` (converti par `Number`), retire cet emprunt des données avec `splice`, puis appelle `filtrer()`. Un clic ailleurs dans le tableau ne fait rien.

Testez : supprimez Fondation, il reste quatre lignes et `4 emprunt(s) · 2 en retard`. Cochez « En retard seulement », supprimez Chroniques martiennes : elle disparaît ; décochez : Dune, Les Fourmis et Le Nom du vent sont là. Si une autre ligne a disparu, la position vient de la liste affichée, pas de `emprunts`. Ajoutez un emprunt, puis supprimez-le : son bouton, créé après le chargement, répond aussi.

```gallery
- src: assets/10-registre-suppression.png
  caption: "Fondation supprimée : quatre lignes, chacune avec son bouton"
```

> 📖 [Event.target (MDN)](https://developer.mozilla.org/fr/docs/Web/API/Event/target) · [Element.closest (MDN)](https://developer.mozilla.org/fr/docs/Web/API/Element/closest) · [Array.prototype.indexOf (MDN)](https://developer.mozilla.org/fr/docs/Web/JavaScript/Reference/Global_Objects/Array/indexOf) · [Array.prototype.splice (MDN)](https://developer.mozilla.org/fr/docs/Web/JavaScript/Reference/Global_Objects/Array/splice) · [HTMLElement.dataset (MDN)](https://developer.mozilla.org/fr/docs/Web/API/HTMLElement/dataset)

```hint
Dans `afficher`, juste après `document.createElement("tr")` : `tr.dataset.index = emprunts.indexOf(emprunt);`. Le bouton se fabrique comme une cellule : `createElement("button")`, `textContent`, `classList.add("supprimer")`, puis il entre dans une nouvelle cellule `td`, qui entre dans la ligne.
```

```hint
L'écouteur tient en cinq lignes : `lignes.addEventListener("click", function (evenement) { … });`, et dedans `if (evenement.target.classList.contains("supprimer")) { … }` ; la ligne est `evenement.target.closest("tr")`, sa position `Number(ligne.dataset.index)`.
```

```verify
F=~/byte-layers/web/js/registre.js
[ -f "$F" ] || { echo "Il n'y a pas de registre.js dans ~/byte-layers/web/js."; exit 1; }
command -v node >/dev/null 2>&1 || { echo "La vérification utilise Node.js, introuvable ici."; exit 1; }
node --check "$F" 2>/dev/null || { echo "registre.js contient une erreur de syntaxe :"; node --check "$F" 2>&1 | grep -m1 Error; exit 1; }
grep -q 'createElement("button")\|createElement('"'"'button'"'"')' "$F" || { echo "afficher ne fabrique pas encore de bouton : document.createElement(\"button\")."; exit 1; }
grep -Eq "[\"']supprimer[\"']" "$F" || { echo "Les boutons doivent porter la classe supprimer : bouton.classList.add(\"supprimer\")."; exit 1; }
grep -q 'dataset.index' "$F" || { echo "Les lignes ne portent pas leur position : tr.dataset.index = emprunts.indexOf(emprunt);."; exit 1; }
grep -q 'indexOf(' "$F" || { echo "La position doit être celle de l'emprunt dans emprunts, pas dans la liste affichée : emprunts.indexOf(emprunt)."; exit 1; }
grep -q 'closest(' "$F" || { echo "L'écouteur doit remonter du bouton à sa ligne : evenement.target.closest(\"tr\")."; exit 1; }
grep -q '\.splice(' "$F" || { echo "L'emprunt doit être retiré des données : emprunts.splice(index, 1)."; exit 1; }
grep -Eq 'querySelectorAll\(\s*["'"'"']\.supprimer' "$F" && { echo "registre.js cherche les boutons au chargement : ils n'existent pas encore. Un seul écouteur, sur #lignes."; exit 1; }
node - "$F" <<'EOF'
const code = require("fs").readFileSync(process.argv[2], "utf8").replace(/\/\/.*$/gm, "");
const debut = code.indexOf("function afficher");
let i = code.indexOf("{", debut), prof = 0, fin = i;
for (; fin < code.length; fin++) { if (code[fin] === "{") prof++; if (code[fin] === "}" && --prof === 0) break; }
if (debut < 0) { console.log("Il manque la fonction afficher(liste)."); process.exit(1); }
if (code.slice(debut, fin + 1).includes("addEventListener")) {
  console.log("afficher pose un écouteur : il serait reposé à chaque redessin, sur des boutons aussitôt jetés. Un seul écouteur, sur #lignes, en dehors de afficher.");
  process.exit(1);
}
const dehors = code.slice(0, debut) + code.slice(fin + 1);
if (!/(lignes|querySelector\(\s*["']#lignes["']\s*\))\s*\.addEventListener\(\s*["']click["']/.test(dehors)) {
  console.log("Le clic n'est pas écouté sur le tableau : lignes.addEventListener(\"click\", …), une fois, à la fin du fichier.");
  process.exit(1);
}
if ((dehors.match(/addEventListener\(\s*["']click["']/g) || []).length > 1) {
  console.log("registre.js pose plusieurs écouteurs de clic : un seul suffit, sur #lignes.");
  process.exit(1);
}
EOF
[ $? -eq 0 ] || exit 1
grep -Eq '\.style\b|innerHTML' "$F" && { echo "registre.js écrit du style ou du HTML brut : des classes avec classList, des cellules avec createElement."; exit 1; }
echo "Un seul écouteur, sur le tableau, supprime la bonne ligne."
```

> 🔍 **Comprendre la vérification.** Comme aux sections précédentes, elle relit `registre.js` : le bouton, sa classe, le `data-index` et `indexOf`, `closest` et `splice`. Puis Node découpe le fichier : aucun `addEventListener` dans `afficher`, un seul écouteur de clic, posé sur `lignes`. Les suppressions, filtre compris, c'est vous qui les essayez.

Voici `registre.js` en entier, à la fin de l'étape :

````solution
`registre.js` :

```javascript
const lignes = document.querySelector("#lignes");
const resume = document.querySelector("#resume");
const formulaire = document.querySelector("#ajout");
const champLivre = document.querySelector("#livre");
const champLecteur = document.querySelector("#lecteur");
const champJours = document.querySelector("#jours");
const message = document.querySelector("#message");
const recherche = document.querySelector("#recherche");
const caseRetards = document.querySelector("#retards");

let emprunts = [];

function statut(jours) {
  if (jours < 0) {
    return "En retard";
  } else if (jours <= 7) {
    return "Bientôt dû";
  } else {
    return "En cours";
  }
}

function afficher(liste) {
  lignes.replaceChildren();
  let retards = 0;
  for (const emprunt of liste) {
    const tr = document.createElement("tr");
    tr.dataset.index = emprunts.indexOf(emprunt);
    for (const valeur of [emprunt.livre, emprunt.lecteur, emprunt.jours, statut(emprunt.jours)]) {
      const td = document.createElement("td");
      td.textContent = valeur;
      tr.append(td);
    }
    const bouton = document.createElement("button");
    bouton.textContent = "Supprimer";
    bouton.classList.add("supprimer");
    const cellule = document.createElement("td");
    cellule.append(bouton);
    tr.append(cellule);
    if (emprunt.jours < 0) {
      tr.classList.add("retard");
      retards = retards + 1;
    }
    lignes.append(tr);
  }
  resume.textContent = liste.length + " emprunt(s) · " + retards + " en retard";
}

function correspond(emprunt) {
  const texte = recherche.value.trim().toLowerCase();
  if (caseRetards.checked && emprunt.jours >= 0) {
    return false;
  }
  const livre = emprunt.livre.toLowerCase();
  const lecteur = emprunt.lecteur.toLowerCase();
  return livre.includes(texte) || lecteur.includes(texte);
}

function filtrer() {
  afficher(emprunts.filter(correspond));
}

recherche.addEventListener("input", filtrer);
caseRetards.addEventListener("change", filtrer);

fetch("emprunts.json")
  .then((reponse) => reponse.json())
  .then((donnees) => {
    emprunts = donnees;
    filtrer();
  });

formulaire.addEventListener("submit", function (evenement) {
  evenement.preventDefault();
  const livre = champLivre.value.trim();
  const lecteur = champLecteur.value.trim();
  const jours = champJours.value.trim();

  if (livre === "" || lecteur === "" || jours === "") {
    message.textContent = "Remplissez les trois champs.";
    message.classList.add("erreur");
  } else {
    emprunts.push({ livre: livre, lecteur: lecteur, jours: Number(jours) });
    filtrer();
    message.textContent = "« " + livre + " » ajouté.";
    message.classList.remove("erreur");
    formulaire.reset();
  }
});

lignes.addEventListener("click", function (evenement) {
  if (evenement.target.classList.contains("supprimer")) {
    const ligne = evenement.target.closest("tr");
    emprunts.splice(Number(ligne.dataset.index), 1);
    filtrer();
  }
});
```
````

> **🧪 Manip : un écouteur par bouton**
>
> 1. Sur une copie de votre version, remplacez l'écouteur de `#lignes` par ces lignes, à la fin du fichier : `const boutons = document.querySelectorAll(".supprimer");`, puis `console.log("Boutons trouvés :", boutons.length);`.
> 2. Enregistrez et rechargez, console ouverte.
>
> *Observé : `Boutons trouvés : 0`, alors que cinq boutons s'affichent. Le fichier s'exécute en entier avant l'arrivée des données : à ce moment, aucune ligne, donc aucun bouton, n'existe.* Remettez votre version.

## 10.6 - Recharger la page : l'ajout disparaît

Ajoutez un emprunt, supprimez-en un autre, puis rechargez la page (F5, ou Cmd+R sous macOS). Le tableau revient à ses cinq lignes de départ : l'ajout a disparu, la ligne supprimée est revenue.

```gallery
- src: assets/10-registre-recharge.png
  caption: "Après le rechargement : les cinq emprunts du fichier, chacun avec son bouton, comme au premier chargement"
```

Le tableau `emprunts` vit dans la **mémoire de la page** : un rechargement relance `registre.js`, qui relit `emprunts.json`, et ce fichier, sur le disque, n'a jamais changé. Une page ne peut pas écrire dans les fichiers du serveur qui la sert. Pour enregistrer un ajout, il faut un **programme côté serveur** qui reçoit l'emprunt et l'écrit dans le fichier ou dans une base de données : c'est ce que fait un serveur écrit en JavaScript avec Node.js, un sujet à venir sur byte_layers.

## 10.7 - Bonus : des données venues d'une API publique

Cette section est **facultative**, sans vérification, et demande une connexion à Internet. Une **API publique** est un serveur qui répond en JSON à qui le demande. `https://dummyjson.com/users` renvoie une liste d'utilisateurs fictifs, faite pour s'entraîner. Ses données n'ont pas la forme des vôtres : un objet `{ users: […], total, skip, limit }`, et des utilisateurs avec `firstName`, `lastName`, `age`… Il faut donc **les convertir** avant de les ranger dans `emprunts`.

À vous : sur une copie de `registre.js`, remplacez `fetch("emprunts.json")` par `fetch("https://dummyjson.com/users?limit=5")`, affichez d'abord ce qui arrive avec `console.log`, puis convertissez chaque utilisateur en emprunt avec la méthode **`map`** d'un tableau, qui rend un nouveau tableau en appliquant une fonction à chaque élément : le lecteur est le prénom suivi du nom, le livre « À attribuer », les jours 14.

> 📖 [Array.prototype.map (MDN)](https://developer.mozilla.org/fr/docs/Web/JavaScript/Reference/Global_Objects/Array/map) · [La ressource users de DummyJSON](https://dummyjson.com/docs/users)

```hint
La liste est dans `donnees.users`, pas dans `donnees`. Une fonction fléchée qui rend un objet met ses accolades entre parenthèses : `(utilisateur) => ({ livre: …, lecteur: …, jours: 14 })`.
```

````solution
Seul le `fetch` change, dans `registre.js` :

```javascript
fetch("https://dummyjson.com/users?limit=5")
  .then((reponse) => reponse.json())
  .then((donnees) => {
    console.log("Reçu :", donnees);
    emprunts = donnees.users.map((utilisateur) => ({
      livre: "À attribuer",
      lecteur: utilisateur.firstName + " " + utilisateur.lastName,
      jours: 14,
    }));
    filtrer();
  });
```
````

Rechargez la page servie en `http://` : le registre se remplit avec les utilisateurs de l'API.

```gallery
- src: assets/10-registre-api.png
  caption: "Le registre rempli par l'API DummyJSON : cinq lecteurs, convertis en emprunts"
```

Ici, `fetch` lit une autre origine que la page, sans erreur CORS : le serveur de DummyJSON répond avec l'en-tête `Access-Control-Allow-Origin`, qui autorise votre page à lire sa réponse. Ajouts et suppressions marchent comme avant, et disparaissent de même au rechargement. Remettez `fetch("emprunts.json")` dans votre version.

```acknowledge
J'ai essayé l'API, puis remis emprunts.json
```

## Récap

- La **console** du navigateur exécute du JavaScript tout de suite ; `alert`, `confirm` et `prompt` parlent au visiteur, et `prompt` rend toujours du texte.
- Un script se branche avec **`<script src="…" defer>`** : sans `defer` dans le `<head>`, il trouve `null`.
- Les **conditions** choisissent (`===`, `else if`, `Number.isNaN`), les **boucles** répètent (`while` jusqu'à trouver, `for…of` sur un tableau), et un `while` a toujours une sortie : ici `break` sur Annuler.
- Une **fonction** rend son résultat avec `return` ; un **objet** décrit, une **classe** fabrique ; Node.js exécute le même JavaScript hors du navigateur.
- Le **DOM** se lit avec `querySelector`, se construit avec `createElement` et `append`, se colore avec `classList` ; les **événements** déclenchent le code, et `preventDefault` garde un formulaire sur la page.
- Des **onglets** : un attribut `data-` lu avec `dataset`, et la règle « tout éteindre, puis rallumer un seul », avec des classes, jamais du style.
- **`fetch`** lit un fichier JSON par un serveur, en `http://`, jamais en `file://`, et ne bloque pas : tout ce qui utilise les données va dans le `.then`.
- **Les données d'abord, la page ensuite** : ajouter (`push`), filtrer (`filter`, sans rien retirer), supprimer (`splice`) changent le tableau, puis `afficher` vide et redessine ; un seul écouteur sur `#lignes` sert tous les boutons, grâce au clic qui remonte.
- Tout cela vit dans la mémoire de la page : **un rechargement l'efface**, et l'enregistrer demande un programme côté serveur.

Vous avez tout ce qu'il faut pour rendre votre portfolio interactif : un formulaire de contact qui valide ses champs, des projets qui se chargent depuis un fichier JSON. C'est le challenge [Portfolio v3 : une page qui réagit](https://byte-layers.com/fr/challenges/portfolio-v3-challenge).

Le lab ne supprime rien : vos fichiers restent dans `~/byte-layers/web/js`. Supprimez ce dossier quand vous n'en avez plus besoin.

## Questions

```quiz
title: "Les bases de JavaScript"
tracksProgress: false
showNotice: false
questions:
  - prompt: "Dans le jeu de devinette, pourquoi tester `saisie === null` avant `Number(saisie)` ?"
    answers:
      - "Parce que Number(null) vaut 0 : sans ce test, Annuler serait pris pour la proposition 0, et la boucle redemanderait sans fin"
      - "Parce que Number(null) lève une erreur"
      - "Pour que le jeu soit plus rapide"
    correct: 1
    explanation: "Number(null) vaut 0, sans erreur. Testé après la conversion, Annuler ressemble à une proposition de zéro, et la boucle continue. Le test doit venir avant."
  - prompt: "Une page ouverte en `file://` fait `fetch(\"emprunts.json\")`. Que se passe-t-il ?"
    answers:
      - "Les données arrivent normalement"
      - "Le navigateur refuse la demande : il faut servir la page par un serveur, en http://"
      - "La page se recharge"
    correct: 2
    explanation: "Le navigateur interdit à une page ouverte depuis le disque de lire d'autres fichiers avec fetch. Un serveur local, Live Preview ou python3 -m http.server, résout le problème."
  - prompt: "Pourquoi la vérification de l'étape 05 peut-elle lancer `formes.js` avec Node.js, alors que celle de l'étape 06 ne lance pas `catalogue.js` ?"
    answers:
      - "Parce que formes.js est plus court"
      - "Parce que formes.js ne fait que calculer et afficher, alors que catalogue.js agit sur une page, que Node.js n'a pas"
      - "Parce que Node.js ne connaît pas les boucles"
    correct: 2
    explanation: "Node.js exécute le langage JavaScript, mais sans navigateur il n'y a ni page ni document : document.querySelector n'existe pas. Le code qui touche au DOM se teste dans un navigateur."
  - prompt: "Dans des onglets, pourquoi éteindre tous les panneaux avant de rallumer celui qu'on a cliqué ?"
    answers:
      - "Pour que le clic soit plus rapide"
      - "Parce que sinon le panneau ouvert avant reste visible : deux panneaux s'affichent"
      - "Parce que classList.add échoue sur un panneau déjà allumé"
    correct: 2
    explanation: "Allumer le nouveau panneau ne touche pas aux autres. Sans tout éteindre d'abord, chaque clic ajoute un panneau visible."
  - prompt: "Dans le registre, une recherche n'affiche plus que deux lignes. Que contient alors le tableau `emprunts` ?"
    answers:
      - "Les deux emprunts affichés"
      - "Tous les emprunts : filter rend un nouveau tableau, que l'on affiche, sans rien retirer des données"
      - "Rien, il est vidé par replaceChildren"
    correct: 2
    explanation: "emprunts.filter(correspond) fabrique un nouveau tableau. Les données restent entières ; c'est pour cela que la recherche effacée fait revenir toutes les lignes."
```
