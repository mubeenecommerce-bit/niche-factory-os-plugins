"""Procedural clean WAV SFX + Ambient BGM Fallback generator using FFmpeg."""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import media_tools as mt  # noqa: E402

BUILTIN_SFX_SPECS: dict[str, tuple[str, str]] = {
    "whoosh.wav": (
        "anoisesrc=color=pink:duration=0.38:sample_rate=48000",
        "bandpass=f=700:w=500,afade=t=in:st=0:d=0.14,afade=t=out:st=0.18:d=0.20,volume=0.55",
    ),
    "pop.wav": (
        "sine=frequency=520:duration=0.11:sample_rate=48000",
        "asetrate=48000*1.15,aresample=48000,afade=t=in:st=0:d=0.01,afade=t=out:st=0.04:d=0.07,volume=0.45",
    ),
    "chime.wav": (
        "sine=frequency=880:duration=0.45:sample_rate=48000",
        "afade=t=in:st=0:d=0.015,afade=t=out:st=0.12:d=0.33,volume=0.35",
    ),
    "tick.wav": (
        "sine=frequency=1200:duration=0.05:sample_rate=48000",
        "afade=t=out:st=0.01:d=0.04,volume=0.40",
    ),
    "thud_soft.wav": (
        "sine=frequency=110:duration=0.24:sample_rate=48000",
        "afade=t=in:st=0:d=0.01,afade=t=out:st=0.06:d=0.18,volume=0.50",
    ),
    "riser.wav": (
        "anoisesrc=color=pink:duration=0.90:sample_rate=48000",
        "highpass=f=220,lowpass=f=2200,afade=t=in:st=0:d=0.75,afade=t=out:st=0.78:d=0.12,volume=0.38",
    ),
    # === Motion Graphics Paired SFX Library (Section 8 — 80Hz high-pass except deep_boom_sub!) ===
    "deep_boom_sub.wav": (
        "sine=frequency=58:duration=0.85:sample_rate=48000",
        "lowpass=f=180,afade=t=in:st=0:d=0.02,afade=t=out:st=0.15:d=0.70,volume=0.58",
    ),
    "cinematic_riser.wav": (
        "anoisesrc=color=pink:duration=1.10:sample_rate=48000",
        "highpass=f=80,bandpass=f=900:w=700,afade=t=in:st=0:d=0.95,afade=t=out:st=0.98:d=0.12,volume=0.40",
    ),
    "mech_typewriter_burst.wav": (
        "aevalsrc='0.35*sin(2*PI*2200*t)*exp(-45*mod(t,0.065))':s=48000:d=0.32",
        "highpass=f=80,bandpass=f=1800:w=900,afade=t=out:st=0.26:d=0.06,volume=0.42",
    ),
    "digital_chirp.wav": (
        "aevalsrc='0.35*sin(2*PI*(1400+1600*t)*t)':s=48000:d=0.16",
        "highpass=f=80,afade=t=in:st=0:d=0.01,afade=t=out:st=0.06:d=0.10,volume=0.36",
    ),
    "soft_whoosh_in.wav": (
        "anoisesrc=color=pink:duration=0.42:sample_rate=48000",
        "highpass=f=80,bandpass=f=560:w=420,afade=t=in:st=0:d=0.16,afade=t=out:st=0.20:d=0.22,volume=0.44",
    ),
    "tick_subtle.wav": (
        "sine=frequency=1650:duration=0.045:sample_rate=48000",
        "highpass=f=80,afade=t=out:st=0.008:d=0.037,volume=0.32",
    ),
    "sonar_ping_soft.wav": (
        "sine=frequency=1320:duration=1.15:sample_rate=48000",
        "highpass=f=80,afade=t=in:st=0:d=0.015,afade=t=out:st=0.08:d=1.07,volume=0.34",
    ),
    "paper_slide.wav": (
        "anoisesrc=color=white:duration=0.34:sample_rate=48000",
        "highpass=f=80,bandpass=f=2400:w=1200,afade=t=in:st=0:d=0.05,afade=t=out:st=0.10:d=0.24,volume=0.28",
    ),
    "marker_swipe.wav": (
        "anoisesrc=color=white:duration=0.28:sample_rate=48000",
        "highpass=f=80,bandpass=f=3200:w=1500,afade=t=in:st=0:d=0.03,afade=t=out:st=0.10:d=0.18,volume=0.24",
    ),
    "hud_open_click.wav": (
        "aevalsrc='0.35*sin(2*PI*1100*t)*exp(-40*t)+0.25*sin(2*PI*2200*t)*exp(-55*t)':s=48000:d=0.12",
        "highpass=f=80,afade=t=out:st=0.03:d=0.09,volume=0.36",
    ),
    "sharp_whoosh_short.wav": (
        "anoisesrc=color=pink:duration=0.26:sample_rate=48000",
        "highpass=f=80,bandpass=f=1100:w=800,afade=t=in:st=0:d=0.06,afade=t=out:st=0.10:d=0.16,volume=0.48",
    ),
}

