// Trace one ring at a time on a separate layer. The print stays still.
(() => {
  const audio = document.querySelector(".listen audio[data-src]");
  const button = document.querySelector(".playback");
  const error = document.querySelector(".listen [role=alert]");
  const drawing = document.querySelector(".score svg");
  const rings = drawing.children;
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  const overlay = drawing.cloneNode(false);
  overlay.classList.add("trace");
  drawing.after(overlay);

  let frame;
  let last = -1;
  function update() {
    const fraction = audio.duration && !audio.ended && !audio.error
      ? audio.currentTime / audio.duration : 0;
    const index = Math.floor(fraction * rings.length);
    if (index === last) return;
    last = index;
    button.style.setProperty("--played", `${fraction * 100}%`);
    if (fraction && !reduced.matches && rings[index]) {
      overlay.replaceChildren(rings[index].cloneNode());
    } else {
      overlay.replaceChildren();
    }
  }

  function follow() {
    update();
    if (!audio.paused && !audio.error && !reduced.matches) frame = requestAnimationFrame(follow);
  }
  function sync() {
    cancelAnimationFrame(frame);
    last = -1;
    button.classList.toggle("playing", !audio.paused && !audio.error);
    if (audio.error) error.hidden = false;
    follow();
  }

  button.addEventListener("click", async () => {
    if (!audio.paused && !audio.error) {
      audio.pause();
      return;
    }
    error.hidden = true;
    // WebKit can request a source even with preload="none".
    if (!audio.src || audio.error) audio.src = audio.dataset.src;
    try {
      await audio.play();
    } catch (reason) {
      if (reason.name !== "AbortError") error.hidden = false;
    }
  });
  for (const event of ["play", "pause", "ended", "error"]) {
    audio.addEventListener(event, sync);
  }
  audio.addEventListener("timeupdate", update);
  reduced.addEventListener("change", sync);
  button.hidden = false;
})();
