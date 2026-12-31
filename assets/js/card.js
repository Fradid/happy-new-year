(() => {
  const reducedMotionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");

  const initCardStage = () => {
    const stage = document.querySelector("[data-card-stage]");
    if (!stage) return null;

    const openBtn = stage.querySelector("[data-open-card]");
    const closeBtn = stage.querySelector("[data-close-card]");
    const title = stage.querySelector("#greeting-title");
    const fwCanvas = document.querySelector("[data-fireworks-canvas]");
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

    const setState = (next) => {
      stage.dataset.state = next;
    };

    const finishOpen = () => {
      openTimer = null;
      setState("open");
      if (title) {
        title.focus({ preventScroll: true });
        const rect = stage.getBoundingClientRect();
        if (rect.top < 12 || rect.top > window.innerHeight * 0.35) {
          stage.scrollIntoView({
            behavior: reducedMotionQuery.matches ? "auto" : "smooth",
            block: "start",
          });
        }
      }
      if (allowFireworks && !reducedMotionQuery.matches) {
        stopFireworks();
        fwController = startWarmSparkles(fwCanvas);
      }
    };

    const openCard = () => {
      const state = stage.dataset.state;
      if (state !== "closed") return;
      clearTimers();
      if (reducedMotionQuery.matches) {
        finishOpen();
        return;
      }
      setState("opening");
      openTimer = window.setTimeout(finishOpen, 760);
    };

    const finishClose = () => {
      closeTimer = null;
      setState("closed");
      if (openBtn) {
        openBtn.focus({ preventScroll: true });
      }
    };

    const closeCard = () => {
      const state = stage.dataset.state;
      if (state !== "open") return;
      clearTimers();
      stopFireworks();
      if (reducedMotionQuery.matches) {
        finishClose();
        return;
      }
      setState("closing");
      closeTimer = window.setTimeout(finishClose, 300);
    };

    if (openBtn) openBtn.addEventListener("click", openCard);
    if (closeBtn) closeBtn.addEventListener("click", closeCard);

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && stage.dataset.state === "open") {
        closeCard();
      }
    });

    const onMotionChange = () => {
      if (reducedMotionQuery.matches) {
        stopFireworks();
      }
    };
    reducedMotionQuery.addEventListener("change", onMotionChange);

    return { stopFireworks };
  };

  const startWarmSparkles = (canvas) => {
    const ctx = canvas.getContext("2d");
    if (!ctx) return { stop: () => {} };

    const stage = document.querySelector("[data-card-stage]");
    const styles = stage ? getComputedStyle(stage) : getComputedStyle(document.documentElement);
    const accent = styles.getPropertyValue("--accent").trim() || "#234236";
    const seal = styles.getPropertyValue("--seal").trim() || "#7c2a32";
    const palette = ["#c9a65b", "#e8d39a", "#f7f0df", "#9c7b38", accent, seal];

    let rafId = null;
    let width = 0;
    let height = 0;
    let stopped = false;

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
      { delay: 0, x: width * 0.22, y: height * 0.24, count: 22 },
      { delay: 320, x: width * 0.78, y: height * 0.22, count: 24 },
      { delay: 680, x: width * 0.5, y: height * 0.16, count: 20 },
    ];

    const particles = [];
    const startTime = performance.now();
    const totalDuration = 2800;

    const spawnBurst = (originX, originY, count) => {
      for (let i = 0; i < count; i++) {
        const angle = (Math.PI * 2 * i) / count + (Math.random() - 0.5) * 0.28;
        const speed = 0.9 + Math.random() * 1.9;
        particles.push({
          x: originX,
          y: originY,
          vx: Math.cos(angle) * speed,
          vy: Math.sin(angle) * speed - 0.45,
          radius: 1.5 + Math.random() * 2.1,
          color: palette[Math.floor(Math.random() * palette.length)],
          born: performance.now(),
          life: 1150 + Math.random() * 750,
          twinkle: Math.random() * Math.PI * 2,
        });
      }
    };

    const clearAndStop = () => {
      if (stopped) return;
      stopped = true;
      if (rafId) {
        window.cancelAnimationFrame(rafId);
        rafId = null;
      }
      window.removeEventListener("resize", onResize);
      ctx.clearRect(0, 0, width, height);
    };

    const onResize = () => {
      clearAndStop();
    };
    window.addEventListener("resize", onResize);

    const tick = (now) => {
      if (stopped) return;
      const elapsed = now - startTime;

      while (bursts.length && elapsed >= bursts[0].delay) {
        const b = bursts.shift();
        spawnBurst(b.x, b.y, b.count);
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

        const progress = age / p.life;
        const fade = progress < 0.2 ? progress / 0.2 : 1 - (progress - 0.2) / 0.8;
        const shimmer = 0.72 + 0.28 * Math.sin(now * 0.012 + p.twinkle);
        ctx.globalAlpha = Math.max(0, fade * shimmer * 0.78);
        ctx.fillStyle = p.color;
        ctx.beginPath();
        ctx.arc(p.x, p.y, p.radius * (1 - progress * 0.35), 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.globalAlpha = 1;

      if (elapsed >= totalDuration && particles.length === 0) {
        clearAndStop();
        return;
      }

      rafId = window.requestAnimationFrame(tick);
    };

    rafId = window.requestAnimationFrame(tick);
    return { stop: clearAndStop };
  };

  const initSnow = () => {
    const canvas = document.querySelector("[data-snow-canvas]");
    const toggle = document.querySelector("[data-snow-toggle]");
    if (!canvas) return;

    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const LABEL_PAUSE = "Вимкнути сніг";
    const LABEL_PLAY = "Увімкнути сніг";
    const labelEl = toggle ? toggle.querySelector("[data-snow-label]") : null;

    let enabled = !reducedMotionQuery.matches;
    let rafId = null;
    let width = 0;
    let height = 0;
    let flakes = [];
    let lastTime = 0;

    const seedFlakes = () => {
      const target = width < 520 ? 20 : 36;
      flakes = Array.from({ length: target }, () => ({
        x: Math.random() * width,
        y: Math.random() * height,
        r: 1.2 + Math.random() * 2.2,
        vy: 14 + Math.random() * 20,
        vx: (Math.random() - 0.5) * 8,
        driftPhase: Math.random() * Math.PI * 2,
        driftSpeed: 0.4 + Math.random() * 0.6,
        alpha: 0.25 + Math.random() * 0.35,
        tone: Math.random() > 0.42 ? "rgba(184, 169, 149, " : "rgba(255, 255, 255, ",
      }));
    };

    const resize = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      width = window.innerWidth;
      height = window.innerHeight;
      canvas.width = Math.round(width * dpr);
      canvas.height = Math.round(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      seedFlakes();
    };

    const draw = (now) => {
      if (!enabled || document.hidden) {
        rafId = null;
        return;
      }
      const dt = lastTime ? Math.min((now - lastTime) / 1000, 0.05) : 0.016;
      lastTime = now;

      ctx.clearRect(0, 0, width, height);
      for (const f of flakes) {
        f.driftPhase += f.driftSpeed * dt;
        f.x += (f.vx + Math.sin(f.driftPhase) * 8) * dt;
        f.y += f.vy * dt;

        if (f.y > height + 8) {
          f.y = -8;
          f.x = Math.random() * width;
        }
        if (f.x > width + 8) f.x = -8;
        if (f.x < -8) f.x = width + 8;

        ctx.fillStyle = `${f.tone}${f.alpha.toFixed(2)})`;
        ctx.beginPath();
        ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
        ctx.fill();
      }
      rafId = window.requestAnimationFrame(draw);
    };

    const syncUI = () => {
      document.body.dataset.snow = enabled ? "on" : "off";
      if (labelEl) {
        labelEl.textContent = enabled ? LABEL_PAUSE : LABEL_PLAY;
      } else if (toggle) {
        toggle.textContent = enabled ? LABEL_PAUSE : LABEL_PLAY;
      }
    };

    const start = () => {
      if (rafId || !enabled || document.hidden) return;
      lastTime = 0;
      rafId = window.requestAnimationFrame(draw);
    };

    const stop = () => {
      if (rafId) {
        window.cancelAnimationFrame(rafId);
        rafId = null;
      }
      ctx.clearRect(0, 0, width, height);
    };

    resize();
    syncUI();
    if (enabled) start();

    if (toggle) {
      /* Label text switches between pause/play, so aria-pressed is omitted intentionally. */
      toggle.addEventListener("click", () => {
        enabled = !enabled;
        syncUI();
        if (enabled) {
          start();
        } else {
          stop();
        }
      });
    }

    window.addEventListener("resize", () => {
      resize();
      if (!enabled) ctx.clearRect(0, 0, width, height);
    });

    document.addEventListener("visibilitychange", () => {
      if (document.hidden) {
        if (rafId) {
          window.cancelAnimationFrame(rafId);
          rafId = null;
        }
      } else if (enabled) {
        start();
      }
    });

    reducedMotionQuery.addEventListener("change", () => {
      if (reducedMotionQuery.matches) {
        enabled = false;
        syncUI();
        stop();
      }
    });
  };

  initCardStage();
  initSnow();
})();
