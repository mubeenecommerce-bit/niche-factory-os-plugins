/* ============================================================================
 * Family 6: Camera Rigs, Splits & Transitions (5 Templates)
 * 30. SMART_1CLIP_2CUT_PUNCHIN
 * 31. SMOOTH_SPEED_RAMP_WHIP
 * 32. SPLIT_SCREEN_A_VS_B
 * 33. SUBTLE_HANDHELD_DOC_DRIFT
 * 34. FILM_BURN_OR_VHS_REW_STING
 * ============================================================================ */
(function (global) {
  "use strict";
  const V = global.V10;
  const { clamp, lerp, envelope, stagger, esc, rescueBackdropHtml, cornersHtml } = V;

  const TEMPLATES = {
    /* ----------------------------------------------------------------------
     * 30. SMART_1CLIP_2CUT_PUNCHIN
     * Optical viewfinder focal-length punch-in rig (1.0x -> 1.26x mid-scene cut
     * indicator with subtle optical crop brackets & focal mm badge).
     * ---------------------------------------------------------------------- */
    SMART_1CLIP_2CUT_PUNCHIN: {
      default_mode: "overlay",
      default_duration_sec: 3.6,
      default_payload: {
        lens_wide: "35MM WIDE · 1.00X",
        lens_tight: "50MM MACRO · 1.26X",
        cut_time_ratio: 0.48,
        subject_tag: "DETAIL ISOLATION"
      },
      mount(stage, payload, ctx) {
        const cutR = clamp(Number(payload.cut_time_ratio ?? 0.48), 0.25, 0.75);
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="bg-bleed" data-bleed="true" style="background:radial-gradient(ellipse at 50% 50%, transparent 62%, rgba(4,9,16,0.42) 100%);"></div>

          <!-- Optical Viewfinder Safe Corner Brackets -->
          <div data-safe="true" id="piFrame"
               style="position:absolute;left:84px;right:84px;top:64px;bottom:88px;pointer-events:none;">
            ${cornersHtml()}
            <div style="position:absolute;top:16px;left:22px;" class="v10-eyebrow">${esc(payload.subject_tag)}</div>
            <div id="piLensPill" class="v10-pill-badge" style="position:absolute;top:12px;right:18px;">
              <span class="v10-status-dot"></span>
              <span class="tabular" id="piLensTxt" style="font-family:var(--font-mono);font-size:17px;font-weight:800;">${esc(payload.lens_wide)}</span>
            </div>
          </div>
        `;
        const frame = stage.querySelector("#piFrame");
        const txt = stage.querySelector("#piLensTxt");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.28, 0.25);
          const isTight = (t / dur) >= cutR;
          txt.textContent = isTight ? V.cleanText(payload.lens_tight) : V.cleanText(payload.lens_wide);
          const insetPx = isTight ? 14 : 0;
          frame.style.opacity = e.vis.toFixed(4);
          frame.style.transform = `scale(${isTight ? '0.985' : '1.000'})`;
          frame.style.border = insetPx ? "1px solid rgba(217,119,6,0.22)" : "none";
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 31. SMOOTH_SPEED_RAMP_WHIP
     * Cinema cubic-bezier directional kinetic whip-pan transition streaks.
     * ---------------------------------------------------------------------- */
    SMOOTH_SPEED_RAMP_WHIP: {
      default_mode: "transition",
      default_duration_sec: 0.9,
      default_payload: {
        direction: "left_to_right",
        transition_label: "SCENE SHIFT"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="bg-bleed" data-bleed="true" id="whipLayer" style="overflow:hidden;">
            <svg viewBox="0 0 1920 1080" width="1920" height="1080">
              <defs>
                <linearGradient id="whipGrad" x1="0" y1="0" x2="1" y2="0">
                  <stop offset="0%" stop-color="var(--bg-dark)" stop-opacity="0.0"/>
                  <stop offset="45%" stop-color="var(--primary)" stop-opacity="0.88"/>
                  <stop offset="55%" stop-color="var(--accent)" stop-opacity="0.78"/>
                  <stop offset="100%" stop-color="var(--bg-dark)" stop-opacity="0.0"/>
                </linearGradient>
              </defs>
              <rect id="whipBar" x="-1920" y="0" width="1920" height="1080" fill="url(#whipGrad)"/>
              <line id="whipStreak1" x1="-900" y1="320" x2="0" y2="320" stroke="var(--accent)" stroke-width="6" opacity="0.75"/>
              <line id="whipStreak2" x1="-1100" y1="540" x2="100" y2="540" stroke="#F8FAFC" stroke-width="4" opacity="0.65"/>
              <line id="whipStreak3" x1="-800" y1="760" x2="50" y2="760" stroke="var(--accent)" stroke-width="5" opacity="0.75"/>
            </svg>
          </div>
          <div class="safe-tr" data-safe="true" id="whipTag">
            <div class="v10-pill-badge">
              <span style="font-family:var(--font-mono);font-size:16px;font-weight:800;">${esc(payload.transition_label)}</span>
            </div>
          </div>
        `;
        const layer = stage.querySelector("#whipLayer");
        const bar = stage.querySelector("#whipBar");
        const s1 = stage.querySelector("#whipStreak1");
        const s2 = stage.querySelector("#whipStreak2");
        const s3 = stage.querySelector("#whipStreak3");
        const tag = stage.querySelector("#whipTag");

        return function update(t, dur) {
          const p = V.easeInOutCinema(clamp(t / Math.max(0.2, dur), 0, 1));
          const x = lerp(-1920, 1920, p);
          const bell = Math.sin(p * Math.PI);
          bar.setAttribute("x", x.toFixed(1));
          [s1, s2, s3].forEach((s, idx) => {
            s.setAttribute("transform", `translate(${(x + 960 + idx * 110).toFixed(1)}, 0)`);
          });
          layer.style.opacity = bell.toFixed(4);
          tag.style.opacity = (bell * 0.85).toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 32. SPLIT_SCREEN_A_VS_B
     * Dual 50/50 architectural split-screen comparison frame with animated
     * center divider bar and top-left / top-right safe badges.
     * ---------------------------------------------------------------------- */
    SPLIT_SCREEN_A_VS_B: {
      default_mode: "overlay",
      default_duration_sec: 4.6,
      default_payload: {
        left_badge: "1972 PROTOTYPE",
        left_metric: "FORGED STEEL BLOCK",
        right_badge: "1976 MASS PRODUCTION",
        right_metric: "THIN-WALL CAST ALLOY",
        center_tag: "VS"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <!-- Center Vertical Divider Bar (Safe-bounded top:52 bottom:76) -->
          <div data-safe="true" id="spDivider"
               style="position:absolute;left:957px;top:52px;bottom:78px;width:6px;background:var(--accent);box-shadow:0 0 28px rgba(0,0,0,0.85);"></div>

          <div data-safe="true" id="spCenterChip"
               style="position:absolute;left:924px;top:504px;width:72px;height:72px;border-radius:50%;background:#09111C;border:3px solid var(--accent);display:flex;align-items:center;justify-content:center;font-family:var(--font-heading);font-size:32px;font-weight:900;color:var(--accent);box-shadow:0 12px 32px rgba(0,0,0,0.68);">
            ${esc(payload.center_tag)}
          </div>

          <!-- Left Panel Frame & Badge -->
          <div class="v10-glass-card" data-safe="true" id="spLeftCard"
               style="position:absolute;left:92px;top:64px;width:440px;padding:20px 26px;border-left:5px solid #94A3B8;">
            <div class="v10-eyebrow" style="color:#CBD5E1;font-size:14px;">${esc(payload.left_badge)}</div>
            <div style="font-family:var(--font-heading);font-size:36px;margin-top:4px;">${esc(payload.left_metric)}</div>
          </div>

          <!-- Right Panel Frame & Badge -->
          <div class="v10-glass-card" data-safe="true" id="spRightCard"
               style="position:absolute;right:92px;top:64px;width:440px;padding:20px 26px;border-right:5px solid var(--accent);text-align:right;">
            <div class="v10-eyebrow" style="font-size:14px;">${esc(payload.right_badge)}</div>
            <div style="font-family:var(--font-heading);font-size:36px;margin-top:4px;">${esc(payload.right_metric)}</div>
          </div>
        `;
        const div = stage.querySelector("#spDivider");
        const chip = stage.querySelector("#spCenterChip");
        const lc = stage.querySelector("#spLeftCard");
        const rc = stage.querySelector("#spRightCard");

        return function update(t, dur) {
          const e = envelope(t, dur, 0.38, 0.28);
          div.style.transform = `scaleY(${e.enter.toFixed(4)})`;
          div.style.opacity = (1 - e.exit).toFixed(4);
          chip.style.opacity = e.vis.toFixed(4);
          chip.style.transform = `scale(${V.criticallyDampedSpring(t, 14).toFixed(4)})`;
          lc.style.opacity = e.vis.toFixed(4);
          lc.style.transform = `translateX(${((1 - e.enter) * -22).toFixed(2)}px)`;
          rc.style.opacity = e.vis.toFixed(4);
          rc.style.transform = `translateX(${((1 - e.enter) * 22).toFixed(2)}px)`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 33. SUBTLE_HANDHELD_DOC_DRIFT
     * Organic 35mm documentary camera frame + micro sinusoidal handheld drift
     * & REC timecode stamp inside safe margins.
     * ---------------------------------------------------------------------- */
    SUBTLE_HANDHELD_DOC_DRIFT: {
      default_mode: "overlay",
      default_duration_sec: 5.0,
      default_payload: {
        camera_tag: "16MM ARCHIVAL REEL · ROLL 04",
        fps_label: "24 FPS FILM GATE"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="bg-bleed" data-bleed="true" style="background:radial-gradient(ellipse at 50% 50%, transparent 66%, rgba(4,8,14,0.48) 100%);"></div>
          <div data-safe="true" id="hhRig"
               style="position:absolute;left:76px;right:76px;top:60px;bottom:88px;">
            ${cornersHtml()}
            <div style="position:absolute;top:14px;left:20px;font-family:var(--font-mono);font-size:16px;color:var(--text-muted);letter-spacing:0.14em;">
              ${esc(payload.camera_tag)}
            </div>
            <div class="tabular" id="hhTc" style="position:absolute;bottom:14px;right:20px;font-family:var(--font-mono);font-size:17px;color:var(--accent);letter-spacing:0.12em;">
              00:00:00:00 · ${esc(payload.fps_label)}
            </div>
          </div>
        `;
        const rig = stage.querySelector("#hhRig");
        const tc = stage.querySelector("#hhTc");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.35, 0.30);
          const dx = Math.sin(t * 1.9) * 4.5 + Math.cos(t * 3.1) * 2.0;
          const dy = Math.cos(t * 1.5) * 3.5 + Math.sin(t * 2.7) * 1.5;
          rig.style.opacity = e.vis.toFixed(4);
          rig.style.transform = `translate(${dx.toFixed(2)}px, ${dy.toFixed(2)}px)`;
          const secs = Math.floor(t);
          const frames = Math.floor((t % 1) * 24);
          tc.textContent = `00:01:${String(12 + secs).padStart(2, "0")}:${String(frames).padStart(2, "0")} · ${V.cleanText(payload.fps_label)}`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 34. FILM_BURN_OR_VHS_REW_STING
     * Temporal flashback transition sting supporting warm celluloid film-burn
     * OR crisp VHS << REW scanline sting (for Born in Lore / Grim History).
     * ---------------------------------------------------------------------- */
    FILM_BURN_OR_VHS_REW_STING: {
      default_mode: "transition",
      default_duration_sec: 1.0,
      default_payload: {
        style_variant: "vhs_rewind",
        label: "<< REW · ORIGIN 1964",
        tape_meta: "SP MODE · ARCHIVE PLAYBACK"
      },
      mount(stage, payload, ctx) {
        const isBurn = String(payload.style_variant || "").toLowerCase().includes("burn");
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="bg-bleed" data-bleed="true" id="fbBg"
               style="${isBurn
                 ? 'background:radial-gradient(circle at 28% 46%, rgba(245,158,11,0.72) 0%, rgba(220,38,38,0.45) 42%, rgba(10,12,18,0.15) 78%);'
                 : 'background:repeating-linear-gradient(0deg, rgba(11,19,32,0.56) 0px, rgba(11,19,32,0.56) 3px, rgba(248,250,252,0.08) 3px, rgba(248,250,252,0.08) 6px);'}">
          </div>
          <div class="v10-glass-card" data-safe="true" id="fbBadge"
               style="position:absolute;left:560px;top:430px;width:800px;padding:28px 48px;border:3px solid var(--accent);text-align:center;">
            <div class="tabular" style="font-family:var(--font-mono);font-size:54px;font-weight:900;color:#FEF3C7;letter-spacing:0.14em;">${esc(payload.label)}</div>
            <div style="font-family:var(--font-mono);font-size:16px;color:var(--accent);letter-spacing:0.18em;margin-top:8px;">${esc(payload.tape_meta)}</div>
          </div>
        `;
        const bg = stage.querySelector("#fbBg");
        const bdg = stage.querySelector("#fbBadge");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.12, 0.16);
          bg.style.opacity = e.vis.toFixed(4);
          bdg.style.opacity = e.vis.toFixed(4);
          const jitterY = isBurn ? 0 : Math.sin(t * 42) * 2.5;
          bdg.style.transform = `translateY(${jitterY.toFixed(2)}px)`;
        };
      }
    }
  };

  V.registerFamily("family_06", "Camera Rigs, Splits & Transitions", TEMPLATES);
})(window);
