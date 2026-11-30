const liste = document.querySelector("#taches");
const ajouter = document.querySelector("#ajouter");

ajouter.addEventListener("click", function () {
  const li = document.createElement("li");
  li.textContent = "Sortir le chat ";
  const bouton = document.createElement("button");
  bouton.textContent = "Fait";
  bouton.classList.add("fini");
  li.append(bouton);
  liste.append(li);
});

liste.addEventListener("click", function (evenement) {
  if (evenement.target.classList.contains("fini")) {
    evenement.target.closest("li").classList.add("faite");
  }
});
