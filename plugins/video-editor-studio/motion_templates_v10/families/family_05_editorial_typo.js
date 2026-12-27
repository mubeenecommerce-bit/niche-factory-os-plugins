/* ============================================================================
 * Family 5: Editorial Typography & Stings (6 Templates)
 * 24. FLOATING_SCRIM_KINETIC_QUOTE (35% soft scrim, zero #000 solid black wall!)
 * 25. SHOCK_VERDICT_RUBBER_STAMP
 * 26. INDUSTRIAL_CHAPTER_BADGE
 * 27. HIGHLIGHTED_RESEARCH_PDF
 * 28. WHISPER_WORD_SYNC_EMPHASIS
 * 29. REDACTED_DOCUMENT_DECLASSIFY (Bonus v10.1 Investigative Reveal)
 * ============================================================================ */
(function (global) {
  "use strict";
  const V = global.V10;
  const { clamp, lerp, envelope, stagger, criticallyDampedSpring, esc, rescueBackdropHtml, cornersHtml } = V;

  const TEMPLATES = {
    /* ----------------------------------------------------------------------
     * 24. FLOATING_SCRIM_KINETIC_QUOTE
     * 35% soft radial/linear scrim over moving footage (ZERO #000 solid wall!)
     * with masked word-by-word serif/editorial kinetic elevation.
     * ---------------------------------------------------------------------- */
    FLOATING_SCRIM_KINETIC_QUOTE: {
      default_mode: "overlay",
      default_duration_sec: 4.2,
      default_payload: {
        attribution: "CHIEF NAVAL ARCHITECT · 1974 INQUIRY",
        quote: "We designed the hull for calm seas, never imagining what waited below.",
        accent_phrase: "never imagining"
      },
      mount(stage, payload, ctx) {
        const words = String(payload.quote || "That moment never arrives.").trim().split(/\s+/);
        const accSet = new Set(String(payload.accent_phrase || "").toLowerCase().split(/\s+/).filter(Boolean));

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <!-- Strictly 35% soft translucent scrim (Law 5: zero #000 solid wall) -->
          <div class="bg-bleed" data-bleed="true" id="fqScrim"
               style="background:radial-gradient(ellipse at 50% 50%, rgba(8,15,26,0.44) 0%, rgba(8,15,26,0.28) 65%, rgba(8,15,26,0.12) 100%);"></div>

          <div data-safe="true" id="fqWrap"
               style="position:absolute;left:160px;right:160px;top:290px;text-align:center;padding:38px 46px;">
            <div style="width:96px;height:3px;background:var(--accent);margin:0 auto 24px;" id="fqRule"></div>
            <div style="line-height:1.34;">
              ${words.map((w, i) => {
                const cleanW = w.toLowerCase().replace(/[^a-z0-9]/g, "");
                const isAcc = accSet.has(cleanW);
                return `<span style="display:inline-block;overflow:hidden;padding:4px 7px;"><span id="fqW${i}" style="display:inline-block;font-family:var(--font-serif);font-size:58px;font-weight:700;color:${isAcc ? 'var(--accent)' : '#F8FAFC'};text-shadow:0 8px 28px rgba(0,0,0,0.72);">${esc(w)}</span></span>`;
              }).join(" ")}
            </div>
            <div id="fqAttr" class="v10-eyebrow" style="margin-top:28px;font-size:17px;color:var(--text-muted);letter-spacing:0.20em;">
              &mdash; ${esc(payload.attribution)}
            </div>
          </div>
        `;
        const scrim = stage.querySelector("#fqScrim");
        const wrap = stage.querySelector("#fqWrap");
        const rule = stage.querySelector("#fqRule");
        const attr = stage.querySelector("#fqAttr");
        const wEls = words.map((_, i) => stage.querySelector(`#fqW${i}`));

        return function update(t, dur) {
          const e = envelope(t, dur, 0.38, 0.30);
          scrim.style.opacity = e.vis.toFixed(4);
          wrap.style.opacity = (1 - e.exit).toFixed(4);
          wrap.style.transform = `scale(${e.ambientScale.toFixed(4)})`;
          rule.style.transform = `scaleX(${stagger(t, 0.04, 0.45).toFixed(4)})`;
          wEls.forEach((el, i) => {
            const wp = stagger(t, 0.06 + i * 0.045, 0.42);
            el.style.transform = `translateY(${((1 - wp) * 108).toFixed(2)}%)`;
            el.style.opacity = wp.toFixed(3);
          });
          attr.style.opacity = (stagger(t, 0.35, 0.45) * (1 - e.exit)).toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 25. SHOCK_VERDICT_RUBBER_STAMP
     * Authoritative forensic rubber stamp slam (EXTINCT / BANKRUPT / SEALED / REJECTED).
     * ---------------------------------------------------------------------- */
    SHOCK_VERDICT_RUBBER_STAMP: {
      default_mode: "overlay",
      default_duration_sec: 2.8,
      default_payload: {
        verdict_word: "CANCELLED",
        sub_line: "OFFICIAL MINISTRY DIRECTIVE · 1982",
        case_ref: "DOCKET #409-B"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="bg-bleed" data-bleed="true" id="svTint" style="background:radial-gradient(circle at 50% 50%, rgba(127,29,29,0.26) 0%, rgba(7,13,22,0.18) 100%);"></div>
          <div data-safe="true" id="svStamp"
               style="position:absolute;left:430px;top:350px;width:1060px;padding:34px 58px;border:10px solid #DC2626;border-radius:10px;background:rgba(45,10,12,0.88);text-align:center;box-shadow:0 26px 70px rgba(0,0,0,0.68);">
            <div style="font-family:var(--font-mono);font-size:16px;font-weight:800;letter-spacing:0.22em;color:#FCA5A5;margin-bottom:8px;">${esc(payload.case_ref)}</div>
            <div style="font-family:var(--font-heading);font-size:122px;font-weight:900;letter-spacing:0.14em;line-height:0.95;color:#FEE2E2;">${esc(payload.verdict_word)}</div>
            <div style="font-family:var(--font-mono);font-size:22px;font-weight:700;letter-spacing:0.16em;color:#FCA5A5;margin-top:14px;border-top:2px solid rgba(252,165,165,0.35);padding-top:12px;">
              ${esc(payload.sub_line)}
            </div>
          </div>
        `;
        const tint = stage.querySelector("#svTint");
        const stamp = stage.querySelector("#svStamp");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.18, 0.24);
          const sp = criticallyDampedSpring(t, 18.0);
          const sc = lerp(1.42, 1.0, sp);
          tint.style.opacity = e.vis.toFixed(4);
          stamp.style.opacity = e.vis.toFixed(4);
          stamp.style.transform = `rotate(-5.5deg) scale(${sc.toFixed(4)})`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 26. INDUSTRIAL_CHAPTER_BADGE
     * Heavy machined architectural chapter opener card.
     * ---------------------------------------------------------------------- */
    INDUSTRIAL_CHAPTER_BADGE: {
      default_mode: "overlay",
      default_duration_sec: 3.6,
      default_payload: {
        chapter_num: "CHAPTER 02",
        chapter_title: "THE SILENT ENGINE ROOM",
        location_meta: "NORTH SEA · 04:18 UTC"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="v10-glass-card" data-safe="true" id="icbBox"
               style="position:absolute;left:96px;top:76px;width:820px;padding:30px 38px;border-left:8px solid var(--accent);">
            ${cornersHtml()}
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <span class="v10-eyebrow" style="padding:4px 12px;background:var(--accent);color:#09111C;border-radius:4px;">${esc(payload.chapter_num)}</span>
              <span class="tabular" style="font-family:var(--font-mono);font-size:16px;color:var(--text-muted);">${esc(payload.location_meta)}</span>
            </div>
            <div class="v10-h1" style="font-size:62px;margin-top:16px;">${esc(payload.chapter_title)}</div>
            <div id="icbBar" style="height:3px;background:var(--accent);margin-top:16px;transform-origin:left center;"></div>
          </div>
        `;
        const box = stage.querySelector("#icbBox");
        const bar = stage.querySelector("#icbBar");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.40, 0.28);
          box.style.opacity = e.vis.toFixed(4);
          box.style.transform = `translateX(${((1 - e.enter) * -28).toFixed(2)}px)`;
          bar.style.transform = `scaleX(${stagger(t, 0.16, 0.52).toFixed(4)})`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 27. HIGHLIGHTED_RESEARCH_PDF
     * Academic / technical paper sheet with progressive amber/yellow marker sweep.
     * ---------------------------------------------------------------------- */
    HIGHLIGHTED_RESEARCH_PDF: {
      default_mode: "overlay",
      default_duration_sec: 4.8,
      default_payload: {
        journal: "JOURNAL OF STRUCTURAL METALLURGY · VOL. 42",
        paper_title: "Low-Temperature Brittle Fracture in Welded Hull Plates",
        quote: "Below four degrees Celsius, impact toughness drops by seventy-two percent across unannealed seams.",
        highlight: "drops by seventy-two percent",
        doi_ref: "ARCHIVAL REPORT · SECTION 4.2"
      },
      mount(stage, payload, ctx) {
        const q = String(payload.quote || "");
        const hi = String(payload.highlight || "");
        let qHtml = esc(q);
        if (hi && q.toLowerCase().includes(hi.toLowerCase())) {
          const idx = q.toLowerCase().indexOf(hi.toLowerCase());
          qHtml = `${esc(q.slice(0, idx))}<span style="position:relative;display:inline;z-index:1;"><span id="pdfHl" style="position:absolute;left:-4px;right:-4px;top:1px;bottom:1px;background:#FDE047;transform-origin:left center;z-index:-1;border-radius:3px;"></span>${esc(q.slice(idx, idx + hi.length))}</span>${esc(q.slice(idx + hi.length))}`;
        }

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div data-safe="true" id="pdfCard"
               style="position:absolute;left:350px;top:190px;width:1220px;background:#FAF8F2;color:#18181B;padding:52px 66px;border:2px solid #D6D3D1;border-radius:8px;box-shadow:0 34px 86px rgba(0,0,0,0.68);">
            <div style="display:flex;justify-content:space-between;border-bottom:2px solid #E5E7EB;padding-bottom:14px;font-family:var(--font-mono);font-size:15px;font-weight:700;color:#57534E;letter-spacing:0.14em;">
              <span>${esc(payload.journal)}</span>
              <span>${esc(payload.doi_ref)}</span>
            </div>
            <div style="font-family:var(--font-serif);font-size:32px;font-weight:800;color:#111827;margin-top:22px;">
              ${esc(payload.paper_title)}
            </div>
            <div style="font-family:var(--font-serif);font-size:34px;line-height:1.52;color:#27272A;margin-top:24px;padding-left:22px;border-left:4px solid #1E293B;">
              &ldquo;${qHtml}&rdquo;
            </div>
          </div>
        `;
        const card = stage.querySelector("#pdfCard");
        const hl = stage.querySelector("#pdfHl");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.42, 0.30);
          card.style.opacity = e.vis.toFixed(4);
          card.style.transform = `translateY(${((1 - e.enter) * 28 + e.ambientY).toFixed(2)}px) rotate(-0.8deg) scale(${e.ambientScale.toFixed(4)})`;
          if (hl) hl.style.transform = `scaleX(${stagger(t, 0.45, 0.85).toFixed(4)})`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 28. WHISPER_WORD_SYNC_EMPHASIS
     * Precision lower-center documentary word-by-word active voiceover highlight
     * (restrained editorial cadence, zero rainbow TikTok bounce!).
     * ---------------------------------------------------------------------- */
    WHISPER_WORD_SYNC_EMPHASIS: {
      default_mode: "overlay",
      default_duration_sec: 3.4,
      default_payload: {
        phrase: "FORTY-ONE SURVIVORS REMAIN ON EARTH",
        emphasis_index: 0
      },
      mount(stage, payload, ctx) {
        const words = String(payload.phrase || "CRITICAL EVIDENCE CONFIRMED").trim().split(/\s+/).slice(0, 8);
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="v10-glass-card" data-safe="true" id="wsBar"
               style="position:absolute;left:260px;right:260px;bottom:104px;padding:20px 36px;text-align:center;border-bottom:4px solid var(--accent);">
            <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:14px;">
              ${words.map((w, i) => `
                <span id="wsW${i}" style="font-family:var(--font-heading);font-size:46px;font-weight:800;letter-spacing:0.05em;padding:2px 12px;border-radius:6px;transition:none;">${esc(w)}</span>
              `).join("")}
            </div>
          </div>
        `;
        const bar = stage.querySelector("#wsBar");
        const wEls = words.map((_, i) => stage.querySelector(`#wsW${i}`));
        return function update(t, dur) {
          const e = envelope(t, dur, 0.26, 0.24);
          bar.style.opacity = e.vis.toFixed(4);
          const activeWord = clamp(Math.floor((t / Math.max(0.4, dur * 0.86)) * words.length), 0, words.length - 1);
          wEls.forEach((el, i) => {
            if (i === activeWord) {
              el.style.background = "var(--accent)";
              el.style.color = "#09111C";
            } else if (i < activeWord) {
              el.style.background = "transparent";
              el.style.color = "#F8FAFC";
            } else {
              el.style.background = "transparent";
              el.style.color = "rgba(203,213,225,0.52)";
            }
          });
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 29. REDACTED_DOCUMENT_DECLASSIFY (Bonus Family 5 Template #44)
     * Classified intelligence memo where black censor bars slide open cleanly
     * to reveal the key date, location, or figure.
     * ---------------------------------------------------------------------- */
    REDACTED_DOCUMENT_DECLASSIFY: {
      default_mode: "overlay",
      default_duration_sec: 4.5,
      default_payload: {
        header: "DECLASSIFIED INCIDENT DISPATCH",
        line_before: "Authorization to bypass thermal testing was signed by",
        revealed_secret: "DIRECTORATE SEVEN",
        line_after: "forty-eight hours before launch.",
        stamp_code: "CLEARANCE LEVEL 4 · UNSEALED"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div data-safe="true" id="rdCard"
               style="position:absolute;left:370px;top:240px;width:1180px;background:#F3EFE6;color:#18181B;padding:48px 60px;border:2px solid #C7C0B0;border-radius:8px;box-shadow:0 32px 80px rgba(0,0,0,0.68);">
            <div style="display:flex;justify-content:space-between;border-bottom:2px solid #D6CFC0;padding-bottom:12px;font-family:var(--font-mono);font-size:15px;font-weight:800;color:#57534E;letter-spacing:0.15em;">
              <span>${esc(payload.header)}</span>
              <span style="color:#991B1B;">${esc(payload.stamp_code)}</span>
            </div>
            <div style="font-family:var(--font-mono);font-size:32px;line-height:1.65;margin-top:28px;color:#1C1917;">
              ${esc(payload.line_before)}
              <span style="position:relative;display:inline-block;padding:2px 12px;background:rgba(217,119,6,0.20);font-weight:900;color:#991B1B;">
                ${esc(payload.revealed_secret)}
                <span id="rdBar" style="position:absolute;inset:0;background:#111827;transform-origin:right center;"></span>
              </span>
              ${esc(payload.line_after)}
            </div>
          </div>
        `;
        const card = stage.querySelector("#rdCard");
        const bar = stage.querySelector("#rdBar");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.40, 0.28);
          card.style.opacity = e.vis.toFixed(4);
          card.style.transform = `translateY(${((1 - e.enter) * 24).toFixed(2)}px)`;
          const unseal = stagger(t, 0.70, 0.65);
          bar.style.transform = `scaleX(${(1 - unseal).toFixed(4)})`;
        };
      }
    }
  };

  V.registerFamily("family_05", "Editorial Typography & Stings", TEMPLATES);
})(window);
