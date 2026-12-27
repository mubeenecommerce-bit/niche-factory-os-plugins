/* ============================================================================
 * Family 7: 2D Lore & Storytelling Overlays (5 Templates)
 * 35. CRISP_SVG_COMIC_BUBBLE (Replaces baked AI speech-bubble gibberish!)
 * 36. ANIMATED_CALLOUT_ARROW
 * 37. CHARACTER_STAT_CARD_SLIDE
 * 38. MEMORY_FLASHBACK_FRAME
 * 39. MORAL_CHOICE_VERDICT_METER
 * ============================================================================ */
(function (global) {
  "use strict";
  const V = global.V10;
  const { clamp, lerp, envelope, stagger, criticallyDampedSpring, esc, rescueBackdropHtml, cornersHtml } = V;

  const TEMPLATES = {
    /* ----------------------------------------------------------------------
     * 35. CRISP_SVG_COMIC_BUBBLE
     * Razor-sharp spell-checked vector speech/thought bubble for 2D Lore,
     * Grim History, & POV Science (0% baked AI gibberish bubbles!).
     * ---------------------------------------------------------------------- */
    CRISP_SVG_COMIC_BUBBLE: {
      default_mode: "overlay",
      default_duration_sec: 3.0,
      default_payload: {
        speaker_tag: "WITNESS ACCOUNT",
        dialogue: "THAT VALVE WAS NEVER SEALED!",
        anchor_x: 1020,
        anchor_y: 220
      },
      mount(stage, payload, ctx) {
        const ax = clamp(Number(payload.anchor_x ?? 1020), 120, 1280);
        const ay = clamp(Number(payload.anchor_y ?? 220), 90, 680);

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div data-safe="true" id="cbWrap"
               style="position:absolute;left:${ax}px;top:${ay}px;width:540px;transform-origin:left bottom;">
            <div style="background:#FEF9E7;color:#111827;border:5px solid #111827;border-radius:28px;padding:24px 32px;box-shadow:10px 10px 0px #111827;position:relative;">
              <div style="font-family:var(--font-mono);font-size:14px;font-weight:800;letter-spacing:0.16em;color:#9A3412;margin-bottom:6px;">
                ${esc(payload.speaker_tag)}
              </div>
              <div style="font-family:var(--font-heading);font-size:44px;font-weight:900;line-height:1.06;letter-spacing:0.03em;color:#111827;">
                ${esc(payload.dialogue)}
              </div>
            </div>
            <!-- Crisp SVG Tail strictly attached inside safe wrapper -->
            <svg width="90" height="54" viewBox="0 0 90 54" style="margin-left:48px;margin-top:-5px;display:block;">
              <polygon points="18,0 64,0 8,50" fill="#FEF9E7" stroke="#111827" stroke-width="5" stroke-linejoin="round"/>
              <line x1="20" y1="0" x2="62" y2="0" stroke="#FEF9E7" stroke-width="7"/>
            </svg>
          </div>
        `;
        const wrap = stage.querySelector("#cbWrap");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.24, 0.22);
          const sp = criticallyDampedSpring(t, 16.0);
          wrap.style.opacity = e.vis.toFixed(4);
          wrap.style.transform = `scale(${lerp(0.72, 1.0, sp).toFixed(4)})`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 36. ANIMATED_CALLOUT_ARROW
     * Hand-inked / tactical vector curved pointer arrow + clean label badge.
     * ---------------------------------------------------------------------- */
    ANIMATED_CALLOUT_ARROW: {
      default_mode: "overlay",
      default_duration_sec: 3.6,
      default_payload: {
        label: "HIDDEN ESCAPE HATCH",
        sub_note: "SEALED FROM THE EXTERIOR",
        target_x: 1150,
        target_y: 560
      },
      mount(stage, payload, ctx) {
        const tx = clamp(Number(payload.target_x ?? 1150), 480, 1680);
        const ty = clamp(Number(payload.target_y ?? 560), 260, 860);
        const cardX = clamp(tx - 540, 84, 1260);
        const cardY = clamp(ty - 210, 84, 720);

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <svg class="bg-bleed" data-bleed="true" viewBox="0 0 1920 1080" width="1920" height="1080">
            <path id="caCurve" pathLength="100"
                  d="M ${cardX + 410} ${cardY + 64} Q ${tx - 40} ${cardY + 64} ${tx} ${ty - 18}"
                  fill="none" stroke="var(--accent)" stroke-width="6" stroke-linecap="round"
                  stroke-dasharray="100" stroke-dashoffset="100"/>
            <polygon id="caHead" points="${tx},${ty} ${tx - 16},${ty - 26} ${tx + 14},${ty - 24}" fill="var(--accent)" opacity="0"/>
          </svg>

          <div class="v10-glass-card" data-safe="true" id="caBox"
               style="position:absolute;left:${cardX}px;top:${cardY}px;width:410px;padding:20px 26px;border-left:5px solid var(--accent);">
            <div style="font-family:var(--font-heading);font-size:38px;font-weight:800;letter-spacing:0.04em;">${esc(payload.label)}</div>
            <div style="font-family:var(--font-mono);font-size:15px;color:var(--accent);margin-top:4px;">${esc(payload.sub_note)}</div>
          </div>
        `;
        const curve = stage.querySelector("#caCurve");
        const head = stage.querySelector("#caHead");
        const box = stage.querySelector("#caBox");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.32, 0.25);
          const ap = stagger(t, 0.12, 0.44);
          curve.style.strokeDashoffset = (100 * (1 - ap)).toFixed(1);
          curve.style.opacity = (1 - e.exit).toFixed(4);
          head.setAttribute("opacity", (ap > 0.82 ? (1 - e.exit) : 0).toFixed(3));
          box.style.opacity = e.vis.toFixed(4);
          box.style.transform = `translateY(${((1 - e.enter) * 18).toFixed(2)}px)`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 37. CHARACTER_STAT_CARD_SLIDE
     * Lore / Crew / Historical Figure dossier card sliding cleanly into safe left.
     * ---------------------------------------------------------------------- */
    CHARACTER_STAT_CARD_SLIDE: {
      default_mode: "overlay",
      default_duration_sec: 4.8,
      default_payload: {
        role_badge: "EXPEDITION COMMANDER",
        character_name: "CAPT. ARTHUR VANCE",
        era_tag: "AGE 44 · ROYAL POLAR CORPS",
        stat_1_k: "ALLEGIANCE",
        stat_1_v: "NORTHERN FLEET",
        stat_2_k: "EXPERIENCE",
        stat_2_v: "19 ARCTIC WINTERS",
        stat_3_k: "FINAL STATUS",
        stat_3_v: "MISSING AT LAT 82°N"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="v10-glass-card" data-safe="true" id="csCard"
               style="position:absolute;left:96px;top:190px;width:540px;padding:32px 36px;border-left:6px solid var(--accent);">
            ${cornersHtml()}
            <div style="display:inline-block;padding:5px 14px;background:var(--accent);color:#09111C;font-family:var(--font-mono);font-size:14px;font-weight:800;letter-spacing:0.16em;border-radius:4px;">
              ${esc(payload.role_badge)}
            </div>
            <div class="v10-h1" style="font-size:54px;margin-top:14px;">${esc(payload.character_name)}</div>
            <div style="font-family:var(--font-mono);font-size:16px;color:var(--accent);margin-top:6px;">${esc(payload.era_tag)}</div>
            <div class="v10-divider" style="margin:20px 0;"></div>

            <div id="csR1" style="display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px dashed rgba(148,163,184,0.2);">
              <span style="font-family:var(--font-mono);font-size:16px;color:var(--text-dim);">${esc(payload.stat_1_k)}</span>
              <span style="font-family:var(--font-body);font-size:18px;font-weight:700;">${esc(payload.stat_1_v)}</span>
            </div>
            <div id="csR2" style="display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px dashed rgba(148,163,184,0.2);">
              <span style="font-family:var(--font-mono);font-size:16px;color:var(--text-dim);">${esc(payload.stat_2_k)}</span>
              <span style="font-family:var(--font-body);font-size:18px;font-weight:700;">${esc(payload.stat_2_v)}</span>
            </div>
            <div id="csR3" style="display:flex;justify-content:space-between;padding:10px 0;">
              <span style="font-family:var(--font-mono);font-size:16px;color:var(--text-dim);">${esc(payload.stat_3_k)}</span>
              <span style="font-family:var(--font-body);font-size:18px;font-weight:700;color:var(--accent);">${esc(payload.stat_3_v)}</span>
            </div>
          </div>
        `;
        const card = stage.querySelector("#csCard");
        const r1 = stage.querySelector("#csR1");
        const r2 = stage.querySelector("#csR2");
        const r3 = stage.querySelector("#csR3");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.42, 0.28);
          card.style.opacity = e.vis.toFixed(4);
          card.style.transform = `translateX(${((1 - e.enter) * -28).toFixed(2)}px)`;
          r1.style.opacity = stagger(t, 0.16, 0.32).toFixed(3);
          r2.style.opacity = stagger(t, 0.26, 0.32).toFixed(3);
          r3.style.opacity = stagger(t, 0.36, 0.32).toFixed(3);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 38. MEMORY_FLASHBACK_FRAME
     * Warm sepia/parchment vignette frame + temporal flashback badge for lore/origin scenes.
     * ---------------------------------------------------------------------- */
    MEMORY_FLASHBACK_FRAME: {
      default_mode: "overlay",
      default_duration_sec: 4.5,
      default_payload: {
        memory_tag: "FLASHBACK · TWELVE YEARS EARLIER",
        location_note: "WINTER ARCHIVE · NORTHERN PROVINCE"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="bg-bleed" data-bleed="true" id="mfVig"
               style="background:radial-gradient(ellipse at 50% 50%, rgba(217,160,91,0.04) 48%, rgba(24,16,8,0.68) 100%);"></div>

          <div data-safe="true" id="mfFrame"
               style="position:absolute;left:76px;right:76px;top:58px;bottom:84px;border:2px solid rgba(217,160,91,0.45);border-radius:18px;">
            <div class="v10-pill-badge" style="position:absolute;top:20px;left:24px;">
              <span class="v10-status-dot"></span>
              <span style="font-family:var(--font-mono);font-size:17px;font-weight:800;letter-spacing:0.14em;">${esc(payload.memory_tag)}</span>
            </div>
            <div style="position:absolute;bottom:18px;right:24px;font-family:var(--font-serif);font-size:20px;color:var(--text-muted);letter-spacing:0.10em;">
              ${esc(payload.location_note)}
            </div>
          </div>
        `;
        const vig = stage.querySelector("#mfVig");
        const frame = stage.querySelector("#mfFrame");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.45, 0.35);
          vig.style.opacity = e.vis.toFixed(4);
          frame.style.opacity = e.vis.toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 39. MORAL_CHOICE_VERDICT_METER
     * Conscience / alignment shift gauge for Born in Lore & character-driven docs.
     * ---------------------------------------------------------------------- */
    MORAL_CHOICE_VERDICT_METER: {
      default_mode: "overlay",
      default_duration_sec: 4.4,
      default_payload: {
        meter_title: "CONSCIENCE ALIGNMENT SHIFT",
        pole_left: "MERCY & DUTY",
        pole_right: "RUTHLESS SURVIVAL",
        start_pct: 32,
        end_pct: 76,
        verdict_note: "TURNING POINT · ACT III"
      },
      mount(stage, payload, ctx) {
        const sP = clamp(Number(payload.start_pct ?? 32), 4, 96);
        const eP = clamp(Number(payload.end_pct ?? 76), 4, 96);

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="v10-glass-card" data-safe="true" id="mcPanel"
               style="position:absolute;right:76px;top:74px;width:500px;padding:24px 28px;border:2.5px solid var(--accent);">
            ${cornersHtml()}
            <div class="v10-eyebrow" style="font-size:15px;">${esc(payload.meter_title)}</div>
            <div style="display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:15px;font-weight:700;color:var(--text-muted);margin:14px 0 8px;">
              <span>${esc(payload.pole_left)}</span>
              <span>${esc(payload.pole_right)}</span>
            </div>
            <div style="position:relative;height:22px;background:#08101B;border:2px solid rgba(148,163,184,0.38);border-radius:999px;overflow:hidden;">
              <div id="mcFill" style="height:100%;width:${sP}%;background:linear-gradient(90deg, var(--secondary) 0%, var(--accent) 100%);border-radius:999px;"></div>
            </div>
            <div style="margin-top:12px;display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:15px;">
              <span style="color:var(--text-dim);">${esc(payload.verdict_note)}</span>
              <span class="tabular" id="mcPct" style="color:var(--accent);font-weight:800;">${sP}% SHIFT</span>
            </div>
          </div>
        `;
        const panel = stage.querySelector("#mcPanel");
        const fill = stage.querySelector("#mcFill");
        const pct = stage.querySelector("#mcPct");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.38, 0.28);
          const p = stagger(t, 0.14, 0.95);
          const cur = lerp(sP, eP, p);
          fill.style.width = `${cur.toFixed(2)}%`;
          pct.textContent = `${Math.round(cur)}% SHIFT`;
          panel.style.opacity = e.vis.toFixed(4);
          panel.style.transform = `translateY(${((1 - e.enter) * -16).toFixed(2)}px)`;
        };
      }
    }
  };

  V.registerFamily("family_07", "2D Lore & Storytelling Overlays", TEMPLATES);
})(window);
