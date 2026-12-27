/* ============================================================================
 * Family 4: Data, Survivor & Financial Proof (6 Templates)
 * 18. SURVIVOR_DECAY_CURVE
 * 19. ODOMETER_COST_TICKER
 * 20. DUAL_SPEC_COMPARISON_BARS
 * 21. ICEBERG_5_TIER_LADDER
 * 22. COUNTDOWN_PROBABILITY_GAUGE
 * 23. TIMELINE_ERA_SCRUBBER
 * ============================================================================ */
(function (global) {
  "use strict";
  const V = global.V10;
  const { clamp, lerp, envelope, stagger, esc, fmtNum, rescueBackdropHtml, cornersHtml } = V;

  const TEMPLATES = {
    /* ----------------------------------------------------------------------
     * 18. SURVIVOR_DECAY_CURVE
     * Animated SVG spline decay area/line chart with milestone drop callout,
     * rolling attrition counter, and verified archival source line.
     * ---------------------------------------------------------------------- */
    SURVIVOR_DECAY_CURVE: {
      default_mode: "full_rescue",
      default_duration_sec: 5.0,
      default_payload: {
        eyebrow: "SURVIVOR ATTRITION REGISTRY",
        title: "1986 PRODUCTION COHORT COLLAPSE",
        rate_label: "ATTRITION RATE",
        rate_value: "-99.996%",
        peak_count: 1180000,
        peak_label: "1,180,000 BUILT",
        milestone_year: "1998",
        milestone_note: "HEAD GASKET WARRANTY CLIFF",
        final_count: 41,
        final_label: "41 SURVIVORS",
        years: ["1986", "1996", "2006", "2016", "2026"],
        source_line: "SOURCE: FACTORY PRODUCTION RECORDS & NATIONAL REGISTRATION AUDIT"
      },
      mount(stage, payload, ctx) {
        const yrs = Array.isArray(payload.years) && payload.years.length >= 5
          ? payload.years.slice(0, 5)
          : ["1986", "1996", "2006", "2016", "2026"];
        const peakN = Number(payload.peak_count ?? 1180000);
        const finalN = Number(payload.final_count ?? 41);

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <!-- Safe Top-Left Title -->
          <div class="safe-tl" data-safe="true" id="sdHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>

          <!-- Safe Top-Right Extinction Badge -->
          <div class="safe-tr" data-safe="true" id="sdBadge"
               style="background:rgba(127,29,29,0.28);border:2px solid #DC2626;padding:10px 24px;border-radius:10px;text-align:right;">
            <div style="font-family:var(--font-mono);font-size:13px;font-weight:800;color:#FCA5A5;letter-spacing:0.15em;">${esc(payload.rate_label)}</div>
            <div class="tabular" style="font-family:var(--font-heading);font-size:44px;font-weight:900;color:#EF4444;line-height:1;">${esc(payload.rate_value)}</div>
          </div>

          <!-- Analytical Chart Card (Strictly inside safe zone: left:88, right:88, top:212, bottom:116) -->
          <div class="v10-glass-card" data-safe="true" id="sdChartBox"
               style="position:absolute;left:88px;right:88px;top:212px;bottom:116px;padding:34px 48px;">
            ${cornersHtml()}
            <svg viewBox="0 0 1600 540" width="100%" height="100%">
              <defs>
                <linearGradient id="sdAreaGrad" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0%" stop-color="#DC2626" stop-opacity="0.44"/>
                  <stop offset="75%" stop-color="#D97706" stop-opacity="0.12"/>
                  <stop offset="100%" stop-color="#0F172A" stop-opacity="0.02"/>
                </linearGradient>
                <clipPath id="sdRevealClip">
                  <rect id="sdClipRect" x="0" y="0" width="1600" height="540"/>
                </clipPath>
              </defs>

              <!-- Horizontal Reference Gridlines & Y-Axis Labels -->
              <g stroke="rgba(148,163,184,0.16)" stroke-width="1.5">
                <line x1="120" y1="74" x2="1510" y2="74"/>
                <line x1="120" y1="204" x2="1510" y2="204"/>
                <line x1="120" y1="334" x2="1510" y2="334"/>
                <line x1="120" y1="464" x2="1510" y2="464"/>
              </g>
              <g fill="#94A3B8" font-family="Consolas, monospace" font-size="16" text-anchor="end">
                <text x="104" y="80">100%</text>
                <text x="104" y="210">1%</text>
                <text x="104" y="340">0.01%</text>
                <text x="104" y="470">0.0001%</text>
              </g>

              <!-- Progressive Clipped Decay Area + Curve -->
              <g clip-path="url(#sdRevealClip)">
                <path d="M 130.0 74.0 L 164.1 84.5 L 198.2 93.5 L 232.4 102.1 L 266.5 110.5 L 300.6 118.6 L 334.8 126.5 L 368.9 134.3 L 403.0 142.0 L 437.1 149.7 L 471.2 157.2 L 505.4 164.6 L 539.5 172.0 L 573.6 179.3 L 607.8 186.6 L 641.9 193.8 L 676.0 201.0 L 710.1 208.1 L 744.2 215.2 L 778.4 222.2 L 812.5 229.2 L 846.6 236.2 L 880.8 243.1 L 914.9 250.0 L 949.0 256.9 L 983.1 263.7 L 1017.2 270.6 L 1051.4 277.3 L 1085.5 284.1 L 1119.6 290.9 L 1153.8 297.6 L 1187.9 304.3 L 1222.0 310.9 L 1256.1 317.6 L 1290.2 324.2 L 1324.4 330.8 L 1358.5 337.4 L 1392.6 344.0 L 1426.8 350.6 L 1460.9 357.1 L 1495.0 363.6 L 1495 464 L 130 464 Z"
                      fill="url(#sdAreaGrad)"/>
                <path d="M 130.0 74.0 L 164.1 84.5 L 198.2 93.5 L 232.4 102.1 L 266.5 110.5 L 300.6 118.6 L 334.8 126.5 L 368.9 134.3 L 403.0 142.0 L 437.1 149.7 L 471.2 157.2 L 505.4 164.6 L 539.5 172.0 L 573.6 179.3 L 607.8 186.6 L 641.9 193.8 L 676.0 201.0 L 710.1 208.1 L 744.2 215.2 L 778.4 222.2 L 812.5 229.2 L 846.6 236.2 L 880.8 243.1 L 914.9 250.0 L 949.0 256.9 L 983.1 263.7 L 1017.2 270.6 L 1051.4 277.3 L 1085.5 284.1 L 1119.6 290.9 L 1153.8 297.6 L 1187.9 304.3 L 1222.0 310.9 L 1256.1 317.6 L 1290.2 324.2 L 1324.4 330.8 L 1358.5 337.4 L 1392.6 344.0 L 1426.8 350.6 L 1460.9 357.1 L 1495.0 363.6"
                      fill="none" stroke="#EF4444" stroke-width="8" stroke-linecap="round"/>
              </g>

              <!-- Peak Node -->
              <g id="sdPeakNode">
                <circle cx="130" cy="76" r="12" fill="var(--accent)" stroke="#F8FAFC" stroke-width="3.5"/>
                <text x="150" y="52" fill="var(--accent)" font-family="Impact, sans-serif" font-size="38" letter-spacing="1.5">${esc(payload.peak_label)}</text>
              </g>

              <!-- Mid-Curve Milestone Callout Pin -->
              <g id="sdMileNode" opacity="0">
                <line x1="539.5" y1="172.0" x2="539.5" y2="128" stroke="var(--accent)" stroke-width="3" stroke-dasharray="6 4"/>
                <circle cx="539.5" cy="172.0" r="10" fill="var(--accent)" stroke="#FFF" stroke-width="3"/>
                <rect x="354.5" y="64" width="370" height="62" rx="8" fill="rgba(9,17,28,0.94)" stroke="var(--accent)" stroke-width="2"/>
                <text x="539.5" y="90" text-anchor="middle" fill="var(--accent)" font-family="Consolas, monospace" font-size="15" font-weight="800">MILESTONE · ${esc(payload.milestone_year)}</text>
                <text x="539.5" y="113" text-anchor="middle" fill="#F8FAFC" font-family="Segoe UI, sans-serif" font-size="16" font-weight="700">${esc(payload.milestone_note)}</text>
              </g>

              <!-- Final Survivor Node -->
              <g id="sdEndNode" opacity="0">
                <line x1="1495" y1="284" x2="1495" y2="347.6" stroke="#EF4444" stroke-width="2.5" stroke-dasharray="6 5"/>
                <circle id="sdEndPulse" cx="1495" cy="363.6" r="24" fill="rgba(239,68,68,0.26)"/>
                <circle cx="1495" cy="363.6" r="11" fill="#EF4444" stroke="#F8FAFC" stroke-width="3.5"/>
                <text x="1495" y="240" text-anchor="end" fill="#EF4444" font-family="Impact, sans-serif" font-size="60" letter-spacing="1.5" id="sdFinalTxt">${esc(payload.final_label)}</text>
                <text x="1495" y="270" text-anchor="end" fill="#CBD5E1" font-family="Consolas, monospace" font-size="17" font-weight="700">VERIFIED REMAINING · LOG SCALE</text>
              </g>

              <!-- X-Axis Era Labels -->
              <g fill="#CBD5E1" font-family="Consolas, monospace" font-size="21" font-weight="700">
                <text x="130" y="512" text-anchor="middle">${esc(yrs[0])}</text>
                <text x="471" y="512" text-anchor="middle">${esc(yrs[1])}</text>
                <text x="812" y="512" text-anchor="middle">${esc(yrs[2])}</text>
                <text x="1153" y="512" text-anchor="middle">${esc(yrs[3])}</text>
                <text x="1495" y="512" text-anchor="middle">${esc(yrs[4])}</text>
              </g>
            </svg>
          </div>

          <!-- Safe Bottom-Left Source Line -->
          <div class="safe-bl" data-safe="true" id="sdSrc" style="font-family:var(--font-mono);font-size:16px;color:var(--text-dim);">
            ${esc(payload.source_line)}
          </div>
        `;

        const clipRect = stage.querySelector("#sdClipRect");
        const mileNode = stage.querySelector("#sdMileNode");
        const endNode = stage.querySelector("#sdEndNode");
        const endPulse = stage.querySelector("#sdEndPulse");
        const chartBox = stage.querySelector("#sdChartBox");
        const hdr = stage.querySelector("#sdHdr");
        const bdg = stage.querySelector("#sdBadge");
        const src = stage.querySelector("#sdSrc");

        return function update(t, dur) {
          const e = envelope(t, dur, 0.42, 0.30);
          const cp = V.easeOutCinema(clamp((t - 0.12) / (dur * 0.62), 0, 1));
          clipRect.setAttribute("width", (130 + cp * 1470).toFixed(1));

          mileNode.setAttribute("opacity", stagger(t, dur * 0.25, 0.38).toFixed(3));
          endNode.setAttribute("opacity", stagger(t, dur * 0.48, 0.38).toFixed(3));
          endPulse.setAttribute("r", (22 + Math.sin(t * 7) * 7).toFixed(1));

          hdr.style.opacity = e.vis.toFixed(4);
          bdg.style.opacity = e.vis.toFixed(4);
          src.style.opacity = e.vis.toFixed(4);
          chartBox.style.opacity = e.vis.toFixed(4);
          chartBox.style.transform = `translateY(${((1 - e.enter) * 20).toFixed(2)}px)`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 19. ODOMETER_COST_TICKER
     * Rolling mechanical digit drum counter for repair bills, losses, & budgets.
     * ---------------------------------------------------------------------- */
    ODOMETER_COST_TICKER: {
      default_mode: "overlay",
      default_duration_sec: 4.0,
      default_payload: {
        eyebrow: "CUMULATIVE FINANCIAL IMPACT",
        label: "AVERAGE ENGINE REBUILD COST",
        prefix: "$",
        start_val: 1200,
        end_val: 18450,
        suffix: " USD",
        sub_note: "ADJUSTED FOR 2026 PARTS & SPECIALIST LABOR"
      },
      mount(stage, payload, ctx) {
        const sV = Number(payload.start_val ?? 1200);
        const eV = Number(payload.end_val ?? 18450);
        const pre = String(payload.prefix ?? "$");
        const suf = String(payload.suffix ?? "");

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="v10-glass-card" data-safe="true" id="odCard"
               style="position:absolute;left:500px;top:310px;width:920px;padding:42px 52px;border-top:6px solid var(--accent);text-align:center;">
            ${cornersHtml()}
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div style="font-family:var(--font-heading);font-size:38px;color:var(--text-muted);margin-top:8px;letter-spacing:0.06em;">${esc(payload.label)}</div>
            <div id="odDigits" class="tabular"
                 style="margin:24px auto;padding:18px 34px;background:#060D16;border:2px solid rgba(148,163,184,0.34);border-radius:10px;font-family:var(--font-mono);font-size:86px;font-weight:900;color:var(--accent);letter-spacing:0.06em;box-shadow:inset 0 10px 24px rgba(0,0,0,0.75);">
              ${esc(pre + fmtNum(sV) + suf)}
            </div>
            <div style="font-family:var(--font-mono);font-size:17px;color:var(--text-muted);letter-spacing:0.10em;">${esc(payload.sub_note)}</div>
          </div>
        `;
        const card = stage.querySelector("#odCard");
        const digits = stage.querySelector("#odDigits");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.38, 0.28);
          const p = V.criticallyDampedSpring(Math.max(0, t - 0.1), 5.2);
          const cur = Math.round(lerp(sV, eV, p));
          digits.textContent = pre + fmtNum(cur) + suf;
          card.style.opacity = e.vis.toFixed(4);
          card.style.transform = `translateY(${((1 - e.enter) * 28 + e.ambientY).toFixed(2)}px) scale(${e.ambientScale.toFixed(4)})`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 20. DUAL_SPEC_COMPARISON_BARS
     * Clean head-to-head engineering or historical benchmark horizontal bars.
     * ---------------------------------------------------------------------- */
    DUAL_SPEC_COMPARISON_BARS: {
      default_mode: "overlay",
      default_duration_sec: 4.5,
      default_payload: {
        eyebrow: "HEAD-TO-HEAD BENCHMARK",
        title: "DISPLACEMENT & ARMOR TONNAGE",
        name_a: "STANDARD CRUISER CLASS",
        val_a: 34200,
        name_b: "BATTLESHIP FLAGSHIP",
        val_b: 50300,
        unit: "TONS"
      },
      mount(stage, payload, ctx) {
        const vA = Math.max(0, Number(payload.val_a ?? 34200));
        const vB = Math.max(0, Number(payload.val_b ?? 50300));
        const maxV = Math.max(1, vA, vB);
        const unit = esc(payload.unit || "TONS");

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="v10-glass-card" data-safe="true" id="cmpBox"
               style="position:absolute;left:96px;bottom:148px;width:960px;padding:34px 42px;border-left:6px solid var(--accent);">
            ${cornersHtml()}
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h2" style="margin-top:6px;margin-bottom:24px;">${esc(payload.title)}</div>

            <div style="margin-bottom:22px;">
              <div style="display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:20px;margin-bottom:8px;">
                <span>${esc(payload.name_a)}</span>
                <span class="tabular" id="cmpTxtA">0 ${unit}</span>
              </div>
              <div style="height:26px;background:rgba(148,163,184,0.16);border-radius:6px;overflow:hidden;">
                <div id="cmpBarA" style="height:100%;width:0%;background:#94A3B8;border-radius:6px;"></div>
              </div>
            </div>

            <div>
              <div style="display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:20px;margin-bottom:8px;">
                <span style="color:var(--accent);font-weight:800;">${esc(payload.name_b)}</span>
                <span class="tabular" id="cmpTxtB" style="color:var(--accent);font-weight:800;">0 ${unit}</span>
              </div>
              <div style="height:26px;background:rgba(148,163,184,0.16);border-radius:6px;overflow:hidden;">
                <div id="cmpBarB" style="height:100%;width:0%;background:var(--accent);border-radius:6px;"></div>
              </div>
            </div>
          </div>
        `;
        const box = stage.querySelector("#cmpBox");
        const bA = stage.querySelector("#cmpBarA"), bB = stage.querySelector("#cmpBarB");
        const tA = stage.querySelector("#cmpTxtA"), tB = stage.querySelector("#cmpTxtB");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.40, 0.28);
          const pA = stagger(t, 0.14, 0.90);
          const pB = stagger(t, 0.28, 0.95);
          bA.style.width = `${((vA / maxV) * 100 * pA).toFixed(2)}%`;
          bB.style.width = `${((vB / maxV) * 100 * pB).toFixed(2)}%`;
          tA.textContent = `${fmtNum(Math.round(vA * pA))} ${unit}`;
          tB.textContent = `${fmtNum(Math.round(vB * pB))} ${unit}`;
          box.style.opacity = e.vis.toFixed(4);
          box.style.transform = `translateY(${((1 - e.enter) * 28 + e.ambientY).toFixed(2)}px)`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 21. ICEBERG_5_TIER_LADDER
     * 5-Tier deep-dive classification ladder highlighting active depth tier.
     * ---------------------------------------------------------------------- */
    ICEBERG_5_TIER_LADDER: {
      default_mode: "full_rescue",
      default_duration_sec: 4.8,
      default_payload: {
        eyebrow: "DEEP ARCHIVE CLASSIFICATION",
        title: "FIVE-TIER OBSCURITY LADDER",
        active_tier: 4,
        tiers: [
          "TIER 1 · PUBLIC CONSUMER RECALLS",
          "TIER 2 · CANCELLED DEALER PROTOTYPES",
          "TIER 3 · CRASH-TESTED MULES DESTROYED",
          "TIER 4 · SEALED WAREHOUSE SURVIVORS",
          "TIER 5 · LOST FACTORY BLUEPRINT ENGINES"
        ]
      },
      mount(stage, payload, ctx) {
        const tiers = Array.isArray(payload.tiers) && payload.tiers.length === 5
          ? payload.tiers
          : ["TIER 1 · SURFACE", "TIER 2 · SHALLOW", "TIER 3 · MIDWATER", "TIER 4 · ABYSSAL", "TIER 5 · TRENCH"];
        const act = clamp(Number(payload.active_tier ?? 4), 1, 5) - 1;

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tl" data-safe="true" id="ibHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>

          <div data-safe="true" id="ibList"
               style="position:absolute;left:220px;right:220px;top:220px;bottom:100px;display:flex;flex-direction:column;justify-content:space-between;">
            ${tiers.map((tr, idx) => {
              const isAct = idx === act;
              return `
                <div id="ibRow${idx}" class="v10-glass-card"
                     style="padding:22px 36px;display:flex;justify-content:space-between;align-items:center;border-left:${isAct ? '8px solid var(--accent)' : '4px solid #475569'};background:${isAct ? 'rgba(217,119,6,0.16)' : 'rgba(11,20,32,0.88)'};">
                  <span style="font-family:var(--font-heading);font-size:${isAct ? '40px' : '32px'};letter-spacing:0.05em;color:${isAct ? '#FFFFFF' : '#94A3B8'};">${esc(tr)}</span>
                  <span class="tabular" style="font-family:var(--font-mono);font-size:17px;font-weight:800;color:${isAct ? 'var(--accent)' : '#64748B'};">${isAct ? 'ACTIVE CHAPTER' : `DEPTH 0${idx + 1}`}</span>
                </div>
              `;
            }).join("")}
          </div>
        `;
        const hdr = stage.querySelector("#ibHdr");
        const rows = tiers.map((_, idx) => stage.querySelector(`#ibRow${idx}`));
        return function update(t, dur) {
          const e = envelope(t, dur, 0.38, 0.28);
          hdr.style.opacity = e.vis.toFixed(4);
          rows.forEach((r, idx) => {
            const rp = stagger(t, 0.08 + idx * 0.09, 0.38);
            r.style.opacity = (rp * (1 - e.exit)).toFixed(4);
            r.style.transform = `translateX(${((1 - rp) * -36 + (idx === act ? 14 : 0)).toFixed(2)}px)`;
          });
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 22. COUNTDOWN_PROBABILITY_GAUGE
     * Circular SVG radial ring gauge for survival odds / failure probability.
     * ---------------------------------------------------------------------- */
    COUNTDOWN_PROBABILITY_GAUGE: {
      default_mode: "overlay",
      default_duration_sec: 4.2,
      default_payload: {
        eyebrow: "STATISTICAL RISK ASSESSMENT",
        label: "SURVIVAL PROBABILITY",
        start_pct: 84,
        end_pct: 12,
        verdict: "CRITICAL ATTRITION THRESHOLD"
      },
      mount(stage, payload, ctx) {
        const sP = clamp(Number(payload.start_pct ?? 84), 0, 100);
        const eP = clamp(Number(payload.end_pct ?? 12), 0, 100);
        const circ = 2 * Math.PI * 126;

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="v10-glass-card" data-safe="true" id="pgCard"
               style="position:absolute;right:96px;top:210px;width:460px;padding:34px;text-align:center;border-top:5px solid var(--accent);">
            ${cornersHtml()}
            <div class="v10-eyebrow" style="font-size:14px;">${esc(payload.eyebrow)}</div>
            <div style="font-family:var(--font-heading);font-size:34px;margin-top:6px;">${esc(payload.label)}</div>
            <div style="position:relative;width:300px;height:300px;margin:18px auto;">
              <svg viewBox="0 0 300 300" width="300" height="300">
                <circle cx="150" cy="150" r="126" fill="none" stroke="rgba(148,163,184,0.18)" stroke-width="20"/>
                <circle id="pgRing" cx="150" cy="150" r="126" fill="none" stroke="var(--accent)" stroke-width="20"
                        stroke-linecap="round" transform="rotate(-90 150 150)"
                        stroke-dasharray="${circ.toFixed(2)}" stroke-dashoffset="0"/>
              </svg>
              <div class="tabular" id="pgVal"
                   style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:var(--font-heading);font-size:84px;font-weight:900;">
                ${sP}%
              </div>
            </div>
            <div style="font-family:var(--font-mono);font-size:16px;color:var(--accent);letter-spacing:0.10em;">${esc(payload.verdict)}</div>
          </div>
        `;
        const card = stage.querySelector("#pgCard");
        const ring = stage.querySelector("#pgRing");
        const val = stage.querySelector("#pgVal");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.38, 0.28);
          const p = V.easeOutCinema(clamp((t - 0.1) / (dur * 0.68), 0, 1));
          const cur = lerp(sP, eP, p);
          const col = cur <= 25 ? "#DC2626" : "var(--accent)";
          ring.style.strokeDashoffset = (circ * (1 - cur / 100)).toFixed(2);
          ring.setAttribute("stroke", col);
          val.textContent = `${Math.round(cur)}%`;
          card.style.opacity = e.vis.toFixed(4);
          card.style.transform = `translateX(${((1 - e.enter) * 24).toFixed(2)}px)`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 23. TIMELINE_ERA_SCRUBBER
     * Sleek horizontal production/historical timeline rail across upper-third.
     * ---------------------------------------------------------------------- */
    TIMELINE_ERA_SCRUBBER: {
      default_mode: "overlay",
      default_duration_sec: 4.5,
      default_payload: {
        eyebrow: "CHRONOLOGICAL PROGRESSION",
        active_index: 2,
        nodes: [
          { year: "1968", label: "CONCEPT APPROVED" },
          { year: "1973", label: "FIRST SEA TRIALS" },
          { year: "1979", label: "DEEP FLEET SERVICE" },
          { year: "1991", label: "FINAL DECOMMISSION" }
        ]
      },
      mount(stage, payload, ctx) {
        const nodes = (Array.isArray(payload.nodes) && payload.nodes.length >= 2
          ? payload.nodes
          : [{ year: "1970", label: "START" }, { year: "1985", label: "PEAK" }, { year: "2000", label: "END" }]).slice(0, 5);
        const actIdx = clamp(Number(payload.active_index ?? 1), 0, nodes.length - 1);
        const targetPct = nodes.length > 1 ? (actIdx / (nodes.length - 1)) * 100 : 100;

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="v10-glass-card" data-safe="true" id="tlBox"
               style="position:absolute;left:110px;right:110px;top:72px;padding:28px 54px 34px;">
            ${cornersHtml()}
            <div class="v10-eyebrow" style="text-align:center;margin-bottom:24px;">${esc(payload.eyebrow)}</div>
            <div style="position:relative;height:5px;background:rgba(148,163,184,0.24);margin:36px 70px 18px;border-radius:999px;">
              <div id="tlFill" style="position:absolute;left:0;top:0;bottom:0;width:0%;background:var(--accent);border-radius:999px;"></div>
            </div>
            <div style="display:flex;justify-content:space-between;margin-top:-34px;">
              ${nodes.map((nd, i) => {
                const isAct = i === actIdx;
                return `
                  <div style="width:240px;text-align:center;display:flex;flex-direction:column;align-items:center;">
                    <div class="tabular" style="font-family:var(--font-mono);font-size:${isAct ? '26px' : '20px'};font-weight:800;color:${isAct ? 'var(--accent)' : 'var(--text-dim)'};margin-bottom:10px;">${esc(nd.year)}</div>
                    <div style="width:${isAct ? '24px' : '16px'};height:${isAct ? '24px' : '16px'};border-radius:50%;background:${isAct ? 'var(--accent)' : '#0B1320'};border:3px solid ${isAct ? '#FFFFFF' : '#64748B'};"></div>
                    <div style="margin-top:14px;font-family:var(--font-body);font-size:17px;font-weight:700;color:${isAct ? '#FFFFFF' : 'var(--text-muted)'};">${esc(nd.label)}</div>
                  </div>
                `;
              }).join("")}
            </div>
          </div>
        `;
        const box = stage.querySelector("#tlBox");
        const fill = stage.querySelector("#tlFill");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.40, 0.28);
          const fp = stagger(t, 0.14, 0.85);
          fill.style.width = `${(targetPct * fp).toFixed(2)}%`;
          box.style.opacity = e.vis.toFixed(4);
          box.style.transform = `translateY(${((1 - e.enter) * -24).toFixed(2)}px)`;
        };
      }
    }
  };

  V.registerFamily("family_04", "Data, Survivor & Financial Proof", TEMPLATES);
})(window);
