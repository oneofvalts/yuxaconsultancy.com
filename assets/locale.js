// build.py supplies the localised routes or navigation for this page.
(routes => {
  function followLanguage() {
    const preferences = navigator.languages?.length ? navigator.languages : [navigator.language];
    const language = preferences.map(tag => tag.toLowerCase().split("-")[0])
      .find(code => Object.hasOwn(routes, code)) || "tr";
    const route = routes[language];

    // Shared policy and error pages have a single URL.
    if (route.navigation) {
      const header = document.querySelector("header.site");
      const nav = header.querySelector("nav");
      header.lang = language;
      header.querySelector("a").href = route.home;
      header.querySelector("button").textContent = route.menu;
      nav.setAttribute("aria-label", route.label);
      document.querySelector(".skip").textContent = route.skip;
      nav.querySelectorAll("a").forEach((link, i) => {
        const [name, href] = route.navigation[i];
        link.textContent = name;
        link.href = href;
      });
      if (route.error) {
        document.documentElement.lang = language;
        document.title = route.error;
        document.querySelector("main h1").textContent = route.error;
      }
      return;
    }

    if (language === document.documentElement.lang) return;
    const id = location.hash.slice(1);
    const hash = Object.hasOwn(route.anchors, id) ? "#" + route.anchors[id] : location.hash;
    location.replace(route.path + location.search + hash);
  }
  followLanguage();
  addEventListener("languagechange", followLanguage);
})
