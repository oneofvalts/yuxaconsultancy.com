// build.py supplies the translated routes immediately after this function.
(routes => {
  function followLanguage() {
    const preferences = navigator.languages?.length ? navigator.languages : [navigator.language];
    const language = preferences.map(tag => tag.toLowerCase().split("-")[0])
      .find(code => Object.hasOwn(routes, code)) || "tr";
    if (language === document.documentElement.lang) return;

    const { path, anchors } = routes[language];
    const id = location.hash.slice(1);
    const hash = Object.hasOwn(anchors, id) ? "#" + anchors[id] : location.hash;
    location.replace(path + location.search + hash);
  }
  followLanguage();
  addEventListener("languagechange", followLanguage);
})
