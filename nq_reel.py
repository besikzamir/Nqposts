# NQ Trader's Instagram Reel (1080x1920, 30fps) using the nq_design templates.
# Usage: python3 nq_reel.py reel.json out.mp4 [--preview DIR] [--music file.m4a]
# reel.json: {"index": <running content number> | "template": "<name>", "variant": 0-2, "seed": 1,
#   "hook": {"category", "title", "subtitle", optional "image": real screenshot path (e.g. the owner's
#            TradingView chart) shown in a moving top panel, optional "image_crop": [x0, y0, x1, y1]},
#   "items": [{"title", "text"}, ...],          # 2-5 items
#   "item_label": "טעות",                        # footer "<label> 1 מתוך 3"
#   "cta": {"title", "subtitle", "footer"}}
# Without --music a silent AAC track is added (Instagram expects an audio stream).
# Hook scene: text readable on frame 0, and frame 0 is already moving: the camera starts zoomed far out
# (0.6x card) and slams in past full size with an impact shake, a sheen crosses the title, then a slow push.
# With hook "image" (real chart screenshot) the panel starts "image_zoom" (default 2x) tight on "image_anchor" [x, y] (panel px,
# e.g. the price) and pulls out to the full chart. A progress line runs the whole reel.
import json, math, os, subprocess, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nq_post import template_for
import nq_design as D
from nq_design import place

D.SCALE = 1.22

W, H, FPS = 1080, 1920, 30


def scenes(spec):
    # short and punchy: viewers decide in the first 1-2 seconds (hook is fully on screen at frame 1)
    out = [(2.4, dict(spec["hook"], bullets=[]), "cover")]
    n = len(spec["items"])
    label = spec.get("item_label", "טיפ")
    for i, it in enumerate(spec["items"]):
        out.append((3.4, {"number": f"0{i + 1}", "title": it["title"], "subtitle": it.get("text", ""),
                          "bullets": [], "footer": f"{label} {i + 1} מתוך {n}"}, "item"))
    c = spec["cta"]
    out.append((2.6, {"title": c["title"], "subtitle": c.get("subtitle", ""), "bullets": [],
                      "footer": c.get("footer", "תוכן חדש כל בוקר ב-10:00")}, "cta"))
    return out


