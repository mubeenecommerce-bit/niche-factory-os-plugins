"""Build Left-vs-Right side-by-side PNG contact sheets + HTML viewer for Step 4 Verification Gate."""

from __future__ import annotations

import argparse
import html
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def _list_images(folder: Path) -> list[Path]:
    if not folder.exists():
        return []
    return sorted(p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS)


def _fit_cover(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    rgb = img.convert("RGB")
    src_w, src_h = rgb.size
    ratio = max(target_w / max(src_w, 1), target_h / max(src_h, 1))
    new_w, new_h = int(src_w * ratio), int(src_h * ratio)
    resized = rgb.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = max(0, (new_w - target_w) // 2)
    top = max(0, (new_h - target_h) // 2)
    return resized.crop((left, top, left + target_w, top + target_h))


def _placeholder(w: int, h: int, text: str) -> Image.Image:
    im = Image.new("RGB", (w, h), (30, 41, 59))
    draw = ImageDraw.Draw(im)
    draw.rectangle([4, 4, w - 5, h - 5], outline=(71, 85, 105), width=2)
    draw.text((20, h // 2 - 8), text, fill=(148, 163, 184))
    return im


def build_contact_sheets(
    comp_dir: Path,
    ours_dir: Path,
    out_dir: Path,
    title: str = "2-Minute Verification Gate",
    pairs_per_sheet: int = 8,
) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    comp_imgs = _list_images(comp_dir)
    ours_imgs = _list_images(ours_dir)
    total = max(len(comp_imgs), len(ours_imgs))
    if total == 0:
        raise RuntimeError("No images found in competitor or our frames folders.")

    thumb_w, thumb_h = 480, 270
    gap = 14
    pad = 24
    header_h = 64
    label_h = 26
    sheet_w = pad * 2 + thumb_w * 2 + gap * 2 + 64
    font = ImageFont.load_default()

    sheets_written: list[Path] = []
    for sheet_idx in range(0, total, pairs_per_sheet):
        chunk_count = min(pairs_per_sheet, total - sheet_idx)
        sheet_h = header_h + pad + chunk_count * (thumb_h + label_h + gap) + pad
        canvas = Image.new("RGB", (sheet_w, sheet_h), (15, 23, 42))
        draw = ImageDraw.Draw(canvas)

        page_num = (sheet_idx // pairs_per_sheet) + 1
        draw.rectangle([0, 0, sheet_w, header_h], fill=(30, 41, 59))
        draw.text((pad, 22), f"{title}  |  Sheet {page_num}  (LEFT: Competitor  |  RIGHT: Our Flow 3.1)", fill=(248, 250, 252), font=font)

        for row_i in range(chunk_count):
            idx = sheet_idx + row_i
            y = header_h + pad + row_i * (thumb_h + label_h + gap)
            draw.text((pad, y + thumb_h // 2 - 6), f"#{idx+1:02d}", fill=(56, 189, 248), font=font)

            left_x = pad + 50
            right_x = left_x + thumb_w + gap

            if idx < len(comp_imgs):
                with Image.open(comp_imgs[idx]) as im:
                    left_im = _fit_cover(im, thumb_w, thumb_h)
                left_lbl = f"COMP: {comp_imgs[idx].name}"
            else:
                left_im = _placeholder(thumb_w, thumb_h, "MISSING COMPETITOR FRAME")
                left_lbl = "COMP: MISSING"

            if idx < len(ours_imgs):
                with Image.open(ours_imgs[idx]) as im:
                    right_im = _fit_cover(im, thumb_w, thumb_h)
                right_lbl = f"OURS: {ours_imgs[idx].name}"
            else:
                right_im = _placeholder(thumb_w, thumb_h, "PENDING FLOW FRAME")
                right_lbl = "OURS: MISSING"

            canvas.paste(left_im, (left_x, y))
            canvas.paste(right_im, (right_x, y))
            draw.text((left_x + 4, y + thumb_h + 6), left_lbl, fill=(203, 213, 225), font=font)
            draw.text((right_x + 4, y + thumb_h + 6), right_lbl, fill=(134, 239, 172), font=font)

        out_png = out_dir / f"compare_sheet_{page_num:02d}.png"
        canvas.save(out_png, "PNG")
        sheets_written.append(out_png)

    # Interactive HTML viewer
    rows_html = []
    for idx in range(total):
        c_tag = (
            f'<img src="{html.escape(comp_imgs[idx].resolve().as_uri())}" alt="Comp {idx+1}">'
            if idx < len(comp_imgs)
            else '<div class="missing">MISSING</div>'
        )
        o_tag = (
            f'<img src="{html.escape(ours_imgs[idx].resolve().as_uri())}" alt="Ours {idx+1}">'
            if idx < len(ours_imgs)
            else '<div class="missing">PENDING</div>'
        )
        c_name = html.escape(comp_imgs[idx].name) if idx < len(comp_imgs) else "MISSING"
        o_name = html.escape(ours_imgs[idx].name) if idx < len(ours_imgs) else "PENDING"
        rows_html.append(
            f"""
            <div class="row">
              <div class="badge">SC_{idx+1:03d}</div>
              <div class="card">{c_tag}<div class="cap">COMP · {c_name}</div></div>
              <div class="card">{o_tag}<div class="cap ours">OURS · {o_name}</div></div>
            </div>"""
        )

    report_html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<style>
  body {{ margin:0; font-family:'Segoe UI',system-ui,sans-serif; background:#0f172a; color:#f8fafc; }}
  header {{ position:sticky; top:0; background:#1e293b; border-bottom:1px solid #334155; padding:16px 24px; z-index:10; }}
  h1 {{ margin:0 0 4px; font-size:20px; }}
  p {{ margin:0; color:#94a3b8; font-size:13px; }}
  .wrap {{ max-width:1360px; margin:20px auto; padding:0 16px; display:flex; flex-direction:column; gap:16px; }}
  .row {{ display:grid; grid-template-columns:80px 1fr 1fr; gap:12px; align-items:center; background:#1e293b; padding:12px; border-radius:10px; border:1px solid #334155; }}
  .badge {{ font-weight:700; color:#38bdf8; text-align:center; font-size:14px; }}
  .card img {{ width:100%; aspect-ratio:16/9; object-fit:cover; border-radius:6px; display:block; background:#0f172a; }}
  .missing {{ width:100%; aspect-ratio:16/9; display:flex; align-items:center; justify-content:center; background:#0f172a; color:#64748b; border:1px dashed #475569; border-radius:6px; }}
  .cap {{ margin-top:6px; font-size:12px; color:#cbd5e1; }}
  .cap.ours {{ color:#86efac; }}
</style>
</head>
<body>
<header>
  <h1>{html.escape(title)}</h1>
  <p>Competitor frames: {len(comp_imgs)} | Our Flow 3.1 frames: {len(ours_imgs)} | Check for white-wash, 4-grid leak, UI bars, and 1:1 style match.</p>
</header>
<div class="wrap">{''.join(rows_html)}</div>
</body>
</html>"""
    html_path = out_dir / "verification_report.html"
    html_path.write_text(report_html, encoding="utf-8")

    return {
        "competitor_count": len(comp_imgs),
        "our_count": len(ours_imgs),
        "sheets": [str(p) for p in sheets_written],
        "html_report": str(html_path),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate side-by-side verification screenshots")
    parser.add_argument("--comp", required=True, help="Competitor frames folder")
    parser.add_argument("--ours", required=True, help="Our Flow frames folder")
    parser.add_argument("--out", required=True, help="Output folder for PNG contact sheets + HTML")
    parser.add_argument("--title", default="2-Minute Verification Gate")
    parser.add_argument("--per-sheet", type=int, default=8)
    args = parser.parse_args()
    try:
        res = build_contact_sheets(Path(args.comp), Path(args.ours), Path(args.out), args.title, args.per_sheet)
        print(f"OK: {len(res['sheets'])} PNG sheet(s) + HTML viewer -> {res['html_report']}")
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