# Clean 24-second seamless ambient BGM beds used ONLY when user's music folder is empty
BUILTIN_BGM_FALLBACK_SPECS: dict[str, str] = {
    "fallback_warm_acoustic.wav": (
        "aevalsrc="
        "'0.12*sin(2*PI*220*t)+0.09*sin(2*PI*277.18*t)+0.08*sin(2*PI*329.63*t)+0.05*sin(2*PI*440*t)"
        "*(0.65+0.35*sin(2*PI*0.125*t))'"
        ":s=48000:d=24"
    ),
    "fallback_ambient_minimal.wav": (
        "aevalsrc="
        "'0.11*sin(2*PI*146.83*t)+0.09*sin(2*PI*220*t)+0.07*sin(2*PI*261.63*t)"
        "*(0.70+0.30*sin(2*PI*0.083*t))'"
        ":s=48000:d=24"
    ),
    "fallback_dark_tension.wav": (
        "aevalsrc="
        "'0.13*sin(2*PI*73.42*t)+0.09*sin(2*PI*110*t)+0.06*sin(2*PI*130.81*t)"
        "*(0.75+0.25*sin(2*PI*0.166*t))'"
        ":s=48000:d=24"
    ),
}


def ensure_builtin_sfx(sfx_dir: str | Path) -> list[str]:
    """Generate clean copyright-free SFX files if missing in sfx_dir."""
    out = Path(sfx_dir)
    out.mkdir(parents=True, exist_ok=True)
    ffmpeg = mt.find_ffmpeg()
    created: list[str] = []
    for fname, (src, af) in BUILTIN_SFX_SPECS.items():
        target = out / fname
        if target.is_file() and target.stat().st_size > 1000:
            created.append(str(target))
            continue
        cmd = [ffmpeg, "-y", "-f", "lavfi", "-i", src, "-af", af, "-ac", "2", "-ar", "48000", str(target)]
        res = mt.run_proc(cmd, timeout=30)
        if res.returncode == 0 and target.is_file():
            created.append(str(target))
    return created


def ensure_builtin_bgm_fallbacks(sfx_dir: str | Path) -> list[str]:
    """Generate clean ambient loopable fallback BGM beds inside sfx_dir/bgm_fallback (used ONLY if user music folder has 0 tracks)."""
    out = Path(sfx_dir) / "bgm_fallback"
    out.mkdir(parents=True, exist_ok=True)
    ffmpeg = mt.find_ffmpeg()
    created: list[str] = []
    for fname, src in BUILTIN_BGM_FALLBACK_SPECS.items():
        target = out / fname
        if target.is_file() and target.stat().st_size > 20_000:
            created.append(str(target))
            continue
        af = "lowpass=f=1100,afade=t=in:st=0:d=1.2,afade=t=out:st=22.8:d=1.2,volume=0.45"
        cmd = [ffmpeg, "-y", "-f", "lavfi", "-i", src, "-af", af, "-ac", "2", "-ar", "48000", str(target)]
        res = mt.run_proc(cmd, timeout=45)
        if res.returncode == 0 and target.is_file():
            created.append(str(target))
    return created
