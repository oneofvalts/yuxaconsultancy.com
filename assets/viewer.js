// Full-screen viewer. Keep the links usable without JavaScript, and only
// collect a gallery's photos when someone actually opens it.

(() => {
  const viewer = document.querySelector("dialog.viewer");
  if (!viewer?.showModal) return;

  const frame = viewer.querySelector(".frame");
  const text = viewer.querySelector(".text");
  const count = viewer.querySelector(".count");
  // The photographs of the gallery the viewer shows; each gallery is a
  // sequence of its own.
  let photos = [];
  const at = (i) => (i + photos.length) % photos.length;
  let current = 0;
  // Whether opening the viewer added an entry to the history: the back
  // button then closes the viewer instead of leaving the page.
  let pushed = false;

  function show(i) {
    current = at(i);
    const photo = photos[current];
    const thumbnail = photo.querySelector("img");
    const img = new Image();
    img.alt = thumbnail.alt;
    img.style.setProperty("--r", photo.style.getPropertyValue("--r"));
    img.style.backgroundImage = `url("${thumbnail.src}")`;
    img.src = photo.href;
    frame.replaceChildren(img);
    text.textContent = thumbnail.alt;
    count.textContent = `${current + 1} / ${photos.length}`;
  }

  document.addEventListener("click", (event) => {
    const link = event.target.closest(".gallery a");
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    photos = [...link.parentElement.children];
    show(photos.indexOf(link));
    viewer.showModal();
    history.pushState({ viewer: true }, "");
    pushed = true;
  });

  viewer.querySelector(".close").addEventListener("click", () => viewer.close());
  viewer.querySelector(".prev").addEventListener("click", () => show(current - 1));
  viewer.querySelector(".next").addEventListener("click", () => show(current + 1));
  viewer.addEventListener("click", (event) => {
    if (event.target === viewer || event.target === frame) viewer.close();
  });
  viewer.addEventListener("keydown", (event) => {
    const step = { ArrowLeft: -1, ArrowRight: 1 }[event.key];
    if (!step) return;
    event.preventDefault();
    show(current + step);
  });

  // Swipes of one finger; with the page zoomed in, the finger pans instead.
  let start = null;
  viewer.addEventListener("touchstart", (event) => {
    const [touch] = event.touches;
    start = event.touches.length === 1 ? { x: touch.clientX, y: touch.clientY } : null;
  }, { passive: true });
  viewer.addEventListener("touchend", (event) => {
    if (!start || window.visualViewport?.scale > 1) return;
    const [touch] = event.changedTouches;
    const dx = touch.clientX - start.x, dy = touch.clientY - start.y;
    start = null;
    if (Math.abs(dx) > 50 && Math.abs(dx) > 2 * Math.abs(dy)) show(current + (dx < 0 ? 1 : -1));
    else if (dy > 80 && dy > 2 * Math.abs(dx)) viewer.close();
  }, { passive: true });

  viewer.addEventListener("close", () => {
    frame.replaceChildren();
    photos = [];
    if (pushed) {
      pushed = false;
      history.back();
    }
  });
  addEventListener("popstate", () => {
    if (pushed) {
      pushed = false;
      viewer.close();
    }
  });
})();
