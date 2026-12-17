"""Generate 4x-supersampled 'WHITE CHALK / BLACK SPACE' (OMORI x Cinematic x School Dossier) UI assets."""
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
GUI_DIR = ROOT / "game" / "gui"
CUSTOM_DIR = GUI_DIR / "custom"


def _hex_to_rgba(hex_str):
    s = hex_str.lstrip("#")
    r = int(s[0:2], 16)
    g = int(s[2:4], 16)
    b = int(s[4:6], 16)
    a = int(s[6:8], 16) if len(s) == 8 else 255
    return (r, g, b, a)


def _textured_fill(w, h, top_hex, bot_hex, grain=1.8, seed=0):
    top = np.array(_hex_to_rgba(top_hex), dtype=np.float32)[None, None, :]
    bot = np.array(_hex_to_rgba(bot_hex), dtype=np.float32)[None, None, :]
    t = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None, None]
    arr = np.broadcast_to(top * (1.0 - t) + bot * t, (h, w, 4)).copy()
    if grain > 0:
        # Coarse 2x2 chalkboard/paper micro-texture compresses cleanly via oxipng while breaking digital flatness
        rng = np.random.default_rng(seed + 101)
        gw, gh = max(1, (w + 1) // 2), max(1, (h + 1) // 2)
        coarse = rng.integers(-1, 2, size=(gh, gw, 1)).astype(np.float32) * float(grain)
        noise = np.repeat(np.repeat(coarse, 2, axis=0), 2, axis=1)[:h, :w, :]
        arr[:, :, :3] = np.clip(arr[:, :, :3] + noise, 0, 255)
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), mode="RGBA")


def _sketch_line(draw, p0, p1, color, width, seed, jitter=0.9, seg_len=20.0, overshoot=0.0):
    x0, y0 = float(p0[0]), float(p0[1])
    x1, y1 = float(p1[0]), float(p1[1])
    dx, dy = x1 - x0, y1 - y0
    dist = math.hypot(dx, dy)
    if dist < 1e-3:
        return
    ux, uy = dx / dist, dy / dist
    nx, ny = -uy, ux

    sx = x0 - ux * overshoot
    sy = y0 - uy * overshoot
    ex = x1 + ux * overshoot
    ey = y1 + uy * overshoot
    total_len = dist + 2.0 * overshoot
    seg_len = max(1.0, float(seg_len))
    steps = max(2, int(round(total_len / seg_len)))

    rng = random.Random(seed)
    phase = rng.uniform(0.0, math.tau)
    pts = []
    for i in range(steps + 1):
        f = i / float(steps)
        px = sx + (ex - sx) * f
        py = sy + (ey - sy) * f
        # Smooth organic bow + tiny micro-tremor, tapered slightly at very tips
        bow = math.sin(f * math.pi * 2.0 + phase) * jitter * 0.55
        tremor = rng.uniform(-jitter, jitter) * 0.48
        offset = bow + tremor
        pts.append((px + nx * offset, py + ny * offset))

    draw.line(pts, fill=color, width=max(1, int(round(width))), joint="curve")


def _sketch_rect_stroke(draw, box, color, width, seed, jitter=0.9, overshoot=2.2, seg_len=20.0):
    x0, y0, x1, y1 = box
    _sketch_line(draw, (x0, y0), (x1, y0), color, width, seed + 1, jitter, seg_len, overshoot)
    _sketch_line(draw, (x1, y0), (x1, y1), color, width, seed + 2, jitter, seg_len, overshoot)
    _sketch_line(draw, (x1, y1), (x0, y1), color, width, seed + 3, jitter, seg_len, overshoot)
    _sketch_line(draw, (x0, y1), (x0, y0), color, width, seed + 4, jitter, seg_len, overshoot)


def _sketch_box(
    w,
    h,
    top_hex,
    bot_hex,
    border_hex,
    inner_border_hex=None,
    left_bar_hex=None,
    right_bar_hex=None,
    seed=0,
    jitter=0.9,
    border_w=2.4,
    inner_w=1.2,
    inset=6,
    inner_inset=11,
    overshoot=2.5,
    grain=4.0,
    scale=4,
):
    # Subtle outer transparent margin keeps hand-drawn jitter & overshoots inside bounds
    base = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    fill_w = max(2, w - inset * 2)
    fill_h = max(2, h - inset * 2)
    fill_img = _textured_fill(fill_w, fill_h, top_hex, bot_hex, grain=grain, seed=seed)
    base.alpha_composite(fill_img, (inset, inset))

    sw, sh = w * scale, h * scale
    ov = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)

    bx0, by0 = inset * scale, inset * scale
    bx1, by1 = (w - 1 - inset) * scale, (h - 1 - inset) * scale
    _sketch_rect_stroke(
        od,
        (bx0, by0, bx1, by1),
        _hex_to_rgba(border_hex),
        width=border_w * scale,
        seed=seed * 31,
        jitter=jitter * scale,
        overshoot=overshoot * scale,
        seg_len=24.0 * scale,
    )

    if inner_border_hex and w > inner_inset * 2 + 12 and h > inner_inset * 2 + 12:
        ix0, iy0 = inner_inset * scale, inner_inset * scale
        ix1, iy1 = (w - 1 - inner_inset) * scale, (h - 1 - inner_inset) * scale
        _sketch_rect_stroke(
            od,
            (ix0, iy0, ix1, iy1),
            _hex_to_rgba(inner_border_hex),
            width=inner_w * scale,
            seed=seed * 53 + 7,
            jitter=(jitter * 0.72) * scale,
            overshoot=1.0 * scale,
            seg_len=26.0 * scale,
        )

    bar_pad = (inner_inset + 4) * scale
    if left_bar_hex and sh > bar_pad * 2 + 8 * scale:
        lx = (inner_inset + 4) * scale
        _sketch_line(
            od,
            (lx, bar_pad),
            (lx, sh - 1 - bar_pad),
            _hex_to_rgba(left_bar_hex),
            width=3.2 * scale,
            seed=seed * 71 + 11,
            jitter=0.45 * scale,
            overshoot=0.0,
            seg_len=14.0 * scale,
        )
    if right_bar_hex and sh > bar_pad * 2 + 8 * scale:
        rx = (w - 1 - inner_inset - 4) * scale
        _sketch_line(
            od,
            (rx, bar_pad),
            (rx, sh - 1 - bar_pad),
            _hex_to_rgba(right_bar_hex),
            width=3.2 * scale,
            seed=seed * 89 + 13,
            jitter=0.45 * scale,
            overshoot=0.0,
            seg_len=14.0 * scale,
        )

    ov_ds = ov.resize((w, h), Image.Resampling.LANCZOS)
    return Image.alpha_composite(base, ov_ds)


def _draw_hand_pointer(fill_hex, outline_hex, cuff_hex=None, seed=0, scale=4):
    w, h = 44, 32
    sw, sh = w * scale, h * scale
    rng = random.Random(seed + 501)
    jx = lambda v: (v + rng.uniform(-0.35, 0.35)) * scale
    jy = lambda v: (v + rng.uniform(-0.35, 0.35)) * scale

    im = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fill_rgba = _hex_to_rgba(fill_hex)
    out_rgba = _hex_to_rgba(outline_hex)
    cuff_rgba = _hex_to_rgba(cuff_hex) if cuff_hex else out_rgba

    # OMORI-inspired pointing hand pointing RIGHT (->)
    poly = [
        (jx(6), jy(11)),
        (jx(15), jy(10)),
        (jx(19), jy(5)),
        (jx(23), jy(5)),
        (jx(22), jy(10)),
        (jx(39), jy(10)),
        (jx(41), jy(12.5)),
        (jx(39), jy(15.5)),
        (jx(26), jy(16)),
        (jx(28), jy(19)),
        (jx(25.5), jy(21.5)),
        (jx(27), jy(24.5)),
        (jx(24.5), jy(27)),
        (jx(14), jy(27)),
        (jx(6), jy(24)),
    ]
    # Dark outer silhouette shadow so cursor reads crisply on any bg
    d.polygon(poly, fill=fill_rgba)
    d.line(poly + [poly[0]], fill=out_rgba, width=int(round(2.4 * scale)), joint="curve")

    # Finger fold creases
    _sketch_line(d, (21 * scale, 16 * scale), (27 * scale, 16 * scale), out_rgba, 1.8 * scale, seed + 1, 0.25 * scale, 10 * scale, 0.0)
    _sketch_line(d, (20 * scale, 21 * scale), (26 * scale, 21.5 * scale), out_rgba, 1.8 * scale, seed + 2, 0.25 * scale, 10 * scale, 0.0)

    # Wrist cuff on the left
    cuff_box = (int(round(jx(2))), int(round(jy(9.5))), int(round(jx(7))), int(round(jy(25.5))))
    d.rectangle(cuff_box, fill=cuff_rgba, outline=out_rgba, width=int(round(1.6 * scale)))

    return im.resize((w, h), Image.Resampling.LANCZOS)


def _make_chalk_underline(w, h, color_hex, seed=0, scale=4):
    sw, sh = w * scale, h * scale
    im = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = _hex_to_rgba(color_hex)
    col_soft = (col[0], col[1], col[2], int(round(col[3] * 0.45)))
    _sketch_line(d, (4 * scale, 4.5 * scale), ((w - 4) * scale, 4.2 * scale), col, 2.2 * scale, seed * 17 + 1, 0.7 * scale, 20.0 * scale, 1.5 * scale)
    _sketch_line(d, (10 * scale, 8.2 * scale), ((w - 14) * scale, 8.4 * scale), col_soft, 1.1 * scale, seed * 17 + 2, 0.55 * scale, 22.0 * scale, 0.0)
    return im.resize((w, h), Image.Resampling.LANCZOS)


