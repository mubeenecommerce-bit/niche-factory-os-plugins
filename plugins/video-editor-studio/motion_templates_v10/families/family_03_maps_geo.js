/* ============================================================================
 * Family 3: Maps, Routes & Geopolitical Motion (5 Templates)
 * 13. VOX_TACTICAL_MAP_ROUTE
 * 14. TRANSATLANTIC_EXPORT_ARC
 * 15. NAUTICAL_SONAR_RADAR_SWEEP
 * 16. TERRITORY_HIGHLIGHT_ZOOM
 * 17. VERTICAL_DEPTH_ALTITUDE_RAIL
 * ============================================================================ */
(function (global) {
  "use strict";
  const V = global.V10;
  const { clamp, lerp, envelope, stagger, esc, fmtNum, rescueBackdropHtml, cornersHtml } = V;

  const TEMPLATES = {
    /* ----------------------------------------------------------------------
     * 13. VOX_TACTICAL_MAP_ROUTE
     * Vox / documentary tactical chart with topographic contour bands, lat/lon
     * graticule, animated dashed route trajectory, lead vector marker, and
     * clean waypoint briefing cards.
     * ---------------------------------------------------------------------- */
    VOX_TACTICAL_MAP_ROUTE: {
      default_mode: "full_rescue",
      default_duration_sec: 5.0,
      default_payload: {
        eyebrow: "TACTICAL ROUTE RECONSTRUCTION",
        title: "NORTH ATLANTIC INTERCEPT CORRIDOR",
        origin_name: "SCAPA FLOW",
        origin_coords: "58.90° N · 03.10° W",
        waypoint_name: "DENMARK STRAIT",
        target_name: "CONVOY SECTOR 4",
        target_coords: "48.20° N · 29.40° W",
        distance_nm: 1420,
        bearing_label: "BEARING 238° SW"
      },
      mount(stage, payload, ctx) {
        const distNm = Number(payload.distance_nm ?? 1420);
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tl" data-safe="true" id="vxHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>

          <div class="safe-tr" data-safe="true" id="vxPill">
            <div class="v10-pill-badge">
              <span class="v10-status-dot"></span>
              <span class="tabular" id="vxDistBadge" style="font-family:var(--font-mono);font-size:19px;font-weight:800;">0 / ${fmtNum(distNm)} NM</span>
            </div>
          </div>

          <!-- Tactical Map Frame (Strictly inside safe zone: left 80, right 80, top 218, bottom 92) -->
          <div class="v10-glass-card" data-safe="true" id="vxMapFrame"
               style="position:absolute;left:80px;right:80px;top:218px;bottom:92px;overflow:hidden;border:2px solid rgba(148,163,184,0.32);">
            ${cornersHtml()}
            <svg viewBox="0 0 1760 790" width="100%" height="100%">
              <rect x="0" y="0" width="1760" height="790" fill="#07131F"/>

              <!-- Lat/Lon Graticule Grid -->
              <g stroke="rgba(148,163,184,0.12)" stroke-width="1.2">
                <line x1="290" y1="0" x2="290" y2="790"/><line x1="580" y1="0" x2="580" y2="790"/>
                <line x1="880" y1="0" x2="880" y2="790"/><line x1="1170" y1="0" x2="1170" y2="790"/><line x1="1460" y1="0" x2="1460" y2="790"/>
                <line x1="0" y1="195" x2="1760" y2="195"/><line x1="0" y1="395" x2="1760" y2="395"/><line x1="0" y1="595" x2="1760" y2="595"/>
              </g>

              <!-- Stylized Landmass & Bathymetric Topographic Contours -->
              <path d="M 1180 0 L 1760 0 L 1760 350 L 1560 330 L 1435 268 L 1355 292 L 1280 210 L 1215 110 Z"
                    fill="#132336" stroke="rgba(148,163,184,0.32)" stroke-width="2"/>
              <path d="M 620 40 L 845 25 L 915 118 L 835 198 L 690 185 L 605 112 Z"
                    fill="#132336" stroke="rgba(148,163,184,0.32)" stroke-width="2"/>
              <path d="M 0 110 L 290 60 L 385 180 L 265 340 L 140 420 L 0 450 Z"
                    fill="#132336" stroke="rgba(148,163,184,0.32)" stroke-width="2"/>

              <!-- Bathymetric Contour Rings -->
              <ellipse cx="900" cy="445" rx="520" ry="230" fill="none" stroke="rgba(148,163,184,0.12)" stroke-width="1.5" stroke-dasharray="10 8"/>
              <ellipse cx="900" cy="445" rx="340" ry="145" fill="none" stroke="rgba(148,163,184,0.15)" stroke-width="1.5" stroke-dasharray="6 8"/>

              <!-- Ghost Planned Trajectory -->
              <path d="M 1340 210 C 1110 155, 865 245, 785 315 C 660 425, 535 525, 390 565"
                    fill="none" stroke="rgba(248,250,252,0.15)" stroke-width="4" stroke-dasharray="12 12"/>

              <!-- Active Animated Dashed Route Trajectory -->
              <defs>
                <clipPath id="vxRouteClip">
                  <rect id="vxClipRect" x="350" y="0" width="1050" height="790"/>
                </clipPath>
              </defs>
              <path id="vxRouteLine" pathLength="1000"
                    d="M 1340 210 C 1110 155, 865 245, 785 315 C 660 425, 535 525, 390 565"
                    fill="none" stroke="var(--accent)" stroke-width="4" stroke-linecap="round" opacity="0.35"
                    stroke-dasharray="1000" stroke-dashoffset="1000"/>
              <path clip-path="url(#vxRouteClip)"
                    d="M 1340 210 C 1110 155, 865 245, 785 315 C 660 425, 535 525, 390 565"
                    fill="none" stroke="var(--accent)" stroke-width="6.5" stroke-linecap="round"
                    stroke-dasharray="22 14"/>

              <!-- Origin Beacon (Right-North) -->
              <g transform="translate(1340, 210)">
                <circle r="24" fill="rgba(217,119,6,0.18)" stroke="var(--accent)" stroke-width="2"/>
                <circle r="9" fill="var(--accent)" stroke="#F8FAFC" stroke-width="3"/>
                <rect x="-150" y="22" width="300" height="62" rx="8" fill="rgba(9,17,28,0.92)" stroke="rgba(148,163,184,0.35)" stroke-width="1.5"/>
                <text x="0" y="48" text-anchor="middle" fill="#F8FAFC" font-family="Consolas, monospace" font-size="18" font-weight="800">${esc(payload.origin_name)}</text>
                <text x="0" y="70" text-anchor="middle" fill="var(--accent)" font-family="Consolas, monospace" font-size="14">${esc(payload.origin_coords)}</text>
              </g>

              <!-- Midpoint Waypoint Marker -->
              <g id="vxMidNode" transform="translate(785, 315)" opacity="0">
                <circle r="8" fill="#F8FAFC" stroke="var(--accent)" stroke-width="3"/>
                <rect x="-125" y="-62" width="250" height="42" rx="6" fill="rgba(9,17,28,0.92)" stroke="var(--accent)" stroke-width="1.5"/>
                <text x="0" y="-35" text-anchor="middle" fill="#F8FAFC" font-family="Consolas, monospace" font-size="16" font-weight="700">${esc(payload.waypoint_name)}</text>
              </g>

              <!-- Target Intercept Beacon (Left-South) -->
              <g id="vxTargetNode" transform="translate(390, 565)">
                <circle id="vxTargetPulse" r="34" fill="rgba(220,38,38,0.18)" stroke="#DC2626" stroke-width="2.5"/>
                <circle r="11" fill="#DC2626" stroke="#F8FAFC" stroke-width="3"/>
                <rect x="-165" y="24" width="330" height="64" rx="8" fill="rgba(9,17,28,0.94)" stroke="#DC2626" stroke-width="2"/>
                <text x="0" y="50" text-anchor="middle" fill="#F8FAFC" font-family="Consolas, monospace" font-size="18" font-weight="800">${esc(payload.target_name)}</text>
                <text x="0" y="72" text-anchor="middle" fill="#FCA5A5" font-family="Consolas, monospace" font-size="14">${esc(payload.target_coords)}</text>
              </g>

              <!-- Map Scale Bar & Compass Rose inside bottom-right of map -->
              <g transform="translate(1410, 718)">
                <line x1="0" y1="16" x2="260" y2="16" stroke="#CBD5E1" stroke-width="3"/>
                <line x1="0" y1="6" x2="0" y2="26" stroke="#CBD5E1" stroke-width="3"/>
                <line x1="130" y1="9" x2="130" y2="23" stroke="#CBD5E1" stroke-width="2"/>
                <line x1="260" y1="6" x2="260" y2="26" stroke="#CBD5E1" stroke-width="3"/>
                <text x="0" y="0" fill="#94A3B8" font-family="Consolas, monospace" font-size="14">0</text>
                <text x="130" y="0" text-anchor="middle" fill="#94A3B8" font-family="Consolas, monospace" font-size="14">250 NM</text>
                <text x="260" y="0" text-anchor="end" fill="#94A3B8" font-family="Consolas, monospace" font-size="14">500 NM</text>
              </g>
              <text x="42" y="738" fill="var(--accent)" font-family="Consolas, monospace" font-size="17" font-weight="700" letter-spacing="2">${esc(payload.bearing_label)} · TACTICAL GRID 15°</text>
            </svg>
          </div>
        `;

        const routeLine = stage.querySelector("#vxRouteLine");
        const clipRect = stage.querySelector("#vxClipRect");
        const midNode = stage.querySelector("#vxMidNode");
        const targetPulse = stage.querySelector("#vxTargetPulse");
        const distBadge = stage.querySelector("#vxDistBadge");
        const mapFrame = stage.querySelector("#vxMapFrame");
        const hdr = stage.querySelector("#vxHdr");
        const pill = stage.querySelector("#vxPill");

        return function update(t, dur) {
          const e = envelope(t, dur, 0.42, 0.30);
          const rp = V.easeOutCinema(clamp((t - 0.12) / (dur * 0.66), 0, 1));
          routeLine.style.strokeDashoffset = (1000 * (1 - rp)).toFixed(1);
          const w = 1020 * rp;
          clipRect.setAttribute("x", (1360 - w).toFixed(1));
          clipRect.setAttribute("width", w.toFixed(1));
          midNode.setAttribute("opacity", stagger(t, dur * 0.28, 0.35).toFixed(3));
          targetPulse.setAttribute("r", (30 + Math.sin(t * 6.5) * 9).toFixed(1));
          distBadge.textContent = `${fmtNum(Math.round(distNm * rp))} / ${fmtNum(distNm)} NM`;

          hdr.style.opacity = e.vis.toFixed(4);
          pill.style.opacity = e.vis.toFixed(4);
          mapFrame.style.opacity = e.vis.toFixed(4);
          mapFrame.style.transform = `scale(${lerp(0.985, 1.0, e.enter).toFixed(4)})`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 14. TRANSATLANTIC_EXPORT_ARC
     * Multi-hub global trade / industrial export arc map (Detroit <-> Coventry <-> Stuttgart).
     * ---------------------------------------------------------------------- */
    TRANSATLANTIC_EXPORT_ARC: {
      default_mode: "full_rescue",
      default_duration_sec: 4.8,
      default_payload: {
        eyebrow: "GLOBAL INDUSTRIAL SUPPLY CORRIDOR",
        title: "TRANS-ATLANTIC PRODUCTION & EXPORT FLOW",
        hub_1: "DETROIT",
        hub_2: "COVENTRY",
        hub_3: "STUTTGART",
        volume_badge: "184,000 UNITS EXPORTED"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tl" data-safe="true" id="taHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>
          <div class="safe-tr" data-safe="true" id="taPill">
            <div class="v10-pill-badge">
              <span class="v10-status-dot"></span>
              <span class="tabular" style="font-family:var(--font-mono);font-size:18px;font-weight:800;">${esc(payload.volume_badge)}</span>
            </div>
          </div>

          <div class="v10-glass-card" data-safe="true" id="taCard"
               style="position:absolute;left:88px;right:88px;top:210px;bottom:96px;overflow:hidden;">
            ${cornersHtml()}
            <svg viewBox="0 0 1744 774" width="100%" height="100%">
              <rect width="1744" height="774" fill="#081421"/>
              <!-- Subtle Latitude Arcs -->
              <path d="M 60 220 Q 872 150 1684 220" fill="none" stroke="rgba(148,163,184,0.14)" stroke-width="1.5"/>
              <path d="M 60 420 Q 872 350 1684 420" fill="none" stroke="rgba(148,163,184,0.14)" stroke-width="1.5"/>
              <path d="M 60 620 Q 872 550 1684 620" fill="none" stroke="rgba(148,163,184,0.14)" stroke-width="1.5"/>

              <!-- Continental Silhouettes -->
              <path d="M 120 190 L 520 160 L 590 320 L 455 470 L 340 530 L 210 410 Z" fill="#13253A" stroke="rgba(148,163,184,0.28)" stroke-width="2"/>
              <path d="M 980 150 L 1480 135 L 1560 365 L 1320 450 L 1060 390 L 970 260 Z" fill="#13253A" stroke="rgba(148,163,184,0.28)" stroke-width="2"/>

              <!-- Great-Circle Export Arcs -->
              <path id="taArc1" pathLength="1000" d="M 430 340 Q 750 85 1075 275" fill="none" stroke="var(--accent)" stroke-width="6" stroke-dasharray="1000" stroke-dashoffset="1000"/>
              <path id="taArc2" pathLength="1000" d="M 1075 275 Q 1190 215 1290 325" fill="none" stroke="#38BDF8" stroke-width="5" stroke-dasharray="1000" stroke-dashoffset="1000"/>

              <!-- Hub Beacons -->
              <g transform="translate(430, 340)">
                <circle r="11" fill="var(--accent)" stroke="#FFF" stroke-width="3"/>
                <text y="38" text-anchor="middle" fill="#F8FAFC" font-family="Consolas, monospace" font-size="22" font-weight="800">${esc(payload.hub_1)}</text>
              </g>
              <g transform="translate(1075, 275)">
                <circle r="11" fill="var(--accent)" stroke="#FFF" stroke-width="3"/>
                <text y="-22" text-anchor="middle" fill="#F8FAFC" font-family="Consolas, monospace" font-size="22" font-weight="800">${esc(payload.hub_2)}</text>
              </g>
              <g transform="translate(1290, 325)">
                <circle r="11" fill="#38BDF8" stroke="#FFF" stroke-width="3"/>
                <text y="38" text-anchor="middle" fill="#F8FAFC" font-family="Consolas, monospace" font-size="22" font-weight="800">${esc(payload.hub_3)}</text>
              </g>
            </svg>
          </div>
        `;
        const a1 = stage.querySelector("#taArc1");
        const a2 = stage.querySelector("#taArc2");
        const card = stage.querySelector("#taCard");
        const hdr = stage.querySelector("#taHdr");
        const pill = stage.querySelector("#taPill");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.40, 0.30);
          a1.style.strokeDashoffset = (1000 * (1 - stagger(t, 0.15, 1.35))).toFixed(1);
          a2.style.strokeDashoffset = (1000 * (1 - stagger(t, 1.25, 0.95))).toFixed(1);
          hdr.style.opacity = e.vis.toFixed(4);
          pill.style.opacity = e.vis.toFixed(4);
          card.style.opacity = e.vis.toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 15. NAUTICAL_SONAR_RADAR_SWEEP
     * 360-degree rotating polar radar/sonar sweep with concentric range rings
     * and detected contact echo blips.
     * ---------------------------------------------------------------------- */
    NAUTICAL_SONAR_RADAR_SWEEP: {
      default_mode: "full_rescue",
      default_duration_sec: 5.0,
      default_payload: {
        eyebrow: "ACOUSTIC SONAR CONTACT PLOT",
        title: "SUBSURFACE ECHO DETECTION",
        contact_id: "CONTACT SIERRA-04",
        range_val: "RANGE: 3,400 YDS",
        bearing_val: "BEARING: 062° RELATIVE",
        depth_val: "EST. DEPTH: 280 M"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tl" data-safe="true" id="snHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>

          <svg class="bg-bleed" data-bleed="true" viewBox="0 0 1920 1080" width="1920" height="1080">
            <defs>
              <linearGradient id="snWedge" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0%" stop-color="var(--accent)" stop-opacity="0.42"/>
                <stop offset="100%" stop-color="var(--accent)" stop-opacity="0.0"/>
              </linearGradient>
            </defs>
            <g transform="translate(1140, 565)">
              <circle r="350" fill="rgba(6,16,28,0.92)" stroke="var(--accent)" stroke-width="3.5"/>
              <circle r="262" fill="none" stroke="rgba(148,163,184,0.24)" stroke-width="1.5"/>
              <circle r="175" fill="none" stroke="rgba(148,163,184,0.24)" stroke-width="1.5"/>
              <circle r="88" fill="none" stroke="rgba(148,163,184,0.24)" stroke-width="1.5"/>
              <line x1="-350" y1="0" x2="350" y2="0" stroke="rgba(148,163,184,0.20)" stroke-width="1.5"/>
              <line x1="0" y1="-350" x2="0" y2="350" stroke="rgba(148,163,184,0.20)" stroke-width="1.5"/>

              <!-- Rotating Radar Sweep Sector -->
              <g id="snSweep">
                <path d="M 0 0 L 0 -348 A 348 348 0 0 0 -185 -294 Z" fill="url(#snWedge)"/>
                <line x1="0" y1="0" x2="0" y2="-348" stroke="var(--accent)" stroke-width="4"/>
              </g>

              <!-- Target Blip at 62 deg -->
              <g transform="translate(178, -96)">
                <circle id="snBlipRing" r="22" fill="none" stroke="#DC2626" stroke-width="2.5"/>
                <circle r="8" fill="#DC2626"/>
              </g>
            </g>
          </svg>

          <div class="v10-glass-card" data-safe="true" id="snCard"
               style="position:absolute;left:84px;top:330px;width:540px;padding:30px 34px;border-left:5px solid var(--accent);">
            ${cornersHtml()}
            <div class="v10-eyebrow" style="font-size:14px;">ACTIVE RETURN</div>
            <div class="v10-h2" style="margin-top:8px;">${esc(payload.contact_id)}</div>
            <div class="v10-divider" style="margin:16px 0;"></div>
            <div class="tabular" style="font-family:var(--font-mono);font-size:20px;color:var(--text-main);margin-bottom:8px;">${esc(payload.range_val)}</div>
            <div class="tabular" style="font-family:var(--font-mono);font-size:20px;color:var(--accent);margin-bottom:8px;">${esc(payload.bearing_val)}</div>
            <div class="tabular" style="font-family:var(--font-mono);font-size:18px;color:var(--text-muted);">${esc(payload.depth_val)}</div>
          </div>
        `;
        const sweep = stage.querySelector("#snSweep");
        const blip = stage.querySelector("#snBlipRing");
        const card = stage.querySelector("#snCard");
        const hdr = stage.querySelector("#snHdr");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.38, 0.28);
          sweep.setAttribute("transform", `rotate(${(t * 135).toFixed(2)})`);
          blip.setAttribute("r", (16 + ((t * 2) % 1) * 22).toFixed(1));
          blip.setAttribute("opacity", (1 - ((t * 2) % 1)).toFixed(3));
          hdr.style.opacity = e.vis.toFixed(4);
          card.style.opacity = (stagger(t, 0.14, 0.4) * (1 - e.exit)).toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 16. TERRITORY_HIGHLIGHT_ZOOM
     * Geopolitical boundary highlight + smooth camera push-in & area stat card.
     * ---------------------------------------------------------------------- */
    TERRITORY_HIGHLIGHT_ZOOM: {
      default_mode: "full_rescue",
      default_duration_sec: 4.6,
      default_payload: {
        eyebrow: "GEOPOLITICAL EXCLUSION ZONE",
        title: "RESTRICTED MARITIME PERIMETER",
        zone_name: "SECTOR SEVEN BOUNDARY",
        area_metric: "48,500 SQ KM LOCKED",
        status_note: "DECLARED OFF-LIMITS · 1954"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tl" data-safe="true" id="tzHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>

          <div class="v10-glass-card" data-safe="true" id="tzMap"
               style="position:absolute;left:620px;right:84px;top:210px;bottom:96px;overflow:hidden;">
            <svg id="tzSvg" viewBox="0 0 1200 760" width="100%" height="100%">
              <rect width="1200" height="760" fill="#081320"/>
              <path d="M 140 160 L 420 120 L 510 260 L 380 410 L 170 350 Z" fill="#132336" stroke="#334155" stroke-width="2"/>
              <path d="M 790 420 L 1060 390 L 1110 610 L 840 650 Z" fill="#132336" stroke="#334155" stroke-width="2"/>
              <!-- Highlighted Territory Polygon -->
              <path id="tzPoly" pathLength="1000"
                    d="M 450 280 L 735 235 L 830 415 L 675 565 L 435 495 Z"
                    fill="rgba(217,119,6,0.22)" stroke="var(--accent)" stroke-width="5"
                    stroke-dasharray="1000" stroke-dashoffset="1000"/>
              <text x="625" y="410" text-anchor="middle" fill="#F8FAFC" font-family="Consolas, monospace" font-size="26" font-weight="800" letter-spacing="3">${esc(payload.zone_name)}</text>
            </svg>
          </div>

          <div class="v10-glass-card" data-safe="true" id="tzCard"
               style="position:absolute;left:84px;top:330px;width:496px;padding:30px 32px;border-left:5px solid var(--accent);">
            ${cornersHtml()}
            <div class="v10-eyebrow" style="font-size:14px;">PERIMETER AUDIT</div>
            <div class="v10-h2" style="margin-top:10px;">${esc(payload.area_metric)}</div>
            <div class="v10-divider" style="margin:14px 0;"></div>
            <div style="font-family:var(--font-mono);font-size:17px;color:var(--text-muted);">${esc(payload.status_note)}</div>
          </div>
        `;
        const svg = stage.querySelector("#tzSvg");
        const poly = stage.querySelector("#tzPoly");
        const map = stage.querySelector("#tzMap");
        const card = stage.querySelector("#tzCard");
        const hdr = stage.querySelector("#tzHdr");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.40, 0.28);
          poly.style.strokeDashoffset = (1000 * (1 - stagger(t, 0.12, 0.95))).toFixed(1);
          const z = lerp(1.0, 1.14, e.prog);
          svg.style.transform = `scale(${z.toFixed(4)})`;
          hdr.style.opacity = e.vis.toFixed(4);
          map.style.opacity = e.vis.toFixed(4);
          card.style.opacity = (stagger(t, 0.16, 0.4) * (1 - e.exit)).toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 17. VERTICAL_DEPTH_ALTITUDE_RAIL
     * Precision right-docked vertical depth or altitude scale rail + zone badge
     * (Strictly locked inside right:64px, top:52px, bottom:96px).
     * ---------------------------------------------------------------------- */
    VERTICAL_DEPTH_ALTITUDE_RAIL: {
      default_mode: "overlay",
      default_duration_sec: 5.5,
      default_payload: {
        mode_label: "DEPTH DESCENT",
        zone_name: "BATHYPELAGIC ZONE",
        unit: "M",
        start_val: 1200,
        end_val: 3850,
        max_scale: 6000,
        secondary_readout: "385 ATM AMBIENT"
      },
      mount(stage, payload, ctx) {
        const sV = Number(payload.start_val ?? 1200);
        const eV = Number(payload.end_val ?? 3850);
        const maxS = Math.max(1000, Number(payload.max_scale ?? 6000), eV);
        const unit = esc(payload.unit || "M");
        const ticks = [0, 0.25, 0.5, 0.75, 1.0].map((f) => Math.round(maxS * f));

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="v10-glass-card" data-safe="true" id="vdBox"
               style="position:absolute;right:88px;top:64px;width:296px;height:890px;padding:24px 24px;display:flex;flex-direction:column;justify-content:space-between;border-right:5px solid var(--accent);">
            ${cornersHtml()}
            <div>
              <div class="v10-eyebrow" style="font-size:13px;">${esc(payload.mode_label)}</div>
              <div id="vdZone" class="nowrap" style="margin-top:8px;font-family:var(--font-mono);font-size:16px;font-weight:800;padding:6px 12px;border:1.5px solid var(--accent);color:var(--accent);text-align:center;">
                ${esc(payload.zone_name)}
              </div>
            </div>

            <div style="flex:1;margin:22px 0;display:flex;gap:18px;align-items:stretch;">
              <div style="position:relative;width:14px;background:rgba(148,163,184,0.16);border-radius:999px;overflow:hidden;">
                <div id="vdFill" style="position:absolute;top:0;left:0;right:0;height:20%;background:var(--accent);border-radius:999px;"></div>
              </div>
              <div class="tabular" style="flex:1;display:flex;flex-direction:column;justify-content:space-between;font-family:var(--font-mono);font-size:15px;color:var(--text-muted);">
                ${ticks.map((tk) => `<span>${fmtNum(tk)} ${unit}</span>`).join("")}
              </div>
            </div>

            <div>
              <div class="tabular nowrap" id="vdVal" style="font-family:var(--font-heading);font-size:56px;font-weight:900;line-height:1;">${fmtNum(sV)} ${unit}</div>
              <div class="tabular nowrap" style="margin-top:6px;font-family:var(--font-mono);font-size:16px;color:var(--accent);">${esc(payload.secondary_readout)}</div>
            </div>
          </div>
        `;
        const box = stage.querySelector("#vdBox");
        const fill = stage.querySelector("#vdFill");
        const val = stage.querySelector("#vdVal");
        return function update(t, dur) {
          const e = envelope(t, dur, 0.42, 0.30);
          const p = V.easeOutCinema(clamp(t / (dur * 0.80), 0, 1));
          const cur = lerp(sV, eV, p);
          fill.style.height = `${clamp((cur / maxS) * 100, 3, 100).toFixed(2)}%`;
          val.textContent = `${fmtNum(Math.round(cur))} ${unit}`;
          box.style.opacity = e.vis.toFixed(4);
          box.style.transform = `translateX(${((1 - e.enter) * 22).toFixed(2)}px)`;
        };
      }
    }
  };

  V.registerFamily("family_03", "Maps, Routes & Geopolitical Motion", TEMPLATES);
})(window);
