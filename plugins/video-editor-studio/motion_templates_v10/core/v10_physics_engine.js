/* ============================================================================
 * Video Editor OS v10.1 — Pure Offline Physics, Easing, 3D Projection & DNA Engine
 * ZERO External CDN Dependencies | 100% Deterministic at window.seekTo(t)
 * ============================================================================ */
(function (global) {
  "use strict";

  function clamp(v, lo, hi) {
    return Math.max(lo, Math.min(hi, v));
  }

  function lerp(a, b, t) {
    return a + (b - a) * t;
  }

  function invLerp(a, b, v) {
    if (Math.abs(b - a) < 1e-9) return 0;
    return clamp((v - a) / (b - a), 0, 1);
  }

  function remap(inLo, inHi, outLo, outHi, v) {
    return lerp(outLo, outHi, invLerp(inLo, inHi, v));
  }

  // Exact Newton-Raphson Cubic-Bezier solver (Cinema Easing Law)
  function cubicBezier(p1x, p1y, p2x, p2y) {
    function sampleX(t) {
      return ((1 - 3 * p2x + 3 * p1x) * t + (3 * p2x - 6 * p1x)) * t * t + 3 * p1x * t;
    }
    function sampleY(t) {
      return ((1 - 3 * p2y + 3 * p1y) * t + (3 * p2y - 6 * p1y)) * t * t + 3 * p1y * t;
    }
    function derivX(t) {
      return (3 * (1 - 3 * p2x + 3 * p1x) * t + 2 * (3 * p2x - 6 * p1x)) * t + 3 * p1x;
    }
    return function (x) {
      if (x <= 0) return 0;
      if (x >= 1) return 1;
      let t = x;
      for (let i = 0; i < 7; i++) {
        const dx = sampleX(t) - x;
        const d = derivX(t);
        if (Math.abs(dx) < 1e-6 || Math.abs(d) < 1e-6) break;
        t = clamp(t - dx / d, 0, 1);
      }
      return sampleY(t);
    };
  }

  // Mandated Cinema Curves (Anti-Slop Constitution Law 2)
  const easeOutCinema = cubicBezier(0.16, 1.0, 0.3, 1.0);
  const easeInCinema = cubicBezier(0.7, 0.0, 0.84, 0.0);
  const easeInOutCinema = cubicBezier(0.65, 0.0, 0.35, 1.0);

  // Analytical Critically Damped Spring (zeta = 1.0 -> zero cartoon bounce!)
  function criticallyDampedSpring(elapsedSec, omega = 14.0) {
    if (elapsedSec <= 0) return 0;
    const wt = omega * elapsedSec;
    return clamp(1 - (1 + wt) * Math.exp(-wt), 0, 1);
  }

  // Slightly firm mechanical stamp settle (max 2.5% tactile micro-compression, non-cartoon)
  function mechanicalStampSettle(elapsedSec, durationSec = 0.24) {
    if (elapsedSec <= 0) return 0;
    const p = clamp(elapsedSec / Math.max(0.05, durationSec), 0, 1);
    return easeOutCinema(p);
  }

  // Standard entrance / hold / exit envelope
  function envelope(t, dur, inSec = 0.44, outSec = 0.30) {
    const safeDur = Math.max(0.4, Number(dur || 4.0));
    const enter = easeOutCinema(clamp(t / Math.max(0.05, inSec), 0, 1));
    const exitStart = Math.max(inSec, safeDur - outSec);
    const exit = t >= exitStart ? easeInCinema(clamp((t - exitStart) / Math.max(0.05, outSec), 0, 1)) : 0;
    const vis = clamp(enter * (1 - exit), 0, 1);
    const prog = clamp(t / safeDur, 0, 1);
    const ambientScale = lerp(1.0, 1.022, prog);
    const ambientY = Math.sin(prog * Math.PI) * -2.8;
    return { enter, exit, vis, prog, ambientScale, ambientY };
  }

  // Staggered sub-element reveal progress
  function stagger(t, delaySec, spanSec = 0.42) {
    return easeOutCinema(clamp((t - delaySec) / Math.max(0.05, spanSec), 0, 1));
  }

  // Deterministic seeded PRNG (Mulberry32) so wave/grain/spark visuals never vary across runs
  function mulberry32(seed) {
    let a = seed >>> 0;
    return function () {
      let t = (a += 0x6d2b79f5);
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  // HTML escape & banned meta-word sanitizer
  const BANNED_META_RE = /\b(POST-EDIT|EDIT-ONLY|TELEMETRY|OVERLAY)\b/gi;
  const META_REPLACEMENTS = {
    "post-edit": "VERIFIED",
    "edit-only": "ARCHIVE",
    "telemetry": "READOUT",
    "overlay": "LAYER"
  };

  function cleanText(raw) {
    return String(raw ?? "").replace(BANNED_META_RE, (m) => {
      return META_REPLACEMENTS[m.toLowerCase()] || "RECORD";
    });
  }

  function esc(s) {
    return cleanText(s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function fmtNum(n, decimals = 0) {
    const val = Number(n);
    if (!Number.isFinite(val)) return "0";
    return val.toLocaleString("en-US", {
      minimumFractionDigits: decimals,
      maximumFractionDigits: decimals
    });
  }

  function hexToRgba(hex, alpha = 1.0) {
    const h = String(hex || "#D97706").replace("#", "").trim();
    let r = 217, g = 119, b = 6;
    if (h.length === 3) {
      r = parseInt(h[0] + h[0], 16);
      g = parseInt(h[1] + h[1], 16);
      b = parseInt(h[2] + h[2], 16);
    } else if (h.length >= 6) {
      r = parseInt(h.slice(0, 2), 16);
      g = parseInt(h.slice(2, 4), 16);
      b = parseInt(h.slice(4, 6), 16);
    }
    if ([r, g, b].some(Number.isNaN)) {
      r = 217; g = 119; b = 6;
    }
    return `rgba(${r}, ${g}, ${b}, ${clamp(alpha, 0, 1).toFixed(3)})`;
  }

  // Pure offline 3D perspective projection utility for procedural Canvas/SVG wireframes
  function project3D(pt, rotX, rotY, rotZ, cx, cy, fov = 680, camDist = 4.6) {
    let x = pt[0], y = pt[1], z = pt[2];
    // Rotate around Y
    const cyA = Math.cos(rotY), syA = Math.sin(rotY);
    let x1 = x * cyA + z * syA;
    let z1 = -x * syA + z * cyA;
    // Rotate around X
    const cxA = Math.cos(rotX), sxA = Math.sin(rotX);
    let y2 = y * cxA - z1 * sxA;
    let z2 = y * sxA + z1 * cxA;
    // Rotate around Z
    const czA = Math.cos(rotZ), szA = Math.sin(rotZ);
    let x3 = x1 * czA - y2 * szA;
    let y3 = x1 * szA + y2 * czA;

    const depth = Math.max(0.8, camDist - z2);
    const scale = fov / depth;
    return {
      x: cx + x3 * scale,
      y: cy + y3 * scale,
      z: z2,
      scale: scale
    };
  }

  // Channel Visual DNA Registry (Strictly 2 Primary + 1 Accent Hex)
  const CHANNEL_DNA = {
    CH_001: { slug: "the_opening", primary: "#1E293B", secondary: "#475569", accent: "#C89B6E", bg_dark: "#0B1017", heading: "'Playfair Display', 'Georgia', serif", body: "'Inter', 'Segoe UI', sans-serif" },
    the_opening: { slug: "the_opening", primary: "#1E293B", secondary: "#475569", accent: "#C89B6E", bg_dark: "#0B1017", heading: "'Playfair Display', 'Georgia', serif", body: "'Inter', 'Segoe UI', sans-serif" },
    AST_006: { slug: "the_opening", primary: "#1E293B", secondary: "#475569", accent: "#C89B6E", bg_dark: "#0B1017", heading: "'Playfair Display', 'Georgia', serif", body: "'Inter', 'Segoe UI', sans-serif" },

    CH_002: { slug: "born_in_lore", primary: "#1F2937", secondary: "#7C2D12", accent: "#D9A05B", bg_dark: "#0D1117", heading: "'Bangers', 'Oswald', 'Impact', sans-serif", body: "'Nunito Sans', 'Segoe UI', sans-serif" },
    born_in_lore: { slug: "born_in_lore", primary: "#1F2937", secondary: "#7C2D12", accent: "#D9A05B", bg_dark: "#0D1117", heading: "'Bangers', 'Oswald', 'Impact', sans-serif", body: "'Nunito Sans', 'Segoe UI', sans-serif" },
    AST_004: { slug: "born_in_lore", primary: "#1F2937", secondary: "#7C2D12", accent: "#D9A05B", bg_dark: "#0D1117", heading: "'Bangers', 'Oswald', 'Impact', sans-serif", body: "'Nunito Sans', 'Segoe UI', sans-serif" },
    AST_005: { slug: "born_in_lore", primary: "#1F2937", secondary: "#7C2D12", accent: "#D9A05B", bg_dark: "#0D1117", heading: "'Bangers', 'Oswald', 'Impact', sans-serif", body: "'Nunito Sans', 'Segoe UI', sans-serif" },

    CH_003: { slug: "forgotten_fleet", primary: "#0C2340", secondary: "#64748B", accent: "#B45309", bg_dark: "#071322", heading: "'Oswald', 'Impact', sans-serif", body: "'Source Sans 3', 'Segoe UI', sans-serif" },
    forgotten_fleet: { slug: "forgotten_fleet", primary: "#0C2340", secondary: "#64748B", accent: "#B45309", bg_dark: "#071322", heading: "'Oswald', 'Impact', sans-serif", body: "'Source Sans 3', 'Segoe UI', sans-serif" },
    AST_007: { slug: "forgotten_fleet", primary: "#0C2340", secondary: "#64748B", accent: "#B45309", bg_dark: "#071322", heading: "'Oswald', 'Impact', sans-serif", body: "'Source Sans 3', 'Segoe UI', sans-serif" },

    CH_004: { slug: "beyond_the_blue", primary: "#07131D", secondary: "#0E7490", accent: "#22D3EE", bg_dark: "#040D15", heading: "'Space Grotesk', 'Segoe UI', sans-serif", body: "'IBM Plex Mono', 'Consolas', monospace" },
    beyond_the_blue: { slug: "beyond_the_blue", primary: "#07131D", secondary: "#0E7490", accent: "#22D3EE", bg_dark: "#040D15", heading: "'Space Grotesk', 'Segoe UI', sans-serif", body: "'IBM Plex Mono', 'Consolas', monospace" },
    AST_008: { slug: "beyond_the_blue", primary: "#07131D", secondary: "#0E7490", accent: "#22D3EE", bg_dark: "#040D15", heading: "'Space Grotesk', 'Segoe UI', sans-serif", body: "'IBM Plex Mono', 'Consolas', monospace" },

    CH_005: { slug: "fatally_curious", primary: "#18181B", secondary: "#3F3F46", accent: "#EA580C", bg_dark: "#0B0C10", heading: "'Barlow Condensed', 'Oswald', 'Impact', sans-serif", body: "'Roboto', 'Segoe UI', sans-serif" },
    fatally_curious: { slug: "fatally_curious", primary: "#18181B", secondary: "#3F3F46", accent: "#EA580C", bg_dark: "#0B0C10", heading: "'Barlow Condensed', 'Oswald', 'Impact', sans-serif", body: "'Roboto', 'Segoe UI', sans-serif" },
    AST_009: { slug: "fatally_curious", primary: "#18181B", secondary: "#3F3F46", accent: "#EA580C", bg_dark: "#0B0C10", heading: "'Barlow Condensed', 'Oswald', 'Impact', sans-serif", body: "'Roboto', 'Segoe UI', sans-serif" },

    CH_009: { slug: "grim_history_2d", primary: "#292524", secondary: "#57534E", accent: "#A16207", bg_dark: "#151312", heading: "'Cinzel', 'Georgia', serif", body: "'Atkinson Hyperlegible', 'Segoe UI', sans-serif" },
    grim_history_2d: { slug: "grim_history_2d", primary: "#292524", secondary: "#57534E", accent: "#A16207", bg_dark: "#151312", heading: "'Cinzel', 'Georgia', serif", body: "'Atkinson Hyperlegible', 'Segoe UI', sans-serif" },
    AST_010: { slug: "grim_history_2d", primary: "#292524", secondary: "#57534E", accent: "#A16207", bg_dark: "#151312", heading: "'Cinzel', 'Georgia', serif", body: "'Atkinson Hyperlegible', 'Segoe UI', sans-serif" },

    CH_010: { slug: "lost_motors_archive", primary: "#1E293B", secondary: "#475569", accent: "#D97706", bg_dark: "#07131D", heading: "'Bebas Neue', 'Oswald', 'Impact', sans-serif", body: "'Libre Franklin', 'Segoe UI', sans-serif" },
    lost_motors_archive: { slug: "lost_motors_archive", primary: "#1E293B", secondary: "#475569", accent: "#D97706", bg_dark: "#07131D", heading: "'Bebas Neue', 'Oswald', 'Impact', sans-serif", body: "'Libre Franklin', 'Segoe UI', sans-serif" },
    AST_011: { slug: "lost_motors_archive", primary: "#1E293B", secondary: "#475569", accent: "#D97706", bg_dark: "#07131D", heading: "'Bebas Neue', 'Oswald', 'Impact', sans-serif", body: "'Libre Franklin', 'Segoe UI', sans-serif" },

    CH_011: { slug: "imaginary_survival_pov", primary: "#2F3E3B", secondary: "#64748B", accent: "#D97706", bg_dark: "#0B1922", heading: "'Teko', 'Oswald', 'Impact', sans-serif", body: "'Inter Tight', 'Segoe UI', sans-serif" },
    imaginary_survival_pov: { slug: "imaginary_survival_pov", primary: "#2F3E3B", secondary: "#64748B", accent: "#D97706", bg_dark: "#0B1922", heading: "'Teko', 'Oswald', 'Impact', sans-serif", body: "'Inter Tight', 'Segoe UI', sans-serif" },
    AST_012: { slug: "imaginary_survival_pov", primary: "#2F3E3B", secondary: "#64748B", accent: "#D97706", bg_dark: "#0B1922", heading: "'Teko', 'Oswald', 'Impact', sans-serif", body: "'Inter Tight', 'Segoe UI', sans-serif" },

    CH_012: { slug: "iron_chronicle_3d", primary: "#1E293B", secondary: "#5E7A99", accent: "#60A5FA", bg_dark: "#09111A", heading: "'Chakra Petch', 'Oswald', 'Segoe UI', sans-serif", body: "'Public Sans', 'Segoe UI', sans-serif" },
    iron_chronicle_3d: { slug: "iron_chronicle_3d", primary: "#1E293B", secondary: "#5E7A99", accent: "#60A5FA", bg_dark: "#09111A", heading: "'Chakra Petch', 'Oswald', 'Segoe UI', sans-serif", body: "'Public Sans', 'Segoe UI', sans-serif" },
    AST_003: { slug: "iron_chronicle_3d", primary: "#1E293B", secondary: "#5E7A99", accent: "#B56A2C", bg_dark: "#09111A", heading: "'Chakra Petch', 'Oswald', 'Segoe UI', sans-serif", body: "'Public Sans', 'Segoe UI', sans-serif" },
    unreal_dark3d_aviation: { slug: "unreal_dark3d_aviation", primary: "#1F2933", secondary: "#5E7A99", accent: "#B56A2C", bg_dark: "#09111A", heading: "'Chakra Petch', 'Oswald', 'Segoe UI', sans-serif", body: "'Public Sans', 'Segoe UI', sans-serif" },

    CH_014: { slug: "pov_science_explores", primary: "#071726", secondary: "#334155", accent: "#22D3EE", bg_dark: "#071726", heading: "'Outfit', 'Segoe UI', sans-serif", body: "'Fira Code', 'Consolas', monospace" },
    pov_science_explores: { slug: "pov_science_explores", primary: "#071726", secondary: "#334155", accent: "#22D3EE", bg_dark: "#071726", heading: "'Outfit', 'Segoe UI', sans-serif", body: "'Fira Code', 'Consolas', monospace" },
    AST_013: { slug: "pov_science_explores", primary: "#071726", secondary: "#334155", accent: "#22D3EE", bg_dark: "#071726", heading: "'Outfit', 'Segoe UI', sans-serif", body: "'Fira Code', 'Consolas', monospace" },

    AST_001: { slug: "three_brothers_anime", primary: "#1C2D45", secondary: "#7D725E", accent: "#C98532", bg_dark: "#0E1724", heading: "'Cinzel', 'Georgia', serif", body: "'Inter', 'Segoe UI', sans-serif" },
    three_brothers_anime: { slug: "three_brothers_anime", primary: "#1C2D45", secondary: "#7D725E", accent: "#C98532", bg_dark: "#0E1724", heading: "'Cinzel', 'Georgia', serif", body: "'Inter', 'Segoe UI', sans-serif" },

    AST_002: { slug: "salman_farsi_anime", primary: "#1E324A", secondary: "#4D6778", accent: "#D4882E", bg_dark: "#0F1A28", heading: "'Cinzel', 'Georgia', serif", body: "'Inter', 'Segoe UI', sans-serif" },
    salman_farsi_anime: { slug: "salman_farsi_anime", primary: "#1E324A", secondary: "#4D6778", accent: "#D4882E", bg_dark: "#0F1A28", heading: "'Cinzel', 'Georgia', serif", body: "'Inter', 'Segoe UI', sans-serif" }
  };

  // Shared Rescue Backdrop HTML builder (only paints opaque slate in full_rescue mode)
  function rescueBackdropHtml(mode) {
    if (mode !== "full_rescue") return "";
    return `
      <div class="bg-bleed rescue-grid" data-bleed="true"></div>
      <div class="bg-bleed rescue-subgrid" data-bleed="true"></div>
      <div class="bg-bleed rescue-vignette" data-bleed="true"></div>
      <div class="bg-bleed film-grain-overlay" data-bleed="true"></div>
    `;
  }

  function cornersHtml() {
    return `<span class="v10-corner tl"></span><span class="v10-corner tr"></span><span class="v10-corner bl"></span><span class="v10-corner br"></span>`;
  }

  // Global Template Registry shared across all 8 family modules
  const REGISTRY = {};

  function registerFamily(familyId, familyName, templatesObj) {
    Object.keys(templatesObj).forEach((tplId) => {
      REGISTRY[tplId] = {
        ...templatesObj[tplId],
        template_id: tplId,
        family_id: familyId,
        family: familyName
      };
    });
  }

  global.V10 = {
    clamp,
    lerp,
    invLerp,
    remap,
    cubicBezier,
    easeOutCinema,
    easeInCinema,
    easeInOutCinema,
    criticallyDampedSpring,
    mechanicalStampSettle,
    envelope,
    stagger,
    mulberry32,
    cleanText,
    esc,
    fmtNum,
    hexToRgba,
    project3D,
    CHANNEL_DNA,
    rescueBackdropHtml,
    cornersHtml,
    REGISTRY,
    registerFamily
  };
})(window);