def _make_hatched_bar(w, h, bg_hex, fill_hex, hatch_hex, border_hex, filled=True, seed=0, scale=4):
    base = _textured_fill(w, h, fill_hex if filled else bg_hex, fill_hex if filled else bg_hex, grain=3.5 if filled else 2.5, seed=seed)
    sw, sh = w * scale, h * scale
    ov = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)

    if filled:
        # Crayon / chalk diagonal hatching strokes across the gauge
        h_col = _hex_to_rgba(hatch_hex)
        rng = random.Random(seed + 303)
        for x in range(-sh, sw + sh, int(round(11 * scale))):
            dx = rng.uniform(-1.0, 1.0) * scale
            _sketch_line(
                od,
                (x + dx, 2 * scale),
                (x - sh * 0.55 + dx, sh - 3 * scale),
                h_col,
                width=2.1 * scale,
                seed=seed + x,
                jitter=0.45 * scale,
                seg_len=8 * scale,
                overshoot=0.0,
            )

    _sketch_rect_stroke(
        od,
        (1 * scale, 1 * scale, (w - 2) * scale, (h - 2) * scale),
        _hex_to_rgba(border_hex),
        width=1.6 * scale,
        seed=seed + 77,
        jitter=0.4 * scale,
        overshoot=0.0,
        seg_len=18 * scale,
    )
    return Image.alpha_composite(base, ov.resize((w, h), Image.Resampling.LANCZOS))


def _make_polaroid_slot(w=414, h=309, hover=False, scale=4):
    # Vintage photo-paper Polaroid card (0px corners): screenshot bay sits at (15, 15, 399, 231)
    top_c = "#f2ece0" if hover else "#dcd4c4"
    bot_c = "#e5dccb" if hover else "#cbc1af"
    border_c = "#f2c96b" if hover else "#f4efe6aa"
    card = _textured_fill(w, h, top_c, bot_c, grain=3.5, seed=42 if hover else 19)

    sw, sh = w * scale, h * scale
    ov = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)

    # Dark photo-bay well (empty slots show subtle pencil crosshatch placeholder)
    bay = (15 * scale, 15 * scale, 399 * scale, 231 * scale)
    od.rectangle(bay, fill=_hex_to_rgba("#12151b"), outline=_hex_to_rgba("#242a34"), width=int(round(1.5 * scale)))
    _sketch_line(od, (15 * scale, 15 * scale), (399 * scale, 231 * scale), _hex_to_rgba("#252b36"), 1.0 * scale, 10, 0.4 * scale, 28 * scale)
    _sketch_line(od, (399 * scale, 15 * scale), (15 * scale, 231 * scale), _hex_to_rgba("#252b36"), 1.0 * scale, 11, 0.4 * scale, 28 * scale)

    # Outer Polaroid border + subtle ruled line in bottom strip
    _sketch_rect_stroke(od, (2 * scale, 2 * scale, (w - 3) * scale, (h - 3) * scale), _hex_to_rgba(border_c), 2.2 * scale, seed=91 if hover else 33, jitter=0.55 * scale, overshoot=1.2 * scale)
    _sketch_line(od, (22 * scale, 294 * scale), ((w - 22) * scale, 294 * scale), _hex_to_rgba("#1a1d2430"), 1.0 * scale, 55, 0.35 * scale, 24 * scale)

    return Image.alpha_composite(card, ov.resize((w, h), Image.Resampling.LANCZOS))


def _make_exam_paper():
    w, h = 920, 860
    # 0px sharp A4 THPT Quoc Hoc exam sheet
    base = _textured_fill(w, h, "#faf7ef", "#f0ebe0", grain=2.8, seed=2412)
    arr = np.asarray(base, dtype=np.uint8).copy()
    for y in range(138, h - 46, 38):
        arr[y, 38:w - 38, 0] = np.clip(arr[y, 38:w - 38, 0].astype(np.int16) - 15, 0, 255)
        arr[y, 38:w - 38, 1] = np.clip(arr[y, 38:w - 38, 1].astype(np.int16) - 11, 0, 255)
        arr[y, 38:w - 38, 2] = np.clip(arr[y, 38:w - 38, 2].astype(np.int16) - 3, 0, 255)
    arr[24:h - 24, 30, 0] = 198
    arr[24:h - 24, 30, 1] = 210
    arr[24:h - 24, 30, 2] = 228
    paper = Image.fromarray(arr, mode="RGBA")

    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.rectangle((0, 0, w - 1, h - 1), outline=_hex_to_rgba("#334155"), width=2)
    od.rectangle((6, 6, w - 7, h - 7), outline=_hex_to_rgba("#94a3b866"), width=1)
    return Image.alpha_composite(paper, ov)


def _make_scrim_main_menu():
    w, h = 1920, 1080
    xs = np.linspace(0.0, 1.0, w, dtype=np.float32)[None, :]
    u = np.clip((xs - 0.24) / 0.38, 0.0, 1.0)
    left_alpha = (1.0 - (u * u * (3.0 - 2.0 * u))) * 0.86

    ys = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None]
    bu = np.clip((ys - 0.80) / 0.20, 0.0, 1.0)
    bot_alpha = (bu * bu) * 0.45

    alpha = np.clip(1.0 - (1.0 - left_alpha) * (1.0 - bot_alpha), 0.0, 1.0)
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[:, :, 0] = 6
    arr[:, :, 1] = 8
    arr[:, :, 2] = 10
    arr[:, :, 3] = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="RGBA")


def _make_vignette_sketch_horror():
    w, h = 1920, 1080
    x = np.linspace(-1.0, 1.0, w, dtype=np.float32)[None, :]
    y = np.linspace(-1.0, 1.0, h, dtype=np.float32)[:, None]
    dist = np.sqrt((x * 0.90) ** 2 + (y * 1.02) ** 2)
    t = np.clip((dist - 0.56) / 0.68, 0.0, 1.0)
    alpha = (t ** 1.9) * 0.78
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[:, :, 0] = 16
    arr[:, :, 1] = 2
    arr[:, :, 2] = 5
    arr[:, :, 3] = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)
    base = Image.fromarray(arr, mode="RGBA")

    # OMORI Red Space corner charcoal & crimson scratch marks near outer edges only
    ov = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    rng = random.Random(666)
    for idx in range(38):
        edge = idx % 4
        if edge == 0:  # top-left
            p0 = (rng.uniform(0, 260), rng.uniform(0, 22))
            p1 = (p0[0] + rng.uniform(-70, 90), rng.uniform(18, 120))
        elif edge == 1:  # top-right
            p0 = (rng.uniform(w - 260, w), rng.uniform(0, 22))
            p1 = (p0[0] + rng.uniform(-90, 70), rng.uniform(18, 120))
        elif edge == 2:  # bottom-left
            p0 = (rng.uniform(0, 240), rng.uniform(h - 22, h))
            p1 = (p0[0] + rng.uniform(-70, 90), rng.uniform(h - 110, h - 16))
        else:  # bottom-right
            p0 = (rng.uniform(w - 240, w), rng.uniform(h - 22, h))
            p1 = (p0[0] + rng.uniform(-90, 70), rng.uniform(h - 110, h - 16))
        col = (220, 45, 60, rng.randint(55, 115)) if idx % 3 == 0 else (245, 240, 232, rng.randint(25, 55))
        _sketch_line(od, p0, p1, col, width=rng.uniform(1.0, 2.0), seed=idx * 13, jitter=2.2, seg_len=14.0)

    return Image.alpha_composite(base, ov)


