// Symbols of Lean source code drift through the empty parts of the page.
//
// The canvas is a window on the page a little taller than the screen. It scrolls
// with the text, so scrolling itself asks nothing of this script.
(() => {
  const SYMBOLS = ("λ ∀ ∃ → ⊢ ∧ ∨ ¬ ↔ ⟨_⟩ := λ ∀ ∃ → ↦ ∈ ≠ ∘ ≤ ⊆ ∪ ∩ ∅ ≃ ≅ ≡ ℕ ℤ ℚ ℝ ℂ "
    + "λ ∑ ∏ ∂ Π Σ ⊤ ⊥ ⊓ ⊔ ∞ α β γ ε φ ψ ω π ⊗ ⊕").split(" ");
  const FONT = '"Lean symbols"';
  const RES = 2; // atlas pixels per CSS pixel, including on low-DPI screens
  const REST = 45e3; // the drift stops when nobody has moved for this long

  const page = document.querySelector(".cu-page");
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

  const allAreas = { sides: true, bottom: true, strip: true };
  function space(x, y, areas = allAreas) {
    const dx = areas.sides ? Math.max(0, left - x, x - right) : 0;
    const bottom = areas.bottom ? y - endY : 0;
    const strip = areas.strip ? Math.min(y - gapY, startY - y) : 0;
    const dy = Math.max(0, bottom, strip);
    return Math.hypot(dx, dy);
  }

  // Use generous spacing for the initial placement only. Once the font has
  // been drawn, each symbol gets its own outline.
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
        if (room < minRoom || Math.min(x, width - x, y, height - y) < reach + 3) continue;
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
          size, reach, x, y,
          vx: 0, vy: 0, glow: 0,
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

  // Read the atlas once at layout time. Keep the ink mask and the centres
  // of its boundary pixels, including the edges of holes and separate strokes.
  function outline(g, pixels) {
    const { w, h, sx, sy } = g;
    const mask = new Uint8Array(w * h);
    const edge = [];
    let r2 = 0;
    for (let y = 0; y < h; y++) {
      for (let x = 0; x < w; x++) {
        mask[y * w + x] = pixels[4 * ((sy + y) * atlas.width + sx + x) + 3] >= 96;
      }
    }
    for (let i = 0; i < mask.length; i++) {
      if (!mask[i] || (mask[i - 1] && mask[i + 1] && mask[i - w] && mask[i + w])) continue;
      const x = i % w - (w - 1) / 2, y = Math.floor(i / w) - (h - 1) / 2;
      edge.push(x, y);
      r2 = Math.max(r2, x * x + y * y);
    }
    g.mask = mask;
    g.edge = new Float32Array(edge);
    g.radius = (Math.sqrt(r2) + 1) / RES;
  }

  // Cache each glyph once per size. Drawing and collision tests share this
  // exact raster, centre of rotation and scale.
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
        ink.font = `${s.size * RES}px ${FONT}`;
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
        g = { sign: s.sign, size: s.size, left, rise, w, h, sx: x, sy: y };
        glyphs.set(key, g);
        x += w;
        shelf = Math.max(shelf, h);
      }
      s.glyph = g;
    }
    atlas.height = y + shelf || 1;
    ink.fillStyle = fill;
    for (const g of glyphs.values()) {
      ink.font = `${g.size * RES}px ${FONT}`;
      ink.fillText(g.sign, g.sx + g.left, g.sy + g.rise);
    }
    const pixels = ink.getImageData(0, 0, atlas.width, atlas.height).data;
    for (const g of glyphs.values()) outline(g, pixels);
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

  // A moving pointer can nudge a stroke out of the way. A stationary or
  // receding pointer only lights it up.
  const pointer = { x: 0, y: 0, lastX: 0, lastY: 0, there: false };

  function tilt(s) {
    const angle = s.tilt + 0.16 * Math.sin(s.phase);
    s.cos = Math.cos(angle);
    s.sin = Math.sin(angle);
  }

  // Leave a little room to turn. Close off passages too thin for this
  // particular glyph so it cannot keep bouncing between opposite walls.
  function place(s) {
    const g = s.glyph;
    const across = Math.min(2 * g.radius, (g.w + 0.45 * g.h) / RES);
    const down = Math.min(2 * g.radius, (g.h + 0.45 * g.w) / RES);
    s.sides = left >= across + 12;
    s.strip = startY - gapY >= down + 14;
    s.bottom = height - endY >= down + 12;
    if (!space(s.x, s.y, s)) return false;
    tilt(s);
    contain(s);
    return true;
  }

  // Absorb slow contacts instead of reflecting tiny velocities back and forth.
  function rebound(speed) {
    return speed <= 0 ? 0 : speed * (speed < 1 ? 1 : 1.78);
  }

  function wall(s, nx, ny, depth) {
    s.x += nx * depth;
    s.y += ny * depth;
    const impulse = rebound(-s.vx * nx - s.vy * ny);
    s.vx += impulse * nx;
    s.vy += impulse * ny;
  }

  function contain(s) {
    const { radius, edge } = s.glyph;
    const room = Math.min(s.x, width - s.x, s.y, height - s.y);
    if (room > radius + 1 && space(s.x, s.y, s) > radius + 3) return;
    // Only inspect the actual rotated outline near a wall. Keep one pixel
    // clear of the screen edge and three clear of the reading column.
    let minX = width, maxX = 0, minY = height, maxY = 0;
    const clearance = 3 + 0.5 / RES;
    let nx = 0, ny = 0, nearest = clearance;
    for (let i = 0; i < edge.length; i += 2) {
      const x = s.x + (s.cos * edge[i] - s.sin * edge[i + 1]) / RES;
      const y = s.y + (s.sin * edge[i] + s.cos * edge[i + 1]) / RES;
      minX = Math.min(minX, x);
      maxX = Math.max(maxX, x);
      minY = Math.min(minY, y);
      maxY = Math.max(maxY, y);
      const dx = s.sides ? x - clamp(x, left, right) : 0;
      let dy = s.bottom ? Math.max(0, y - endY) : 0;
      if (s.strip && y > gapY && y < startY) dy = y - (y < (gapY + startY) / 2 ? gapY : startY);
      const d2 = dx * dx + dy * dy;
      if (d2 > 0 && d2 < nearest * nearest) {
        nearest = Math.sqrt(d2);
        nx = dx / nearest;
        ny = dy / nearest;
      }
    }
    const pad = 1 + 0.5 / RES;
    if (minX < pad) wall(s, 1, 0, pad - minX);
    if (maxX > width - pad) wall(s, -1, 0, maxX + pad - width);
    if (minY < pad) wall(s, 0, 1, pad - minY);
    if (maxY > height - pad) wall(s, 0, -1, maxY + pad - height);
    if (nx || ny) wall(s, nx, ny, clearance - nearest);
  }

  // Transform A's boundary into B's pixel grid. Two ink pixels touch when
  // their centres are one pixel apart. Average the contact normals along
  // the touching strokes so a flat edge gives a single, smooth bounce.
  function collide(a, b) {
    const dx = b.x - a.x, dy = b.y - a.y;
    const range = a.glyph.radius + b.glyph.radius;
    if (dx * dx + dy * dy >= range * range) return;
    const { edge } = a.glyph;
    const { mask, w, h } = b.glyph;
    const cos = a.cos * b.cos + a.sin * b.sin;
    const sin = a.sin * b.cos - a.cos * b.sin;
    const cx = (w - 1) / 2 - RES * (b.cos * dx + b.sin * dy);
    const cy = (h - 1) / 2 - RES * (b.cos * dy - b.sin * dx);
    let sumX = 0, sumY = 0, nearest2 = 1;
    for (let i = 0; i < edge.length; i += 2) {
      const x = cx + cos * edge[i] - sin * edge[i + 1];
      const y = cy + sin * edge[i] + cos * edge[i + 1];
      if (x < 0 || x >= w - 1 || y < 0 || y >= h - 1) continue;
      const col = Math.floor(x), row = Math.floor(y);
      for (let v = row; v <= row + 1; v++) {
        for (let u = col; u <= col + 1; u++) {
          if (!mask[v * w + u]) continue;
          const rx = u - x, ry = v - y, d2 = rx * rx + ry * ry;
          if (d2 >= 1) continue;
          nearest2 = Math.min(nearest2, d2);
          sumX += rx * (1 - d2);
          sumY += ry * (1 - d2);
        }
      }
    }
    if (nearest2 === 1) return;
    const len = Math.hypot(sumX, sumY);
    const nx = len ? (b.cos * sumX - b.sin * sumY) / len : 1;
    const ny = len ? (b.sin * sumX + b.cos * sumY) / len : 0;
    const shift = (1 - Math.sqrt(nearest2)) / (2 * RES);
    a.x -= nx * shift;
    a.y -= ny * shift;
    b.x += nx * shift;
    b.y += ny * shift;
    const impulse = rebound((a.vx - b.vx) * nx + (a.vy - b.vy) * ny) / 2;
    a.vx -= impulse * nx;
    a.vy -= impulse * ny;
    b.vx += impulse * nx;
    b.vy += impulse * ny;
    contain(a);
    contain(b);
  }

  function move(dt, tempo) {
    const p = pointer;
    const near = symbols.filter(s => s.y > top - 90 && s.y < top + tall + 90);
    // Scale the random impulses with drag to keep the same pace at any frame rate.
    const decay = Math.exp(-dt / 1.65);
    const noise = Math.sqrt(12 * (1 - decay * decay));
    let span = 0;
    for (const s of near) {
      span = Math.max(span, s.glyph.radius * 2);
      // Ease the drift in the phone strip and narrow side margins.
      const narrow = (s.strip && s.y > gapY && s.y < startY) ||
        (s.sides && left < 100) || (s.bottom && s.y > endY && height - endY < 90);
      const kick = noise * (narrow ? 3.5 : 5.5);
      s.vx = decay * s.vx + kick * (Math.random() - 0.5);
      s.vy = decay * s.vy + kick * (Math.random() - 0.5);

      const dx = s.x - p.x, dy = s.y - p.y - scrollY;
      const r = Math.sqrt(dx * dx + dy * dy) || 1;
      const fade = p.there && r < 180 ? (1 - r / 180) ** 2 : 0;
      if (fade) {
        const approach = ((p.x - p.lastX) * dx + (p.y - p.lastY) * dy) / r;
        const push = Math.min(14 * dt, Math.max(0, approach) * 0.12) * fade;
        s.vx += dx / r * push;
        s.vy += dy / r * push;
      }
      s.glow += (Math.min(1, 2.2 * fade) - s.glow) * ease(dt, 0.3);
      const limit = narrow ? 7 : 11;
      const speed = Math.sqrt(s.vx * s.vx + s.vy * s.vy);
      if (speed > limit) {
        s.vx *= limit / speed;
        s.vy *= limit / speed;
      }
    }
    p.lastX = p.x;
    p.lastY = p.y;

    // Short steps keep the thinnest strokes from crossing between frames.
    const steps = Math.ceil(dt * 60), step = dt * tempo / steps;
    for (let k = 0; k < steps; k++) {
      for (const s of near) {
        s.phase += s.pace * step;
        tilt(s);
        s.x += s.vx * step;
        s.y += s.vy * step;
        contain(s);
      }
      near.sort((a, b) => a.y - b.y);
      for (let i = 0; i < near.length; i++) {
        const a = near[i];
        for (let j = i + 1; j < near.length && near[j].y - a.y < span; j++) {
          collide(a, near[j]);
        }
      }
    }
  }

  function draw() {
    pen.setTransform(1, 0, 0, 1, 0, 0);
    pen.clearRect(0, 0, canvas.width, canvas.height);
    const ratio = scale / RES;
    for (const s of symbols) {
      if (s.y < top - 60 || s.y > top + tall + 60) continue;
      const { sx, sy, w, h } = s.glyph;
      pen.globalAlpha = s.strength + (0.8 - s.strength) * s.glow;
      pen.setTransform(s.cos, s.sin, -s.sin, s.cos, s.x * scale, (s.y - top) * scale);
      pen.drawImage(atlas, sx, sy, w, h, -w * ratio / 2, -h * ratio / 2, w * ratio, h * ratio);
    }
  }

  let frame = 0, last = 0, tempo = 0, stirred = 0, scrolled = -1e3;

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
    move(dt, tempo);
    draw();
    if (quiet > REST && tempo < 0.01) {
      cancelAnimationFrame(frame);
      frame = 0;
    }
  }

  function wake() {
    stirred = performance.now();
    if (!frame && !still.matches && symbols.length) {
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
    symbols = symbols.filter(place);
    draw();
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
    const ink = atlas.getContext("2d");
    ink.globalCompositeOperation = "source-in";
    ink.fillStyle = getComputedStyle(page).getPropertyValue("--cu-muted").trim();
    ink.fillRect(0, 0, atlas.width, atlas.height);
    ink.globalCompositeOperation = "source-over";
    draw();
  }

  async function start() {
    await Promise.all([document.fonts.load(`20px ${FONT}`, "λ"), document.fonts.ready]);
    document.body.prepend(layer);
    layOut();
    const observer = new ResizeObserver(changed);
    observer.observe(document.body);
    observer.observe(page);
    matchMedia("(prefers-color-scheme: dark)").addEventListener("change", repaint);
    still.addEventListener("change", () => {
      cancelAnimationFrame(frame);
      frame = 0;
      wake();
    });
    addEventListener("pointermove", event => {
      if (!pointer.there) [pointer.lastX, pointer.lastY] = [event.clientX, event.clientY];
      [pointer.x, pointer.y, pointer.there] = [event.clientX, event.clientY, true];
      wake();
    }, { passive: true });
    const gone = () => { pointer.there = false; };
    document.documentElement.addEventListener("pointerleave", gone);
    addEventListener("pointercancel", gone, { passive: true });
    addEventListener("scroll", () => {
      scrolled = performance.now();
      if (still.matches && follow()) draw();
      wake();
    }, { passive: true });
  }

  const idle = window.requestIdleCallback || (run => setTimeout(run, 200));
  if (document.readyState === "complete") idle(start);
  else addEventListener("load", () => idle(start), { once: true });
})();
