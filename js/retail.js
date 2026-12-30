(() => {
  const controls = document.querySelector("#example .stock-switch");
  if (!controls) return;
  const buttons = controls.querySelectorAll("button");
  for (const button of buttons) {
    button.addEventListener("click", () => {
      if (button.getAttribute("aria-pressed") === "true") return;
      for (const item of buttons) {
        item.setAttribute("aria-pressed", String(item === button));
        document.getElementById(item.getAttribute("aria-controls")).hidden = item !== button;
      }
    });
  }
  controls.hidden = false;
})();