def _draw_icons():
    s = 4
    sz = 32 * s
    fg = _hex_to_rgba("#f4efe6")
    gold = _hex_to_rgba("#f2c96b")
    dark = _hex_to_rgba("#0b0e10")

    def _new():
        return Image.new("RGBA", (sz, sz), (0, 0, 0, 0))

    def _save(img, name):
        img.resize((36, 36), Image.Resampling.LANCZOS).save(CUSTOM_DIR / name)

    # Hand-drawn Phone (0px rectangular silhouette)
    im = _new()
    d = ImageDraw.Draw(im)
    _sketch_rect_stroke(d, (34, 16, 94, 112), fg, 6.5, seed=10, jitter=1.4, overshoot=2.0, seg_len=18.0)
    _sketch_rect_stroke(d, (44, 28, 84, 88), gold, 4.2, seed=11, jitter=1.1, overshoot=1.0, seg_len=18.0)
    _sketch_line(d, (56, 100), (72, 100), fg, 5.5, seed=12, jitter=0.9, seg_len=12.0)
    _save(im, "icon_phone.png")

    # Hand-drawn Schoolbag / Backpack (0px boxy)
    im = _new()
    d = ImageDraw.Draw(im)
    _sketch_rect_stroke(d, (26, 36, 102, 108), fg, 6.5, seed=20, jitter=1.5, overshoot=2.0, seg_len=18.0)
    _sketch_line(d, (46, 36), (46, 18), fg, 6.0, seed=21, jitter=1.1, seg_len=12.0)
    _sketch_line(d, (46, 18), (82, 18), fg, 6.0, seed=22, jitter=1.1, seg_len=12.0)
    _sketch_line(d, (82, 18), (82, 36), fg, 6.0, seed=23, jitter=1.1, seg_len=12.0)
    _sketch_line(d, (26, 58), (102, 58), fg, 5.0, seed=24, jitter=1.2, seg_len=16.0)
    _sketch_rect_stroke(d, (44, 70, 84, 96), gold, 4.5, seed=25, jitter=1.0, overshoot=1.0, seg_len=16.0)
    _save(im, "icon_backpack.png")

    # Hand-drawn Breathe / Wind waves
    im = _new()
    d = ImageDraw.Draw(im)
    _sketch_line(d, (16, 42), (86, 40), fg, 6.5, seed=30, jitter=2.2, seg_len=18.0)
    _sketch_line(d, (86, 40), (96, 28), fg, 6.5, seed=31, jitter=1.2, seg_len=12.0)
    _sketch_line(d, (14, 66), (102, 64), gold, 6.5, seed=32, jitter=2.2, seg_len=18.0)
    _sketch_line(d, (102, 64), (92, 78), gold, 6.5, seed=33, jitter=1.2, seg_len=12.0)
    _sketch_line(d, (24, 90), (80, 92), fg, 6.5, seed=34, jitter=2.2, seg_len=18.0)
    _sketch_line(d, (80, 92), (70, 104), fg, 6.5, seed=35, jitter=1.2, seg_len=12.0)
    _save(im, "icon_wind.png")

    # Hand-drawn Note / Info (square framed 'i')
    im = _new()
    d = ImageDraw.Draw(im)
    _sketch_rect_stroke(d, (20, 20, 108, 108), fg, 5.5, seed=40, jitter=1.5, overshoot=2.5, seg_len=18.0)
    d.rectangle((58, 36, 70, 48), fill=gold)
    _sketch_line(d, (64, 58), (64, 92), fg, 7.0, seed=41, jitter=1.2, seg_len=12.0)
    _save(im, "icon_info.png")

    # Hand-drawn Help (square framed '?')
    im = _new()
    d = ImageDraw.Draw(im)
    _sketch_rect_stroke(d, (20, 20, 108, 108), fg, 5.5, seed=50, jitter=1.5, overshoot=2.5, seg_len=18.0)
    _sketch_line(d, (46, 42), (76, 36), gold, 6.5, seed=51, jitter=1.0, seg_len=14.0)
    _sketch_line(d, (76, 36), (78, 56), gold, 6.5, seed=52, jitter=1.0, seg_len=14.0)
    _sketch_line(d, (78, 56), (62, 70), gold, 6.5, seed=53, jitter=1.0, seg_len=14.0)
    _sketch_line(d, (62, 70), (62, 78), gold, 6.5, seed=54, jitter=1.0, seg_len=10.0)
    d.rectangle((57, 86, 68, 97), fill=fg)
    _save(im, "icon_help.png")

    # Hand-drawn Globe
    im = _new()
    d = ImageDraw.Draw(im)
    _sketch_rect_stroke(d, (20, 20, 108, 108), gold, 5.2, seed=60, jitter=1.4, overshoot=2.0, seg_len=18.0)
    _sketch_line(d, (64, 20), (64, 108), gold, 4.5, seed=61, jitter=1.1, seg_len=18.0)
    _sketch_line(d, (20, 64), (108, 64), gold, 4.5, seed=62, jitter=1.1, seg_len=18.0)
    _sketch_line(d, (20, 42), (108, 42), gold, 3.8, seed=63, jitter=1.1, seg_len=18.0)
    _sketch_line(d, (20, 86), (108, 86), gold, 3.8, seed=64, jitter=1.1, seg_len=18.0)
    _save(im, "icon_globe.png")

    # Hand-drawn GitHub square emblem
    im = _new()
    d = ImageDraw.Draw(im)
    _sketch_rect_stroke(d, (16, 16, 112, 112), fg, 5.5, seed=70, jitter=1.4, overshoot=2.0, seg_len=18.0)
    d.ellipse((34, 38, 94, 88), fill=fg)
    d.polygon([(36, 52), (38, 24), (56, 40)], fill=fg)
    d.polygon([(92, 52), (90, 24), (72, 40)], fill=fg)
    d.rectangle((50, 82, 78, 110), fill=fg)
    d.rectangle((48, 56, 58, 68), fill=dark)
    d.rectangle((70, 56, 80, 68), fill=dark)
    _save(im, "icon_github.png")

    # Smartphone Notes / Dossier App Icon (128x128, 4x supersampled, warm amber notepad)
    nsz = 128 * s
    nim = Image.new("RGBA", (nsz, nsz), (0, 0, 0, 0))
    nd = ImageDraw.Draw(nim)
    pad = 8 * s
    rad = 26 * s
    # Outer dark parchment squircle card + warm golden header bar
    nd.rounded_rectangle((pad, pad, nsz - pad, nsz - pad), radius=rad, fill=_hex_to_rgba("#f5efe0"), outline=_hex_to_rgba("#d4a442"), width=4 * s)
    nd.rounded_rectangle((pad, pad, nsz - pad, pad + 30 * s), radius=rad, fill=_hex_to_rgba("#d99b26"))
    nd.rectangle((pad + 2 * s, pad + 18 * s, nsz - pad - 2 * s, pad + 32 * s), fill=_hex_to_rgba("#d99b26"))
    nd.line([(pad + 2 * s, pad + 32 * s), (nsz - pad - 2 * s, pad + 32 * s)], fill=_hex_to_rgba("#926212"), width=3 * s)
    # Red notebook margin line & dark ink ruled lines
    nd.line([(pad + 22 * s, pad + 35 * s), (pad + 22 * s, nsz - pad - 8 * s)], fill=_hex_to_rgba("#dc262699"), width=2 * s)
    for row_i, y_off in enumerate((48, 62, 76, 90)):
        x_end = nsz - pad - (24 * s if row_i == 3 else 14 * s)
        nd.line([(pad + 28 * s, pad + y_off * s), (x_end, pad + y_off * s)], fill=_hex_to_rgba("#334155cc"), width=4 * s)
    # Crimson pin dot on golden header
    nd.ellipse((nsz - pad - 24 * s, pad + 10 * s, nsz - pad - 12 * s, pad + 22 * s), fill=_hex_to_rgba("#dc2626"), outline=_hex_to_rgba("#fff7ed"), width=2 * s)
    nim.resize((128, 128), Image.Resampling.LANCZOS).save(CUSTOM_DIR / "app_icon_notes.png")


def _generate_stock_gui_chrome():
    # Sharp 0px stock Ren'Py frames & toasts
    _sketch_box(900, 375, "#0b0e10f2", "#07090cf5", "#f4efe6", "#f4efe648", seed=1, jitter=0.65, border_w=2.0, inset=6, inner_inset=11).save(GUI_DIR / "frame.png")
    _sketch_box(1383, 64, "#0b0e10f0", "#07090cf4", "#f4efe6bb", left_bar_hex="#f2c96b", seed=2, jitter=0.6, border_w=1.8, inset=4, inner_inset=6).save(GUI_DIR / "notify.png")
    _sketch_box(360, 64, "#0b0e10f0", "#07090cf4", "#f4efe6bb", left_bar_hex="#f2c96b", seed=3, jitter=0.6, border_w=1.8, inset=4, inner_inset=6).save(GUI_DIR / "skip.png")

    # Polaroid Save / Load slots (414x309)
    slot_idle = _make_polaroid_slot(414, 309, hover=False)
    slot_hover = _make_polaroid_slot(414, 309, hover=True)
    slot_idle.save(GUI_DIR / "button" / "slot_idle_background.png")
    slot_hover.save(GUI_DIR / "button" / "slot_hover_background.png")
    slot_idle.save(GUI_DIR / "phone" / "button" / "slot_idle_background.png")
    slot_hover.save(GUI_DIR / "phone" / "button" / "slot_hover_background.png")

    # Overlay scrims
    Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)).save(GUI_DIR / "overlay" / "main_menu.png")
    Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)).save(GUI_DIR / "phone" / "overlay" / "main_menu.png")
    Image.new("RGBA", (1920, 1080), (5, 7, 10, 195)).save(GUI_DIR / "overlay" / "game_menu.png")
    Image.new("RGBA", (1920, 1080), (5, 7, 10, 195)).save(GUI_DIR / "phone" / "overlay" / "game_menu.png")
    Image.new("RGBA", (1920, 1080), (4, 5, 8, 222)).save(GUI_DIR / "overlay" / "confirm.png")

    # Hand-drawn 0px Checkboxes & Diamond Radios (27x49, 4x supersampled)
    s = 4
    w, h = 27, 49
    for selected in (False, True):
        im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        cy = (h * s) // 2
        r = 9 * s
        cx = 12 * s
        box = (cx - r, cy - r, cx + r, cy + r)
        if selected:
            d.rectangle(box, fill=_hex_to_rgba("#f2c96b"))
            _sketch_rect_stroke(d, box, _hex_to_rgba("#fff4d4"), 2.0 * s, seed=81, jitter=0.55 * s, overshoot=1.2 * s, seg_len=14 * s)
            _sketch_line(d, (cx - 5.5 * s, cy), (cx - 1.5 * s, cy + 4.5 * s), _hex_to_rgba("#090b0e"), 2.8 * s, seed=82, jitter=0.25 * s, seg_len=10 * s)
            _sketch_line(d, (cx - 1.5 * s, cy + 4.5 * s), (cx + 6.5 * s, cy - 4.5 * s), _hex_to_rgba("#090b0e"), 2.8 * s, seed=83, jitter=0.25 * s, seg_len=10 * s)
        else:
            d.rectangle(box, fill=_hex_to_rgba("#0c0f12"))
            _sketch_rect_stroke(d, box, _hex_to_rgba("#a8b2bd"), 1.8 * s, seed=84, jitter=0.55 * s, overshoot=1.0 * s, seg_len=14 * s)
        out = im.resize((w, h), Image.Resampling.LANCZOS)
        fname = "check_selected_foreground.png" if selected else "check_foreground.png"
        out.save(GUI_DIR / "button" / fname)
        out.save(GUI_DIR / "phone" / "button" / fname)

        # Sharp Diamond Radio indicator (no rounded circle!)
        im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
        d.polygon(pts, fill=_hex_to_rgba("#161b22" if selected else "#0c0f12"))
        rcol = _hex_to_rgba("#f2c96b" if selected else "#a8b2bd")
        for idx_p in range(4):
            _sketch_line(d, pts[idx_p], pts[(idx_p + 1) % 4], rcol, 1.9 * s, seed=90 + idx_p, jitter=0.45 * s, overshoot=0.6 * s, seg_len=12 * s)
        if selected:
            ir = 4.2 * s
            d.polygon([(cx, cy - ir), (cx + ir, cy), (cx, cy + ir), (cx - ir, cy)], fill=_hex_to_rgba("#ffe49e"))
        out = im.resize((w, h), Image.Resampling.LANCZOS)
        fname = "radio_selected_foreground.png" if selected else "radio_foreground.png"
        out.save(GUI_DIR / "button" / fname)
        out.save(GUI_DIR / "phone" / "button" / fname)

    # Sharp 0px Ruler Sliders
    for prefix, bg_c, bd_c, thumb_c in (
        ("idle", "#0c0f13", "#a8b2bd88", "#f2c969"),
        ("hover", "#131820", "#ffe49ecc", "#ffe49e"),
    ):
        hbar = _sketch_box(525, 42, bg_c, bg_c, bd_c, seed=10, jitter=0.4, border_w=1.5, inset=4, overshoot=0.0, grain=2.5)
        hthumb = _sketch_box(24, 42, thumb_c, "#d49f3a", "#fff4d4", seed=11, jitter=0.2, border_w=1.2, inset=1, overshoot=0.0, grain=2.0)
        vbar = _sketch_box(42, 525, bg_c, bg_c, bd_c, seed=12, jitter=0.4, border_w=1.5, inset=4, overshoot=0.0, grain=2.5)
        vthumb = _sketch_box(42, 24, thumb_c, "#d49f3a", "#fff4d4", seed=13, jitter=0.2, border_w=1.2, inset=1, overshoot=0.0, grain=2.0)
        for folder in (GUI_DIR / "slider", GUI_DIR / "phone" / "slider"):
            hbar.save(folder / f"horizontal_{prefix}_bar.png")
            hthumb.save(folder / f"horizontal_{prefix}_thumb.png")
            vbar.save(folder / f"vertical_{prefix}_bar.png")
            vthumb.save(folder / f"vertical_{prefix}_thumb.png")

    # Crisp 0px Scrollbars
    for prefix, bar_c, th_c in (
        ("idle", "#090c10aa", "#64748bcc"),
        ("hover", "#0f141acc", "#f2c969dd"),
    ):
        vs_bar = _textured_fill(14, 1050, bar_c, bar_c, grain=1.5, seed=21)
        vs_th = _textured_fill(14, 1050, th_c, th_c, grain=2.0, seed=22)
        hs_bar = _textured_fill(1050, 14, bar_c, bar_c, grain=1.5, seed=23)
        hs_th = _textured_fill(1050, 14, th_c, th_c, grain=2.0, seed=24)
        for folder in (GUI_DIR / "scrollbar", GUI_DIR / "phone" / "scrollbar"):
            vs_bar.save(folder / f"vertical_{prefix}_bar.png")
            vs_th.save(folder / f"vertical_{prefix}_thumb.png")
            hs_bar.save(folder / f"horizontal_{prefix}_bar.png")
            hs_th.save(folder / f"horizontal_{prefix}_thumb.png")


