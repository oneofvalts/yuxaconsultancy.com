// The initial theme is applied in the head before the first paint.
(() => {
  const root = document.documentElement;
  const system = matchMedia("(prefers-color-scheme: dark)");
  const toggle = document.querySelector(".theme-toggle");
  const dark = () => root.dataset.theme ? root.dataset.theme === "dark" : system.matches;
  const sync = () => {
    toggle.textContent = dark() ? toggle.dataset.light : toggle.dataset.dark;
  };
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
})();
