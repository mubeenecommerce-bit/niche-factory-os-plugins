/* ============================================================================
 * Family 8: Persistent HUDs & Polish (5 Templates)
 * 40. SAFE_ZONE_PILL_HUD
 * 41. SURVIVAL_RESOURCE_BAR
 * 42. SUBTLE_AUDIO_WAVEFORM_TAPE
 * 43. FINAL_35MM_POLISH_SHIELD
 * 44. ANIME_CINEMATIC_SUBTITLE_BAR (for AST_001 / AST_002 Historical Anime!)
 * ============================================================================ */
(function (global) {
  "use strict";
  const V = global.V10;
  const { clamp, lerp, envelope, stagger, esc, rescueBackdropHtml, cornersHtml } = V;

  const TEMPLATES = {
    /* ----------------------------------------------------------------------
     * 40. SAFE_ZONE_PILL_HUD
     * Strict right:64px top:52px nowrap persistent corner status pill
     * (0% right-edge clipping guaranteed!).
     * ---------------------------------------------------------------------- */
    SAFE_ZONE_PILL_HUD: {
      default_mode: "overlay",
      default_duration_sec: 6.0,
      default_payload: {
        category: "SURVIVORS",
        value_text: "41 VERIFIED UNITS"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tr" data-safe="true" id="szPill">
            <div class="v10-pill-badge">
              <span class="v10-status-dot" id="szDot"></span>
              <span style="font-family:var(--font-mono);font-size:15px;font-weight:700;color:var(--text-muted);letter-spacing:0.14em;">${esc(payload.category)}</span>
              <span style="width:1px;height:18px;background:rgba(148,163,184,0.35);"></span>
              <span class="tabular nowrap" style="font-family:var(--font-mono);font-size:19px;font-weight:800;color:var(--accent);letter-spacing:0.08em;">${esc(payload.value_text)}</span>
            </div>
          </div>
        `;
        const pill = stage.querySelector("#szPill");
        const dot = stage.querySelector("#szDot");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.32, 0.26);
          pill.style.opacity = e.vis.toFixed(4);
          pill.style.transform = `translateY(${((1 - e.enter) * -10).toFixed(2)}px)`;
          dot.style.opacity = (0.65 + Math.sin(t * 4.5) * 0.35).toFixed(3);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 41. SURVIVAL_RESOURCE_BAR
     * 3-metric survival compound / expedition HUD bar (Power / Water / Thermal)
     * for Imaginary Survival POV & Extreme Geography channels.
     * ---------------------------------------------------------------------- */
    SURVIVAL_RESOURCE_BAR: {
      default_mode: "overlay",
      default_duration_sec: 5.5,
      default_payload: {
        day_stamp: "DAY 64 · BLIZZARD LOCKDOWN",
        res_1_name: "BATTERY BANK",
        res_1_pct: 38,
        res_2_name: "POTABLE WATER",
        res_2_pct: 72,
        res_3_name: "CABIN HEAT",
        res_3_pct: 54
      },
      mount(stage, payload, ctx) {
        const items = [
          { k: payload.res_1_name || "POWER", p: clamp(Number(payload.res_1_pct ?? 38), 2, 100) },
          { k: payload.res_2_name || "WATER", p: clamp(Number(payload.res_2_pct ?? 72), 2, 100) },
          { k: payload.res_3_name || "THERMAL", p: clamp(Number(payload.res_3_pct ?? 54), 2, 100) }
        ];

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="v10-glass-card" data-safe="true" id="srBox"
               style="position:absolute;left:76px;top:68px;width:620px;padding:20px 26px;border-left:5px solid var(--accent);">
            ${cornersHtml()}
            <div class="v10-eyebrow" style="font-size:14px;margin-bottom:14px;">${esc(payload.day_stamp)}</div>
            <div style="display:grid;grid-template-columns:repeat(3, 1fr);gap:18px;">
              ${items.map((it, idx) => `
                <div>
                  <div style="display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:13px;margin-bottom:6px;">
                    <span style="color:var(--text-muted);">${esc(it.k)}</span>
                    <span class="tabular" style="font-weight:800;color:${it.p < 40 ? '#FCA5A5' : 'var(--accent)'};">${it.p}%</span>
                  </div>
                  <div style="height:10px;background:rgba(148,163,184,0.18);border-radius:999px;overflow:hidden;">
                    <div id="srB${idx}" style="height:100%;width:0%;background:${it.p < 40 ? '#DC2626' : 'var(--accent)'};border-radius:999px;"></div>
                  </div>
                </div>
              `).join("")}
            </div>
          </div>
        `;
        const box = stage.querySelector("#srBox");
        const bars = items.map((_, i) => stage.querySelector(`#srB${i}`));
        return function update(t, dur) {
          const e = envelope(t, dur, 0.36, 0.28);
          box.style.opacity = e.vis.toFixed(4);
          box.style.transform = `translateY(${((1 - e.enter) * -14).toFixed(2)}px)`;
          items.forEach((it, i) => {
            const bp = stagger(t, 0.12 + i * 0.10, 0.65);
            bars[i].style.width = `${(it.p * bp).toFixed(1)}%`;
          });
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 42. SUBTLE_AUDIO_WAVEFORM_TAPE
     * Declassified cockpit / black-box / archival tape reel & deterministic
     * 40-bar audio spectrum visualizer.
     * ---------------------------------------------------------------------- */
    SUBTLE_AUDIO_WAVEFORM_TAPE: {
      default_mode: "overlay",
      default_duration_sec: 4.8,
      default_payload: {
        source_label: "FLIGHT RECORDER TRANSCRIPT · CH-2",
        speaker_name: "CONTROL TOWER DISPATCH",
        time_stamp: "22:14:09 UTC"
      },
      mount(stage, payload, ctx) {
        const barCount = 40;
        const barsHtml = Array.from({ length: barCount }, (_, i) =>
          `<div id="awB${i}" style="width:8px;height:16px;background:var(--accent);border-radius:4px;"></div>`
        ).join("");

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="v10-glass-card" data-safe="true" id="awCard"
               style="position:absolute;left:84px;bottom:108px;width:720px;padding:22px 30px;border-left:5px solid var(--accent);">
            ${cornersHtml()}
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <span class="v10-eyebrow" style="font-size:14px;">${esc(payload.source_label)}</span>
              <span class="tabular" style="font-family:var(--font-mono);font-size:15px;color:var(--text-muted);">${esc(payload.time_stamp)}</span>
            </div>
            <div style="font-family:var(--font-heading);font-size:32px;margin-top:6px;">${esc(payload.speaker_name)}</div>
            <div style="height:64px;margin-top:14px;display:flex;align-items:center;gap:6px;">
              ${barsHtml}
            </div>
          </div>
        `;
        const card = stage.querySelector("#awCard");
        const barEls = Array.from({ length: barCount }, (_, i) => stage.querySelector(`#awB${i}`));

        return function update(t, dur) {
          const e = envelope(t, dur, 0.35, 0.28);
          card.style.opacity = e.vis.toFixed(4);
          card.style.transform = `translateY(${((1 - e.enter) * 24).toFixed(2)}px)`;
          for (let i = 0; i < barCount; i++) {
            // Deterministic speech-envelope harmonic wave
            const envWave = Math.abs(Math.sin(t * 6.2 + i * 0.38) * Math.cos(t * 3.7 - i * 0.21));
            const h = Math.round(10 + envWave * 50);
            barEls[i].style.height = `${h}px`;
            barEls[i].style.opacity = (0.45 + envWave * 0.55).toFixed(2);
          }
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 43. FINAL_35MM_POLISH_SHIELD
     * Subtle optical 35mm cinema vignette, edge-artifact rescue matte guard,
     * and fine organic film grain finishing layer.
     * ---------------------------------------------------------------------- */
    FINAL_35MM_POLISH_SHIELD: {
      default_mode: "overlay",
      default_duration_sec: 6.0,
      default_payload: {
        matte_ratio: "2.00:1 UNIVISIUM SOFT MATTE",
        grain_pct: 2.0
      },
      mount(stage, payload, ctx) {
        const gOp = clamp(Number(payload.grain_pct ?? 2.0) * 0.022, 0.01, 0.08);
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="bg-bleed" data-bleed="true"
               style="background:radial-gradient(ellipse at 50% 50%, transparent 64%, rgba(4,8,14,0.44) 100%);"></div>
          <div class="bg-bleed film-grain-overlay" data-bleed="true" id="fpGrain" style="opacity:${gOp.toFixed(3)};"></div>
          <!-- Safe subtle archival corner calibration ticks -->
          <div data-safe="true" id="fpTicks"
               style="position:absolute;left:64px;right:64px;top:48px;bottom:76px;pointer-events:none;opacity:0.42;">
            ${cornersHtml()}
          </div>
        `;
        const grain = stage.querySelector("#fpGrain");
        const ticks = stage.querySelector("#fpTicks");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.30, 0.30);
          // Subtle deterministic grain phase shift without jittering layout
          const gx = Math.floor((t * 30) % 4);
          const gy = Math.floor((t * 17) % 4);
          grain.style.backgroundPosition = `${gx}px ${gy}px`;
          ticks.style.opacity = (0.36 * e.vis).toFixed(3);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 44. ANIME_CINEMATIC_SUBTITLE_BAR
     * Theatrical 2D historical anime subtitle & speaker plate tailored for
     * AST_001 (Three Brothers Anime) & AST_002 (Salman Farsi Anime).
     * ---------------------------------------------------------------------- */
    ANIME_CINEMATIC_SUBTITLE_BAR: {
      default_mode: "overlay",
      default_duration_sec: 4.0,
      default_payload: {
        speaker: "SALMAN AL-FARSI",
        subtitle_line: "Beyond these mountains lies the truth I crossed three empires to find.",
        scene_act: "ACT II · CARAVAN DUSK"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <!-- Soft lower theatrical gradient scrim (never solid black!) -->
          <div class="bg-bleed" data-bleed="true" id="anScrim"
               style="background:linear-gradient(180deg, transparent 62%, rgba(10,16,26,0.68) 100%);"></div>

          <div data-safe="true" id="anSubBox"
               style="position:absolute;left:210px;right:210px;bottom:84px;text-align:center;padding:18px 36px;background:rgba(14,23,36,0.82);border-top:2px solid var(--accent);border-bottom:2px solid rgba(201,133,50,0.38);border-radius:6px;box-shadow:0 18px 46px rgba(0,0,0,0.58);">
            <div style="display:flex;justify-content:center;align-items:center;gap:16px;margin-bottom:8px;">
              <span style="width:28px;height:1.5px;background:var(--accent);"></span>
              <span style="font-family:var(--font-serif);font-size:17px;font-weight:800;letter-spacing:0.20em;color:var(--accent);text-transform:uppercase;">
                ${esc(payload.speaker)}
              </span>
              <span style="width:28px;height:1.5px;background:var(--accent);"></span>
            </div>
            <div style="font-family:var(--font-serif);font-size:34px;font-weight:600;line-height:1.38;color:#FAF6EE;text-shadow:0 3px 14px rgba(0,0,0,0.88);">
              &ldquo;${esc(payload.subtitle_line)}&rdquo;
            </div>
          </div>
        `;
        const scrim = stage.querySelector("#anScrim");
        const box = stage.querySelector("#anSubBox");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.30, 0.25);
          scrim.style.opacity = e.vis.toFixed(4);
          box.style.opacity = e.vis.toFixed(4);
          box.style.transform = `translateY(${((1 - e.enter) * 14).toFixed(2)}px)`;
        };
      }
    }
  };

  V.registerFamily("family_08", "Persistent HUDs & Polish", TEMPLATES);
})(window);
