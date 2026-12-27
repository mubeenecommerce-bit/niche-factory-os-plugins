/* ============================================================================
 * Family 1: Archival & Cinematic Background Compositing (5 Templates)
 *  1. BG_SPOTLIGHT_RING_FOCUS
 *  2. BG_FAMOUS_ARCHIVE_PARALLAX
 *  3. ARCHIVAL_POLAROID_SLAM
 *  4. NEWSPAPER_CLIPPING_HIGHLIGHT
 *  5. EVIDENCE_BOARD_CONNECTOR
 * ============================================================================ */
(function (global) {
  "use strict";
  const V = global.V10;
  const { clamp, lerp, envelope, stagger, criticallyDampedSpring, esc, rescueBackdropHtml, cornersHtml } = V;

  const TEMPLATES = {
    /* ----------------------------------------------------------------------
     * 1. BG_SPOTLIGHT_RING_FOCUS
     * Dark radial optical vignette + rotating precision reticle spotlight ring
     * highlighting a specific subject coordinate over background visual.
     * ---------------------------------------------------------------------- */
    BG_SPOTLIGHT_RING_FOCUS: {
      default_mode: "overlay",
      default_duration_sec: 4.5,
      default_payload: {
        eyebrow: "FORENSIC VISUAL LOCK",
        title: "ANOMALY AT BULKHEAD SEAM",
        subtitle: "MAGNIFICATION 2.4X · FRAME 114",
        badge: "FOCUS LOCKED",
        focus_x: 1120,
        focus_y: 510,
        radius: 175,
        metric_label: "STRESS CONCENTRATION",
        metric_value: "412 MPA PEAK"
      },
      mount(stage, payload, ctx) {
        const fx = clamp(Number(payload.focus_x ?? 1120), 340, 1560);
        const fy = clamp(Number(payload.focus_y ?? 510), 250, 790);
        const rad = clamp(Number(payload.radius ?? 175), 90, 260);
        const cardLeft = fx > 960 ? 84 : 1240;

        // In full_rescue mode, render an atmospheric archival contact-plate schematic behind the spotlight
        const rescuePlate = ctx.mode === "full_rescue" ? `
          <svg class="bg-bleed" data-bleed="true" viewBox="0 0 1920 1080" width="1920" height="1080">
            <g opacity="0.34" stroke="rgba(148,163,184,0.35)" fill="none">
              <rect x="680" y="210" width="880" height="580" rx="10" stroke-width="2" stroke-dasharray="10 8"/>
              <line x1="680" y1="510" x2="1560" y2="510" stroke-width="1.5"/>
              <line x1="1120" y1="210" x2="1120" y2="790" stroke-width="1.5"/>
              <rect x="860" y="340" width="520" height="330" rx="8" fill="rgba(30,41,59,0.55)" stroke-width="2.5"/>
              <path d="M 880 510 L 1040 510 L 1085 482 L 1145 538 L 1190 510 L 1360 510" stroke="var(--accent)" stroke-width="3.5"/>
              <circle cx="${fx}" cy="${fy}" r="54" fill="rgba(255,255,255,0.04)" stroke="rgba(226,232,240,0.45)" stroke-width="2"/>
            </g>
          </svg>
        ` : "";

        const leaderEndX = fx > 960 ? cardLeft + 540 : cardLeft;
        const leaderMidX = fx > 960 ? fx - rad - 58 : fx + rad + 58;
        const ringEdgeX = fx > 960 ? fx - rad : fx + rad;

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          ${rescuePlate}
          <!-- Optical Radial Dimming Mask with Crisp Aperture Cutout -->
          <svg class="bg-bleed" data-bleed="true" viewBox="0 0 1920 1080" width="1920" height="1080" id="spMaskSvg">
            <defs>
              <radialGradient id="spVigGrad" cx="${(fx / 1920 * 100).toFixed(2)}%" cy="${(fy / 1080 * 100).toFixed(2)}%" r="58%">
                <stop offset="0%" stop-color="#040911" stop-opacity="0.00"/>
                <stop offset="22%" stop-color="#040911" stop-opacity="0.06"/>
                <stop offset="38%" stop-color="#040911" stop-opacity="0.62"/>
                <stop offset="100%" stop-color="#040911" stop-opacity="0.82"/>
              </radialGradient>
            </defs>
            <rect x="0" y="0" width="1920" height="1080" fill="url(#spVigGrad)"/>
          </svg>

          <!-- Precision Reticle Ring & Leader Line -->
          <svg class="bg-bleed" data-bleed="true" viewBox="0 0 1920 1080" width="1920" height="1080">
            <g id="spRingGroup" transform="translate(${fx}, ${fy})">
              <circle r="${rad + 26}" fill="none" stroke="rgba(248,250,252,0.22)" stroke-width="1.5" stroke-dasharray="4 10"/>
              <circle id="spOuterDash" r="${rad + 12}" fill="none" stroke="var(--accent)" stroke-width="2.5" stroke-dasharray="28 16" opacity="0.85"/>
              <circle r="${rad}" fill="none" stroke="var(--accent)" stroke-width="4.5"/>
              <circle id="spPulseRing" r="${rad}" fill="none" stroke="var(--accent)" stroke-width="2" opacity="0.4"/>
              <line x1="${-rad - 34}" y1="0" x2="${-rad + 14}" y2="0" stroke="var(--accent)" stroke-width="3"/>
              <line x1="${rad - 14}" y1="0" x2="${rad + 34}" y2="0" stroke="var(--accent)" stroke-width="3"/>
              <line x1="0" y1="${-rad - 34}" x2="0" y2="${-rad + 14}" stroke="var(--accent)" stroke-width="3"/>
              <line x1="0" y1="${rad - 14}" x2="0" y2="${rad + 34}" stroke="var(--accent)" stroke-width="3"/>
            </g>
            <polyline id="spLeader" points="${ringEdgeX},${fy} ${leaderMidX},${fy} ${leaderEndX},490"
              fill="none" stroke="var(--accent)" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"
              stroke-dasharray="600" stroke-dashoffset="600"/>
            <circle cx="${ringEdgeX}" cy="${fy}" r="6" fill="var(--accent)"/>
            <circle cx="${leaderEndX}" cy="490" r="6" fill="var(--accent)"/>
          </svg>

          <!-- Top-Left Safe Header -->
          <div class="safe-tl" data-safe="true" id="spHeader">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>

          <!-- Top-Right Safe Pill -->
          <div class="safe-tr" data-safe="true" id="spBadge">
            <div class="v10-pill-badge">
              <span class="v10-status-dot"></span>
              <span style="font-family:var(--font-mono);font-size:20px;font-weight:800;letter-spacing:0.12em;">${esc(payload.badge)}</span>
            </div>
          </div>

          <!-- Forensic Callout Card -->
          <div class="v10-glass-card" data-safe="true" id="spCard"
               style="position:absolute;left:${cardLeft}px;top:388px;width:540px;padding:28px 32px;border-left:5px solid var(--accent);">
            ${cornersHtml()}
            <div class="v10-eyebrow" style="font-size:14px;">${esc(payload.subtitle)}</div>
            <div class="v10-divider" style="margin:14px 0 18px;"></div>
            <div style="font-family:var(--font-mono);font-size:15px;color:var(--text-dim);letter-spacing:0.14em;">${esc(payload.metric_label)}</div>
            <div class="tabular" style="font-family:var(--font-heading);font-size:54px;font-weight:800;color:var(--text-main);margin-top:4px;letter-spacing:0.04em;">
              ${esc(payload.metric_value)}
            </div>
            <div class="tabular" style="margin-top:12px;font-family:var(--font-mono);font-size:16px;color:var(--accent);">
              SECTOR X:${fx} · Y:${fy} · APERTURE ${rad * 2}PX
            </div>
          </div>
        `;

        const maskSvg = stage.querySelector("#spMaskSvg");
        const ringGrp = stage.querySelector("#spRingGroup");
        const outerDash = stage.querySelector("#spOuterDash");
        const pulseRing = stage.querySelector("#spPulseRing");
        const leader = stage.querySelector("#spLeader");
        const hdr = stage.querySelector("#spHeader");
        const bdg = stage.querySelector("#spBadge");
        const card = stage.querySelector("#spCard");

        return function update(t, dur) {
          const e = envelope(t, dur, 0.45, 0.30);
          const sp = criticallyDampedSpring(t, 12.5);
          maskSvg.style.opacity = e.vis.toFixed(4);

          const scaleRing = lerp(1.38, 1.0, sp);
          ringGrp.setAttribute("transform", `translate(${fx}, ${fy}) scale(${scaleRing.toFixed(4)})`);
          ringGrp.style.opacity = e.vis.toFixed(4);
          outerDash.setAttribute("transform", `rotate(${(t * 22).toFixed(2)})`);

          const pulseCyc = (t % 1.6) / 1.6;
          pulseRing.setAttribute("r", (rad + pulseCyc * 44).toFixed(1));
          pulseRing.setAttribute("opacity", ((1 - pulseCyc) * 0.55 * e.vis).toFixed(3));

          const lp = stagger(t, 0.16, 0.42);
          leader.style.strokeDashoffset = (600 * (1 - lp)).toFixed(1);
          leader.style.opacity = e.vis.toFixed(4);

          const cp = stagger(t, 0.24, 0.44);
          card.style.opacity = (cp * (1 - e.exit)).toFixed(4);
          card.style.transform = `translateY(${((1 - cp) * 22 + e.ambientY).toFixed(2)}px)`;

          hdr.style.opacity = e.vis.toFixed(4);
          hdr.style.transform = `translateY(${((1 - e.enter) * -10).toFixed(2)}px)`;
          bdg.style.opacity = e.vis.toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 2. BG_FAMOUS_ARCHIVE_PARALLAX
     * Blurred slow-zooming archival microfilm backdrop + razor-sharp elevated
     * foreground archival evidence dossier card with counter-parallax drift.
     * ---------------------------------------------------------------------- */
    BG_FAMOUS_ARCHIVE_PARALLAX: {
      default_mode: "full_rescue",
      default_duration_sec: 5.0,
      default_payload: {
        archive_code: "NATIONAL ARCHIVE · RECORD GROUP 84",
        year_stamp: "NOVEMBER 1973",
        headline: "CONFIDENTIAL ENGINEERING MEMORANDUM",
        excerpt: "Internal pressure tests confirmed hull buckling twelve months prior to the maiden voyage.",
        highlight_phrase: "twelve months prior",
        curator_note: "DECLASSIFIED MICROFILM · PLATE 09-B",
        figure_caption: "FIG 4. BULKHEAD LONGITUDINAL SECTION"
      },
      mount(stage, payload, ctx) {
        const rawExcerpt = String(payload.excerpt || "");
        const hi = String(payload.highlight_phrase || "");
        let excerptHtml = esc(rawExcerpt);
        if (hi && rawExcerpt.toLowerCase().includes(hi.toLowerCase())) {
          const idx = rawExcerpt.toLowerCase().indexOf(hi.toLowerCase());
          const pre = esc(rawExcerpt.slice(0, idx));
          const mid = esc(rawExcerpt.slice(idx, idx + hi.length));
          const post = esc(rawExcerpt.slice(idx + hi.length));
          excerptHtml = `${pre}<span style="position:relative;display:inline-block;padding:0 6px;z-index:1;"><span id="apHiBar" style="position:absolute;inset:2px 0;background:rgba(217,119,6,0.34);border-bottom:3px solid var(--accent);transform-origin:left center;z-index:-1;"></span>${mid}</span>${post}`;
        }

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <!-- Plane 0: Soft-Blurred Slow-Drifting Archival Microfilm Backdrop -->
          <div class="bg-bleed" data-bleed="true" id="apBackPlane"
               style="opacity:${ctx.mode === 'overlay' ? '0.68' : '0.92'};filter:blur(4.5px);">
            <svg viewBox="0 0 1920 1080" width="1920" height="1080">
              <rect x="0" y="0" width="1920" height="1080" fill="rgba(9,15,24,0.76)"/>
              <!-- Simulated blurred archival broadsheet columns & technical plates -->
              <g opacity="0.26" fill="rgba(226,232,240,0.45)">
                <rect x="110" y="90" width="460" height="44" rx="4"/>
                <rect x="110" y="156" width="420" height="14" rx="3"/>
                <rect x="110" y="184" width="450" height="14" rx="3"/>
                <rect x="110" y="212" width="390" height="14" rx="3"/>
                <rect x="110" y="260" width="450" height="290" rx="6" fill="none" stroke="rgba(226,232,240,0.5)" stroke-width="3"/>
                <line x1="110" y1="260" x2="560" y2="550" stroke="rgba(226,232,240,0.3)" stroke-width="2"/>
                <rect x="1340" y="130" width="460" height="320" rx="6" fill="none" stroke="rgba(226,232,240,0.45)" stroke-width="3"/>
                <circle cx="1570" cy="290" r="98" fill="none" stroke="rgba(226,232,240,0.4)" stroke-width="3"/>
                <rect x="1340" y="485" width="440" height="16" rx="3"/>
                <rect x="1340" y="516" width="410" height="16" rx="3"/>
                <rect x="1340" y="547" width="455" height="16" rx="3"/>
                <rect x="1340" y="578" width="360" height="16" rx="3"/>
              </g>
            </svg>
          </div>
          <div class="bg-bleed" data-bleed="true" style="background:radial-gradient(ellipse at 50% 50%, rgba(5,10,18,0.22) 0%, rgba(5,10,18,0.78) 100%);"></div>

          <!-- Top-Left & Top-Right Archival Identifiers -->
          <div class="safe-tl" data-safe="true" id="apTopLeft">
            <div class="v10-eyebrow">${esc(payload.archive_code)}</div>
          </div>
          <div class="safe-tr" data-safe="true" id="apTopRight">
            <div class="v10-pill-badge">
              <span class="v10-status-dot"></span>
              <span class="tabular" style="font-family:var(--font-mono);font-size:19px;font-weight:800;letter-spacing:0.12em;">${esc(payload.year_stamp)}</span>
            </div>
          </div>

          <!-- Plane 1: Sharp Foreground Evidence Card -->
          <div data-safe="true" id="apForeCard"
               style="position:absolute;left:180px;top:156px;width:1560px;height:730px;background:#F4EFE4;color:#1C1917;border:2px solid #D6CFC0;border-radius:10px;box-shadow:0 36px 90px rgba(0,0,0,0.72);display:flex;overflow:hidden;">
            <!-- Left Technical Engraving Plate -->
            <div style="width:600px;background:#141E2B;padding:34px;display:flex;flex-direction:column;justify-content:space-between;border-right:4px solid var(--accent);">
              <div style="font-family:var(--font-mono);font-size:15px;letter-spacing:0.16em;color:var(--accent);font-weight:700;">
                EXHIBIT PLATE // ARCHIVAL SCAN
              </div>
              <svg viewBox="0 0 520 440" width="100%" height="440">
                <rect x="16" y="20" width="488" height="400" rx="6" fill="#0B131E" stroke="rgba(148,163,184,0.34)" stroke-width="2"/>
                <g stroke="rgba(148,163,184,0.14)" stroke-width="1">
                  <line x1="16" y1="120" x2="504" y2="120"/><line x1="16" y1="220" x2="504" y2="220"/><line x1="16" y1="320" x2="504" y2="320"/>
                  <line x1="138" y1="20" x2="138" y2="420"/><line x1="260" y1="20" x2="260" y2="420"/><line x1="382" y1="20" x2="382" y2="420"/>
                </g>
                <!-- Clean Architectural Cross-Section Engraving -->
                <path d="M 68 290 L 116 170 L 412 170 L 456 290 Z" fill="rgba(217,119,6,0.10)" stroke="#E2E8F0" stroke-width="3"/>
                <line x1="185" y1="170" x2="185" y2="290" stroke="#94A3B8" stroke-width="2.5" stroke-dasharray="6 5"/>
                <line x1="265" y1="170" x2="265" y2="290" stroke="var(--accent)" stroke-width="3.5"/>
                <line x1="345" y1="170" x2="345" y2="290" stroke="#94A3B8" stroke-width="2.5" stroke-dasharray="6 5"/>
                <circle cx="265" cy="230" r="34" fill="none" stroke="var(--accent)" stroke-width="3" stroke-dasharray="10 6"/>
                <circle cx="265" cy="230" r="7" fill="var(--accent)"/>
                <line x1="68" y1="346" x2="456" y2="346" stroke="var(--accent)" stroke-width="2"/>
                <text x="260" y="378" text-anchor="middle" fill="#CBD5E1" font-family="Consolas, monospace" font-size="16" letter-spacing="2">SECTION A-A · SCALE 1:48</text>
              </svg>
              <div style="font-family:var(--font-mono);font-size:15px;color:#CBD5E1;letter-spacing:0.10em;">
                ${esc(payload.figure_caption)}
              </div>
            </div>

            <!-- Right Document Excerpt Column -->
            <div style="flex:1;padding:54px 62px;display:flex;flex-direction:column;justify-content:space-between;position:relative;">
              <div>
                <div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #D6CFC0;padding-bottom:16px;">
                  <span style="font-family:var(--font-mono);font-size:16px;font-weight:800;letter-spacing:0.16em;color:#57534E;">PRIMARY SOURCE DOSSIER</span>
                  <span style="font-family:var(--font-mono);font-size:15px;font-weight:800;padding:4px 12px;border:2px solid #991B1B;color:#991B1B;letter-spacing:0.14em;">VERIFIED ARCHIVE</span>
                </div>
                <div style="font-family:var(--font-heading);font-size:52px;font-weight:800;color:#1C1917;letter-spacing:0.03em;line-height:1.05;margin-top:28px;">
                  ${esc(payload.headline)}
                </div>
                <div style="font-family:var(--font-serif);font-size:34px;line-height:1.52;color:#292524;margin-top:28px;font-weight:600;">
                  &ldquo;${excerptHtml}&rdquo;
                </div>
              </div>
              <div style="border-top:1.5px solid #D6CFC0;padding-top:18px;display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:16px;color:#57534E;letter-spacing:0.10em;">
                <span>${esc(payload.curator_note)}</span>
                <span class="tabular">FOLIO ${esc(payload.year_stamp)}</span>
              </div>
            </div>
          </div>
        `;

        const backPlane = stage.querySelector("#apBackPlane");
        const foreCard = stage.querySelector("#apForeCard");
        const hiBar = stage.querySelector("#apHiBar");
        const tl = stage.querySelector("#apTopLeft");
        const tr = stage.querySelector("#apTopRight");

        return function update(t, dur) {
          const e = envelope(t, dur, 0.50, 0.34);
          // Opposing 2.5D parallax: background zooms out 1.09 -> 1.02 while foreground card pushes in 0.97 -> 1.01
          const bgScale = lerp(1.09, 1.02, e.prog);
          const bgX = lerp(-18, 14, e.prog);
          backPlane.style.transform = `translate3d(${bgX.toFixed(2)}px, 0px, 0px) scale(${bgScale.toFixed(4)})`;

          const fgEnter = criticallyDampedSpring(t, 11.5);
          const fgScale = lerp(0.95, 1.0, fgEnter) * lerp(1.0, 1.014, e.prog);
          foreCard.style.opacity = e.vis.toFixed(4);
          foreCard.style.transform = `translate3d(0px, ${((1 - fgEnter) * 28 + e.ambientY).toFixed(2)}px, 0px) scale(${fgScale.toFixed(4)})`;

          if (hiBar) {
            const hp = stagger(t, 0.52, 0.78);
            hiBar.style.transform = `scaleX(${hp.toFixed(4)})`;
          }
          tl.style.opacity = e.vis.toFixed(4);
          tr.style.opacity = e.vis.toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 3. ARCHIVAL_POLAROID_SLAM
     * Tactile aged photographic plate with mounting tape slamming smoothly
     * onto screen with critically damped settle.
     * ---------------------------------------------------------------------- */
    ARCHIVAL_POLAROID_SLAM: {
      default_mode: "overlay",
      default_duration_sec: 4.2,
      default_payload: {
        caption: "PROTOTYPE CHASSIS #004",
        date_stamp: "COVENTRY · 1979",
        catalog_id: "EXHIBIT A-19",
        sub_note: "FINAL SURVIVING FACTORY TEST MULE"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div data-safe="true" id="polCard"
               style="position:absolute;left:600px;top:178px;width:720px;background:#EFE8D8;padding:28px 28px 38px 28px;border:2px solid #CFC4AE;border-radius:4px;box-shadow:0 34px 80px rgba(0,0,0,0.68);">
            <!-- Translucent Archival Mounting Tape -->
            <div style="position:absolute;top:-12px;left:265px;width:190px;height:30px;background:rgba(234,218,179,0.78);border:1px solid rgba(180,160,120,0.5);transform:rotate(-2deg);"></div>

            <div style="width:100%;height:415px;background:linear-gradient(145deg,#182230 0%,#293548 52%,#0F172A 100%);border:2px solid rgba(28,25,23,0.28);position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center;">
              <svg viewBox="0 0 660 440" width="100%" height="100%">
                <g stroke="rgba(226,232,240,0.20)" stroke-width="1.5" fill="none">
                  <rect x="34" y="34" width="592" height="372"/>
                  <line x1="34" y1="310" x2="626" y2="310"/>
                </g>
                <!-- Stylized Silhouette Artifact / Chassis Illustration -->
                <path d="M 118 292 L 165 232 L 265 198 L 435 198 L 538 242 L 562 292 Z" fill="rgba(217,119,6,0.18)" stroke="#E2E8F0" stroke-width="3.5"/>
                <circle cx="205" cy="296" r="38" fill="#0F172A" stroke="var(--accent)" stroke-width="4"/>
                <circle cx="468" cy="296" r="38" fill="#0F172A" stroke="var(--accent)" stroke-width="4"/>
                <text x="56" y="72" fill="var(--accent)" font-family="Consolas, monospace" font-size="18" font-weight="700" letter-spacing="3">${esc(payload.catalog_id)}</text>
              </svg>
            </div>

            <div style="margin-top:24px;display:flex;justify-content:space-between;align-items:baseline;">
              <div style="font-family:var(--font-heading);font-size:44px;font-weight:800;color:#1C1917;letter-spacing:0.04em;">${esc(payload.caption)}</div>
              <div class="tabular" style="font-family:var(--font-mono);font-size:21px;font-weight:800;color:#991B1B;letter-spacing:0.08em;">${esc(payload.date_stamp)}</div>
            </div>
            <div style="margin-top:6px;font-family:var(--font-mono);font-size:16px;color:#57534E;letter-spacing:0.12em;">
              ${esc(payload.sub_note)}
            </div>
          </div>
        `;
        const card = stage.querySelector("#polCard");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.34, 0.28);
          const sp = criticallyDampedSpring(t, 15.0);
          const sc = lerp(1.14, 1.0, sp) * lerp(1.0, 1.018, e.prog);
          const rot = lerp(-4.5, -1.6, sp);
          card.style.opacity = e.vis.toFixed(4);
          card.style.transform = `rotate(${rot.toFixed(2)}deg) scale(${sc.toFixed(4)})`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 4. NEWSPAPER_CLIPPING_HIGHLIGHT
     * Broadsheet masthead + multi-column archival press clipping with animated
     * editorial marker sweep across key evidence sentence.
     * ---------------------------------------------------------------------- */
    NEWSPAPER_CLIPPING_HIGHLIGHT: {
      default_mode: "overlay",
      default_duration_sec: 4.8,
      default_payload: {
        publication: "THE MARITIME CHRONICLE",
        issue_date: "OCTOBER 14, 1968 · MORNING EDITION",
        headline: "FLEET ADMIRALTY HALTS DEEP-WATER TRIALS",
        lead_quote: " Naval inspectors discovered hairline fractures across three primary pressure rings after just forty hours at depth.",
        highlight_text: "hairline fractures across three primary pressure rings",
        column_ref: "SECTION A · PAGE 1 · COL 3"
      },
      mount(stage, payload, ctx) {
        const quote = String(payload.lead_quote || "").trim();
        const hi = String(payload.highlight_text || "").trim();
        let qHtml = esc(quote);
        if (hi && quote.toLowerCase().includes(hi.toLowerCase())) {
          const i = quote.toLowerCase().indexOf(hi.toLowerCase());
          qHtml = `${esc(quote.slice(0, i))}<span style="position:relative;display:inline;z-index:1;"><span id="npMark" style="position:absolute;left:-3px;right:-3px;top:1px;bottom:1px;background:rgba(250,204,21,0.72);transform-origin:left center;z-index:-1;"></span>${esc(quote.slice(i, i + hi.length))}</span>${esc(quote.slice(i + hi.length))}`;
        }

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="bg-bleed" data-bleed="true" style="background:rgba(4,9,16,0.42);" id="npScrim"></div>
          <div data-safe="true" id="npBox"
               style="position:absolute;left:320px;top:164px;width:1280px;background:#F5F0E4;color:#18181B;padding:48px 64px;border:2px solid #C7BFA8;border-radius:6px;box-shadow:0 34px 85px rgba(0,0,0,0.70);">
            <div style="text-align:center;border-bottom:4px double #27272A;padding-bottom:16px;">
              <div style="font-family:var(--font-serif);font-size:42px;font-weight:900;letter-spacing:0.14em;color:#18181B;">${esc(payload.publication)}</div>
              <div style="margin-top:8px;display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:15px;font-weight:700;color:#52525B;letter-spacing:0.14em;">
                <span>${esc(payload.issue_date)}</span>
                <span>${esc(payload.column_ref)}</span>
              </div>
            </div>
            <div style="font-family:var(--font-heading);font-size:64px;font-weight:900;line-height:1.02;letter-spacing:0.02em;color:#111827;margin-top:26px;text-transform:uppercase;">
              ${esc(payload.headline)}
            </div>
            <div style="margin-top:24px;display:grid;grid-template-columns:2fr 1fr;gap:36px;align-items:start;">
              <div style="font-family:var(--font-serif);font-size:31px;line-height:1.5;color:#1F2937;font-weight:600;">
                ${qHtml}
              </div>
              <div style="border-left:2px solid #D4CCB8;padding-left:24px;font-family:var(--font-serif);font-size:17px;line-height:1.55;color:#52525B;">
                Official dispatch archived in naval registry logs. Cross-examined during the subsequent parliamentary inquiry into hull alloy procurement standards.
              </div>
            </div>
          </div>
        `;
        const scrim = stage.querySelector("#npScrim");
        const box = stage.querySelector("#npBox");
        const mark = stage.querySelector("#npMark");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.45, 0.30);
          scrim.style.opacity = e.vis.toFixed(4);
          box.style.opacity = e.vis.toFixed(4);
          box.style.transform = `translateY(${((1 - e.enter) * 32 + e.ambientY).toFixed(2)}px) rotate(-0.9deg) scale(${e.ambientScale.toFixed(4)})`;
          if (mark) {
            const mp = stagger(t, 0.48, 0.85);
            mark.style.transform = `scaleX(${mp.toFixed(4)})`;
          }
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 5. EVIDENCE_BOARD_CONNECTOR
     * Investigative 3-node forensic dossier board with animated crimson/accent
     * vector link threads connecting cause -> decision -> outcome.
     * ---------------------------------------------------------------------- */
    EVIDENCE_BOARD_CONNECTOR: {
      default_mode: "full_rescue",
      default_duration_sec: 5.2,
      default_payload: {
        board_title: "CAUSAL CHAIN INVESTIGATION",
        case_id: "CASE FILE #77-C",
        node_1_tag: "ORIGIN · 1981",
        node_1_title: "COST-CUTTING ALLOY",
        node_1_sub: "SAVED $14 PER ENGINE BLOCK",
        node_2_tag: "ESCALATION · 1984",
        node_2_title: "THERMAL WARPING",
        node_2_sub: "42,000 MILE GASKET BREACH",
        node_3_tag: "OUTCOME · 1989",
        node_3_title: "FLEET RECALL COLLAPSE",
        node_3_sub: "98.4% SCRAPPED WITHIN DECADE"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tl" data-safe="true" id="ebHdr">
            <div class="v10-eyebrow">${esc(payload.case_id)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.board_title)}</div>
          </div>

          <svg class="bg-bleed" data-bleed="true" viewBox="0 0 1920 1080" width="1920" height="1080">
            <path id="ebLink1" d="M 556 540 C 660 540, 660 390, 728 390" fill="none" stroke="var(--accent)" stroke-width="5" stroke-dasharray="360" stroke-dashoffset="360"/>
            <path id="ebLink2" d="M 1192 390 C 1270 390, 1270 620, 1364 620" fill="none" stroke="#DC2626" stroke-width="5" stroke-dasharray="420" stroke-dashoffset="420"/>
          </svg>

          <!-- Node 1 -->
          <div class="v10-glass-card" data-safe="true" id="ebN1"
               style="position:absolute;left:92px;top:410px;width:464px;padding:28px 30px;border-top:5px solid var(--accent);">
            <div class="v10-eyebrow" style="font-size:14px;">${esc(payload.node_1_tag)}</div>
            <div class="v10-h2" style="margin-top:10px;">${esc(payload.node_1_title)}</div>
            <div class="v10-meta" style="margin-top:12px;font-size:16px;">${esc(payload.node_1_sub)}</div>
          </div>

          <!-- Node 2 -->
          <div class="v10-glass-card" data-safe="true" id="ebN2"
               style="position:absolute;left:728px;top:260px;width:464px;padding:28px 30px;border-top:5px solid var(--accent);">
            <div class="v10-eyebrow" style="font-size:14px;">${esc(payload.node_2_tag)}</div>
            <div class="v10-h2" style="margin-top:10px;">${esc(payload.node_2_title)}</div>
            <div class="v10-meta" style="margin-top:12px;font-size:16px;">${esc(payload.node_2_sub)}</div>
          </div>

          <!-- Node 3 -->
          <div class="v10-glass-card" data-safe="true" id="ebN3"
               style="position:absolute;left:1364px;top:490px;width:464px;padding:28px 30px;border-top:5px solid #DC2626;">
            <div class="v10-eyebrow" style="font-size:14px;color:#FCA5A5;">${esc(payload.node_3_tag)}</div>
            <div class="v10-h2" style="margin-top:10px;">${esc(payload.node_3_title)}</div>
            <div class="v10-meta" style="margin-top:12px;font-size:16px;color:#FECACA;">${esc(payload.node_3_sub)}</div>
          </div>
        `;
        const n1 = stage.querySelector("#ebN1");
        const n2 = stage.querySelector("#ebN2");
        const n3 = stage.querySelector("#ebN3");
        const l1 = stage.querySelector("#ebLink1");
        const l2 = stage.querySelector("#ebLink2");
        const hdr = stage.querySelector("#ebHdr");

        return function update(t, dur) {
          const e = envelope(t, dur, 0.40, 0.30);
          hdr.style.opacity = e.vis.toFixed(4);
          const p1 = stagger(t, 0.05, 0.38);
          const pL1 = stagger(t, 0.32, 0.38);
          const p2 = stagger(t, 0.50, 0.38);
          const pL2 = stagger(t, 0.78, 0.40);
          const p3 = stagger(t, 0.98, 0.40);

          n1.style.opacity = (p1 * (1 - e.exit)).toFixed(4);
          n1.style.transform = `translateY(${((1 - p1) * 24).toFixed(2)}px)`;
          l1.style.strokeDashoffset = (360 * (1 - pL1)).toFixed(1);
          l1.style.opacity = (1 - e.exit).toFixed(4);

          n2.style.opacity = (p2 * (1 - e.exit)).toFixed(4);
          n2.style.transform = `translateY(${((1 - p2) * 24).toFixed(2)}px)`;
          l2.style.strokeDashoffset = (420 * (1 - pL2)).toFixed(1);
          l2.style.opacity = (1 - e.exit).toFixed(4);

          n3.style.opacity = (p3 * (1 - e.exit)).toFixed(4);
          n3.style.transform = `translateY(${((1 - p3) * 24).toFixed(2)}px)`;
        };
      }
    }
  };

  V.registerFamily("family_01", "Archival & Cinematic Background Compositing", TEMPLATES);
})(window);
