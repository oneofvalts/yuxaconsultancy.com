// The sidebar and the compact mobile picker share the same product links.
// Without this script all products remain directly accessible by hash.
(() => {
  const shelf = document.querySelector(".shelf");
  const tabs = [...shelf.querySelectorAll("a.tab")];
  const picker = document.createElement("select");
  picker.disabled = true;
  picker.className = "product-picker";
  picker.setAttribute("aria-label", shelf.getAttribute("aria-label"));
  for (const group of shelf.querySelectorAll(".shelf-group")) {
    const options = document.createElement("optgroup");
    options.label = group.querySelector("h3").textContent;
    for (const tab of group.querySelectorAll(".tab")) {
      options.append(new Option(tab.textContent, tab.hash));
    }
    picker.append(options);
  }
  shelf.before(picker);
  if ("IntersectionObserver" in window) shelf.classList.add("thumbnails");

  document.addEventListener("DOMContentLoaded", () => {
    picker.disabled = false;
    const products = new Map(tabs.map(tab => [
      tab.hash, { tab, panel: document.getElementById(tab.hash.slice(1)) }
    ]));
    // Only the desktop index needs thumbnails. Reuse each piece's first photo
    // when its link approaches the visible part of the index.
    if ("IntersectionObserver" in window) {
      const observer = new IntersectionObserver(entries => {
        for (const { target: tab, isIntersecting } of entries) {
          if (!isIntersecting) continue;
          observer.unobserve(tab);
          const img = products.get(tab.hash).panel.querySelector("img").cloneNode();
          img.alt = "";
          img.fetchPriority = "low";
          tab.prepend(img);
        }
      }, { root: shelf, rootMargin: "160px" });
      for (const tab of tabs) observer.observe(tab);
    }

    let active;
    function select(hash, scroll) {
      const product = products.get(hash);
      if (!product) return;
      if (active) {
        active.panel.hidden = true;
        active.tab.removeAttribute("aria-current");
      }
      active = product;
      const { tab, panel } = product;
      panel.hidden = false;
      tab.setAttribute("aria-current", "true");
      picker.value = hash;
      // Only scroll the index if the selected item is outside its viewport.
      const box = shelf.getBoundingClientRect();
      const own = tab.getBoundingClientRect();
      if (own.top < box.top || own.bottom > box.bottom) {
        shelf.scrollTop += own.top + own.height / 2 - (box.top + box.height / 2);
      }
      if (scroll) panel.scrollIntoView({ block: "start" });
    }

    function choose(hash) {
      select(hash, true);
      history.replaceState(history.state, "", hash);
    }
    picker.addEventListener("change", () => choose(picker.value));
    shelf.addEventListener("click", event => {
      const tab = event.target.closest(".tab");
      if (!tab || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      choose(tab.hash);
    });
    addEventListener("hashchange", () => select(location.hash, true));
    for (const { panel } of products.values()) panel.hidden = true;
    select(products.has(location.hash) ? location.hash : tabs[0].hash, false);

    // The preview still opens the complete album in the viewer.
    const more = document.querySelector(".show-album");
    if (more) {
      const extra = [...more.previousElementSibling.children].slice(8);
      for (const link of extra) link.hidden = true;
      more.hidden = !extra.length;
      more.addEventListener("click", () => {
        for (const link of extra) link.hidden = false;
        extra[0].focus({ preventScroll: true });
        more.hidden = true;
      });
    }
  });
})();
