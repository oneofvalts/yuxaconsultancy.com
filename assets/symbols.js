// Symbols of Lean source code drift through the empty parts of the page and part
// around the pointer, as leaves on a pond part around a hand.
//
// The canvas is a window on the page a little taller than the screen. It scrolls
// with the text, so scrolling itself asks nothing of this script.
(() => {
  const SYMBOLS = ("λ ∀ ∃ → ⊢ ∧ ∨ ¬ ↔ ⟨_⟩ := λ ∀ ∃ → ↦ ∈ ≠ ∘ ≤ ⊆ ∪ ∩ ∅ ≃ ≅ ≡ ℕ ℤ ℚ ℝ ℂ "
    + "λ ∑ ∏ ∂ Π Σ ⊤ ⊥ ⊓ ⊔ ∞ α β γ ε φ ψ ω π ⊗ ⊕").split(" ");
  const FONT = '"Lean symbols"';
  const REST = 45e3; // the drift stops when nobody has moved for this long

  const page = document.querySelector(".cu-page");
  const toggle = document.querySelector(".motion-toggle");
  let paused = false;
  try {
    paused = localStorage.getItem("yuxa-symbols") === "paused";
  } catch {}
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  const touch = matchMedia("(pointer: coarse)");
  const layer = document.createElement("div");
  const canvas = document.createElement("canvas");
  const atlas = document.createElement("canvas");
  const pen = canvas.getContext("2d");
  layer.className = "symbols";
  layer.setAttribute("aria-hidden", "true");
  layer.append(canvas);

  let width = 0, height = 0; // of the page
  let top = 0, tall = 0, scale = 1; // of the canvas
  let left, right, startY, endY, gapY; // edges of the reading area
  let symbols = [];

  const clamp = (v, low, high) => Math.max(low, Math.min(high, v));
  // How much of a change is done after dt seconds when it takes about T.
  const ease = (dt, T) => 1 - Math.exp(-dt / T);

  // The same arrangement at every visit.
  function dice(seed) {
    return () => {
      seed = seed + 0x6D2B79F5 | 0;
      let t = Math.imul(seed ^ seed >>> 15, 1 | seed);
      t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
      return ((t ^ t >>> 14) >>> 0) / 2 ** 32;
    };
  }

  // Leave the entire reading column clear. On narrow screens there is a
  // strip between the header and the text instead of two wide margins.
  function survey() {
    const bounds = page.getBoundingClientRect();
    left = bounds.left;
    right = bounds.right;
    endY = bounds.bottom + scrollY;
    const main = page.querySelector("main");
    startY = main.getBoundingClientRect().top + scrollY;
    gapY = startY - parseFloat(getComputedStyle(main).marginTop);
  }

  function space(x, y) {
    const dx = Math.max(0, left - x, x - right);
    const dy = Math.max(0, y - endY, Math.min(y - gapY, startY - y));
    return Math.hypot(dx, dy);
  }

  // Fill the empty parts, the large symbols first and small ones between them.
  function arrange() {
    const random = dice(110);
    const small = startY > gapY;
    const bin = 96;
    const across = Math.ceil(width / bin) || 1;
    const down = Math.ceil(height / bin) || 1;
    const grid = Array.from({ length: across * down }, () => []);
    symbols = [];
    for (const size of small ? [24, 18, 13] : [36, 26, 19, 14]) {
      const reach = size * 0.46;
      const between = size * 0.35 + (small ? 8 : 17);
      const minRoom = small ? reach + 8 : reach + 18;
      const wide = small ? 34 : 56;
      for (let tries = width * height / (size * 11); tries > 0; tries--) {
        const x = random() * width, y = random() * height, room = space(x, y);
        if (room < minRoom) continue;
        // In a narrow place they keep further apart, so as not to form a line.
        const apart = reach + between + Math.max(0, wide - room) * 0.85;
        const gx = Math.min(across - 1, x / bin | 0);
        const gy = Math.min(down - 1, y / bin | 0);
        const y0 = gy > 0 ? gy - 1 : 0, y1 = gy + 1 < down ? gy + 1 : down - 1;
        const x0 = gx > 0 ? gx - 1 : 0, x1 = gx + 1 < across ? gx + 1 : across - 1;
        let crowded = false;
        for (let ny = y0; ny <= y1 && !crowded; ny++) {
          const row = ny * across;
          for (let nx = x0; nx <= x1; nx++) {
            const bucket = grid[row + nx];
            for (let k = 0; k < bucket.length; k++) {
              const s = bucket[k];
              const dx = s.x - x, dy = s.y - y, limit = s.reach + apart;
              if (dx * dx + dy * dy < limit * limit) {
                crowded = true;
                break;
              }
            }
            if (crowded) break;
          }
        }
        if (crowded) continue;
        const sym = {
          size, reach, x, y, homeX: x, homeY: y,
          vx: 0, vy: 0, turn: 0, twist: 0, glow: 0,
          tilt: (random() - 0.5) * 0.6, phase: random() * 7, pace: 0.25 + random() * 0.3,
          strength: (small ? 0.4 : 0.33) - size / 200,
        };
        symbols.push(sym);
        grid[gy * across + gx].push(sym);
      }
    }
    // Deal them from top to bottom, every symbol once before any returns.
    symbols.sort((a, b) => a.y - b.y);
    let deck = [];
    symbols.forEach(s => {
      if (!deck.length) {
        deck = [...SYMBOLS];
        for (let k = deck.length - 1; k > 0; k--) {
          const j = random() * (k + 1) | 0;
          [deck[k], deck[j]] = [deck[j], deck[k]];
        }
      }
      s.sign = deck.pop();
    });
  }

  // Cache each glyph once per size, in the muted ink of the current theme.
  function paint() {
    const ink = atlas.getContext("2d");
    const fill = getComputedStyle(page).getPropertyValue("--cu-muted").trim();
    const glyphs = new Map();
    let x = 0, y = 0, shelf = 0;
    atlas.width = 1024;
    for (const s of symbols) {
      const key = `${s.sign}\0${s.size}`;
      let g = glyphs.get(key);
      if (!g) {
        ink.font = `${s.size * scale}px ${FONT}`;
        const m = ink.measureText(s.sign);
        const left = Math.ceil(m.actualBoundingBoxLeft) + 1;
        const rise = Math.ceil(m.actualBoundingBoxAscent) + 1;
        const w = left + Math.ceil(m.actualBoundingBoxRight) + 1;
        const h = rise + Math.ceil(m.actualBoundingBoxDescent) + 1;
        if (x + w > atlas.width) {
          x = 0;
          y += shelf;
          shelf = 0;
        }
        g = { sign: s.sign, size: s.size, fill, left, rise, w, h, sx: x, sy: y };
        glyphs.set(key, g);
        x += w;
        shelf = Math.max(shelf, h);
      }
      [s.sx, s.sy, s.w, s.h] = [g.sx, g.sy, g.w, g.h];
    }
    atlas.height = y + shelf || 1;
    for (const g of glyphs.values()) {
      ink.font = `${g.size * scale}px ${FONT}`;
      ink.fillStyle = g.fill;
      ink.fillText(g.sign, g.sx + g.left, g.sy + g.rise);
    }
  }

  // Keep the canvas around the screen. In between, it travels with the page.
  function follow() {
    const y = scrollY;
    if (y >= top && y + innerHeight <= top + tall) return false;
    const goal = clamp(y - (tall - innerHeight) / 2, 0, height - tall);
    if (goal === top) return false;
    top = goal;
    canvas.style.transform = `translateY(${top}px)`;
    return true;
  }

  // The pointer, in the coordinates of the page. It leads, and the centre of the
  // disturbance glides after it.
  const pointer = { x: 0, y: 0, there: 0, grip: 0, cx: 0, cy: 0 };
  const BODY = 74, REACH = 250;

  function move(dt, t, tempo) {
    const p = pointer, goalY = p.y + scrollY;
    if (p.grip < 0.02) [p.cx, p.cy] = [p.x, goalY];
    p.grip += (p.there - p.grip) * ease(dt, 0.25);
    const lead = ease(dt, 0.09) / dt;
    let ux = (p.x - p.cx) * lead, uy = (goalY - p.cy) * lead;
    p.cx += ux * dt;
    p.cy += uy * dt;
    const speed = Math.hypot(ux, uy), brake = speed > 900 ? 900 / speed : 1;
    ux *= brake;
    uy *= brake;

    const near = symbols.filter(s => s.y > top - 90 && s.y < top + tall + 90);
    near.sort((a, b) => a.y - b.y);
    const span = near.reduce((m, s) => Math.max(m, s.reach), 0) * 2 + 9;
    for (let i = 0; i < near.length; i++) {
      const s = near[i];
      // The current is that of a stream function, so it gathers the symbols
      // nowhere. A light pull keeps each one near its place.
      const a = Math.cos(0.0058 * s.x + 0.0041 * s.y + 0.23 * t);
      const b = Math.cos(-0.0035 * s.x + 0.0069 * s.y - 0.19 * t + 2);
      const c = Math.cos(0.0023 * s.x - 0.0029 * s.y + 0.14 * t + 4);
      let u = tempo * (6.5 * a + 9.8 * b - 8.6 * c + 0.09 * (s.homeX - s.x));
      let v = tempo * (-9.2 * a + 5 * b - 6.8 * c + 0.09 * (s.homeY - s.y));

      // Ease away from the document.
      const need = s.reach + 8, d = space(s.x, s.y);
      if (d < need) {
        const gx = space(s.x + 4, s.y) - space(s.x - 4, s.y);
        const gy = space(s.x, s.y + 4) - space(s.x, s.y - 4);
        const push = (need - d) * 2.4 / (Math.hypot(gx, gy) || 1);
        u += gx * push;
        v += gy * push;
      }

      // They keep out of one another's way.
      for (const step of [-1, 1]) {
        for (let j = i + step; j >= 0 && j < near.length; j += step) {
          const o = near[j], ey = s.y - o.y;
          if (Math.abs(ey) >= span) break;
          const ex = s.x - o.x, gap = s.reach + o.reach + 9;
          const ee = ex * ex + ey * ey;
          if (ee >= gap * gap) continue;
          const e = Math.sqrt(ee) || 1;
          u += ex / e * (gap - e) * 2.4;
          v += ey / e * (gap - e) * 2.4;
        }
      }

      // The flow around a cylinder that moves through still water, with a slight
      // push outwards so that nothing rests under the pointer.
      const dx = s.x - p.cx, dy = s.y - p.cy, rr = dx * dx + dy * dy;
      let fade = 0;
      if (rr < REACH * REACH) {
        const r = Math.sqrt(rr) || 1;
        fade = p.grip * (1 - r / REACH) ** 2;
        const flow = 0.95 * fade * BODY * BODY / Math.max(rr, BODY * BODY);
        const along = 2 * (ux * dx + uy * dy) / (rr || 1);
        u += flow * (along * dx - ux) + dx / r * 150 * fade;
        v += flow * (along * dy - uy) + dy / r * 150 * fade;
        s.twist += (ux * dy - uy * dx) / r * fade * 0.006 * dt * 34 / s.size;
      }

      // They brighten as it comes near.
      s.glow += (Math.min(1, 2.2 * fade) - s.glow) * ease(dt, 0.3);

      const drag = ease(dt, 0.3);
      s.vx += (u - s.vx) * drag;
      s.vy += (v - s.vy) * drag;
      s.twist -= (s.twist * 1.6 + s.turn * 0.9) * dt;
      s.turn += s.twist * dt;
    }
    for (const s of near) {
      s.x += s.vx * dt;
      s.y += s.vy * dt;
    }
  }

  function draw(t) {
    pen.setTransform(1, 0, 0, 1, 0, 0);
    pen.clearRect(0, 0, canvas.width, canvas.height);
    for (const s of symbols) {
      if (s.y < top - 60 || s.y > top + tall + 60) continue;
      const clear = clamp((space(s.x, s.y) - s.reach * 0.35) / (s.reach * 0.65 + 5), 0, 1);
      if (!clear) continue;
      const angle = s.tilt + s.turn + 0.16 * Math.sin(s.pace * t + s.phase);
      const cos = Math.cos(angle), sin = Math.sin(angle);
      pen.globalAlpha = clear * (s.strength + (0.8 - s.strength) * s.glow);
      pen.setTransform(cos, sin, -sin, cos, s.x * scale, (s.y - top) * scale);
      pen.drawImage(atlas, s.sx, s.sy, s.w, s.h, -s.w / 2, -s.h / 2, s.w, s.h);
    }
  }

  let frame = 0, last = 0, clock = 0, tempo = 0, stirred = 0, scrolled = -1e3;

  function tick(now) {
    frame = requestAnimationFrame(tick);
    const quiet = now - stirred;
    // Sixty steps a second near a moving pointer and thirty otherwise. On a
    // phone the symbols wait while a finger scrolls.
    if (now - last < (quiet < 1500 && pointer.there ? 12 : 30)) return;
    if (touch.matches && now - scrolled < 180 && !follow()) {
      last = now;
      return;
    }
    follow();
    const dt = Math.min((now - last) / 1e3, 0.05) || 0.016;
    last = now;
    tempo += ((quiet < REST ? 1 : 0) - tempo) * ease(dt, 1.2);
    clock += dt * tempo;
    move(dt, clock, tempo);
    draw(clock);
    if (quiet > REST && tempo < 0.01) {
      cancelAnimationFrame(frame);
      frame = 0;
    }
  }

  function wake() {
    stirred = performance.now();
    if (!frame && !paused && !still.matches && symbols.length) {
      last = stirred;
      frame = requestAnimationFrame(tick);
    }
  }

  let laidOut = "";
  function layOut() {
    survey();
    const size = [document.documentElement.clientWidth, document.body.offsetHeight, startY, gapY, endY, innerHeight];
    if (laidOut === String(size)) return;
    laidOut = String(size);
    [width, height] = size;
    scale = Math.min(devicePixelRatio, 2);
    tall = Math.min(height, Math.ceil(innerHeight * 1.7));
    canvas.width = Math.round(width * scale);
    canvas.height = Math.round(tall * scale);
    canvas.style.width = `${width}px`;
    canvas.style.height = `${tall}px`;
    top = -1e9;
    follow();
    arrange();
    paint();
    draw(clock);
    wake();
  }

  // Lay out again when the page changes size, once it has settled.
  let settling = 0;
  function changed() {
    clearTimeout(settling);
    settling = setTimeout(layOut, 200);
  }

  function repaint() {
    if (!symbols.length) return;
    paint();
    draw(clock);
  }

  async function start() {
    await Promise.all([document.fonts.load(`20px ${FONT}`, "λ"), document.fonts.ready]);
    document.body.prepend(layer);
    layOut();
    const observer = new ResizeObserver(changed);
    observer.observe(document.body);
    observer.observe(page);
    new MutationObserver(repaint).observe(document.documentElement, { attributeFilter: ["data-theme"] });
    matchMedia("(prefers-color-scheme: dark)").addEventListener("change", repaint);
    function syncMotion() {
      toggle.hidden = still.matches;
      toggle.textContent = paused ? toggle.dataset.resume : toggle.dataset.pause;
      cancelAnimationFrame(frame);
      frame = 0;
      wake();
    }
    toggle.addEventListener("click", () => {
      paused = !paused;
      try {
        localStorage.setItem("yuxa-symbols", paused ? "paused" : "playing");
      } catch {}
      syncMotion();
    });
    still.addEventListener("change", syncMotion);
    syncMotion();
    addEventListener("pointermove", event => {
      [pointer.x, pointer.y, pointer.there] = [event.clientX, event.clientY, 1];
      wake();
    }, { passive: true });
    const gone = () => { pointer.there = 0; };
    document.documentElement.addEventListener("pointerleave", gone);
    addEventListener("pointercancel", gone, { passive: true });
    addEventListener("scroll", () => {
      scrolled = performance.now();
      if ((paused || still.matches) && follow()) draw(clock);
      wake();
    }, { passive: true });
  }

  const idle = window.requestIdleCallback || (run => setTimeout(run, 200));
  if (document.readyState === "complete") idle(start);
  else addEventListener("load", () => idle(start), { once: true });
})();
