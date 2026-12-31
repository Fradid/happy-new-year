(() => {
  const reducedMotionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");

  const initAmbientToggle = () => {
    const toggle = document.querySelector("[data-ambient-toggle]");
    if (!toggle) return;

    const labelEl = toggle.querySelector("[data-ambient-label]");
    const labelOn = toggle.dataset.labelOn || "Вимкнути рух";
    const labelOff = toggle.dataset.labelOff || "Увімкнути рух";

    let enabled = !reducedMotionQuery.matches;

    const sync = () => {
      document.body.dataset.ambient = enabled ? "on" : "off";
      if (labelEl) {
        labelEl.textContent = enabled ? labelOn : labelOff;
      } else {
        toggle.textContent = enabled ? labelOn : labelOff;
      }
    };

    sync();

    /* Label switches between pause/play text, so aria-pressed is omitted intentionally. */
    toggle.addEventListener("click", () => {
      enabled = !enabled;
      sync();
    });

    reducedMotionQuery.addEventListener("change", () => {
      if (reducedMotionQuery.matches) {
        enabled = false;
        sync();
      }
    });
  };

  const startBurstFireworks = (canvas, stage) => {
    const ctx = canvas.getContext("2d");
    if (!ctx) return { stop: () => {} };

    const styles = getComputedStyle(stage);
    const palette = [
      styles.getPropertyValue("--fw-1").trim() || "#d4af64",
      styles.getPropertyValue("--fw-2").trim() || "#f6f0e2",
      styles.getPropertyValue("--fw-3").trim() || "#b58d3d",
      styles.getPropertyValue("--fw-4").trim() || "#e7d4a6",
    ];

    let rafId = null;
    let stopped = false;
    let width = 0;
    let height = 0;

    const resize = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      width = window.innerWidth;
      height = window.innerHeight;
      canvas.width = Math.round(width * dpr);
      canvas.height = Math.round(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };

    resize();

    const bursts = [
      { delay: 40, x: width * 0.2, y: height * 0.22, count: 22 },
      { delay: 380, x: width * 0.8, y: height * 0.2, count: 24 },
      { delay: 760, x: width * 0.5, y: height * 0.14, count: 20 },
    ];
    const particles = [];
    const startTime = performance.now();
    const totalDuration = 2600;

    const spawn = (ox, oy, count) => {
      for (let i = 0; i < count; i++) {
        const angle = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.26;
        const speed = 1.0 + Math.random() * 2.0;
        particles.push({
          x: ox,
          y: oy,
          vx: Math.cos(angle) * speed,
          vy: Math.sin(angle) * speed - 0.4,
          r: 1.4 + Math.random() * 2.0,
          color: palette[Math.floor(Math.random() * palette.length)],
          born: performance.now(),
          life: 1050 + Math.random() * 700,
          phase: Math.random() * Math.PI * 2,
        });
      }
    };

    const stop = () => {
      if (stopped) return;
      stopped = true;
      if (rafId) {
        window.cancelAnimationFrame(rafId);
        rafId = null;
      }
      window.removeEventListener("resize", stop);
      ctx.clearRect(0, 0, width, height);
    };

    window.addEventListener("resize", stop);

    const tick = (now) => {
      if (stopped) return;
      const elapsed = now - startTime;

      while (bursts.length && elapsed >= bursts[0].delay) {
        const b = bursts.shift();
        spawn(b.x, b.y, b.count);
      }

      ctx.clearRect(0, 0, width, height);

      for (let i = particles.length - 1; i >= 0; i--) {
        const p = particles[i];
        const age = now - p.born;
        if (age >= p.life) {
          particles.splice(i, 1);
          continue;
        }
        p.x += p.vx;
        p.y += p.vy;
        p.vx *= 0.985;
        p.vy = p.vy * 0.985 + 0.022;

        const t = age / p.life;
        const alpha = (t < 0.18 ? t / 0.18 : 1 - (t - 0.18) / 0.82) * (0.74 + 0.26 * Math.sin(now * 0.012 + p.phase));
        ctx.globalAlpha = Math.max(0, alpha * 0.85);
        ctx.fillStyle = p.color;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.r * (1 - t * 0.35), 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.globalAlpha = 1;

      if (elapsed >= totalDuration && particles.length === 0) {
        stop();
        return;
      }
      rafId = window.requestAnimationFrame(tick);
    };

    rafId = window.requestAnimationFrame(tick);
    return { stop };
  };

  const initCardStage = () => {
    const stage = document.querySelector("[data-card-stage]");
    if (!stage) return;

    const openBtn = stage.querySelector("[data-open-card]");
    const closeBtn = stage.querySelector("[data-close-card]");
    const title = stage.querySelector("[data-greeting-title]");
    const fwCanvas = document.querySelector("[data-fireworks-canvas]");
    const openDuration = Number(stage.dataset.openDuration) || 720;
    const closeDuration = Number(stage.dataset.closeDuration) || 280;
    const allowFireworks = stage.dataset.fireworks === "true" && Boolean(fwCanvas);

    let openTimer = null;
    let closeTimer = null;
    let fwController = null;

    const stopFireworks = () => {
      if (fwController) {
        fwController.stop();
        fwController = null;
      }
    };

    const clearTimers = () => {
      if (openTimer) {
        window.clearTimeout(openTimer);
        openTimer = null;
      }
      if (closeTimer) {
        window.clearTimeout(closeTimer);
        closeTimer = null;
      }
    };

    const finishOpen = () => {
      openTimer = null;
      stage.dataset.state = "open";
      if (title) {
        title.focus({ preventScroll: true });
        window.scrollTo({ top: 0, behavior: reducedMotionQuery.matches ? "auto" : "smooth" });
      }
      if (allowFireworks && !reducedMotionQuery.matches && document.body.dataset.ambient !== "off") {
        stopFireworks();
        fwController = startBurstFireworks(fwCanvas, stage);
      }
    };

    const openCard = () => {
      if (stage.dataset.state !== "closed") return;
      clearTimers();
      if (reducedMotionQuery.matches) {
        finishOpen();
        return;
      }
      stage.dataset.state = "opening";
      openTimer = window.setTimeout(finishOpen, openDuration);
    };

    const finishClose = () => {
      closeTimer = null;
      stage.dataset.state = "closed";
      if (openBtn) {
        openBtn.focus({ preventScroll: true });
      }
    };

    const closeCard = () => {
      if (stage.dataset.state !== "open") return;
      clearTimers();
      stopFireworks();
      if (reducedMotionQuery.matches) {
        finishClose();
        return;
      }
      stage.dataset.state = "closing";
      closeTimer = window.setTimeout(finishClose, closeDuration);
    };

    if (openBtn) openBtn.addEventListener("click", openCard);
    if (closeBtn) closeBtn.addEventListener("click", closeCard);

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && stage.dataset.state === "open") {
        closeCard();
      }
    });

    reducedMotionQuery.addEventListener("change", () => {
      if (reducedMotionQuery.matches) {
        stopFireworks();
      }
    });
  };

  initAmbientToggle();
  initCardStage();
})();
