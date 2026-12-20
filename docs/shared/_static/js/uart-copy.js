(() => {
  const labels = {
    en: ["Copy code", "Code copied.", "Could not copy. Select and copy the code manually."],
    de: ["Code kopieren", "Code kopiert.", "Kopieren fehlgeschlagen. Markiere und kopiere den Code manuell."],
    it: ["Copia codice", "Codice copiato.", "Copia non riuscita. Seleziona e copia il codice manualmente."],
  };
  const [copy, success, failure] = labels[document.documentElement.lang] || labels.en;

  for (const block of document.querySelectorAll(".uart-source pre")) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "btn btn-neutral";
    button.textContent = copy;

    const status = document.createElement("span");
    status.setAttribute("role", "status");
    button.addEventListener("click", async () => {
      status.textContent = "";
      try {
        await navigator.clipboard.writeText(block.textContent);
        status.textContent = success;
      } catch {
        status.textContent = failure;
      }
    });
    const controls = document.createElement("p");
    controls.append(button, " ", status);
    block.closest(".uart-source").prepend(controls);
  }
})();
