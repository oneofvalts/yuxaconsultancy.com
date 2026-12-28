(() => {
  // With no script the links are shown in the normal flow.
  const menu = document.querySelector(".menu-toggle");
  const nav = document.getElementById("navigation");
  const open = () => menu.getAttribute("aria-expanded") === "true";
  const close = () => menu.setAttribute("aria-expanded", "false");
  menu.hidden = false;
  menu.addEventListener("click", () => menu.setAttribute("aria-expanded", String(!open())));
  document.addEventListener("click", event => {
    if (open() && !menu.contains(event.target)) close();
  });
  document.addEventListener("focusin", event => {
    if (open() && event.target !== menu && !nav.contains(event.target)) close();
  });
  document.addEventListener("keydown", event => {
    if (open() && event.key === "Escape") {
      close();
      menu.focus();
    }
  });
})();
