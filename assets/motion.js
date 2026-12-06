// yuxaconsultancy.com: lightweight progressive enhancement for theme toggle,
// sticky header elevation, scroll reveal and pointer-reactive card glow.

(() => {
  const root = document.documentElement;
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const prefersDark = matchMedia("(prefers-color-scheme: dark)");

  // Theme switcher (dark / light, persisted to localStorage).
  const effectiveTheme = () => {
    const saved = root.dataset.theme;
    if (saved === "dark" || saved === "light") return saved;
    return prefersDark.matches ? "dark" : "light";
  };

  const toggleBtn = document.querySelector(".theme-toggle");
  if (toggleBtn) {
    const syncAria = () => toggleBtn.setAttribute("aria-pressed", String(effectiveTheme() === "dark"));
    syncAria();
    toggleBtn.addEventListener("click", () => {
      const next = effectiveTheme() === "dark" ? "light" : "dark";
      root.dataset.theme = next;
      try {
        localStorage.setItem("yuxa-theme", next);
      } catch (_) {}
      syncAria();
    });
  }

  // Sticky header subtle shadow once scrolled.
  const siteHeader = document.querySelector("header.site");
  if (siteHeader) {
    const onScroll = () => siteHeader.classList.toggle("scrolled", scrollY > 12);
    onScroll();
    addEventListener("scroll", onScroll, { passive: true });
  }

  if (reduced) return;

  // Scroll-triggered entrance animations.
  const reveals = [...document.querySelectorAll("[data-reveal]")];
  if (reveals.length && "IntersectionObserver" in window) {
    root.classList.add("js-motion");
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      },
      { rootMargin: "0px 0px -6% 0px", threshold: 0.08 }
    );
    for (const el of reveals) observer.observe(el);
  }

  // Subtle pointer-following radial spotlight on elevated cards (desktop pointer).
  if (matchMedia("(hover: hover) and (pointer: fine)").matches) {
    for (const card of document.querySelectorAll("[data-spotlight]")) {
      card.addEventListener("pointermove", (event) => {
        const rect = card.getBoundingClientRect();
        card.style.setProperty("--mx", `${event.clientX - rect.left}px`);
        card.style.setProperty("--my", `${event.clientY - rect.top}px`);
      });
    }
  }
})();
