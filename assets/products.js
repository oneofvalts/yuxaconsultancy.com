// The same six groups of links work as a sidebar and an inline phone menu.
// With scripts off, the index and every gallery stay accessible by hash.
(() => {
  const shelf = document.querySelector(".shelf");
  const wrapper = shelf.parentElement;
  const button = wrapper.querySelector(".picker-toggle");
  const choose = button.textContent;
  const list = shelf.querySelector(".shelf-list");
  const search = shelf.querySelector("input");
  const output = shelf.querySelector("output");
  const tabs = [...list.querySelectorAll(".tab")];
  const mobile = matchMedia("(max-width: 650px)");
  wrapper.classList.add("loading");
  button.hidden = false;
  button.disabled = true;

  document.addEventListener("DOMContentLoaded", () => {
    const products = new Map(tabs.map(tab => [
      tab.hash, { tab, panel: document.getElementById(tab.hash.slice(1)) }
    ]));
    if ("IntersectionObserver" in window) {
      shelf.classList.add("thumbnails");
      const observer = new IntersectionObserver(entries => {
        for (const { target: tab, isIntersecting } of entries) {
          if (!isIntersecting) continue;
          observer.unobserve(tab);
          const img = products.get(tab.hash).panel.querySelector("img").cloneNode();
          img.alt = "";
          img.fetchPriority = "low";
          tab.prepend(img);
        }
      }, { root: list, rootMargin: "160px" });
      for (const tab of tabs) observer.observe(tab);
    }

    let active;
    function reveal(tab) {
      const box = list.getBoundingClientRect();
      const own = tab.getBoundingClientRect();
      if (own.top < box.top + 24 || own.bottom > box.bottom) {
        list.scrollTop += own.top + own.height / 2 - (box.top + box.height / 2);
      }
    }

    // Also find Turkish and French names typed without accents.
    const fold = text => text.toLowerCase().normalize("NFD").replace(/\p{M}/gu, "").replaceAll("ı", "i");
    const names = tabs.map(tab => fold(tab.textContent));
    function filter() {
      const words = fold(search.value.trim()).split(/\s+/);
      let count = 0;
      tabs.forEach((tab, i) => {
        const match = words.every(word => names[i].includes(word));
        tab.parentElement.hidden = !match;
        if (match) count++;
      });
      for (const group of list.children) group.hidden = !group.querySelector("li:not([hidden])");
      output.textContent = count ? String(count) + " / " + tabs.length : output.dataset.empty;
      list.scrollTop = 0;
    }

    const open = () => button.getAttribute("aria-expanded") === "true";
    function setOpen(value) {
      button.setAttribute("aria-expanded", String(value));
      button.textContent = value ? button.dataset.close : choose;
      search.value = "";
      filter();
      if (value || !mobile.matches) reveal(active.tab);
    }
    function select(hash, scroll) {
      const product = products.get(hash);
      if (!product) return;
      if (active) {
        active.panel.hidden = true;
        active.tab.removeAttribute("aria-current");
      }
      active = product;
      active.panel.hidden = false;
      active.tab.setAttribute("aria-current", "true");
      if (open()) {
        setOpen(false);
        button.focus({ preventScroll: true });
      }
      if (!mobile.matches) reveal(active.tab);
      if (scroll) active.panel.scrollIntoView({ block: "start" });
    }

    for (const { panel } of products.values()) panel.hidden = true;
    wrapper.classList.remove("loading");
    select(products.has(location.hash) ? location.hash : tabs[0].hash, false);
    button.disabled = false;
    search.parentElement.hidden = false;
    button.addEventListener("click", () => setOpen(!open()));
    search.addEventListener("input", filter);
    mobile.addEventListener("change", () => setOpen(false));
    shelf.addEventListener("click", event => {
      const tab = event.target.closest(".tab");
      if (!tab || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      select(tab.hash, true);
      history.replaceState(history.state, "", tab.hash);
    });
    addEventListener("hashchange", () => select(location.hash, true));
    document.addEventListener("click", event => {
      if (open() && !shelf.contains(event.target) && event.target !== button) setOpen(false);
    });
    wrapper.addEventListener("keydown", event => {
      if (!open()) return;
      if (event.key === "Escape") {
        event.preventDefault();
        setOpen(false);
        button.focus();
        return;
      }
      if (!["ArrowUp", "ArrowDown", "Enter"].includes(event.key)) return;
      const visible = tabs.filter(tab => !tab.parentElement.hidden);
      if (event.key === "Enter") {
        if (event.target === search) visible[0]?.click();
        return;
      }
      event.preventDefault();
      const index = visible.indexOf(event.target);
      const next = index + (event.key === "ArrowDown" ? 1 : -1);
      if (next < 0) search.focus();
      else visible[next]?.focus();
    });
  });
})();
