/* ============================================================================
 * Family 2: Mechanical, Engineering & Science Code-Rescue Animations (7 Templates)
 * Replaces distorted/broken AI Flow mechanics & science clips with crisp vector rigs!
 *  6. CODE_ENGINE_WORKFLOW_SVG
 *  7. CODE_XRAY_CROSS_SECTION
 *  8. CODE_PRESSURE_STRESS_SIM
 *  9. CODE_BIO_ANATOMY_PULSE
 * 10. CODE_GEAR_TRANSMISSION_RIG
 * 11. CODE_3D_WIREFRAME_TURNTABLE
 * 12. CODE_THERMAL_HEATMAP_FLOW (Bonus v10.1 Engineering Rescue)
 * ============================================================================ */
(function (global) {
  "use strict";
  const V = global.V10;
  const { clamp, lerp, envelope, stagger, esc, fmtNum, project3D, rescueBackdropHtml, cornersHtml } = V;

  const TEMPLATES = {
    /* ----------------------------------------------------------------------
     * 6. CODE_ENGINE_WORKFLOW_SVG
     * Full 4-stroke articulated reciprocating piston, connecting rod, rotating
     * crankshaft journal, cam-driven intake/exhaust valves, spark ignition flash,
     * and synchronized engineering callout rails.
     * ---------------------------------------------------------------------- */
    CODE_ENGINE_WORKFLOW_SVG: {
      default_mode: "full_rescue",
      default_duration_sec: 5.0,
      default_payload: {
        eyebrow: "CODE-RESCUE ENGINEERING SCHEMATIC",
        title: "FOUR-STROKE COMBUSTION & GASKET LOAD",
        engine_code: "INLINE-4 BLOCK · CUTAWAY B-2",
        fault_title: "HEAD GASKET THERMAL SEAM",
        fault_metric: "PEAK LOAD: 1,140 PSI @ TDC",
        fault_note: "BIMETALLIC EXPANSION SHEAR ZONE",
        rpm_target: 4200,
        displacement_label: "2.4L TWIN-CAM ARCHITECTURE"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <!-- Safe Top-Left Header -->
          <div class="safe-tl" data-safe="true" id="engHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>

          <!-- Safe Top-Right Live Cycle Phase Badge -->
          <div class="safe-tr" data-safe="true" id="engPhasePill">
            <div class="v10-pill-badge">
              <span class="v10-status-dot" id="engPhaseDot"></span>
              <span class="tabular" id="engPhaseTxt" style="font-family:var(--font-mono);font-size:19px;font-weight:800;letter-spacing:0.12em;">PHASE: COMPRESSION</span>
            </div>
          </div>

          <!-- Main Articulated Engineering SVG Rig (Strictly inside safe bounds) -->
          <svg class="bg-bleed" data-bleed="true" viewBox="0 0 1920 1080" width="1920" height="1080">
            <defs>
              <linearGradient id="engBlockGrad" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0%" stop-color="#1E293B"/>
                <stop offset="100%" stop-color="#0F172A"/>
              </linearGradient>
              <linearGradient id="engPistonGrad" x1="0" y1="0" x2="1" y2="0">
                <stop offset="0%" stop-color="#64748B"/>
                <stop offset="50%" stop-color="#CBD5E1"/>
                <stop offset="100%" stop-color="#475569"/>
              </linearGradient>
            </defs>

            <!-- Technical Registration Frame around Schematic -->
            <g transform="translate(650, 204)">
              <rect x="0" y="0" width="640" height="726" rx="16" fill="rgba(11,20,33,0.88)" stroke="rgba(148,163,184,0.28)" stroke-width="2"/>

              <!-- Cylinder Head Casting -->
              <rect x="115" y="52" width="410" height="135" rx="12" fill="url(#engBlockGrad)" stroke="#64748B" stroke-width="3.5"/>
              <!-- Intake & Exhaust Runners -->
              <path d="M 45 96 L 195 96 L 235 186" fill="none" stroke="#38BDF8" stroke-width="18" stroke-linecap="round" opacity="0.25"/>
              <path d="M 595 96 L 445 96 L 405 186" fill="none" stroke="var(--accent)" stroke-width="18" stroke-linecap="round" opacity="0.25"/>

              <!-- Critical Head Gasket Seam -->
              <rect x="102" y="187" width="436" height="14" rx="3" fill="#DC2626" opacity="0.88" id="engGasketBar"/>

              <!-- Cylinder Block & Coolant Jackets -->
              <rect x="125" y="201" width="390" height="330" rx="10" fill="#0B1523" stroke="#64748B" stroke-width="3.5"/>
              <!-- Left & Right Coolant Passages -->
              <rect x="145" y="222" width="36" height="260" rx="6" fill="rgba(56,189,248,0.16)" stroke="#38BDF8" stroke-width="2"/>
              <rect x="459" y="222" width="36" height="260" rx="6" fill="rgba(56,189,248,0.16)" stroke="#38BDF8" stroke-width="2"/>

              <!-- Cylinder Bore Liner -->
              <rect x="206" y="201" width="228" height="315" fill="#070E17" stroke="#94A3B8" stroke-width="3"/>

              <!-- Dynamic Combustion Chamber Volume -->
              <rect id="engChamberGlow" x="209" y="202" width="222" height="90" fill="var(--accent)" opacity="0.18"/>

              <!-- Intake Valve (Left) & Exhaust Valve (Right) -->
              <g id="engIntakeValve" transform="translate(262, 188)">
                <line x1="0" y1="-95" x2="0" y2="8" stroke="#CBD5E1" stroke-width="7" stroke-linecap="round"/>
                <polygon points="-26,10 26,10 8,2 -8,2" fill="#E2E8F0"/>
              </g>
              <g id="engExhaustValve" transform="translate(378, 188)">
                <line x1="0" y1="-95" x2="0" y2="8" stroke="#CBD5E1" stroke-width="7" stroke-linecap="round"/>
                <polygon points="-26,10 26,10 8,2 -8,2" fill="#E2E8F0"/>
              </g>

              <!-- Spark Plug & Arc Flash -->
              <rect x="310" y="34" width="20" height="58" rx="3" fill="#E2E8F0" stroke="#475569" stroke-width="2"/>
              <rect x="315" y="92" width="10" height="96" fill="#94A3B8"/>
              <circle id="engSparkGlow" cx="320" cy="198" r="24" fill="#FDE047" opacity="0"/>
              <path id="engSparkBolt" d="M 320 188 L 311 204 L 326 206 L 316 224" fill="none" stroke="#FEF08A" stroke-width="3.5" opacity="0"/>

              <!-- Crankcase Sump Circle -->
              <circle cx="320" cy="585" r="118" fill="#08111D" stroke="#64748B" stroke-width="3.5"/>
              <circle cx="320" cy="585" r="88" fill="none" stroke="rgba(148,163,184,0.22)" stroke-width="1.5" stroke-dasharray="8 8"/>

              <!-- Connecting Rod (articulated dynamically) -->
              <line id="engConRod" x1="320" y1="320" x2="320" y2="585" stroke="#94A3B8" stroke-width="22" stroke-linecap="round"/>
              <line id="engConRodCore" x1="320" y1="320" x2="320" y2="585" stroke="#334155" stroke-width="8" stroke-linecap="round"/>

              <!-- Reciprocating Piston Head + Compression Rings -->
              <g id="engPiston" transform="translate(210, 270)">
                <rect x="0" y="0" width="220" height="118" rx="8" fill="url(#engPistonGrad)" stroke="#E2E8F0" stroke-width="2.5"/>
                <line x1="2" y1="18" x2="218" y2="18" stroke="#0F172A" stroke-width="4"/>
                <line x1="2" y1="32" x2="218" y2="32" stroke="#0F172A" stroke-width="4"/>
                <line x1="2" y1="46" x2="218" y2="46" stroke="var(--accent)" stroke-width="3.5"/>
                <circle cx="110" cy="68" r="18" fill="#1E293B" stroke="#E2E8F0" stroke-width="3"/>
              </g>

              <!-- Rotating Crankshaft Web & Crankpin -->
              <g id="engCrankWeb" transform="translate(320, 585)">
                <path d="M -38 -18 L 38 -18 L 24 82 L -24 82 Z" fill="#475569" stroke="#CBD5E1" stroke-width="2.5"/>
                <circle cx="0" cy="0" r="24" fill="#1E293B" stroke="var(--accent)" stroke-width="4"/>
              </g>
              <circle id="engCrankPin" cx="320" cy="525" r="15" fill="var(--accent)" stroke="#F8FAFC" stroke-width="3"/>

              <!-- Pulsing Fault Reticle on Gasket Seam -->
              <circle id="engFaultRing" cx="434" cy="194" r="30" fill="none" stroke="#DC2626" stroke-width="3" stroke-dasharray="8 6"/>
            </g>

            <!-- Precision Elbow Callout Leader Lines -->
            <polyline id="engLeadLeft" points="755,369 600,369 556,330" fill="none" stroke="#DC2626" stroke-width="3.5" stroke-dasharray="300"/>
            <circle cx="755" cy="369" r="6" fill="#DC2626"/>
            <polyline id="engLeadRight" points="1084,760 1310,760 1356,690" fill="none" stroke="var(--accent)" stroke-width="3.5" stroke-dasharray="360"/>
            <circle cx="1084" cy="760" r="6" fill="var(--accent)"/>
          </svg>

          <!-- Left Engineering Fault Spec Card -->
          <div class="v10-glass-card" data-safe="true" id="engCardLeft"
               style="position:absolute;left:88px;top:264px;width:472px;padding:26px 30px;border-left:5px solid #DC2626;">
            ${cornersHtml()}
            <div class="v10-eyebrow" style="color:#FCA5A5;font-size:14px;">PRIMARY FAILURE VECTOR</div>
            <div class="v10-h2" style="margin-top:8px;">${esc(payload.fault_title)}</div>
            <div class="v10-divider" style="margin:14px 0;"></div>
            <div class="tabular" style="font-family:var(--font-mono);font-size:21px;font-weight:800;color:var(--accent);">${esc(payload.fault_metric)}</div>
            <div style="margin-top:8px;font-family:var(--font-mono);font-size:15px;color:var(--text-muted);">${esc(payload.fault_note)}</div>
          </div>

          <!-- Lower-Left Architecture Card -->
          <div class="v10-glass-card" data-safe="true" id="engCardSub"
               style="position:absolute;left:88px;top:568px;width:472px;padding:22px 30px;border-left:5px solid var(--accent);">
            <div class="v10-eyebrow" style="font-size:14px;">${esc(payload.engine_code)}</div>
            <div style="font-family:var(--font-heading);font-size:36px;font-weight:700;margin-top:6px;">${esc(payload.displacement_label)}</div>
            <div class="tabular" id="engAngleReadout" style="margin-top:8px;font-family:var(--font-mono);font-size:17px;color:var(--text-muted);">CRANK ANGLE: 000 DEG · STROKE 1/4</div>
          </div>

          <!-- Right Dynamic Mechanical Output Card -->
          <div class="v10-glass-card" data-safe="true" id="engCardRight"
               style="position:absolute;right:88px;top:540px;width:478px;padding:26px 30px;border-right:5px solid var(--accent);">
            <div class="v10-eyebrow" style="font-size:14px;">RECIPROCATING KINEMATICS</div>
            <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:12px;">
              <span style="font-family:var(--font-mono);font-size:16px;color:var(--text-dim);">TEST BENCH SPEED</span>
              <span class="tabular" id="engRpmVal" style="font-family:var(--font-heading);font-size:54px;font-weight:800;color:var(--text-main);">4,200 RPM</span>
            </div>
            <div style="height:10px;background:rgba(148,163,184,0.16);border-radius:999px;margin-top:12px;overflow:hidden;">
              <div id="engBarFill" style="height:100%;width:72%;background:var(--accent);border-radius:999px;"></div>
            </div>
            <div class="tabular" id="engTempVal" style="margin-top:14px;font-family:var(--font-mono);font-size:17px;color:var(--accent);">
              CHAMBER TEMP: 840 °C · COOLANT SEAL CRITICAL
            </div>
          </div>
        `;

        const piston = stage.querySelector("#engPiston");
        const conRod = stage.querySelector("#engConRod");
        const conRodCore = stage.querySelector("#engConRodCore");
        const crankWeb = stage.querySelector("#engCrankWeb");
        const crankPin = stage.querySelector("#engCrankPin");
        const intakeV = stage.querySelector("#engIntakeValve");
        const exhaustV = stage.querySelector("#engExhaustValve");
        const sparkGlow = stage.querySelector("#engSparkGlow");
        const sparkBolt = stage.querySelector("#engSparkBolt");
        const chamberGlow = stage.querySelector("#engChamberGlow");
        const phaseTxt = stage.querySelector("#engPhaseTxt");
        const phaseDot = stage.querySelector("#engPhaseDot");
        const angleReadout = stage.querySelector("#engAngleReadout");
        const rpmVal = stage.querySelector("#engRpmVal");
        const tempVal = stage.querySelector("#engTempVal");
        const barFill = stage.querySelector("#engBarFill");
        const faultRing = stage.querySelector("#engFaultRing");
        const cardL = stage.querySelector("#engCardLeft");
        const cardS = stage.querySelector("#engCardSub");
        const cardR = stage.querySelector("#engCardRight");
        const hdr = stage.querySelector("#engHdr");
        const pill = stage.querySelector("#engPhasePill");

        const crankCx = 320, crankCy = 585, crankR = 64, rodLen = 235;
        const targetRpm = Number(payload.rpm_target || 4200);

        return function update(t, dur) {
          const e = envelope(t, dur, 0.38, 0.28);
          // 1 full 720-degree (4*PI) 4-stroke cycle every 2.4 seconds
          const cyclePos = ((t / 2.4) % 1 + 1) % 1; // 0..1 across 720 deg
          const theta = cyclePos * Math.PI * 4; // 0..4*PI
          const deg720 = Math.floor(cyclePos * 720);

          // Exact slider-crank kinematics!
          const pinX = crankCx + crankR * Math.sin(theta);
          const pinY = crankCy - crankR * Math.cos(theta);
          const dx = pinX - crankCx;
          const wristY = pinY - Math.sqrt(Math.max(100, rodLen * rodLen - dx * dx));
          const pistonTopY = wristY - 68;

          piston.setAttribute("transform", `translate(210, ${pistonTopY.toFixed(2)})`);
          conRod.setAttribute("x1", String(crankCx));
          conRod.setAttribute("y1", wristY.toFixed(2));
          conRod.setAttribute("x2", pinX.toFixed(2));
          conRod.setAttribute("y2", pinY.toFixed(2));
          conRodCore.setAttribute("x1", String(crankCx));
          conRodCore.setAttribute("y1", wristY.toFixed(2));
          conRodCore.setAttribute("x2", pinX.toFixed(2));
          conRodCore.setAttribute("y2", pinY.toFixed(2));

          const webDeg = (theta * 180 / Math.PI) + 180;
          crankWeb.setAttribute("transform", `translate(${crankCx}, ${crankCy}) rotate(${webDeg.toFixed(2)})`);
          crankPin.setAttribute("cx", pinX.toFixed(2));
          crankPin.setAttribute("cy", pinY.toFixed(2));

          const chamberH = Math.max(8, pistonTopY - 201);
          chamberGlow.setAttribute("height", chamberH.toFixed(1));

          // 4-Stroke phase logic (0..0.25 Intake, 0.25..0.50 Compression, 0.50..0.75 Power/Ignition, 0.75..1.00 Exhaust)
          let intakeLift = 0, exhaustLift = 0, phaseName = "INTAKE", chColor = "#38BDF8", chOp = 0.22, sparkOp = 0, tempC = 320;
          if (cyclePos < 0.25) {
            const p = cyclePos / 0.25;
            intakeLift = Math.sin(p * Math.PI) * 18;
            phaseName = "1/4 · INTAKE";
            chColor = "#38BDF8";
            chOp = 0.22;
            tempC = Math.round(lerp(290, 340, p));
          } else if (cyclePos < 0.50) {
            const p = (cyclePos - 0.25) / 0.25;
            phaseName = "2/4 · COMPRESSION";
            chColor = "#F59E0B";
            chOp = lerp(0.18, 0.48, p);
            tempC = Math.round(lerp(340, 620, p));
          } else if (cyclePos < 0.75) {
            const p = (cyclePos - 0.50) / 0.25;
            phaseName = "3/4 · IGNITION";
            chColor = "#EF4444";
            chOp = lerp(0.72, 0.25, p);
            sparkOp = p < 0.22 ? (1 - p / 0.22) : 0;
            tempC = Math.round(lerp(1180, 790, p));
          } else {
            const p = (cyclePos - 0.75) / 0.25;
            exhaustLift = Math.sin(p * Math.PI) * 18;
            phaseName = "4/4 · EXHAUST";
            chColor = "#94A3B8";
            chOp = 0.24;
            tempC = Math.round(lerp(760, 410, p));
          }

          intakeV.setAttribute("transform", `translate(262, ${(188 + intakeLift).toFixed(2)})`);
          exhaustV.setAttribute("transform", `translate(378, ${(188 + exhaustLift).toFixed(2)})`);
          chamberGlow.setAttribute("fill", chColor);
          chamberGlow.setAttribute("opacity", (chOp * e.vis).toFixed(3));
          sparkGlow.setAttribute("opacity", (sparkOp * e.vis).toFixed(3));
          sparkBolt.setAttribute("opacity", (sparkOp * e.vis).toFixed(3));

          phaseTxt.textContent = `PHASE: ${phaseName}`;
          phaseDot.style.background = chColor;
          angleReadout.textContent = `CRANK ANGLE: ${String(deg720).padStart(3, "0")}° · 4-STROKE CYCLE`;

          const curRpm = Math.round(lerp(targetRpm * 0.4, targetRpm, stagger(t, 0, 0.9)));
          rpmVal.textContent = `${fmtNum(curRpm)} RPM`;
          barFill.style.width = `${clamp((tempC / 1250) * 100, 18, 98).toFixed(1)}%`;
          tempVal.textContent = `CHAMBER TEMP: ${fmtNum(tempC)} °C · GASKET SEAL LOAD`;

          const pulse = 26 + Math.sin(t * 7) * 6;
          faultRing.setAttribute("r", pulse.toFixed(1));

          hdr.style.opacity = e.vis.toFixed(4);
          pill.style.opacity = e.vis.toFixed(4);
          const c1 = stagger(t, 0.14, 0.4);
          const c2 = stagger(t, 0.26, 0.4);
          cardL.style.opacity = (c1 * (1 - e.exit)).toFixed(4);
          cardL.style.transform = `translateX(${((1 - c1) * -20).toFixed(2)}px)`;
          cardS.style.opacity = (c2 * (1 - e.exit)).toFixed(4);
          cardR.style.opacity = (c2 * (1 - e.exit)).toFixed(4);
          cardR.style.transform = `translateX(${((1 - c2) * 20).toFixed(2)}px)`;
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 7. CODE_XRAY_CROSS_SECTION
     * #07131d blueprint structural cutaway with sweeping X-ray scan beam and
     * pulsing fault vector callouts.
     * ---------------------------------------------------------------------- */
    CODE_XRAY_CROSS_SECTION: {
      default_mode: "full_rescue",
      default_duration_sec: 4.8,
      default_payload: {
        eyebrow: "STRUCTURAL X-RAY CUTAWAY",
        title: "PRESSURE HULL BULKHEAD FRACTURE",
        scan_badge: "X-RAY AXIS: LONGITUDINAL",
        fault_a_label: "PRIMARY FRACTURE VECTOR",
        fault_a_val: "WELD SEAM RING #04",
        fault_b_label: "WALL THICKNESS LOSS",
        fault_b_val: "-38% FATIGUE THINNING"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tl" data-safe="true" id="xrHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>
          <div class="safe-tr" data-safe="true" id="xrPill">
            <div class="v10-pill-badge">
              <span class="v10-status-dot"></span>
              <span style="font-family:var(--font-mono);font-size:18px;font-weight:800;letter-spacing:0.12em;">${esc(payload.scan_badge)}</span>
            </div>
          </div>

          <svg class="bg-bleed" data-bleed="true" viewBox="0 0 1920 1080" width="1920" height="1080">
            <!-- Hull / Structural Cutaway Blueprint -->
            <g transform="translate(590, 250)">
              <rect x="0" y="60" width="1140" height="420" rx="190" fill="rgba(14,28,45,0.86)" stroke="var(--accent)" stroke-width="4"/>
              <rect x="26" y="86" width="1088" height="368" rx="168" fill="rgba(7,19,29,0.92)" stroke="rgba(148,163,184,0.45)" stroke-width="2.5" stroke-dasharray="12 8"/>
              <!-- Internal Structural Ribs -->
              <line x1="230" y1="86" x2="230" y2="454" stroke="#64748B" stroke-width="6"/>
              <line x1="450" y1="86" x2="450" y2="454" stroke="#DC2626" stroke-width="7"/>
              <line x1="690" y1="86" x2="690" y2="454" stroke="#64748B" stroke-width="6"/>
              <line x1="910" y1="86" x2="910" y2="454" stroke="#64748B" stroke-width="6"/>
              <!-- Longitudinal Deck & Conduits -->
              <line x1="90" y1="270" x2="1050" y2="270" stroke="var(--accent)" stroke-width="3" opacity="0.65"/>
              <rect x="255" y="150" width="170" height="95" rx="8" fill="rgba(148,163,184,0.12)" stroke="#94A3B8" stroke-width="2"/>
              <rect x="480" y="150" width="185" height="95" rx="8" fill="rgba(220,38,38,0.16)" stroke="#DC2626" stroke-width="2.5"/>
              <rect x="715" y="150" width="170" height="95" rx="8" fill="rgba(148,163,184,0.12)" stroke="#94A3B8" stroke-width="2"/>

              <!-- Sweeping X-Ray Laser Scan Bar -->
              <g id="xrBeam" transform="translate(120, 40)">
                <line x1="0" y1="0" x2="0" y2="460" stroke="var(--accent)" stroke-width="3.5"/>
                <rect x="-44" y="0" width="44" height="460" fill="var(--accent)" opacity="0.12"/>
              </g>

              <!-- Pulsing Fault Vector -->
              <path d="M 450 112 L 436 154 L 463 196 L 444 242" fill="none" stroke="#FCA5A5" stroke-width="4"/>
              <circle id="xrFaultPulse" cx="450" cy="176" r="36" fill="rgba(220,38,38,0.20)" stroke="#DC2626" stroke-width="3.5"/>
            </g>

            <!-- Leader Lines to Left Cards -->
            <polyline points="1040,426 640,426 556,375" fill="none" stroke="#DC2626" stroke-width="3.5"/>
            <polyline points="1040,560 640,655 556,655" fill="none" stroke="var(--accent)" stroke-width="3.5"/>
          </svg>

          <div class="v10-glass-card" data-safe="true" id="xrC1"
               style="position:absolute;left:72px;top:290px;width:484px;padding:24px 28px;border-left:5px solid #DC2626;">
            <div class="v10-eyebrow" style="color:#FCA5A5;font-size:14px;">${esc(payload.fault_a_label)}</div>
            <div class="v10-h2" style="margin-top:8px;">${esc(payload.fault_a_val)}</div>
          </div>

          <div class="v10-glass-card" data-safe="true" id="xrC2"
               style="position:absolute;left:72px;top:580px;width:484px;padding:24px 28px;border-left:5px solid var(--accent);">
            <div class="v10-eyebrow" style="font-size:14px;">${esc(payload.fault_b_label)}</div>
            <div class="v10-h2" style="margin-top:8px;">${esc(payload.fault_b_val)}</div>
          </div>
        `;
        const beam = stage.querySelector("#xrBeam");
        const pulse = stage.querySelector("#xrFaultPulse");
        const c1 = stage.querySelector("#xrC1");
        const c2 = stage.querySelector("#xrC2");
        const hdr = stage.querySelector("#xrHdr");
        const pill = stage.querySelector("#xrPill");

        return function update(t, dur) {
          const e = envelope(t, dur, 0.40, 0.28);
          const scanX = lerp(80, 1060, (t % 2.6) / 2.6);
          beam.setAttribute("transform", `translate(${scanX.toFixed(1)}, 40)`);
          pulse.setAttribute("r", (32 + Math.sin(t * 8) * 9).toFixed(1));
          hdr.style.opacity = e.vis.toFixed(4);
          pill.style.opacity = e.vis.toFixed(4);
          c1.style.opacity = (stagger(t, 0.14, 0.4) * (1 - e.exit)).toFixed(4);
          c2.style.opacity = (stagger(t, 0.28, 0.4) * (1 - e.exit)).toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 8. CODE_PRESSURE_STRESS_SIM
     * Fluid/structural load radial dial gauge + inward compression stress vectors.
     * ---------------------------------------------------------------------- */
    CODE_PRESSURE_STRESS_SIM: {
      default_mode: "full_rescue",
      default_duration_sec: 4.8,
      default_payload: {
        eyebrow: "HYDROSTATIC & STRUCTURAL LOAD SIMULATION",
        title: "CRUSH THRESHOLD VS DESIGN LIMIT",
        unit: "ATM",
        start_val: 80,
        end_val: 410,
        limit_val: 350,
        status_badge: "EXCEEDS SAFETY MARGIN"
      },
      mount(stage, payload, ctx) {
        const sV = Number(payload.start_val ?? 80);
        const eV = Number(payload.end_val ?? 410);
        const limV = Math.max(1, Number(payload.limit_val ?? 350));
        const maxScale = Math.max(eV, limV) * 1.18;
        const unit = esc(payload.unit || "ATM");

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tl" data-safe="true" id="psHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>
          <div class="safe-tr" data-safe="true" id="psBadge">
            <div class="v10-pill-badge" id="psPillBox">
              <span class="v10-status-dot" id="psDot"></span>
              <span id="psStatusTxt" style="font-family:var(--font-mono);font-size:18px;font-weight:800;letter-spacing:0.12em;">${esc(payload.status_badge)}</span>
            </div>
          </div>

          <!-- Left Precision Dial Gauge Card -->
          <div class="v10-glass-card" data-safe="true" id="psGaugeCard"
               style="position:absolute;left:96px;top:236px;width:760px;height:660px;padding:36px;display:flex;flex-direction:column;align-items:center;justify-content:center;">
            ${cornersHtml()}
            <svg viewBox="0 0 520 360" width="520" height="360">
              <path d="M 70 300 A 190 190 0 1 1 450 300" fill="none" stroke="rgba(148,163,184,0.20)" stroke-width="26" stroke-linecap="round"/>
              <path id="psArc" d="M 70 300 A 190 190 0 1 1 450 300" fill="none" stroke="var(--accent)" stroke-width="26" stroke-linecap="round" stroke-dasharray="820" stroke-dashoffset="820"/>
              <g id="psNeedle" transform="translate(260, 260) rotate(-125)">
                <line x1="0" y1="16" x2="0" y2="-162" stroke="#F8FAFC" stroke-width="6" stroke-linecap="round"/>
                <circle cx="0" cy="0" r="14" fill="var(--accent)" stroke="#F8FAFC" stroke-width="3"/>
              </g>
            </svg>
            <div class="tabular" id="psNum" style="font-family:var(--font-heading);font-size:92px;font-weight:900;line-height:0.95;margin-top:-20px;">${fmtNum(sV)} ${unit}</div>
            <div class="tabular" style="font-family:var(--font-mono);font-size:19px;color:var(--text-muted);margin-top:12px;">
              DESIGN RATED LIMIT: ${fmtNum(limV)} ${unit}
            </div>
          </div>

          <!-- Right Compression Vector Chamber -->
          <div class="v10-glass-card" data-safe="true" id="psVecCard"
               style="position:absolute;right:96px;top:236px;width:880px;height:660px;padding:36px;display:flex;flex-direction:column;justify-content:space-between;">
            <div class="v10-eyebrow">RADIAL COMPRESSION VECTOR FIELD</div>
            <svg viewBox="0 0 800 480" width="100%" height="480">
              <circle cx="400" cy="240" r="175" fill="none" stroke="rgba(148,163,184,0.22)" stroke-width="2" stroke-dasharray="8 8"/>
              <ellipse id="psShell" cx="400" cy="240" rx="122" ry="122" fill="rgba(217,119,6,0.10)" stroke="var(--accent)" stroke-width="6"/>
              <!-- 8 Inward Load Vectors -->
              <g id="psVectors" stroke="var(--accent)" stroke-width="4.5" fill="var(--accent)">
                <line x1="400" y1="24" x2="400" y2="96"/><polygon points="400,108 391,90 409,90"/>
                <line x1="400" y1="456" x2="400" y2="384"/><polygon points="400,372 391,390 409,390"/>
                <line x1="184" y1="240" x2="256" y2="240"/><polygon points="268,240 250,231 250,249"/>
                <line x1="616" y1="240" x2="544" y2="240"/><polygon points="532,240 550,231 550,249"/>
              </g>
            </svg>
            <div class="tabular" id="psBuckleTxt" style="font-family:var(--font-mono);font-size:18px;color:var(--accent);">
              ELASTIC DEFORMATION: 0.4% · STRUCTURAL INTEGRITY NOMINAL
            </div>
          </div>
        `;

        const arc = stage.querySelector("#psArc");
        const needle = stage.querySelector("#psNeedle");
        const num = stage.querySelector("#psNum");
        const shell = stage.querySelector("#psShell");
        const buckleTxt = stage.querySelector("#psBuckleTxt");
        const dot = stage.querySelector("#psDot");
        const pillBox = stage.querySelector("#psPillBox");
        const gc = stage.querySelector("#psGaugeCard");
        const vc = stage.querySelector("#psVecCard");
        const hdr = stage.querySelector("#psHdr");
        const bdg = stage.querySelector("#psBadge");

        return function update(t, dur) {
          const e = envelope(t, dur, 0.40, 0.28);
          const p = V.easeOutCinema(clamp(t / (dur * 0.72), 0, 1));
          const cur = lerp(sV, eV, p);
          const ratio = clamp(cur / maxScale, 0, 1);
          const over = cur >= limV;
          const col = over ? "#DC2626" : "var(--accent)";

          arc.style.strokeDashoffset = (820 * (1 - ratio * 0.78)).toFixed(1);
          arc.setAttribute("stroke", col);
          const deg = lerp(-125, 125, ratio);
          needle.setAttribute("transform", `translate(260, 260) rotate(${deg.toFixed(2)})`);
          num.textContent = `${fmtNum(Math.round(cur))} ${unit}`;
          num.style.color = over ? "#FCA5A5" : "var(--text-main)";

          const deform = over ? (cur - limV) / Math.max(20, limV) * 18 : 0;
          shell.setAttribute("rx", (122 + deform).toFixed(2));
          shell.setAttribute("ry", (122 - deform * 0.85).toFixed(2));
          shell.setAttribute("stroke", col);
          dot.style.background = col;
          pillBox.style.borderColor = col;
          buckleTxt.style.color = over ? "#FCA5A5" : "var(--accent)";
          buckleTxt.textContent = over
            ? `CRITICAL BUCKLING DETECTED · +${Math.round(((cur - limV) / limV) * 100)}% OVER DESIGN LIMIT`
            : `ELASTIC COMPRESSION WITHIN RATED ENVELOPE`;

          hdr.style.opacity = e.vis.toFixed(4);
          bdg.style.opacity = e.vis.toFixed(4);
          gc.style.opacity = e.vis.toFixed(4);
          vc.style.opacity = e.vis.toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 9. CODE_BIO_ANATOMY_PULSE
     * Clean scientific vector organ/vascular/neural signal pulse diagram +
     * live ECG/oscilloscope waveform for POV Science & Survival channels.
     * ---------------------------------------------------------------------- */
    CODE_BIO_ANATOMY_PULSE: {
      default_mode: "full_rescue",
      default_duration_sec: 5.0,
      default_payload: {
        eyebrow: "PHYSIOLOGICAL RESPONSE SCHEMATIC",
        title: "AUTONOMIC CARDIO-NEURAL SURGE",
        badge: "VASCULAR SCAN ACTIVE",
        heart_rate_bpm: 148,
        oxygen_pct: "91% SPO2",
        pathway_a: "VAGUS NERVE SIGNAL PATHWAY",
        pathway_a_val: "CONDUCTION: 62 M/S",
        pathway_b: "CORONARY ARTERIAL OUTPUT",
        pathway_b_val: "VASOCONSTRICTION +34%"
      },
      mount(stage, payload, ctx) {
        const bpm = Number(payload.heart_rate_bpm ?? 148);
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tl" data-safe="true" id="bioHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>

          <div class="safe-tr" data-safe="true" id="bioPill">
            <div class="v10-pill-badge">
              <span class="v10-status-dot"></span>
              <span style="font-family:var(--font-mono);font-size:18px;font-weight:800;letter-spacing:0.12em;">${esc(payload.badge)}</span>
            </div>
          </div>

          <!-- Central Anatomical Thoracic & Neural Vector Schematic -->
          <svg class="bg-bleed" data-bleed="true" viewBox="0 0 1920 1080" width="1920" height="1080">
            <g transform="translate(650, 204)">
              <rect x="0" y="0" width="620" height="726" rx="18" fill="rgba(7,23,38,0.86)" stroke="rgba(148,163,184,0.26)" stroke-width="2"/>
              <!-- Clean Vector Cranial & Thoracic Silhouette -->
              <path d="M 310 55 C 258 55, 224 94, 224 146 C 224 186, 245 215, 268 232 L 268 272 C 178 286, 126 342, 118 446 L 114 700 L 506 700 L 502 446 C 494 342, 442 286, 352 272 L 352 232 C 375 215, 396 186, 396 146 C 396 94, 362 55, 310 55 Z"
                    fill="rgba(15,32,52,0.75)" stroke="rgba(148,163,184,0.42)" stroke-width="3"/>

              <!-- Ribcage Geometric Arcs -->
              <g stroke="rgba(148,163,184,0.18)" stroke-width="2.5" fill="none">
                <path d="M 295 335 C 230 335, 190 365, 186 402"/>
                <path d="M 295 375 C 220 375, 180 410, 178 448"/>
                <path d="M 295 415 C 222 415, 184 452, 182 492"/>
                <path d="M 325 335 C 390 335, 430 365, 434 402"/>
                <path d="M 325 375 C 400 375, 440 410, 442 448"/>
                <path d="M 325 415 C 398 415, 436 452, 438 492"/>
              </g>

              <!-- Neural Cortex Node + Brainstem-to-Heart Conduction Tracts -->
              <circle cx="310" cy="134" r="38" fill="rgba(34,211,238,0.12)" stroke="var(--accent)" stroke-width="2.5"/>
              <path id="bioNeuralPath" d="M 310 172 L 310 285 C 310 340, 336 375, 336 426"
                    fill="none" stroke="var(--accent)" stroke-width="4.5" stroke-dasharray="14 10"/>

              <!-- Arterial & Venous Branching Tree -->
              <path id="bioArteryL" d="M 336 426 C 280 390, 210 435, 158 555" fill="none" stroke="#FB7185" stroke-width="4" opacity="0.85"/>
              <path id="bioArteryR" d="M 336 426 C 392 390, 438 445, 468 565" fill="none" stroke="var(--accent)" stroke-width="4" opacity="0.85"/>
              <path d="M 336 426 L 316 650" fill="none" stroke="#FB7185" stroke-width="5" opacity="0.85"/>

              <!-- Pulsing Cardiac Core -->
              <g id="bioHeartGroup" transform="translate(336, 426)">
                <circle r="44" fill="rgba(251,113,133,0.18)" stroke="#FB7185" stroke-width="2.5"/>
                <path d="M 0 24 C -26 6, -34 -16, -16 -26 C -6 -32, 0 -22, 0 -16 C 0 -22, 6 -32, 16 -26 C 34 -16, 26 6, 0 24 Z"
                      fill="#FB7185" stroke="#FFF1F2" stroke-width="2"/>
              </g>

              <!-- Traveling Neural Action Potential Signal -->
              <circle id="bioSignalDot" cx="310" cy="200" r="8" fill="#F8FAFC" stroke="var(--accent)" stroke-width="4"/>
            </g>

            <!-- Elbow Callout Leaders -->
            <polyline points="960,304 615,304 560,335" fill="none" stroke="var(--accent)" stroke-width="3"/>
            <circle cx="960" cy="304" r="6" fill="var(--accent)"/>
            <polyline points="986,596 1310,596 1360,555" fill="none" stroke="#FB7185" stroke-width="3"/>
            <circle cx="986" cy="596" r="6" fill="#FB7185"/>
          </svg>

          <!-- Left Neural Pathway Card -->
          <div class="v10-glass-card" data-safe="true" id="bioCardL"
               style="position:absolute;left:72px;top:268px;width:488px;padding:26px 30px;border-left:5px solid var(--accent);">
            ${cornersHtml()}
            <div class="v10-eyebrow" style="font-size:14px;">NEURAL CONDUCTION</div>
            <div class="v10-h2" style="margin-top:8px;">${esc(payload.pathway_a)}</div>
            <div class="tabular" style="font-family:var(--font-mono);font-size:20px;color:var(--accent);margin-top:10px;">${esc(payload.pathway_a_val)}</div>
          </div>

          <!-- Left Live Oscilloscope / ECG Card -->
          <div class="v10-glass-card" data-safe="true" id="bioEcgCard"
               style="position:absolute;left:72px;top:520px;width:488px;padding:24px 30px;border-left:5px solid #FB7185;">
            <div style="display:flex;justify-content:space-between;align-items:baseline;">
              <span class="v10-eyebrow" style="color:#FDA4AF;font-size:14px;">CARDIAC RHYTHM TRACE</span>
              <span class="tabular" id="bioBpmTxt" style="font-family:var(--font-heading);font-size:44px;font-weight:800;color:#F8FAFC;">${bpm} BPM</span>
            </div>
            <svg viewBox="0 0 420 110" width="100%" height="110" style="margin-top:10px;">
              <line x1="0" y1="62" x2="420" y2="62" stroke="rgba(148,163,184,0.20)" stroke-width="1.5"/>
              <path d="M 0 62 L 70 62 L 86 48 L 100 62 L 118 62 L 128 76 L 142 14 L 156 94 L 170 62 L 200 44 L 222 62 L 290 62 L 306 76 L 320 14 L 334 94 L 348 62 L 420 62"
                    fill="none" stroke="var(--accent)" stroke-width="2" opacity="0.24"/>
              <path id="bioEcgWave" d="M 0 62 L 70 62 L 86 48 L 100 62 L 118 62 L 128 76 L 142 14 L 156 94 L 170 62 L 200 44 L 222 62 L 290 62 L 306 76 L 320 14 L 334 94 L 348 62 L 420 62"
                    fill="none" stroke="var(--accent)" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"
                    stroke-dasharray="560" stroke-dashoffset="560"/>
            </svg>
          </div>

          <!-- Right Vascular Output Card -->
          <div class="v10-glass-card" data-safe="true" id="bioCardR"
               style="position:absolute;right:72px;top:430px;width:488px;padding:28px 30px;border-right:5px solid #FB7185;">
            <div class="v10-eyebrow" style="color:#FDA4AF;font-size:14px;">PERFUSION READOUT</div>
            <div class="v10-h2" style="margin-top:8px;">${esc(payload.pathway_b)}</div>
            <div class="v10-divider" style="margin:14px 0;"></div>
            <div class="tabular" style="font-family:var(--font-heading);font-size:52px;font-weight:800;color:var(--accent);">${esc(payload.oxygen_pct)}</div>
            <div class="tabular" style="font-family:var(--font-mono);font-size:17px;color:var(--text-muted);margin-top:8px;">${esc(payload.pathway_b_val)}</div>
          </div>
        `;

        const heartGrp = stage.querySelector("#bioHeartGroup");
        const neuralPath = stage.querySelector("#bioNeuralPath");
        const sigDot = stage.querySelector("#bioSignalDot");
        const ecgWave = stage.querySelector("#bioEcgWave");
        const hdr = stage.querySelector("#bioHdr");
        const pill = stage.querySelector("#bioPill");
        const cL = stage.querySelector("#bioCardL");
        const cE = stage.querySelector("#bioEcgCard");
        const cR = stage.querySelector("#bioCardR");

        return function update(t, dur) {
          const e = envelope(t, dur, 0.40, 0.28);
          // Systolic double-beat pulse
          const beatPeriod = 60 / Math.max(40, bpm);
          const bp = (t % beatPeriod) / beatPeriod;
          const thump = bp < 0.16 ? Math.sin((bp / 0.16) * Math.PI) * 0.16 : bp < 0.34 ? Math.sin(((bp - 0.16) / 0.18) * Math.PI) * 0.09 : 0;
          heartGrp.setAttribute("transform", `translate(336, 426) scale(${(1 + thump).toFixed(4)})`);

          neuralPath.style.strokeDashoffset = (-t * 48).toFixed(1);
          const sigP = (t % 1.2) / 1.2;
          const sy = lerp(172, 426, sigP);
          const sx = sigP > 0.45 ? lerp(310, 336, (sigP - 0.45) / 0.55) : 310;
          sigDot.setAttribute("cx", sx.toFixed(1));
          sigDot.setAttribute("cy", sy.toFixed(1));

          const ecgSweep = clamp(t / 1.4, 0, 1);
          ecgWave.style.strokeDashoffset = (560 * (1 - ecgSweep)).toFixed(1);

          hdr.style.opacity = e.vis.toFixed(4);
          pill.style.opacity = e.vis.toFixed(4);
          cL.style.opacity = (stagger(t, 0.12, 0.4) * (1 - e.exit)).toFixed(4);
          cE.style.opacity = (stagger(t, 0.24, 0.4) * (1 - e.exit)).toFixed(4);
          cR.style.opacity = (stagger(t, 0.32, 0.4) * (1 - e.exit)).toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 10. CODE_GEAR_TRANSMISSION_RIG
     * Procedurally generated interlocking involute-style SVG gear train +
     * shear torque stress indicator (replaces broken AI gear teeth!).
     * ---------------------------------------------------------------------- */
    CODE_GEAR_TRANSMISSION_RIG: {
      default_mode: "full_rescue",
      default_duration_sec: 4.6,
      default_payload: {
        eyebrow: "DRIVETRAIN KINEMATIC AUTOPSY",
        title: "SYNCHROMESH & PINION TORQUE SHEAR",
        ratio_label: "GEAR RATIO 3.42 : 1",
        torque_val: "640 NM PEAK TORQUE",
        failure_note: "PINION TOOTH ROOT FATIGUE AT HIGH LOAD"
      },
      mount(stage, payload, ctx) {
        function makeGearPath(teeth, rOuter, rInner) {
          const pts = [];
          const step = (Math.PI * 2) / teeth;
          for (let i = 0; i < teeth; i++) {
            const a0 = i * step;
            const a1 = a0 + step * 0.22;
            const a2 = a0 + step * 0.48;
            const a3 = a0 + step * 0.70;
            pts.push(`${(Math.cos(a0) * rInner).toFixed(2)},${(Math.sin(a0) * rInner).toFixed(2)}`);
            pts.push(`${(Math.cos(a1) * rOuter).toFixed(2)},${(Math.sin(a1) * rOuter).toFixed(2)}`);
            pts.push(`${(Math.cos(a2) * rOuter).toFixed(2)},${(Math.sin(a2) * rOuter).toFixed(2)}`);
            pts.push(`${(Math.cos(a3) * rInner).toFixed(2)},${(Math.sin(a3) * rInner).toFixed(2)}`);
          }
          return `M ${pts[0]} L ${pts.slice(1).join(" L ")} Z`;
        }

        const driveGear = makeGearPath(12, 134, 108);
        const drivenGear = makeGearPath(20, 212, 186);

        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tl" data-safe="true" id="grHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>
          <div class="safe-tr" data-safe="true" id="grPill">
            <div class="v10-pill-badge">
              <span class="v10-status-dot"></span>
              <span class="tabular" style="font-family:var(--font-mono);font-size:19px;font-weight:800;">${esc(payload.ratio_label)}</span>
            </div>
          </div>

          <svg class="bg-bleed" data-bleed="true" viewBox="0 0 1920 1080" width="1920" height="1080">
            <!-- Drive Pinion (12T) meshing cleanly with Ring Gear (20T) -->
            <g id="grPinion" transform="translate(835, 555)">
              <path d="${driveGear}" fill="rgba(30,41,59,0.92)" stroke="var(--accent)" stroke-width="4"/>
              <circle r="68" fill="#0B1320" stroke="#94A3B8" stroke-width="3"/>
              <circle r="24" fill="var(--accent)"/>
              <line x1="-68" y1="0" x2="68" y2="0" stroke="#94A3B8" stroke-width="3"/>
            </g>
            <g id="grRing" transform="translate(1152, 555)">
              <path d="${drivenGear}" fill="rgba(15,23,42,0.92)" stroke="#CBD5E1" stroke-width="4"/>
              <circle r="130" fill="#09111C" stroke="#64748B" stroke-width="3"/>
              <circle r="34" fill="#475569" stroke="#E2E8F0" stroke-width="3"/>
              <line x1="0" y1="-130" x2="0" y2="130" stroke="#64748B" stroke-width="3"/>
              <line x1="-130" y1="0" x2="130" y2="0" stroke="#64748B" stroke-width="3"/>
            </g>
            <!-- Mesh Contact Shear Highlight -->
            <circle id="grContact" cx="956" cy="555" r="32" fill="rgba(220,38,38,0.25)" stroke="#DC2626" stroke-width="3.5" stroke-dasharray="8 6"/>
            <polyline points="956,523 640,420 560,420" fill="none" stroke="#DC2626" stroke-width="3.5"/>
          </svg>

          <div class="v10-glass-card" data-safe="true" id="grCard"
               style="position:absolute;left:72px;top:340px;width:488px;padding:28px 32px;border-left:5px solid #DC2626;">
            ${cornersHtml()}
            <div class="v10-eyebrow" style="color:#FCA5A5;font-size:14px;">MESH CONTACT STRESS</div>
            <div class="v10-h2" style="margin-top:8px;">${esc(payload.torque_val)}</div>
            <div class="v10-divider" style="margin:14px 0;"></div>
            <div style="font-family:var(--font-mono);font-size:16px;color:var(--text-muted);line-height:1.45;">${esc(payload.failure_note)}</div>
          </div>
        `;
        const pinion = stage.querySelector("#grPinion");
        const ring = stage.querySelector("#grRing");
        const contact = stage.querySelector("#grContact");
        const card = stage.querySelector("#grCard");
        const hdr = stage.querySelector("#grHdr");
        const pill = stage.querySelector("#grPill");

        return function update(t, dur) {
          const e = envelope(t, dur, 0.38, 0.28);
          const ang1 = t * 90; // degrees/sec
          const ang2 = -ang1 * (12 / 20) + 9; // exact 12:20 tooth mesh offset
          pinion.setAttribute("transform", `translate(835, 555) rotate(${ang1.toFixed(2)})`);
          ring.setAttribute("transform", `translate(1152, 555) rotate(${ang2.toFixed(2)})`);
          contact.setAttribute("r", (28 + Math.sin(t * 10) * 6).toFixed(1));
          hdr.style.opacity = e.vis.toFixed(4);
          pill.style.opacity = e.vis.toFixed(4);
          card.style.opacity = (stagger(t, 0.14, 0.4) * (1 - e.exit)).toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 11. CODE_3D_WIREFRAME_TURNTABLE
     * Pure offline procedural HTML5 Canvas 3D perspective wireframe turntable
     * (submarine/aircraft fuselage hull + radial bulkheads + stabilizer fins)
     * with ZERO external Three.js CDN risk!
     * ---------------------------------------------------------------------- */
    CODE_3D_WIREFRAME_TURNTABLE: {
      default_mode: "full_rescue",
      default_duration_sec: 5.2,
      default_payload: {
        eyebrow: "3D CAD WIREFRAME RECONSTRUCTION",
        title: "PRESSURE HULL & STABILIZER GEOMETRY",
        model_id: "CAD-MESH // 288 VERTICES",
        spec_1_k: "OVERALL LENGTH",
        spec_1_v: "110.4 METERS",
        spec_2_k: "BEAM DIAMETER",
        spec_2_v: "10.8 METERS",
        spec_3_k: "TEST DEPTH RATING",
        spec_3_v: "480 METERS"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <canvas id="wfCanvas" class="bg-bleed" data-bleed="true" width="1920" height="1080"></canvas>

          <div class="safe-tl" data-safe="true" id="wfHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>

          <div class="safe-tr" data-safe="true" id="wfPill">
            <div class="v10-pill-badge">
              <span class="v10-status-dot"></span>
              <span class="tabular" id="wfAzimuth" style="font-family:var(--font-mono);font-size:18px;font-weight:800;">AZIMUTH: 035°</span>
            </div>
          </div>

          <div class="v10-glass-card" data-safe="true" id="wfSpecs"
               style="position:absolute;left:72px;bottom:92px;width:460px;padding:24px 28px;border-left:5px solid var(--accent);">
            ${cornersHtml()}
            <div class="v10-eyebrow" style="font-size:14px;">${esc(payload.model_id)}</div>
            <div class="v10-divider" style="margin:12px 0;"></div>
            <div style="display:flex;justify-content:space-between;padding:6px 0;font-family:var(--font-mono);font-size:16px;">
              <span style="color:var(--text-dim);">${esc(payload.spec_1_k)}</span><span class="tabular" style="font-weight:700;">${esc(payload.spec_1_v)}</span>
            </div>
            <div style="display:flex;justify-content:space-between;padding:6px 0;font-family:var(--font-mono);font-size:16px;">
              <span style="color:var(--text-dim);">${esc(payload.spec_2_k)}</span><span class="tabular" style="font-weight:700;">${esc(payload.spec_2_v)}</span>
            </div>
            <div style="display:flex;justify-content:space-between;padding:6px 0;font-family:var(--font-mono);font-size:16px;">
              <span style="color:var(--text-dim);">${esc(payload.spec_3_k)}</span><span class="tabular" style="font-weight:700;color:var(--accent);">${esc(payload.spec_3_v)}</span>
            </div>
          </div>
        `;

        const canvas = stage.querySelector("#wfCanvas");
        const c2d = canvas.getContext("2d");
        const azEl = stage.querySelector("#wfAzimuth");
        const hdr = stage.querySelector("#wfHdr");
        const pill = stage.querySelector("#wfPill");
        const specs = stage.querySelector("#wfSpecs");

        // Build procedural hull mesh (rings along X axis + longitudinal stringers + conning tower / fin)
        const slices = 15;
        const sides = 14;
        const rings = [];
        for (let i = 0; i < slices; i++) {
          const u = i / (slices - 1); // 0..1
          const x = lerp(-2.1, 2.1, u);
          // Tapered hydrodynamic hull profile
          const r = Math.sin(Math.pow(u, 0.72) * Math.PI) * 0.62 + 0.06;
          const ring = [];
          for (let j = 0; j < sides; j++) {
            const a = (j / sides) * Math.PI * 2;
            ring.push([x, Math.cos(a) * r, Math.sin(a) * r]);
          }
          rings.push(ring);
        }
        // Dorsal sail / fin box
        const sail = [
          [-0.35, -0.58, -0.10], [0.22, -0.58, -0.10], [0.14, -1.05, -0.07], [-0.25, -1.05, -0.07],
          [-0.35, -0.58,  0.10], [0.22, -0.58,  0.10], [0.14, -1.05,  0.07], [-0.25, -1.05,  0.07]
        ];

        return function update(t, dur) {
          const e = envelope(t, dur, 0.42, 0.30);
          const accentColor = getComputedStyle(document.documentElement).getPropertyValue("--accent").trim() || "#D97706";

          c2d.clearRect(0, 0, 1920, 1080);
          c2d.save();
          c2d.globalAlpha = e.vis;

          const rotY = 0.55 + t * 0.30;
          const rotX = 0.24 + Math.sin(t * 0.6) * 0.06;
          const cx = 1080, cy = 545;

          // Draw turntable ground reference ellipse
          c2d.strokeStyle = "rgba(148, 163, 184, 0.20)";
          c2d.lineWidth = 1.5;
          c2d.beginPath();
          for (let k = 0; k <= 48; k++) {
            const a = (k / 48) * Math.PI * 2;
            const gp = project3D([Math.cos(a) * 2.3, 0.95, Math.sin(a) * 2.3], rotX, rotY, 0, cx, cy, 980, 5.4);
            if (k === 0) c2d.moveTo(gp.x, gp.y); else c2d.lineTo(gp.x, gp.y);
          }
          c2d.stroke();

          // Project all hull vertices
          const projRings = rings.map((rg) => rg.map((pt) => project3D(pt, rotX, rotY, 0, cx, cy, 980, 5.4)));

          // Draw cross-sectional bulkhead rings
          for (let i = 0; i < slices; i++) {
            c2d.beginPath();
            c2d.strokeStyle = i === 6 ? accentColor : "rgba(226, 232, 240, 0.42)";
            c2d.lineWidth = i === 6 ? 3.0 : 1.5;
            for (let j = 0; j < sides; j++) {
              const p = projRings[i][j];
              if (j === 0) c2d.moveTo(p.x, p.y); else c2d.lineTo(p.x, p.y);
            }
            c2d.closePath();
            c2d.stroke();
          }

          // Draw longitudinal stringers
          c2d.strokeStyle = V.hexToRgba(accentColor, 0.65);
          c2d.lineWidth = 1.6;
          for (let j = 0; j < sides; j += 2) {
            c2d.beginPath();
            for (let i = 0; i < slices; i++) {
              const p = projRings[i][j];
              if (i === 0) c2d.moveTo(p.x, p.y); else c2d.lineTo(p.x, p.y);
            }
            c2d.stroke();
          }

          // Draw dorsal structure
          const ps = sail.map((pt) => project3D(pt, rotX, rotY, 0, cx, cy, 980, 5.4));
          const sailEdges = [[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]];
          c2d.strokeStyle = accentColor;
          c2d.lineWidth = 2.2;
          sailEdges.forEach(([a, b]) => {
            c2d.beginPath();
            c2d.moveTo(ps[a].x, ps[a].y);
            c2d.lineTo(ps[b].x, ps[b].y);
            c2d.stroke();
          });

          c2d.restore();

          const deg = Math.round(((rotY * 180 / Math.PI) % 360 + 360) % 360);
          azEl.textContent = `AZIMUTH: ${String(deg).padStart(3, "0")}°`;
          hdr.style.opacity = e.vis.toFixed(4);
          pill.style.opacity = e.vis.toFixed(4);
          specs.style.opacity = (stagger(t, 0.15, 0.4) * (1 - e.exit)).toFixed(4);
        };
      }
    },

    /* ----------------------------------------------------------------------
     * 12. CODE_THERMAL_HEATMAP_FLOW (Bonus Family 2 Rescue Template #43)
     * Clean 2-primary + 1-accent thermal dissipation & airflow vector cutaway.
     * ---------------------------------------------------------------------- */
    CODE_THERMAL_HEATMAP_FLOW: {
      default_mode: "full_rescue",
      default_duration_sec: 4.6,
      default_payload: {
        eyebrow: "THERMODYNAMIC DISSIPATION RESCUE",
        title: "BOUNDARY LAYER HEAT FLUX SPIKE",
        peak_temp: "1,420 °C CORE",
        gradient_note: "COOLING DUCT STAGNATION ZONE"
      },
      mount(stage, payload, ctx) {
        stage.innerHTML = `
          ${rescueBackdropHtml(ctx.mode)}
          <div class="safe-tl" data-safe="true" id="thHdr">
            <div class="v10-eyebrow">${esc(payload.eyebrow)}</div>
            <div class="v10-h1" style="margin-top:6px;">${esc(payload.title)}</div>
          </div>
          <div class="safe-tr" data-safe="true" id="thPill">
            <div class="v10-pill-badge">
              <span class="v10-status-dot" style="background:#DC2626;"></span>
              <span class="tabular" style="font-family:var(--font-mono);font-size:19px;font-weight:800;">${esc(payload.peak_temp)}</span>
            </div>
          </div>

          <div class="v10-glass-card" data-safe="true" id="thMain"
               style="position:absolute;left:96px;right:96px;top:220px;bottom:110px;padding:36px 48px;display:flex;flex-direction:column;justify-content:space-between;">
            ${cornersHtml()}
            <svg viewBox="0 0 1600 540" width="100%" height="540">
              <defs>
                <radialGradient id="thCore" cx="56%" cy="50%" r="36%">
                  <stop offset="0%" stop-color="#DC2626" stop-opacity="0.72"/>
                  <stop offset="52%" stop-color="#D97706" stop-opacity="0.34"/>
                  <stop offset="100%" stop-color="#0F172A" stop-opacity="0.0"/>
                </radialGradient>
              </defs>
              <rect x="60" y="60" width="1480" height="420" rx="16" fill="rgba(7,15,26,0.9)" stroke="rgba(148,163,184,0.3)" stroke-width="2"/>
              <rect x="60" y="60" width="1480" height="420" rx="16" fill="url(#thCore)" id="thGlow"/>
              <!-- Streamlines -->
              <path id="thS1" d="M 110 170 C 420 170, 620 110, 900 110 C 1180 110, 1320 170, 1490 170" fill="none" stroke="var(--accent)" stroke-width="4" stroke-dasharray="22 14"/>
              <path id="thS2" d="M 110 270 C 460 270, 660 270, 900 270 C 1140 270, 1320 270, 1490 270" fill="none" stroke="#FCA5A5" stroke-width="5" stroke-dasharray="26 14"/>
              <path id="thS3" d="M 110 370 C 420 370, 620 430, 900 430 C 1180 430, 1320 370, 1490 370" fill="none" stroke="var(--accent)" stroke-width="4" stroke-dasharray="22 14"/>
              <!-- Baffle Obstacle -->
              <rect x="830" y="175" width="130" height="190" rx="14" fill="#1E293B" stroke="#F8FAFC" stroke-width="3"/>
            </svg>
            <div style="display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:18px;color:var(--text-muted);">
              <span>${esc(payload.gradient_note)}</span>
              <span class="tabular" style="color:var(--accent);">LAMINAR -> TURBULENT SEPARATION</span>
            </div>
          </div>
        `;
        const s1 = stage.querySelector("#thS1");
        const s2 = stage.querySelector("#thS2");
        const s3 = stage.querySelector("#thS3");
        const glow = stage.querySelector("#thGlow");
        const main = stage.querySelector("#thMain");
        const hdr = stage.querySelector("#thHdr");
        const pill = stage.querySelector("#thPill");

        return function update(t, dur) {
          const e = envelope(t, dur, 0.40, 0.28);
          const off = (-t * 110).toFixed(1);
          s1.style.strokeDashoffset = off;
          s2.style.strokeDashoffset = (-t * 150).toFixed(1);
          s3.style.strokeDashoffset = off;
          glow.setAttribute("opacity", (0.78 + Math.sin(t * 5) * 0.16).toFixed(3));
          hdr.style.opacity = e.vis.toFixed(4);
          pill.style.opacity = e.vis.toFixed(4);
          main.style.opacity = e.vis.toFixed(4);
        };
      }
    }
  };

  V.registerFamily("family_02", "Mechanical, Engineering & Science Code-Rescue Animations", TEMPLATES);
})(window);

