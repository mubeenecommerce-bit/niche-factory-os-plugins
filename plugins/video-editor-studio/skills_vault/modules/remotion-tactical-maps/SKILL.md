---
name: remotion-tactical-maps
version: 1.0.0
roi_score: 95
workflow_scope: faceless
source: remotion-dev/skills (offline pure-SVG/JS geographic & bathymetric motion patterns)
---

# Remotion-Pattern Tactical Maps, Sonar & Depth Rails (`remotion-tactical-maps` · v10.1 Vault Module)

> **1-Line Progressive-Disclosure Trigger:** Vox map routes, arcs, sonar, depth rails.
> **STRICT FACELESS-ONLY SCOPE:** Load ONLY when `workflow_type == 'faceless'`. NEVER invoke inside `--workflow slow_english` jobs!

## 1. Needs-First Coverage & Mapped Channels
- **5-Gate Audit Score:** **`95 / 100` (5/5 Gates PASS)**
- **Mapped Channels:** `CH_003..012`, `AST_002`
- **Powered `v10` Broadcast Templates / Buses:** `VOX_TACTICAL_MAP_ROUTE`, `TRANSATLANTIC_EXPORT_ARC`, `NAUTICAL_SONAR_RADAR_SWEEP`, `TERRITORY_HIGHLIGHT_ZOOM`, `VERTICAL_DEPTH_ALTITUDE_RAIL`

## 2. Operational Engineering Rules (100% Local / Anti-Slop Enforced)
1. Render contour/topographic grids locally in vector SVG paths (zero external Mapbox/Google Maps API keys or tile CDNs!).
2. Animate curved quadratic/cubic Bezier trajectories while pinning the active waypoint beacon via `SVGPathElement.getPointAtLength(p * L)`.
3. Vertical depth/altitude rails MUST anchor at `right: 56px` with `white-space: nowrap` meter/foot readouts so digits never clip.
4. Sonar sweep uses subtle conical alpha gradient (`0 -> 22%` opacity `--accent`) rotating smoothly at `0.35 rev/sec`.

## 3. Broadcast Safe-Zone & Brand Palette Contract
- **Palette Binding:** Inherit `--primary`, `--secondary`, `--accent`, and `--bg-dark` (`#07131d` / `#071726`) from the active channel's `CHANNEL_IDENTITY.json` / `AST_*` lock (strict `2 + 1` colors; **0 rainbow math slop**).
- **Safe-Zone Box:** Keep all `[data-safe='true']` text, badges, and chart labels inside `x >= 56, y >= 44, right <= 1864, bottom <= 1008` (`1920x1080`) with `white-space: nowrap` on pills.
- **Deterministic Clock:** Drive every visual state from `window.seekTo(t)` after `await document.fonts.ready`.
