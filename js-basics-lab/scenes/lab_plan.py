"""Scènes 2D (kit plan) du lab « Les bases de JavaScript, sur votre machine » (courses-web-basics/js-basics-lab),
étapes 08 (onglets) et 10 (le registre qui réagit).

Quatre étapes, une idée chacune (lab.scene.json) :
- onglets : trois boutons qui portent data-panel, trois panneaux ; allumer sans éteindre laisse deux panneaux
  visibles ; la règle : tout éteindre, puis rallumer un seul (le bouton et le panneau que nomme dataset.panel) ;
- donnees : les données d'abord, la page ensuite. Le tableau emprunts à gauche, afficher() au milieu, la page à
  droite ; chaque événement (ajout, filtre, suppression) change les données, puis afficher() redessine tout ; le
  filtre ne touche pas aux données, il en montre une partie ;
- ajout-direct : le contre-exemple. Une ligne ajoutée directement dans le tableau HTML : la page a 6 lignes, les
  données 5, le résumé dit 5 ; au premier filtre, afficher() redessine depuis les données et la ligne disparaît ;
- delegation : un seul écouteur, sur le corps du tableau ; le clic part du bouton « Supprimer », remonte jusqu'à
  #lignes ; closest("tr") retrouve la ligne et son data-index ; une ligne ajoutée plus tard est servie par le même
  écouteur.

Kit plan : x vers la droite, y vers le bas, en unités de 28 px ; un enfant (in) est relatif au centre du parent.
Une règle par sorte : la page affichée est un layer bleu (b) qui porte ses éléments ; les données (le tableau
emprunts) sont un store jaune (y) ; une fonction ou une expression JavaScript est un node pervenche (v) ; un
événement du visiteur est un node neutre (n).
Couleurs : g allumé, affiché, juste ; r faux ou en double ; n éteint (estompé) ; v ce que fait JavaScript ;
y les données.
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools" / "scenes"))
from paths import outputs
from scene_kit import L, scene, send, wait, write, hud


def ent(id, kind, at, size=None, tone=None, parent=None, **kw):
    d = {"id": id, "kind": kind, "at": list(at)}
    if tone: d["tone"] = tone
    if size: d["size"] = list(size) + ([] if kind == "zone" else [1])
    if parent: d["in"] = parent
    d.update({k: v for k, v in kw.items() if v is not None})
    return d


# ---------- 1. onglets : allumer sans éteindre, puis la règle
XS = (-9.5, 0, 9.5)
TABS = (("catalogue", "Catalogue"), ("emprunts", "Emprunts"), ("retards", "Retards"))
O = [ent("o-page", "layer", (0, 0), (30, 15), "b", title="onglets.html")]
for i, (x, (pid, name)) in enumerate(zip(XS, TABS), start=1):
    O.append(ent(f"o-b{i}", "node", (x, -4.2), (8.4, 2.4), "b", parent="o-page", title=name,
                 sub=f"data-panel=\"{pid}\""))
    O.append(ent(f"o-p{i}", "node", (x, 2.6), (8.4, 3.6), "b", parent="o-page", title=f"#{pid}",
                 sub="un panneau"))
O[1]["detail"] = ("Un attribut **`data-`** est un attribut qu'on invente. Ici, `data-panel` dit quel panneau ce "
                  "bouton ouvre ; en JavaScript, `onglet.dataset.panel` le lit.")
ON_B = {"tone": "g", "dim": False, "label": "tab-active"}
ON_P = {"tone": "g", "dim": False, "label": "active"}
OFF = {"tone": "n", "dim": True, "label": None}
LINKS_O = [L(f"o-b{i}", f"o-p{i}", dashed=True) for i in (1, 2, 3)]


def lit(*on):
    out = []
    for i in (1, 2, 3):
        out.append({"id": f"o-b{i}", **(ON_B if i in on else OFF)})
        out.append({"id": f"o-p{i}", **(ON_P if i in on else OFF)})
    return out


onglets = {
    "id": "onglets", "label": "Les onglets", "title": "Tout éteindre, puis rallumer un seul",
    "body": ["Chaque bouton nomme son panneau dans data-panel ; allumer sans éteindre laisse deux panneaux visibles."],
    "hud": [{"label": "clic sur", "value": "—"}, {"label": "dataset.panel", "value": "—"},
            {"label": "visibles", "value": 1}],
    "labels": "left",
    "show": ["o-page"] + lit(1),
    "links": [],
    "script": [
        wait(900),
        scene(link=LINKS_O,
              say="Chaque bouton porte un attribut `data-panel` : l'identifiant du panneau qu'il ouvre."),
        wait(1400),
        {"do": "pulse", "at": "o-b2"},
        scene(hud=[hud("clic sur", "Emprunts", "v"), hud("dataset.panel", "emprunts", "v")],
              say="Un clic sur « Emprunts » : `onglet.dataset.panel` vaut `\"emprunts\"`."),
        send(["o-b2", "o-p2"], tone="v", label="emprunts"),
        scene(set=[{"id": "o-b2", **ON_B}, {"id": "o-p2", **ON_P}, {"id": "o-p1", "tone": "r"}],
              hud=[hud("visibles", 2, "r")],
              say="Si l'on allume seulement le nouveau, l'ancien reste allumé : **deux panneaux** visibles."),
        wait(1700),
        scene(set=lit(), hud=[hud("visibles", 0, None)], ms=600,
              say="D'où la règle : d'abord **tout éteindre**, les onglets et les panneaux."),
        wait(900),
        scene(set=lit(2), hud=[hud("visibles", 1, "g")],
              say="Puis **rallumer un seul** : le bouton cliqué, et le panneau qu'il nomme."),
        wait(1500),
        {"do": "pulse", "at": "o-b3"},
        scene(set=lit(), hud=[hud("clic sur", "Retards", "v"), hud("dataset.panel", "retards", "v"),
                              hud("visibles", 0, None)], ms=600,
              say="Un clic sur « Retards » : tout s'éteint de nouveau…"),
        send(["o-b3", "o-p3"], tone="v", label="retards"),
        scene(set=lit(3), hud=[hud("visibles", 1, "g")],
              say="… et seul « Retards » se rallume. Le JavaScript pose des classes ; le CSS montre ou cache."),
        wait(2600),
    ],
}

# ---------- 2 et 3. les données d'abord, la page ensuite
XD, XA, XP = -13, 0, 13
D = [
    ent("d-data", "store", (XD, 0), (8.5, 3.4), "y", title="emprunts", sub="le tableau en mémoire",
        detail="Les données de la page : un tableau JavaScript d'objets `{ livre, lecteur, jours }`, rempli par "
               "`fetch`, puis modifié par les événements."),
    ent("d-aff", "node", (XA, 0), (8.5, 3.0), "v", title="afficher(liste)", sub="vide, puis redessine",
        detail="`afficher` commence par **vider** le corps du tableau, puis crée une ligne par emprunt de la liste "
               "reçue, et écrit le résumé."),
    ent("d-page", "layer", (XP, 1.4), (11, 9.6), "b", title="registre.html"),
    ent("d-rows", "node", (0, -1.2), (8.6, 3.0), "b", parent="d-page", title="#lignes", sub="5 lignes"),
    ent("d-sum", "node", (0, 2.6), (8.6, 2.2), "b", parent="d-page", title="#resume",
        sub="5 emprunt(s) · 2 en retard"),
    ent("d-add", "node", (XD, -7), (8.5, 2.4), "n", title="submit", sub="le formulaire d'ajout"),
    ent("d-filter", "node", (XA, -7), (8.5, 2.4), "n", title="input", sub="la recherche"),
    ent("d-del", "node", (XD, 7), (8.5, 2.4), "n", title="click", sub="un bouton Supprimer"),
    ent("d-flt", "node", (XA, -3.6), (8.5, 2.0), "v", title="emprunts.filter(…)", sub="une partie, sans rien retirer"),
]
LINKS_D = [L("d-data", "d-aff"), L("d-aff", "d-rows")]

donnees = {
    "id": "donnees", "label": "Les données d'abord", "title": "On change les données, puis on redessine",
    "body": ["Chaque événement modifie le tableau emprunts ; afficher() vide la page et la redessine depuis les données."],
    "hud": [{"label": "emprunts", "value": 5}, {"label": "lignes", "value": 5}],
    "labels": "left",
    "show": ["d-data", "d-aff", "d-page", "d-rows", "d-sum"],
    "links": LINKS_D,
    "script": [
        wait(900),
        send(["d-data", "d-aff", "d-rows"], tone="y"),
        scene(set=[{"id": "d-data", "label": "5 emprunts"}],
              say="Au chargement, `fetch` remplit **les données**, puis `afficher(emprunts)` dessine le tableau."),
        wait(1300),
        scene(show=["d-add"], link=[L("d-add", "d-data")]),
        send(["d-add", "d-data"], tone="n", label="push"),
        scene(set=[{"id": "d-data", "label": "6 emprunts"}], hud=[hud("emprunts", 6, "y")],
              say="Le formulaire n'écrit pas dans la page : il ajoute un objet **aux données**, avec `push`."),
        send(["d-data", "d-aff", "d-rows"], tone="y"),
        scene(set=[{"id": "d-rows", "sub": "6 lignes"}, {"id": "d-sum", "sub": "6 emprunt(s) · 3 en retard"}],
              hud=[hud("lignes", 6, "g")],
              say="Puis `afficher` **vide** le tableau et le redessine en entier : la page et le résumé suivent."),
        wait(1500),
        scene(show=["d-filter", "d-flt"], unlink=[L("d-data", "d-aff")],
              link=[L("d-filter", "d-flt"), L("d-data", "d-flt"), L("d-flt", "d-aff")]),
        send(["d-data", "d-flt", "d-aff", "d-rows"], tone="y"),
        scene(set=[{"id": "d-rows", "sub": "2 lignes"}, {"id": "d-sum", "sub": "2 emprunt(s) · 1 en retard"}],
              hud=[hud("lignes", 2, "g")],
              say="Une recherche **filtre** : `afficher` reçoit une partie des emprunts. Les données gardent les 6."),
        wait(1700),
        scene(hide=["d-filter", "d-flt"], show=["d-del"], link=[L("d-data", "d-aff"), L("d-del", "d-data")],
              set=[{"id": "d-rows", "sub": "6 lignes"}, {"id": "d-sum", "sub": "6 emprunt(s) · 3 en retard"}],
              hud=[hud("lignes", 6, None)], ms=800,
              say="La recherche effacée, les 6 reviennent : rien n'avait été retiré."),
        send(["d-del", "d-data"], tone="n", label="splice"),
        scene(set=[{"id": "d-data", "label": "5 emprunts"}], hud=[hud("emprunts", 5, "y")],
              say="Supprimer suit le même chemin : on retire l'emprunt **des données**, avec `splice`…"),
        send(["d-data", "d-aff", "d-rows"], tone="y"),
        scene(set=[{"id": "d-rows", "sub": "5 lignes"}, {"id": "d-sum", "sub": "5 emprunt(s) · 2 en retard"}],
              hud=[hud("lignes", 5, "g")],
              say="… puis on redessine. Un seul chemin vers la page : elle dit toujours ce que disent les données."),
        wait(2600),
    ],
}

ajout_direct = {
    "id": "ajout-direct", "label": "Le contre-exemple", "title": "Une ligne ajoutée directement dans la page",
    "body": ["Ajouter une ligne dans le tableau HTML sans toucher aux données : la page et les données divergent."],
    "hud": [{"label": "emprunts", "value": 5}, {"label": "lignes", "value": 5}],
    "labels": "left",
    "show": ["d-data", "d-aff", "d-page", "d-rows", "d-sum", "d-add"],
    "links": LINKS_D + [L("d-add", "d-rows")],
    "script": [
        wait(900),
        send(["d-add", "d-rows"], tone="n", label="<tr>"),
        scene(set=[{"id": "d-rows", "sub": "6 lignes", "tone": "r"}], hud=[hud("lignes", 6, "r")],
              say="Cette fois, le formulaire crée un `<tr>` et l'ajoute **directement** au tableau de la page."),
        wait(1300),
        scene(set=[{"id": "d-sum", "tone": "r", "label": "faux"}],
              say="La page montre 6 lignes, mais les données en ont toujours 5 : le **résumé** dit 5, il est faux."),
        wait(1700),
        scene(show=["d-filter"], link=[L("d-filter", "d-aff")]),
        send(["d-filter", "d-aff"], tone="n"),
        send(["d-data", "d-aff", "d-rows"], tone="y"),
        scene(set=[{"id": "d-rows", "sub": "5 lignes", "tone": "b"}, {"id": "d-sum", "tone": "b", "label": None}],
              hud=[hud("lignes", 5, None)],
              say="Au premier filtre, `afficher` redessine **depuis les données** : la ligne ajoutée disparaît."),
        wait(1700),
        scene(set=[{"id": "d-data", "label": "la référence"}],
              say="La page n'est qu'une **vue** des données. Ce qui n'est pas dans les données ne survit pas."),
        wait(2600),
    ],
}

# ---------- 4. délégation : un écouteur sur #lignes
R = [("Dune", 0), ("Fondation", 1), ("Les Fourmis", 2)]
YR = (-4.0, -1.0, 2.0)
G4 = [ent("g-body", "layer", (-7, 0), (21, 15), "b", title="#lignes", sub="un seul écouteur click",
          detail="Le corps du tableau, `<tbody id=\"lignes\">`, existe dès le chargement : c'est lui qui porte "
                 "**l'écouteur**, pas les boutons.")]
for (book, idx), y in zip(R, YR):
    G4.append(ent(f"g-r{idx}", "node", (-3.2, y), (12, 2.4), "b", parent="g-body", title=book,
                  sub=f"<tr data-index=\"{idx}\">"))
    G4.append(ent(f"g-x{idx}", "node", (6.6, y), (5.4, 2.0), "b", parent="g-body", title="Supprimer"))
G4[1]["detail"] = "Chaque ligne porte sa position dans le tableau `emprunts`, dans `data-index`."
G4 += [
    ent("g-r3", "node", (-3.2, 5.0), (12, 2.4), "g", parent="g-body", title="Le Petit Prince",
        sub="ajoutée plus tard"),
    ent("g-x3", "node", (6.6, 5.0), (5.4, 2.0), "g", parent="g-body", title="Supprimer"),
    ent("g-code", "node", (13.5, -2.5), (12.5, 2.8), "v", title="evenement.target.closest(\"tr\")",
        sub="remonte du bouton jusqu'à sa ligne"),
    ent("g-data", "store", (13.5, 3.5), (8, 3.0), "y", title="emprunts", sub="splice(index, 1)"),
]

delegation = {
    "id": "delegation", "label": "Un seul écouteur", "title": "Le clic remonte jusqu'au tableau",
    "body": ["Un écouteur sur #lignes reçoit les clics de tous ses boutons, même ceux d'une ligne ajoutée plus tard."],
    "hud": [{"label": "écouteurs", "value": 1}, {"label": "evenement.target", "value": "—"},
            {"label": "data-index", "value": "—"}],
    "labels": "left",
    "show": ["g-body"] + [f"g-{k}{i}" for i in (0, 1, 2) for k in ("r", "x")],
    "links": [],
    "script": [
        wait(900),
        {"do": "pulse", "at": "g-x1"},
        scene(set=[{"id": "g-x1", "tone": "v"}], hud=[hud("evenement.target", "le bouton", "v")],
              say="Un clic sur « Supprimer », dans la ligne de Fondation. L'élément cliqué est `evenement.target`."),
        send(["g-x1", "g-r1", "g-body"], tone="v"),
        scene(set=[{"id": "g-body", "label": "reçoit le clic"}],
              say="Le clic **remonte** de parent en parent : la ligne, puis le corps du tableau, qui l'écoute."),
        wait(1300),
        scene(show=["g-code"], link=[L("g-x1", "g-code")],
              set=[{"id": "g-r1", "tone": "v", "label": "data-index = 1"}], hud=[hud("data-index", 1, "v")],
              say="`closest(\"tr\")` remonte du bouton jusqu'à **sa ligne**, qui donne sa position : 1."),
        wait(1300),
        scene(show=["g-data"], link=[L("g-code", "g-data")]),
        send(["g-code", "g-data"], tone="y", label="1"),
        scene(hide=["g-r1", "g-x1"], set=[{"id": "g-body", "label": None}],
              say="On retire l'emprunt 1 des données, puis on redessine : la ligne disparaît."),
        wait(1300),
        scene(hide=["g-code", "g-data"], show=["g-r3", "g-x3"], hud=[hud("evenement.target", "—", None),
                                                                     hud("data-index", "—", None)], ms=800,
              say="Un emprunt est ajouté : sa ligne et son bouton n'existaient pas au chargement."),
        wait(900),
        {"do": "pulse", "at": "g-x3"},
        send(["g-x3", "g-r3", "g-body"], tone="v"),
        scene(set=[{"id": "g-body", "label": "reçoit le clic"}], hud=[hud("evenement.target", "le bouton", "v"),
                                                                      hud("écouteurs", 1, "g")],
              say="Son clic remonte au même endroit : **le même écouteur** le sert, sans rien ajouter."),
        wait(2600),
    ],
}

write({
    "format": "bl-scenes/0.3", "id": "js-basics-lab-plan", "title": "Onglets et registre (2D)",
    "lang": "fr", "kit": "plan",
    "legend": [{"tone": "b", "label": "la page"}, {"tone": "y", "label": "les données"},
               {"tone": "v", "label": "JavaScript"}, {"tone": "g", "label": "affiché, juste"},
               {"tone": "r", "label": "faux, en double"}],
    "entities": O + D + G4, "steps": [onglets, donnees, ajout_direct, delegation],
}, *outputs(HERE, "lab.scene.json", "js-basics-lab-plan"))
