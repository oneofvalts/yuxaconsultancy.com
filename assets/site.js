// The initial theme is applied in the head before the first paint.
(() => {
  const root = document.documentElement;
  const system = matchMedia("(prefers-color-scheme: dark)");
  const toggle = document.querySelector(".theme-toggle");
  const dark = () => root.dataset.theme ? root.dataset.theme === "dark" : system.matches;
  const sync = () => toggle.setAttribute("aria-pressed", String(dark()));
  toggle.hidden = false;
  sync();
  system.addEventListener("change", sync);
  toggle.addEventListener("click", () => {
    root.dataset.theme = dark() ? "light" : "dark";
    try {
      localStorage.setItem("yuxa-theme", root.dataset.theme);
    } catch {}
    sync();
  });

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