def _make_folded_box(
    w,
    h,
    top_hex,
    bot_hex,
    border_hex,
    fold_fill_hex,
    fold_edge_hex,
    inner_border_hex=None,
    left_bar_hex=None,
    seed=0,
    jitter=0.9,
    border_w=2.4,
    inner_w=1.2,
    inset=6,
    inner_inset=12,
    fold_sz=28,
    scale=4,
):
    """Vẽ hộp 0px phong cách giấy gập góc trên-phải (dog-ear corner)."""
    base = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    fill_w = max(2, w - inset * 2)
    fill_h = max(2, h - inset * 2)
    fill_img = _textured_fill(fill_w, fill_h, top_hex, bot_hex, grain=3.5, seed=seed)
    mask = Image.new("L", (fill_w, fill_h), 255)
    md = ImageDraw.Draw(mask)
    md.polygon([(fill_w - fold_sz, 0), (fill_w, 0), (fill_w, fold_sz)], fill=0)
    fill_img.putalpha(ImageChops.multiply(fill_img.split()[3], mask))
    base.alpha_composite(fill_img, (inset, inset))

    sw, sh = w * scale, h * scale
    ov = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)

    bx0, by0 = inset * scale, inset * scale
    bx1, by1 = (w - 1 - inset) * scale, (h - 1 - inset) * scale
    fsz = fold_sz * scale
    col = _hex_to_rgba(border_hex)
    w_px = border_w * scale

    _sketch_line(od, (bx0, by0), (bx1 - fsz, by0), col, w_px, seed=seed * 31 + 1, jitter=jitter * scale, seg_len=24.0 * scale)
    _sketch_line(od, (bx1, by0 + fsz), (bx1, by1), col, w_px, seed=seed * 31 + 2, jitter=jitter * scale, seg_len=24.0 * scale)
    _sketch_line(od, (bx1, by1), (bx0, by1), col, w_px, seed=seed * 31 + 3, jitter=jitter * scale, seg_len=24.0 * scale)
    _sketch_line(od, (bx0, by1), (bx0, by0), col, w_px, seed=seed * 31 + 4, jitter=jitter * scale, seg_len=24.0 * scale)

    if inner_border_hex and w > inner_inset * 2 + 12 and h > inner_inset * 2 + 12:
        ix0, iy0 = inner_inset * scale, inner_inset * scale
        ix1, iy1 = (w - 1 - inner_inset) * scale, (h - 1 - inner_inset) * scale
        ifsz = max(8 * scale, fsz - (inner_inset - inset) * scale)
        icol = _hex_to_rgba(inner_border_hex)
        iw_px = inner_w * scale
        _sketch_line(od, (ix0, iy0), (ix1 - ifsz, iy0), icol, iw_px, seed=seed * 53 + 1, jitter=(jitter * 0.7) * scale, seg_len=24.0 * scale)
        _sketch_line(od, (ix1, iy0 + ifsz), (ix1, iy1), icol, iw_px, seed=seed * 53 + 2, jitter=(jitter * 0.7) * scale, seg_len=24.0 * scale)
        _sketch_line(od, (ix1, iy1), (ix0, iy1), icol, iw_px, seed=seed * 53 + 3, jitter=(jitter * 0.7) * scale, seg_len=24.0 * scale)
        _sketch_line(od, (ix0, iy1), (ix0, iy0), icol, iw_px, seed=seed * 53 + 4, jitter=(jitter * 0.7) * scale, seg_len=24.0 * scale)

    if left_bar_hex:
        bar_pad = (inner_inset + 4) * scale
        lx = (inner_inset + 4) * scale
        _sketch_line(od, (lx, bar_pad), (lx, sh - 1 - bar_pad), _hex_to_rgba(left_bar_hex), 3.2 * scale, seed=seed * 71 + 11, jitter=0.45 * scale, overshoot=0.0, seg_len=14.0 * scale)

    # Folded dog-ear flap
    fx0, fy0 = bx1 - fsz, by0
    fx1, fy1 = bx1, by0 + fsz
    flap_pts = [(fx0, fy0), (fx0, fy1), (fx1, fy1)]
    od.polygon(flap_pts, fill=_hex_to_rgba(fold_fill_hex))
    fcol = _hex_to_rgba(fold_edge_hex)
    _sketch_line(od, (fx0, fy0), (fx1, fy1), col, w_px, seed=seed * 97 + 1, jitter=(jitter * 0.55) * scale, overshoot=0.5 * scale, seg_len=16.0 * scale)
    _sketch_line(od, (fx0, fy0), (fx0, fy1), fcol, max(1.4, border_w * 0.8) * scale, seed=seed * 97 + 2, jitter=(jitter * 0.45) * scale, overshoot=0.0, seg_len=14.0 * scale)
    _sketch_line(od, (fx0, fy1), (fx1, fy1), fcol, max(1.4, border_w * 0.8) * scale, seed=seed * 97 + 3, jitter=(jitter * 0.45) * scale, overshoot=0.0, seg_len=14.0 * scale)

    ov_ds = ov.resize((w, h), Image.Resampling.LANCZOS)
    return Image.alpha_composite(base, ov_ds)