def encode(frames, path):
    tmp = path[:-4] + ".part.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for im in frames:
        p.stdin.write(im.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        sys.exit(f"ffmpeg failed on {path}")
    os.replace(tmp, path)


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def zoom(img, s, dx=0, dy=0, ax=None, ay=None):
    """Camera zoom by factor s around an anchor (default centre). s < 1 shows the frame as a smaller
    card over a dark blurred copy of itself; s > 1 crops in. No borders either way."""
    w, h = img.size
    ax = w / 2 if ax is None else ax
    ay = h / 2 if ay is None else ay
    if s < 1:
        back = img.resize((w // 8, h // 8)).filter(ImageFilter.GaussianBlur(3)).resize((w, h))
        back = Image.blend(Image.new("RGB", (w, h), (0, 0, 0)), back, 0.45)
        small = img.resize((int(w * s), int(h * s)), Image.BICUBIC)
        back.paste(small, (int(ax - ax * s + dx), int(ay - ay * s + dy)))
        return back
    if s <= 1.0005 and not dx and not dy:
        return img
    cw, ch = w / s, h / s
    x0 = max(0.0, min(w - cw, ax - ax / s + dx))
    y0 = max(0.0, min(h - ch, ay - ay / s + dy))
    return img.resize((w, h), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


def slam(ts, dur):
    """Hook camera: frame 0 starts zoomed far out, slams in past full size, settles, then pushes."""
    if ts < 0.32:
        return 0.6 + 0.5 * ease(ts / 0.32)            # 0.60 -> 1.10
    if ts < 0.55:
        return 1.10 - 0.10 * ease((ts - 0.32) / 0.23)  # settle 1.10 -> 1.00
    return 1.0 + 0.05 * (ts - 0.55) / max(0.1, dur - 0.55)


def sheen(img, el, k):
    """A light band sweeping right-to-left across the hook title (k: 0..1), masked to the glyphs."""
    if not 0 < k < 1:
        return img
    tw, th = el.img.size
    band = Image.new("L", (tw, th), 0)
    cx = int(tw * (1.15 - 1.3 * k))
    d = ImageDraw.Draw(band)
    for i in range(-110, 111, 6):  # soft slanted band
        a = int(255 * (1 - abs(i) / 110) ** 1.5)
        d.line([(cx + i + th * 0.35, 0), (cx + i - th * 0.35, th)], fill=a, width=7)
    a = ImageChops.multiply(band, el.img.getchannel("A"))
    lay = Image.new("RGBA", (tw, th), (255, 255, 255, 0))
    lay.putalpha(a)
    out = img.convert("RGBA")
    out.alpha_composite(lay, (max(0, el.x), max(0, el.y)))
    return out.convert("RGB")


def hook_title(els):
    """The hook title is the tallest text block in the cover's content stack (decor excluded)."""
    cand = [e for e in els if e.img.height < H * 0.4]
    return max(cand, key=lambda e: e.img.height) if cand else None


def progress(img, frac, dark_bg):
    """Thin progress line at the very top: moves from frame 0 and tells the viewer it is short."""
    d = ImageDraw.Draw(img)
    col = (255, 255, 255) if dark_bg else (20, 20, 22)
    d.rectangle([W - int(W * frac), 0, W, 9], fill=col)  # fills right-to-left (Hebrew)
    return img


PANEL_H = 920  # real-chart hook: top panel height


def chart_panel(path, crop=None):
    """Real screenshot (e.g. the owner's TradingView chart) cropped into the top hook panel."""
    im = Image.open(path).convert("RGB")
    if crop:
        im = im.crop(tuple(crop))
    sw, sh = im.size
    th = sw * PANEL_H / W
    if th <= sh:
        y0 = (sh - th) / 2 if not crop else 0
        im = im.resize((W, PANEL_H), Image.BICUBIC, box=(0, y0, sw, y0 + th))
    else:
        tw = sh * W / PANEL_H
        x0 = (sw - tw) / 2
        im = im.resize((W, PANEL_H), Image.BICUBIC, box=(x0, 0, x0 + tw, sh))
    return im


def render_hook(t, slide, ts, tg, els, panel, pz=1.0, anchor=None):
    """Hook with a real image: chart panel on top (moving), the template's hook text below it."""
    canvas = t.background(tg).copy()
    for el in els:
        place(canvas, el, ts)
    canvas = canvas.convert("RGB")
    canvas.paste(zoom_panel(panel, pz, anchor), (0, 0))
    d = ImageDraw.Draw(canvas)
    d.rectangle([0, PANEL_H - 3, W, PANEL_H + 3], fill=(214, 178, 106))
    return canvas


def zoom_panel(panel, s, anchor=None):
    ax, ay = anchor or (W / 2, PANEL_H / 2)
    return zoom(panel, s, ax=ax, ay=ay)


def hook_els(t, slide, kind):
    """Hook text stacked below the chart panel (content box starts under the panel)."""
    top = t.top
    t.top = PANEL_H + 40
    try:
        return t.stack(t.blocks(slide, kind), "center")
    finally:
        t.top = top


def scene_frames(t, slide, kind, dur, t0, first, total=15.0, dark_bg=True):
    panel = chart_panel(slide["image"], slide.get("image_crop")) if first and slide.get("image") else None
    els = hook_els(t, slide, kind) if panel else t.elements(slide, kind)
    title = hook_title(els if panel else els[len(t.decor(slide, kind)):]) if first else None
    for f in range(int(round(dur * FPS))):
        ts = f / FPS
        # the hook scene starts fully drawn so the first frame already carries the message
        if panel:
            # chart panel: frame 0 is tight on the anchor (e.g. the price), then pulls out to the chart
            z0 = slide.get("image_zoom", 2.0)
            pz = z0 - (z0 - 1) * ease(ts / 1.0) if ts < 1.0 else 1.0 + 0.08 * (ts - 1.0) / max(0.1, dur - 1.0)
            img = render_hook(t, slide, None, t0 + ts, els, panel, pz, slide.get("image_anchor"))
        else:
            img = t.render(slide, kind, None if first else ts, t0 + ts, els)
        if not first and ts < 0.2:  # quick dip from the bare background, inside the scene file
            img = Image.blend(t.background(t0 + ts).convert("RGB"), img, ts / 0.2)
        if first:
            img = sheen(img, title, (ts - 0.35) / 0.9) if title else img
            sh = 14 * math.sin((ts - 0.32) * 70) * (1 - (ts - 0.32) / 0.3) if 0.32 <= ts < 0.62 else 0.0
            if panel:  # text stays put; the impact shake lands when the chart starts revealing
                img = zoom(img, 1.015, sh, -sh * 0.5) if sh else img
            else:
                img = zoom(img, max(slam(ts, dur), 1.02) if sh and slam(ts, dur) >= 1 else slam(ts, dur), sh, -sh * 0.5)
        yield progress(img, (t0 + ts) / total, dark_bg)


def main(spec_path, out, preview_dir=None, music=None):
    spec = json.load(open(spec_path, encoding="utf-8"))
    t = template_for(spec, W, H)
    sc = scenes(spec)
    if preview_dir:
        os.makedirs(preview_dir, exist_ok=True)
        t0 = 0.0
        for i, (dur, slide, kind) in enumerate(sc):
            img = (render_hook(t, slide, None, t0 + dur, hook_els(t, slide, kind),
                               chart_panel(slide["image"], slide.get("image_crop")))
                   if i == 0 and slide.get("image") else t.render(slide, kind, None, t0 + dur))
            img.save(os.path.join(preview_dir, f"scene{i + 1}.jpg"), quality=90)
            t0 += dur
        print("template:", t.name)
        return
    work = out[:-4] + "_scenes"
    os.makedirs(work, exist_ok=True)
    parts, t0 = [], 0.0
    total = sum(d for d, _, _ in sc)
    bg = t.background(0).convert("L").crop((0, 0, W, 40))
    dark_bg = sum(bg.resize((W // 8, 5)).tobytes()) / (W // 8 * 5) < 140
    for i, (dur, slide, kind) in enumerate(sc):
        part = os.path.join(work, f"s{i}.mp4")
        encode(scene_frames(t, slide, kind, dur, t0, i == 0, total, dark_bg), part)
        parts.append(part)
        t0 += dur
    lst = os.path.join(work, "list.txt")
    with open(lst, "w") as f:
        f.writelines(f"file '{os.path.abspath(p)}'\n" for p in parts)
    tmp = out[:-4] + ".part.mp4"
    if music:
        audio = ["-stream_loop", "-1", "-i", music]
        af = ["-af", f"afade=t=in:d=0.8,afade=t=out:st={t0 - 1.5}:d=1.5"]
    else:
        audio = ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
        af = []
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, *audio,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", *af, "-c:a", "aac", "-b:a", "192k",
                    "-t", f"{t0}", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)
    for p in parts:
        os.unlink(p)
    os.unlink(lst)
    os.rmdir(work)
    print(out, "template:", t.name)


if __name__ == "__main__":
    args = sys.argv[1:]
    opts = {}
    for flag in ("--preview", "--music"):
        if flag in args:
            i = args.index(flag)
            opts[flag] = args[i + 1]
            args = args[:i] + args[i + 2:]
    main(args[0], args[1], opts.get("--preview"), opts.get("--music"))