def _make_tape_and_stamps(scale=4):
    # Translucent torn masking tape (96x22)
    tw, th = 96, 22
    rng = random.Random(1401)
    tape = Image.new("RGBA", (tw * scale, th * scale), (0, 0, 0, 0))
    td = ImageDraw.Draw(tape)
    pts = []
    for i in range(6):
        pts.append((rng.uniform(2, 6) * scale, (i * 4.0) * scale))
    pts.append((tw * scale - rng.uniform(2, 6) * scale, th * scale))
    for i in range(5, -1, -1):
        pts.append((tw * scale - rng.uniform(2, 6) * scale, (i * 4.0) * scale))
    td.polygon(pts, fill=_hex_to_rgba("#e7dec8aa"))
    _sketch_line(td, (4 * scale, 2 * scale), ((tw - 4) * scale, 2 * scale), _hex_to_rgba("#fff6e044"), 1.2 * scale, seed=1402, jitter=0.35 * scale, overshoot=0.0)
    _sketch_line(td, (4 * scale, (th - 2) * scale), ((tw - 4) * scale, (th - 2) * scale), _hex_to_rgba("#00000033"), 1.2 * scale, seed=1403, jitter=0.35 * scale, overshoot=0.0)
    tape.resize((tw, th), Image.Resampling.LANCZOS).save(CUSTOM_DIR / "tape_strip.png")

    # 0px Rectangular Ink Stamp Seals (180x56)
    for name, bd_c, bg_c in (
        ("stamp_seal_green.png", "#4ade80", "#0b2418e8"),
        ("stamp_seal_red.png", "#ff5c6a", "#26080ee8"),
        ("stamp_seal_gold.png", "#f2c96b", "#241b09e8"),
    ):
        _sketch_box(180, 56, bg_c, bg_c, bd_c, inner_border_hex=bd_c, seed=1500 + hash(name) % 50, jitter=0.55, border_w=2.2, inner_w=1.0, inset=4, inner_inset=8, overshoot=1.6, grain=3.5).save(CUSTOM_DIR / name)

    # Diegetic Phone Signal & Battery & Compass Icons (4x supersampled)
    # Signal OK (24x18) & None
    for ok in (True, False):
        im = Image.new("RGBA", (24 * scale, 18 * scale), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for bi, bh in enumerate((4, 7, 10, 14)):
            bx = (2 + bi * 5) * scale
            by = (16 - bh) * scale
            col = _hex_to_rgba("#86efac" if ok else "#47556999")
            d.rectangle((bx, by, bx + 3 * scale, 16 * scale), fill=col)
        if not ok:
            _sketch_line(d, (14 * scale, 3 * scale), (22 * scale, 11 * scale), _hex_to_rgba("#ef4444"), 2.0 * scale, seed=1601, jitter=0.2 * scale, overshoot=0.0)
            _sketch_line(d, (22 * scale, 3 * scale), (14 * scale, 11 * scale), _hex_to_rgba("#ef4444"), 2.0 * scale, seed=1602, jitter=0.2 * scale, overshoot=0.0)
        im.resize((24, 18), Image.Resampling.LANCZOS).save(CUSTOM_DIR / ("phone_sig_ok.png" if ok else "phone_sig_none.png"))

    # Battery icons (28x16)
    for bname, pct, bcol in (
        ("phone_bat_full.png", 0.85, "#86efac"),
        ("phone_bat_mid.png", 0.45, "#f2c96b"),
        ("phone_bat_low.png", 0.18, "#f97316"),
        ("phone_bat_zero.png", 0.05, "#ef4444"),
    ):
        im = Image.new("RGBA", (28 * scale, 16 * scale), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle((2 * scale, 2 * scale, 23 * scale, 13 * scale), outline=_hex_to_rgba("#cbd5e1"), width=max(2, int(1.6 * scale)))
        d.rectangle((24 * scale, 5 * scale, 26 * scale, 10 * scale), fill=_hex_to_rgba("#cbd5e1"))
        fw = max(2 * scale, int(17 * scale * pct))
        d.rectangle((4 * scale, 4 * scale, 4 * scale + fw, 11 * scale), fill=_hex_to_rgba(bcol))
        im.resize((28, 16), Image.Resampling.LANCZOS).save(CUSTOM_DIR / bname)

    # Compass Icon for Map (32x32)
    im = Image.new("RGBA", (32 * scale, 32 * scale), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    _sketch_rect_stroke(d, (3 * scale, 3 * scale, 28 * scale, 28 * scale), _hex_to_rgba("#f2c96b"), 1.6 * scale, seed=1700, jitter=0.35 * scale, overshoot=1.0 * scale)
    d.polygon([(16 * scale, 6 * scale), (20 * scale, 17 * scale), (16 * scale, 14 * scale)], fill=_hex_to_rgba("#ff6b78"))
    d.polygon([(16 * scale, 6 * scale), (12 * scale, 17 * scale), (16 * scale, 14 * scale)], fill=_hex_to_rgba("#f2c96b"))
    d.polygon([(16 * scale, 26 * scale), (19 * scale, 17 * scale), (16 * scale, 18 * scale), (13 * scale, 17 * scale)], fill=_hex_to_rgba("#94a3b8"))
    im.resize((32, 32), Image.Resampling.LANCZOS).save(CUSTOM_DIR / "map_compass.png")


def _make_inventory_slots(scale=4):
    # 108x108 Minecraft-inspired beveled 0px OMORI sketchbook inventory slots
    specs = (
        ("slot_idle.png", "#0b0f14eb", "#07090df2", "#f4efe678", "#020306bb", "#f4efe624", None, 2101),
        ("slot_hover.png", "#1b170ef5", "#110e09f8", "#f2c96b", "#050402aa", "#ffe49e44", None, 2102),
        ("slot_selected.png", "#211c10f7", "#141009fa", "#ffe49e", "#050402aa", "#ffe49e66", "#f2c96b", 2103),
        ("slot_empty.png", "#06080be0", "#050609e6", "#64748b48", "#020305cc", "#64748b22", None, 2104),
        ("slot_horror_idle.png", "#130609ee", "#090305f4", "#e6394688", "#030102cc", "#ff6b7828", None, 2105),
        ("slot_relic_locked.png", "#080b10e4", "#06080ce8", "#64748b58", "#020305cc", "#47556922", None, 2106),
        ("slot_relic_found.png", "#0c1e17f2", "#08140ff6", "#6ee7b7cc", "#030a07bb", "#a7f3d044", "#f2c96b", 2107),
    )
    w, h = 108, 108
    for fname, top_h, bot_h, bd_h, bevel_dark, bevel_light, bracket_h, seed in specs:
        img = _sketch_box(
            w,
            h,
            top_h,
            bot_h,
            bd_h,
            seed=seed,
            jitter=0.45,
            border_w=1.8,
            inset=3,
            overshoot=1.4,
            grain=2.5,
        )
        sw, sh = w * scale, h * scale
        ov = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        pad = 6 * scale
        bw = max(2, int(2.2 * scale))
        # Recessed Minecraft-style top/left inner shadow & bottom/right subtle rim
        d.line([(pad, pad), (sw - pad, pad)], fill=_hex_to_rgba(bevel_dark), width=bw)
        d.line([(pad, pad), (pad, sh - pad)], fill=_hex_to_rgba(bevel_dark), width=bw)
        d.line([(pad, sh - pad), (sw - pad, sh - pad)], fill=_hex_to_rgba(bevel_light), width=max(1, int(1.4 * scale)))
        d.line([(sw - pad, pad), (sw - pad, sh - pad)], fill=_hex_to_rgba(bevel_light), width=max(1, int(1.4 * scale)))
        if bracket_h:
            bcol = _hex_to_rgba(bracket_h)
            c = 16 * scale
            o = 4 * scale
            lw = max(2, int(2.6 * scale))
            for (cx, cy), (dx, dy) in (
                ((o, o), (1, 1)),
                ((sw - 1 - o, o), (-1, 1)),
                ((o, sh - 1 - o), (1, -1)),
                ((sw - 1 - o, sh - 1 - o), (-1, -1)),
            ):
                d.line([(cx, cy), (cx + dx * c, cy)], fill=bcol, width=lw)
                d.line([(cx, cy), (cx, cy + dy * c)], fill=bcol, width=lw)
        img = Image.alpha_composite(img, ov.resize((w, h), Image.Resampling.LANCZOS))
        img.save(CUSTOM_DIR / fname)


def _make_atmosphere_fx(scale=4):
    # Dialogue box blood/ink drips & cracks (1740x238, keeps central text box clear!)
    w, h = 1740, 238
    for fname, drips, smear_alpha, seed in (
        ("textbox_bleed_a.png", 14, 150, 3101),
        ("textbox_bleed_b.png", 28, 205, 3202),
    ):
        rng = random.Random(seed)
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        # Edge corner crimson vignettes/smears (only outermost edges)
        for edge_x, rad in ((14, 24), (w - 14, 24), (24, h - 12), (w - 24, h - 12)):
            for _ in range(3 if drips < 20 else 6):
                ox = edge_x + rng.randint(-12, 12)
                oy = rng.randint(6, 22) if edge_x < 40 else (h - rng.randint(6, 20))
                if edge_x > w - 40 and _ % 2 == 0:
                    oy = rng.randint(6, 24)
                r0 = rng.randint(3, 8)
                d.ellipse((ox - r0, oy - r0, ox + r0, oy + r0), fill=(155, 16, 30, smear_alpha // 2))
        # Hanging top-edge ink/blood drips (confined safely to outer left/right flanks or shallow top edge <= 26px)
        for i in range(drips):
            # Cluster slightly near edges & behind namebox area while keeping top 16px shallow over text
            if i % 3 == 0:
                dx = rng.randint(18, 280)
            elif i % 3 == 1:
                dx = rng.randint(w - 300, w - 18)
            else:
                dx = rng.randint(290, w - 310)
            max_len = 28 if (dx < 290 or dx > w - 310) else (18 if drips > 20 else 12)
            dlen = rng.randint(8, max_len)
            dw = rng.randint(2, 5)
            col = (rng.randint(155, 210), 14, 28, smear_alpha)
            d.rounded_rectangle((dx - dw // 2, 5, dx + dw // 2, 5 + dlen), radius=dw // 2, fill=col)
            d.ellipse((dx - dw, 3 + dlen, dx + dw, 3 + dlen + dw * 2), fill=(215, 28, 44, min(230, smear_alpha + 25)))
        img.save(CUSTOM_DIR / fname)

    # Hairline chalk fracture lines on outer corners of textbox
    cr = Image.new("RGBA", (w * scale, h * scale), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cr)
    crack_paths = [
        [(1732, 8), (1704, 24), (1686, 46), (1658, 62)],
        [(1704, 24), (1688, 18), (1662, 26)],
        [(10, 230), (36, 214), (62, 198), (78, 178)],
        [(36, 214), (48, 222), (76, 226)],
        [(1728, 228), (1696, 214), (1674, 194)],
    ]
    for ci, path in enumerate(crack_paths):
        for seg_i in range(len(path) - 1):
            p0 = (path[seg_i][0] * scale, path[seg_i][1] * scale)
            p1 = (path[seg_i + 1][0] * scale, path[seg_i + 1][1] * scale)
            col = _hex_to_rgba("#ff5c6a99" if ci % 2 == 0 else "#f4efe6aa")
            _sketch_line(cd, p0, p1, col, 1.5 * scale, seed=3300 + ci * 10 + seg_i, jitter=1.1 * scale, overshoot=0.0, seg_len=12.0 * scale)
    cr.resize((w, h), Image.Resampling.LANCZOS).save(CUSTOM_DIR / "textbox_crack.png")

    # 12x12 Ambient Dust / Ash Motes for SnowBlossom atmosphere depth
    for mname, core_hex, halo_hex in (
        ("mote_warm.png", "#ffe8a3cc", "#fde68a44"),
        ("mote_cold.png", "#bae6fdcc", "#7dd3fc44"),
        ("mote_ash.png", "#fca5a5cc", "#dc262655"),
    ):
        m = Image.new("RGBA", (12 * scale, 12 * scale), (0, 0, 0, 0))
        md = ImageDraw.Draw(m)
        md.ellipse((2 * scale, 2 * scale, 10 * scale, 10 * scale), fill=_hex_to_rgba(halo_hex))
        md.ellipse((4 * scale, 4 * scale, 8 * scale, 8 * scale), fill=_hex_to_rgba(core_hex))
        m.resize((12, 12), Image.Resampling.LANCZOS).save(CUSTOM_DIR / mname)


def _make_new_item_icons(scale=4):
    """Tạo 3 icon vật phẩm 64x64 RGBA sắc nét cho phần thưởng minigame mới."""
    items_dir = ROOT / "game" / "images" / "items"
    items_dir.mkdir(parents=True, exist_ok=True)
    sz = 64 * scale

    # 1) gingerbread.png - Bánh quy gừng Noel hình người/ngôi sao ấm áp
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((14 * scale, 8 * scale, 50 * scale, 44 * scale), fill=_hex_to_rgba("#b45309"), outline=_hex_to_rgba("#fde68a"), width=2 * scale)
    d.rounded_rectangle((12 * scale, 22 * scale, 52 * scale, 42 * scale), radius=8 * scale, fill=_hex_to_rgba("#b45309"), outline=_hex_to_rgba("#fde68a"), width=2 * scale)
    d.rounded_rectangle((18 * scale, 34 * scale, 46 * scale, 56 * scale), radius=7 * scale, fill=_hex_to_rgba("#b45309"), outline=_hex_to_rgba("#fde68a"), width=2 * scale)
    d.ellipse((24 * scale, 18 * scale, 28 * scale, 22 * scale), fill=_hex_to_rgba("#fffbeb"))
    d.ellipse((36 * scale, 18 * scale, 40 * scale, 22 * scale), fill=_hex_to_rgba("#fffbeb"))
    d.ellipse((29 * scale, 33 * scale, 35 * scale, 39 * scale), fill=_hex_to_rgba("#ef4444"))
    d.ellipse((29 * scale, 43 * scale, 35 * scale, 49 * scale), fill=_hex_to_rgba("#22c55e"))
    im.resize((64, 64), Image.Resampling.LANCZOS).save(items_dir / "gingerbread.png")

    # 2) coffee_candy.png - Kẹo cà phê bọc giấy hổ phách
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(6 * scale, 20 * scale), (18 * scale, 28 * scale), (18 * scale, 36 * scale), (6 * scale, 44 * scale)], fill=_hex_to_rgba("#d97706"), outline=_hex_to_rgba("#fef3c7"), width=2 * scale)
    d.polygon([(58 * scale, 20 * scale), (46 * scale, 28 * scale), (46 * scale, 36 * scale), (58 * scale, 44 * scale)], fill=_hex_to_rgba("#d97706"), outline=_hex_to_rgba("#fef3c7"), width=2 * scale)
    d.ellipse((14 * scale, 16 * scale, 50 * scale, 48 * scale), fill=_hex_to_rgba("#451a03"), outline=_hex_to_rgba("#f59e0b"), width=2 * scale)
    d.arc((22 * scale, 20 * scale, 42 * scale, 44 * scale), start=20, end=190, fill=_hex_to_rgba("#fde68a"), width=3 * scale)
    im.resize((64, 64), Image.Resampling.LANCZOS).save(items_dir / "coffee_candy.png")

    # 3) earplugs.png - Tai nghe chống ồn (khung vòm xanh bạc + đệm mút trắng)
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.arc((12 * scale, 10 * scale, 52 * scale, 50 * scale), start=185, end=355, fill=_hex_to_rgba("#38bdf8"), width=5 * scale)
    d.rounded_rectangle((8 * scale, 30 * scale, 20 * scale, 52 * scale), radius=5 * scale, fill=_hex_to_rgba("#0284c7"), outline=_hex_to_rgba("#e0f2fe"), width=2 * scale)
    d.rounded_rectangle((44 * scale, 30 * scale, 56 * scale, 52 * scale), radius=5 * scale, fill=_hex_to_rgba("#0284c7"), outline=_hex_to_rgba("#e0f2fe"), width=2 * scale)
    d.rectangle((18 * scale, 35 * scale, 22 * scale, 47 * scale), fill=_hex_to_rgba("#f8fafc"))
    d.rectangle((42 * scale, 35 * scale, 46 * scale, 47 * scale), fill=_hex_to_rgba("#f8fafc"))
    im.resize((64, 64), Image.Resampling.LANCZOS).save(items_dir / "earplugs.png")


def _make_ghost_heartbeat_assets():
    """Tạo tài nguyên trái tim cỡ lớn, hào quang toàn màn hình & vignette cho minigame bóng ma."""
    w, h = 270, 250
    sw, sh = w * 2, h * 2
    t = np.linspace(0.0, 2.0 * math.pi, 420, endpoint=False)
    hx = 16.0 * (np.sin(t) ** 3)
    hy = -(13.0 * np.cos(t) - 5.0 * np.cos(2.0 * t) - 2.0 * np.cos(3.0 * t) - np.cos(4.0 * t))
    hx_n = (hx / 16.0) * (sw * 0.36) + (sw * 0.5)
    hy_n = ((hy + 2.0) / 17.0) * (sh * 0.37) + (sh * 0.46)
    poly = [(float(px), float(py)) for px, py in zip(hx_n, hy_n)]

    mask_im = Image.new("L", (sw, sh), 0)
    ImageDraw.Draw(mask_im).polygon(poly, fill=255)
    inner_mask = mask_im.filter(ImageFilter.GaussianBlur(radius=1.6))
    eroded = mask_im.filter(ImageFilter.MinFilter(31))
    eroded_blur = eroded.filter(ImageFilter.GaussianBlur(radius=14.0))
    halo_near = mask_im.filter(ImageFilter.GaussianBlur(radius=8.0))
    halo_far = mask_im.filter(ImageFilter.GaussianBlur(radius=24.0))

    m_arr = np.asarray(inner_mask, dtype=np.float32) / 255.0
    core_arr = np.asarray(eroded_blur, dtype=np.float32) / 255.0
    near_arr = np.asarray(halo_near, dtype=np.float32) / 255.0
    far_arr = np.asarray(halo_far, dtype=np.float32) / 255.0
    glow_arr = np.clip(near_arr * 0.65 + far_arr * 0.55, 0.0, 1.0)

    # Ánh sáng nhẹ phía trên-trái tạo chiều sâu mịn cho trái tim
    hy_grid, hx_grid = np.mgrid[0:sh, 0:sw].astype(np.float32)
    sheen_d = np.sqrt(((hx_grid - sw * 0.36) / (sw * 0.28)) ** 2 + ((hy_grid - sh * 0.32) / (sh * 0.24)) ** 2)
    sheen = np.clip(1.0 - sheen_d, 0.0, 1.0) ** 2.0

    # 1) hb_heart_center.png (270x250): viền kem ngà rực, lõi tối ấm mịn
    rim_rgb = np.array([255.0, 248.0, 224.0], dtype=np.float32)[None, None, :]
    core_rgb = np.array([42.0, 30.0, 22.0], dtype=np.float32)[None, None, :]
    glow_rgb = np.array([248.0, 228.0, 176.0], dtype=np.float32)[None, None, :]

    fill_rgb = rim_rgb * (1.0 - core_arr[:, :, None] * 0.84) + core_rgb * (core_arr[:, :, None] * 0.84)
    fill_rgb = fill_rgb + sheen[:, :, None] * 26.0 * m_arr[:, :, None]
    out_rgb = fill_rgb * m_arr[:, :, None] + glow_rgb * ((1.0 - m_arr[:, :, None]) * glow_arr[:, :, None] * 0.95)
    out_a = np.clip(m_arr * 255.0 + (1.0 - m_arr) * glow_arr * 165.0, 0.0, 255.0)
    center_rgba = np.dstack([np.clip(out_rgb, 0, 255), out_a]).astype(np.uint8)
    center_im = Image.fromarray(center_rgba, mode="RGBA").resize((w, h), Image.Resampling.LANCZOS)
    center_im.save(CUSTOM_DIR / "hb_heart_center.png")

    # 2) hb_heart_center_err.png (270x250): đỏ thẫm nứt vỡ khi bấm trượt
    err_rim = np.array([254.0, 205.0, 205.0], dtype=np.float32)[None, None, :]
    err_core = np.array([127.0, 22.0, 22.0], dtype=np.float32)[None, None, :]
    err_glow = np.array([239.0, 68.0, 68.0], dtype=np.float32)[None, None, :]
    efill = err_rim * (1.0 - core_arr[:, :, None] * 0.80) + err_core * (core_arr[:, :, None] * 0.80)
    eout = efill * m_arr[:, :, None] + err_glow * ((1.0 - m_arr[:, :, None]) * glow_arr[:, :, None] * 0.98)
    ealpha = np.clip(m_arr * 255.0 + (1.0 - m_arr) * glow_arr * 175.0, 0.0, 255.0)
    err_im = Image.fromarray(np.dstack([np.clip(eout, 0, 255), ealpha]).astype(np.uint8), mode="RGBA")
    ed = ImageDraw.Draw(err_im)
    ed.line([(sw * 0.53, sh * 0.22), (sw * 0.44, sh * 0.45), (sw * 0.57, sh * 0.62), (sw * 0.47, sh * 0.82)], fill=(255, 244, 244, 245), width=7)
    ed.line([(sw * 0.44, sh * 0.45), (sw * 0.32, sh * 0.55)], fill=(255, 215, 215, 215), width=5)
    ed.line([(sw * 0.57, sh * 0.62), (sw * 0.68, sh * 0.56)], fill=(255, 215, 215, 195), width=4)
    err_im.resize((w, h), Image.Resampling.LANCZOS).save(CUSTOM_DIR / "hb_heart_center_err.png")

    # 3) hb_heart_ring.png (380x350): vòng sóng xung kích bung ra khi khớp nhịp
    rw, rh = 380, 350
    rsw, rsh = rw * 2, rh * 2
    rhx = (hx / 16.0) * (rsw * 0.38) + (rsw * 0.5)
    rhy = ((hy + 2.0) / 17.0) * (rsh * 0.39) + (rsh * 0.46)
    rpoly = [(float(px), float(py)) for px, py in zip(rhx, rhy)]
    ring_im = Image.new("RGBA", (rsw, rsh), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring_im)
    rd.polygon(rpoly, outline=(255, 246, 214, 235), width=14)
    ring_im = ring_im.filter(ImageFilter.GaussianBlur(radius=9.0))
    ring_im.resize((rw, rh), Image.Resampling.LANCZOS).save(CUSTOM_DIR / "hb_heart_ring.png")

    # 4) hb_heart_left.png & hb_heart_right.png (140x250): khớp khít tâm 270x250
    c_arr = np.asarray(center_im, dtype=np.float32)
    left_arr = np.zeros((h, 140, 4), dtype=np.float32)
    left_arr[:, :135, :] = c_arr[:, :135, :]
    fade_l = np.clip((135.0 - np.arange(135, dtype=np.float32)) / 34.0, 0.0, 1.0)
    left_arr[:, :135, 3] *= (fade_l[None, :] ** 1.15)
    Image.fromarray(np.clip(left_arr, 0, 255).astype(np.uint8), mode="RGBA").save(CUSTOM_DIR / "hb_heart_left.png")

    right_arr = np.zeros((h, 140, 4), dtype=np.float32)
    right_arr[:, 5:140, :] = c_arr[:, 135:270, :]
    fade_r = np.clip(np.arange(135, dtype=np.float32) / 34.0, 0.0, 1.0)
    right_arr[:, 5:140, 3] *= (fade_r[None, :] ** 1.15)
    Image.fromarray(np.clip(right_arr, 0, 255).astype(np.uint8), mode="RGBA").save(CUSTOM_DIR / "hb_heart_right.png")

    # 5) hb_spark.png (28x28): hạt sáng bung tỏa khi bấm chuẩn
    sp_sz = 28
    sy, sx = np.mgrid[0:sp_sz, 0:sp_sz].astype(np.float32)
    sd = np.sqrt(((sx - 13.5) / 13.5) ** 2 + ((sy - 13.5) / 13.5) ** 2)
    sp_a = np.clip(1.0 - sd, 0.0, 1.0) ** 1.85
    sp_arr = np.zeros((sp_sz, sp_sz, 4), dtype=np.uint8)
    sp_arr[:, :, 0] = 255
    sp_arr[:, :, 1] = 247
    sp_arr[:, :, 2] = 214
    sp_arr[:, :, 3] = np.clip(sp_a * 255.0, 0, 255).astype(np.uint8)
    Image.fromarray(sp_arr, mode="RGBA").save(CUSTOM_DIR / "hb_spark.png")

    # 6) Hiệu ứng quét sáng 2 bên toàn màn hình (640x360 -> scale phủ 1920x1080)
    vw, vh = 640, 360
    yy, xx = np.mgrid[0:vh, 0:vw].astype(np.float32)
    y_norm = (yy - vh * 0.5) / (vh * 0.5)
    vert_bell = 0.58 + 0.42 * np.exp(-(y_norm ** 2) * 1.4)

    for is_err, suffix, rgb_outer, rgb_rim in (
        (False, "", (248, 224, 158), (255, 250, 232)),
        (True, "_err", (220, 38, 38), (254, 180, 180)),
    ):
        u_left = xx / float(vw)
        sweep_l = np.clip(1.0 - (u_left / 0.45), 0.0, 1.0) ** 1.75
        rim_l = np.exp(-u_left / 0.025)
        alpha_l = np.clip((sweep_l * 0.72 + rim_l * 0.45) * vert_bell, 0.0, 1.0)
        mix_l = np.clip(rim_l, 0.0, 1.0)[:, :, None]
        col_l = np.array(rgb_outer, dtype=np.float32)[None, None, :] * (1.0 - mix_l) + np.array(rgb_rim, dtype=np.float32)[None, None, :] * mix_l
        img_l = np.dstack([np.clip(col_l, 0, 255), np.clip(alpha_l * 245.0, 0, 255)]).astype(np.uint8)
        im_l = Image.fromarray(img_l, mode="RGBA")
        im_l.save(CUSTOM_DIR / f"hb_side_glow{suffix}_left.png")
        im_l.transpose(Image.Transpose.FLIP_LEFT_RIGHT).save(CUSTOM_DIR / f"hb_side_glow{suffix}_right.png")

    # 7) hb_vignette_0/1/2.png (640x360): viền tối siết dần theo số lần trượt
    nx = (xx - vw * 0.5) / (vw * 0.5)
    ny = (yy - vh * 0.45) / (vh * 0.55)
    dist = np.sqrt(nx * nx + ny * ny)
    configs = (
        (0, 0.52, 1.25, 185.0, (6, 3, 6)),
        (1, 0.36, 1.05, 224.0, (24, 4, 8)),
        (2, 0.22, 0.86, 246.0, (42, 4, 10)),
    )
    for lvl, r_in, r_out, max_a, col in configs:
        t_v = np.clip((dist - r_in) / (r_out - r_in), 0.0, 1.0)
        alpha = (t_v ** 1.55) * max_a
        v_arr = np.zeros((vh, vw, 4), dtype=np.uint8)
        v_arr[:, :, 0] = col[0]
        v_arr[:, :, 1] = col[1]
        v_arr[:, :, 2] = col[2]
        v_arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
        Image.fromarray(v_arr, mode="RGBA").save(CUSTOM_DIR / f"hb_vignette_{lvl}.png")


def main():
    CUSTOM_DIR.mkdir(parents=True, exist_ok=True)

    # 1) 3-frame Boiling Textbox (1740x238) - OMORI 0px black/chalkboard box + double stroke
    for idx in range(3):
        _sketch_box(
            1740,
            238,
            "#0b0e10ee",
            "#07090bf4",
            "#f4efe6",
            inner_border_hex="#f4efe655",
            seed=100 + idx * 19,
            jitter=0.85,
            border_w=2.4,
            inner_w=1.1,
            inset=6,
            inner_inset=12,
            overshoot=2.8,
            grain=3.5,
        ).save(CUSTOM_DIR / f"textbox_normal_f{idx}.png")

        _sketch_box(
            1740,
            238,
            "#040406f7",
            "#080204f9",
            "#f8fafc",
            inner_border_hex="#ff4554e6",
            seed=200 + idx * 23,
            jitter=1.25,
            border_w=2.5,
            inner_w=1.5,
            inset=6,
            inner_inset=12,
            overshoot=3.4,
            grain=2.0,
        ).save(CUSTOM_DIR / f"textbox_horror_f{idx}.png")

        _sketch_box(
            280,
            58,
            "#0f1317f6",
            "#0b0e10f8",
            "#f4efe6",
            seed=300 + idx * 17,
            jitter=0.75,
            border_w=2.2,
            inset=4,
            inner_inset=5,
            overshoot=2.0,
            grain=3.0,
        ).save(CUSTOM_DIR / f"namebox_normal_f{idx}.png")

        _sketch_box(
            280,
            58,
            "#0c0406f8",
            "#050203fa",
            "#f8fafc",
            seed=400 + idx * 29,
            jitter=1.1,
            border_w=2.3,
            inset=4,
            inner_inset=5,
            overshoot=2.5,
            grain=4.0,
        ).save(CUSTOM_DIR / f"namebox_horror_f{idx}.png")

        _sketch_box(
            480,
            360,
            "#0b0e10f2",
            "#07090bf6",
            "#f4efe6",
            inner_border_hex="#f4efe648",
            seed=500 + idx * 31,
            jitter=0.75,
            border_w=2.3,
            inner_w=1.1,
            inset=7,
            inner_inset=13,
            overshoot=2.8,
            grain=3.5,
        ).save(CUSTOM_DIR / f"panel_sketch_f{idx}.png")

        _sketch_box(
            480,
            360,
            "#060405f5",
            "#0d0407f8",
            "#f8fafc",
            inner_border_hex="#ff4554dd",
            seed=600 + idx * 37,
            jitter=1.15,
            border_w=2.4,
            inner_w=1.4,
            inset=7,
            inner_inset=13,
            overshoot=3.2,
            grain=2.0,
        ).save(CUSTOM_DIR / f"panel_horror_f{idx}.png")

        _draw_hand_pointer("#f7f4ee", "#07080b", "#0f1318", seed=700 + idx * 7).save(
            CUSTOM_DIR / f"cursor_hand_white_f{idx}.png"
        )
        _draw_hand_pointer("#e63946", "#050203", "#1e0509", seed=800 + idx * 7).save(
            CUSTOM_DIR / f"cursor_hand_red_f{idx}.png"
        )
        _make_chalk_underline(340, 12, "#f2c96b", seed=900 + idx * 11).save(
            CUSTOM_DIR / f"chalk_rule_gold_f{idx}.png"
        )
        _make_chalk_underline(340, 12, "#ff4d5a", seed=950 + idx * 13).save(
            CUSTOM_DIR / f"chalk_rule_red_f{idx}.png"
        )
        _make_folded_box(
            1740,
            238,
            "#0d1115f0",
            "#080b0ef6",
            "#f4efe6",
            fold_fill_hex="#232a34",
            fold_edge_hex="#f2c96baa",
            inner_border_hex="#f2c96b55",
            seed=1100 + idx * 19,
            jitter=0.85,
            border_w=2.4,
            inner_w=1.1,
            inset=6,
            inner_inset=12,
            fold_sz=30,
        ).save(CUSTOM_DIR / f"textbox_folded_f{idx}.png")
        _make_folded_box(
            1740,
            238,
            "#070305f7",
            "#0c0204fa",
            "#f8fafc",
            fold_fill_hex="#2a0a11",
            fold_edge_hex="#ff5c6acc",
            inner_border_hex="#ff4554dd",
            seed=1200 + idx * 23,
            jitter=1.25,
            border_w=2.5,
            inner_w=1.5,
            inset=6,
            inner_inset=12,
            fold_sz=30,
        ).save(CUSTOM_DIR / f"textbox_folded_horror_f{idx}.png")

    # 2) Crisp 0px Cards & Utility Surfaces
    _sketch_box(320, 120, "#0e1217e8", "#0a0d11ee", "#f4efe648", seed=11, jitter=0.5, border_w=1.6, inset=4, overshoot=1.2, grain=3.0).save(CUSTOM_DIR / "card_surface.png")
    _sketch_box(320, 120, "#0c1b15ec", "#08140ff2", "#6ee7b7aa", left_bar_hex="#34d399", seed=12, jitter=0.5, border_w=1.8, inset=4, inner_inset=6, overshoot=1.5, grain=3.0).save(CUSTOM_DIR / "card_active.png")
    _sketch_box(320, 120, "#090b0edc", "#07080be2", "#64748b44", seed=13, jitter=0.45, border_w=1.4, inset=4, overshoot=0.8, grain=2.5).save(CUSTOM_DIR / "card_locked.png")
    _sketch_box(320, 120, "#140609ee", "#0b0305f4", "#e6394688", left_bar_hex="#e63946", seed=14, jitter=0.65, border_w=1.8, inset=4, inner_inset=6, overshoot=1.5, grain=3.5).save(CUSTOM_DIR / "card_horror.png")

    # Choices (1100x70) + Folded Pivotal Choice Variants
    _sketch_box(1100, 70, "#0b0e11eb", "#080a0df2", "#f4efe680", seed=21, jitter=0.6, border_w=1.8, inset=4, overshoot=1.6, grain=3.0).save(CUSTOM_DIR / "btn_choice_idle.png")
    _sketch_box(1100, 70, "#17140ef5", "#0f0d09f8", "#f2c96b", left_bar_hex="#f2c96b", right_bar_hex="#f2c96b", seed=22, jitter=0.65, border_w=2.2, inset=4, inner_inset=8, overshoot=2.2, grain=3.0).save(CUSTOM_DIR / "btn_choice_hover.png")
    _sketch_box(1100, 70, "#0a0406ee", "#050203f5", "#e6394677", seed=23, jitter=0.85, border_w=1.9, inset=4, overshoot=2.0, grain=4.0).save(CUSTOM_DIR / "btn_choice_horror_idle.png")
    _sketch_box(1100, 70, "#1d070cf7", "#110407fa", "#ff4d5a", left_bar_hex="#ff4d5a", right_bar_hex="#ff4d5a", seed=24, jitter=0.95, border_w=2.3, inset=4, inner_inset=8, overshoot=2.4, grain=4.0).save(CUSTOM_DIR / "btn_choice_horror_hover.png")
    _make_folded_box(1100, 70, "#10141aeb", "#090c10f2", "#f2c96bbb", "#242c36", "#f2c96b", left_bar_hex="#f2c96b", seed=25, jitter=0.6, border_w=1.9, inset=4, inner_inset=8, fold_sz=20).save(CUSTOM_DIR / "btn_choice_folded_idle.png")
    _make_folded_box(1100, 70, "#1e180ff5", "#120e09f8", "#ffe49e", "#382f1b", "#ffe49e", left_bar_hex="#ffe49e", seed=26, jitter=0.65, border_w=2.2, inset=4, inner_inset=8, fold_sz=20).save(CUSTOM_DIR / "btn_choice_folded_hover.png")
    _make_folded_box(1100, 70, "#110508f0", "#080204f6", "#e63946aa", "#2a0b12", "#ff5c6a", left_bar_hex="#e63946", seed=27, jitter=0.85, border_w=2.0, inset=4, inner_inset=8, fold_sz=20).save(CUSTOM_DIR / "btn_choice_folded_horror_idle.png")
    _make_folded_box(1100, 70, "#24080ef8", "#150408fa", "#ff6b78", "#3e101a", "#ff8c99", left_bar_hex="#ff6b78", seed=28, jitter=0.95, border_w=2.3, inset=4, inner_inset=8, fold_sz=20).save(CUSTOM_DIR / "btn_choice_folded_horror_hover.png")

    # Sharp 0px Action Buttons
    _sketch_box(220, 52, "#0d1115eb", "#080b0ef2", "#f4efe67a", seed=31, jitter=0.55, border_w=1.8, inset=4, overshoot=1.4, grain=3.0).save(CUSTOM_DIR / "btn_sharp_idle.png")
    _sketch_box(220, 52, "#19150df4", "#100e09f8", "#f2c96b", left_bar_hex="#f2c96b", seed=32, jitter=0.6, border_w=2.1, inset=4, inner_inset=6, overshoot=1.8, grain=3.0).save(CUSTOM_DIR / "btn_sharp_hover.png")

    _sketch_box(320, 56, "#1a070ceb", "#100407f2", "#e6394699", seed=33, jitter=0.7, border_w=1.8, inset=4, overshoot=1.5, grain=3.5).save(CUSTOM_DIR / "btn_danger_idle.png")
    _sketch_box(320, 56, "#2c0b13f5", "#1b060bf8", "#ff5c6a", left_bar_hex="#ff5c6a", seed=34, jitter=0.75, border_w=2.1, inset=4, inner_inset=6, overshoot=2.0, grain=3.5).save(CUSTOM_DIR / "btn_danger_hover.png")

    _sketch_box(320, 56, "#0b1c15eb", "#07130ef2", "#34d39988", seed=35, jitter=0.55, border_w=1.8, inset=4, overshoot=1.4, grain=3.0).save(CUSTOM_DIR / "btn_success_idle.png")
    _sketch_box(320, 56, "#112c20f5", "#0b1f16f8", "#6ee7b7", left_bar_hex="#6ee7b7", seed=36, jitter=0.6, border_w=2.1, inset=4, inner_inset=6, overshoot=1.8, grain=3.0).save(CUSTOM_DIR / "btn_success_hover.png")

    # 68x68 Square Tool Tiles (replacing round pill circles)
    _sketch_box(68, 68, "#0c1014ee", "#070a0df4", "#f4efe6aa", seed=41, jitter=0.55, border_w=1.9, inset=3, overshoot=1.5, grain=3.0).save(CUSTOM_DIR / "btn_tool_idle.png")
    _sketch_box(68, 68, "#1b160cf5", "#110e08f8", "#f2c96b", seed=42, jitter=0.6, border_w=2.2, inset=3, overshoot=1.8, grain=3.0).save(CUSTOM_DIR / "btn_tool_hover.png")
    _sketch_box(68, 68, "#140508f0", "#090305f6", "#e63946bb", seed=43, jitter=0.75, border_w=2.0, inset=3, overshoot=1.8, grain=3.5).save(CUSTOM_DIR / "btn_tool_horror_idle.png")
    _sketch_box(68, 68, "#290910f6", "#170509fa", "#ff5c6a", seed=44, jitter=0.85, border_w=2.3, inset=3, overshoot=2.0, grain=3.5).save(CUSTOM_DIR / "btn_tool_horror_hover.png")

    # 3) OMORI Hatched Vital Bars (310x24, clipped without stretching!)
    _make_hatched_bar(310, 24, "#090b0de0", "#090b0de0", "#00000000", "#f4efe655", filled=False, seed=50).save(CUSTOM_DIR / "hud_bar_bg.png")
    _make_hatched_bar(310, 24, "#090b0d", "#3b82f6", "#bfdbfe55", "#93c5fdcc", filled=True, seed=51).save(CUSTOM_DIR / "hud_bar_stress_low.png")
    _make_hatched_bar(310, 24, "#090b0d", "#e09f24", "#fef3c766", "#fde68acc", filled=True, seed=52).save(CUSTOM_DIR / "hud_bar_stress_mid.png")
    _make_hatched_bar(310, 24, "#090b0d", "#dc2626", "#fecaca66", "#fca5a5dd", filled=True, seed=53).save(CUSTOM_DIR / "hud_bar_stress_high.png")
    _make_hatched_bar(310, 24, "#090b0d", "#10b981", "#d1fae555", "#6ee7b7cc", filled=True, seed=54).save(CUSTOM_DIR / "hud_bar_hunger_ok.png")
    _make_hatched_bar(310, 24, "#090b0d", "#d97706", "#fef3c766", "#fde68acc", filled=True, seed=55).save(CUSTOM_DIR / "hud_bar_hunger_mid.png")
    _make_hatched_bar(310, 24, "#090b0d", "#dc2626", "#fecaca66", "#fca5a5dd", filled=True, seed=56).save(CUSTOM_DIR / "hud_bar_hunger_low.png")

    # 4) Atmospheric Scrims, Sketch Horror Vignette & 0px A4 Exam Paper
    _make_scrim_main_menu().save(CUSTOM_DIR / "scrim_main_menu.png")
    _make_vignette_sketch_horror().save(CUSTOM_DIR / "vignette_sketch_horror.png")
    _make_exam_paper().save(CUSTOM_DIR / "exam_paper_bg.png")

    # 5) Hand-drawn 32x32 Icons, Folded/Tape/Stamp/Slot Details & Stock 0px Chrome
    _draw_icons()
    _make_tape_and_stamps()
    _make_inventory_slots()
    _make_atmosphere_fx()
    _make_new_item_icons()
    _make_ghost_heartbeat_assets()
    _generate_stock_gui_chrome()
    print("Generated all WHITE CHALK / BLACK SPACE (OMORI 0px) UI assets successfully.")


if __name__ == "__main__":
    main()
