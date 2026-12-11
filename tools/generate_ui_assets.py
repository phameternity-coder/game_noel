"""Generate supersampled 'Editorial Winter Noir' UI assets for game_noel-main."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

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


def _vertical_gradient(w, h, top_rgba, bot_rgba):
    t = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None, None]
    c1 = np.array(top_rgba, dtype=np.float32)[None, None, :]
    c2 = np.array(bot_rgba, dtype=np.float32)[None, None, :]
    arr = np.broadcast_to(c1 * (1.0 - t) + c2 * t, (h, w, 4)).copy()
    return np.clip(arr, 0, 255).astype(np.uint8)


def _rounded_rect_mask(w, h, radius, scale=4):
    sw, sh = w * scale, h * scale
    sr = max(0, int(round(radius * scale)))
    m = Image.new("L", (sw, sh), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle((0, 0, sw - 1, sh - 1), radius=sr, fill=255)
    return m.resize((w, h), Image.Resampling.LANCZOS)


def _aa_rounded_panel(
    w,
    h,
    radius,
    top_hex,
    bot_hex,
    border_hex,
    top_glow_hex=None,
    left_accent_hex=None,
    right_accent_hex=None,
    accent_inset=(10, 11),
    accent_w=4,
    border_w=1.5,
    scale=4,
):
    sw, sh = w * scale, h * scale
    sr = max(0, int(round(radius * scale)))

    # 1) Smooth vertical gradient fill clipped by 4x rounded mask
    grad_arr = _vertical_gradient(w, h, _hex_to_rgba(top_hex), _hex_to_rgba(bot_hex))
    base = Image.fromarray(grad_arr, mode="RGBA")

    # Subtle top interior warmth/glow (soft fade in top 22px)
    if top_glow_hex:
        glow_rgba = _hex_to_rgba(top_glow_hex)
        gh = min(h, 28)
        g_arr = np.zeros((h, w, 4), dtype=np.float32)
        fade = np.linspace(1.0, 0.0, gh, dtype=np.float32) ** 2.2
        g_arr[:gh, :, 0] = glow_rgba[0]
        g_arr[:gh, :, 1] = glow_rgba[1]
        g_arr[:gh, :, 2] = glow_rgba[2]
        g_arr[:gh, :, 3] = glow_rgba[3] * fade[:, None]
        glow_img = Image.fromarray(np.clip(g_arr, 0, 255).astype(np.uint8), mode="RGBA")
        base = Image.alpha_composite(base, glow_img)

    mask = _rounded_rect_mask(w, h, radius, scale=scale)
    r_ch, g_ch, b_ch, a_ch = base.split()
    a_np = (np.asarray(a_ch, dtype=np.float32) * (np.asarray(mask, dtype=np.float32) / 255.0)).astype(np.uint8)
    base = Image.merge("RGBA", (r_ch, g_ch, b_ch, Image.fromarray(a_np, mode="L")))

    # 2) Crisp supersampled border, top specular hairline, and optional accent pills
    overlay = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    bw = max(1, int(round(border_w * scale)))
    inset = max(0, bw // 2)
    od.rounded_rectangle(
        (inset, inset, sw - 1 - inset, sh - 1 - inset),
        radius=max(0, sr - inset),
        outline=_hex_to_rgba(border_hex),
        width=bw,
    )

    if top_glow_hex and w >= 80:
        hx0 = max(sr, int(round(18 * scale)))
        hx1 = min(sw - sr, sw - int(round(18 * scale)))
        if hx1 > hx0:
            hy = bw + scale
            od.line((hx0, hy, hx1, hy), fill=_hex_to_rgba(top_glow_hex), width=max(1, scale))

    ax_pad, ay_pad = accent_inset[0] * scale, accent_inset[1] * scale
    aw = max(2, int(round(accent_w * scale)))
    if left_accent_hex and sh > ay_pad * 2 + aw:
        od.rounded_rectangle(
            (ax_pad, ay_pad, ax_pad + aw, sh - 1 - ay_pad),
            radius=aw // 2,
            fill=_hex_to_rgba(left_accent_hex),
        )
    if right_accent_hex and sh > ay_pad * 2 + aw:
        od.rounded_rectangle(
            (sw - 1 - ax_pad - aw, ay_pad, sw - 1 - ax_pad, sh - 1 - ay_pad),
            radius=aw // 2,
            fill=_hex_to_rgba(right_accent_hex),
        )

    overlay_ds = overlay.resize((w, h), Image.Resampling.LANCZOS)
    return Image.alpha_composite(base, overlay_ds)


def _aa_circle_button(size, top_hex, bot_hex, border_hex, glow_hex=None, scale=4):
    ss = size * scale
    grad_arr = _vertical_gradient(size, size, _hex_to_rgba(top_hex), _hex_to_rgba(bot_hex))
    base = Image.fromarray(grad_arr, mode="RGBA")

    m = Image.new("L", (ss, ss), 0)
    md = ImageDraw.Draw(m)
    md.ellipse((scale, scale, ss - 1 - scale, ss - 1 - scale), fill=255)
    mask = m.resize((size, size), Image.Resampling.LANCZOS)

    r_ch, g_ch, b_ch, a_ch = base.split()
    a_np = (np.asarray(a_ch, dtype=np.float32) * (np.asarray(mask, dtype=np.float32) / 255.0)).astype(np.uint8)
    base = Image.merge("RGBA", (r_ch, g_ch, b_ch, Image.fromarray(a_np, mode="L")))

    ov = Image.new("RGBA", (ss, ss), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    bw = int(round(1.5 * scale))
    od.ellipse((scale, scale, ss - 1 - scale, ss - 1 - scale), outline=_hex_to_rgba(border_hex), width=bw)
    if glow_hex:
        od.arc(
            (scale * 3, scale * 3, ss - 1 - scale * 3, ss - 1 - scale * 3),
            start=215,
            end=325,
            fill=_hex_to_rgba(glow_hex),
            width=max(1, scale),
        )
    ov_ds = ov.resize((size, size), Image.Resampling.LANCZOS)
    return Image.alpha_composite(base, ov_ds)


def _make_scrim_main_menu():
    w, h = 1920, 1080
    xs = np.linspace(0.0, 1.0, w, dtype=np.float32)[None, :]
    # Solid editorial legibility zone on the left (0..540px), smooth feather out to 1220px
    u = np.clip((xs - 0.25) / 0.40, 0.0, 1.0)
    left_alpha = (1.0 - (u * u * (3.0 - 2.0 * u))) * 0.84

    # Subtle bottom edge scrim so bottom-left & bottom-right buttons remain crisp
    ys = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None]
    bu = np.clip((ys - 0.78) / 0.22, 0.0, 1.0)
    bot_alpha = (bu * bu) * 0.42

    # Probabilistic blend avoids C1 crease where left and bottom gradients meet
    alpha = np.clip(1.0 - (1.0 - left_alpha) * (1.0 - bot_alpha), 0.0, 1.0)
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[:, :, 0] = 6
    arr[:, :, 1] = 9
    arr[:, :, 2] = 15
    arr[:, :, 3] = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="RGBA")


def _make_vignette_horror():
    w, h = 1920, 1080
    x = np.linspace(-1.0, 1.0, w, dtype=np.float32)[None, :]
    y = np.linspace(-1.0, 1.0, h, dtype=np.float32)[:, None]
    dist = np.sqrt((x * 0.92) ** 2 + (y * 1.02) ** 2)
    t = np.clip((dist - 0.52) / 0.72, 0.0, 1.0)
    alpha = (t ** 1.9) * 0.72
    arr = np.zeros((h, w, 4), dtype=np.uint8)
    arr[:, :, 0] = 28
    arr[:, :, 1] = 4
    arr[:, :, 2] = 9
    arr[:, :, 3] = np.clip(alpha * 255.0, 0, 255).astype(np.uint8)
    return Image.fromarray(arr, mode="RGBA")


def _make_exam_paper():
    w, h = 920, 860
    base = _aa_rounded_panel(
        w,
        h,
        12,
        "#faf8f3",
        "#f1ede2",
        "#94a3b8",
        top_glow_hex="#ffffffaa",
        border_w=1.5,
    )
    arr = np.asarray(base, dtype=np.uint8).copy()
    # Faint academic ruled horizontal lines
    for y in range(138, h - 48, 38):
        arr[y, 38:w - 38, 0] = np.clip(arr[y, 38:w - 38, 0].astype(np.int16) - 14, 0, 255)
        arr[y, 38:w - 38, 1] = np.clip(arr[y, 38:w - 38, 1].astype(np.int16) - 10, 0, 255)
        arr[y, 38:w - 38, 2] = np.clip(arr[y, 38:w - 38, 2].astype(np.int16) - 2, 0, 255)
    # Subtle left notebook margin rule
    arr[28:h - 28, 30, 0] = 205
    arr[28:h - 28, 30, 1] = 216
    arr[28:h - 28, 30, 2] = 232
    return Image.fromarray(arr, mode="RGBA")


def _draw_icons():
    s = 4
    sz = 32 * s
    fg = (245, 241, 232, 255)
    gold = (243, 201, 105, 255)
    dark = (14, 19, 27, 255)

    def _new():
        return Image.new("RGBA", (sz, sz), (0, 0, 0, 0))

    def _save(img, name):
        img.resize((32, 32), Image.Resampling.LANCZOS).save(CUSTOM_DIR / name)

    # Phone icon
    im = _new()
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((34, 16, 94, 112), radius=14, outline=fg, width=7)
    d.rounded_rectangle((46, 30, 82, 90), radius=4, outline=gold, width=4)
    d.rounded_rectangle((56, 98, 72, 103), radius=2, fill=fg)
    _save(im, "icon_phone.png")

    # Backpack icon
    im = _new()
    d = ImageDraw.Draw(im)
    d.arc((46, 14, 82, 46), start=180, end=360, fill=fg, width=7)
    d.rounded_rectangle((28, 34, 100, 108), radius=20, outline=fg, width=7)
    d.rounded_rectangle((42, 66, 86, 96), radius=8, outline=gold, width=5)
    d.line((28, 54, 100, 54), fill=fg, width=5)
    _save(im, "icon_backpack.png")

    # Wind / breathe icon (tangent-aligned curls)
    im = _new()
    d = ImageDraw.Draw(im)
    d.line((18, 46, 86, 46), fill=fg, width=7)
    d.arc((70, 22, 98, 48), start=195, end=90, fill=fg, width=7)
    d.line((14, 66, 98, 66), fill=gold, width=7)
    d.arc((84, 64, 112, 90), start=270, end=155, fill=gold, width=7)
    d.line((24, 88, 76, 88), fill=fg, width=7)
    d.arc((62, 86, 88, 110), start=270, end=150, fill=fg, width=7)
    _save(im, "icon_wind.png")

    # Info icon
    im = _new()
    d = ImageDraw.Draw(im)
    d.ellipse((18, 18, 110, 110), outline=fg, width=6)
    d.ellipse((58, 38, 70, 50), fill=gold)
    d.rounded_rectangle((59, 58, 69, 92), radius=4, fill=fg)
    _save(im, "icon_info.png")

    # Help icon
    im = _new()
    d = ImageDraw.Draw(im)
    d.ellipse((18, 18, 110, 110), outline=fg, width=6)
    d.arc((46, 36, 82, 66), start=190, end=30, fill=gold, width=7)
    d.line((76, 60, 64, 72), fill=gold, width=7)
    d.line((64, 72, 64, 78), fill=gold, width=7)
    d.ellipse((58, 86, 70, 98), fill=fg)
    _save(im, "icon_help.png")

    # Globe icon
    im = _new()
    d = ImageDraw.Draw(im)
    d.ellipse((18, 18, 110, 110), outline=gold, width=6)
    d.ellipse((44, 18, 84, 110), outline=gold, width=5)
    d.line((20, 64, 108, 64), fill=gold, width=5)
    d.line((28, 42, 100, 42), fill=gold, width=4)
    d.line((28, 86, 100, 86), fill=gold, width=4)
    _save(im, "icon_globe.png")

    # GitHub icon
    im = _new()
    d = ImageDraw.Draw(im)
    d.ellipse((14, 14, 114, 114), fill=fg)
    d.ellipse((32, 34, 96, 86), fill=dark)
    d.polygon([(34, 48), (36, 22), (54, 38)], fill=dark)
    d.polygon([(94, 48), (92, 22), (74, 38)], fill=dark)
    d.rounded_rectangle((48, 80, 80, 114), radius=8, fill=dark)
    _save(im, "icon_github.png")


def _generate_stock_gui_chrome():
    # Generic frame & floating toasts
    _aa_rounded_panel(900, 375, 16, "#101620ee", "#0a0f16f4", "#f3c96948", "#ffe5a333").save(GUI_DIR / "frame.png")
    _aa_rounded_panel(1383, 64, 14, "#121924eb", "#0b1018f2", "#f3c96955", left_accent_hex="#f3c969", accent_inset=(12, 12), accent_w=4).save(GUI_DIR / "notify.png")
    _aa_rounded_panel(360, 64, 14, "#121924eb", "#0b1018f2", "#f3c96966", left_accent_hex="#f3c969", accent_inset=(10, 12), accent_w=4).save(GUI_DIR / "skip.png")

    # Save slots
    slot_idle = _aa_rounded_panel(414, 309, 14, "#151d29e8", "#0f151fef", "#94a3b833", "#ffffff18")
    slot_hover = _aa_rounded_panel(414, 309, 14, "#1e2736f2", "#141b26f6", "#f3c969a8", "#ffe5a338")
    slot_idle.save(GUI_DIR / "button" / "slot_idle_background.png")
    slot_hover.save(GUI_DIR / "button" / "slot_hover_background.png")
    slot_idle.save(GUI_DIR / "phone" / "button" / "slot_idle_background.png")
    slot_hover.save(GUI_DIR / "phone" / "button" / "slot_hover_background.png")

    # Overlay scrims
    main_ov = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    main_ov.save(GUI_DIR / "overlay" / "main_menu.png")
    main_ov.save(GUI_DIR / "phone" / "overlay" / "main_menu.png")

    gm_ov = Image.new("RGBA", (1920, 1080), (7, 10, 16, 175))
    gm_ov.save(GUI_DIR / "overlay" / "game_menu.png")
    gm_ov.save(GUI_DIR / "phone" / "overlay" / "game_menu.png")

    cf_ov = Image.new("RGBA", (1920, 1080), (5, 8, 13, 210))
    cf_ov.save(GUI_DIR / "overlay" / "confirm.png")

    # Checkboxes & Radio indicators (27x49, 4x supersampled)
    s = 4
    w, h = 27, 49
    for selected in (False, True):
        # Check
        im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        cy = (h * s) // 2
        r = 9 * s
        cx = 12 * s
        box = (cx - r, cy - r, cx + r, cy + r)
        if selected:
            d.rounded_rectangle(box, radius=4 * s, fill=_hex_to_rgba("#f3c969"), outline=_hex_to_rgba("#ffe5a3"), width=2 * s)
            d.line([(cx - 5 * s, cy), (cx - 1 * s, cy + 4 * s), (cx + 6 * s, cy - 4 * s)], fill=_hex_to_rgba("#0c1118"), width=3 * s)
        else:
            d.rounded_rectangle(box, radius=4 * s, fill=_hex_to_rgba("#121924"), outline=_hex_to_rgba("#64748b"), width=2 * s)
        out = im.resize((w, h), Image.Resampling.LANCZOS)
        fname = "check_selected_foreground.png" if selected else "check_foreground.png"
        out.save(GUI_DIR / "button" / fname)
        out.save(GUI_DIR / "phone" / "button" / fname)

        # Radio
        im = Image.new("RGBA", (w * s, h * s), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        if selected:
            d.ellipse(box, fill=_hex_to_rgba("#161f2c"), outline=_hex_to_rgba("#f3c969"), width=2 * s)
            d.ellipse((cx - 4 * s, cy - 4 * s, cx + 4 * s, cy + 4 * s), fill=_hex_to_rgba("#ffe5a3"))
        else:
            d.ellipse(box, fill=_hex_to_rgba("#121924"), outline=_hex_to_rgba("#64748b"), width=2 * s)
        out = im.resize((w, h), Image.Resampling.LANCZOS)
        fname = "radio_selected_foreground.png" if selected else "radio_foreground.png"
        out.save(GUI_DIR / "button" / fname)
        out.save(GUI_DIR / "phone" / "button" / fname)

    # Sliders (horizontal & vertical)
    for prefix, bg_c, bd_c, thumb_c in (
        ("idle", "#141c27", "#47556988", "#f3c969"),
        ("hover", "#1c2636", "#f3c969aa", "#ffe5a3"),
    ):
        hbar = _aa_rounded_panel(525, 38, 8, bg_c, bg_c, bd_c)
        hthumb = _aa_rounded_panel(15, 38, 6, thumb_c, "#d9a441", "#fff3ccaa")
        vbar = _aa_rounded_panel(38, 525, 8, bg_c, bg_c, bd_c)
        vthumb = _aa_rounded_panel(38, 15, 6, thumb_c, "#d9a441", "#fff3ccaa")
        for folder in (GUI_DIR / "slider", GUI_DIR / "phone" / "slider"):
            hbar.save(folder / f"horizontal_{prefix}_bar.png")
            hthumb.save(folder / f"horizontal_{prefix}_thumb.png")
            vbar.save(folder / f"vertical_{prefix}_bar.png")
            vthumb.save(folder / f"vertical_{prefix}_thumb.png")

    # Scrollbars
    for prefix, bar_c, th_c in (
        ("idle", "#0c111888", "#475569cc"),
        ("hover", "#121a26aa", "#f3c969cc"),
    ):
        vs_bar = _aa_rounded_panel(18, 1050, 7, bar_c, bar_c, "#ffffff14")
        vs_th = _aa_rounded_panel(18, 1050, 7, th_c, th_c, "#ffffff28")
        hs_bar = _aa_rounded_panel(1050, 18, 7, bar_c, bar_c, "#ffffff14")
        hs_th = _aa_rounded_panel(1050, 18, 7, th_c, th_c, "#ffffff28")
        for folder in (GUI_DIR / "scrollbar", GUI_DIR / "phone" / "scrollbar"):
            vs_bar.save(folder / f"vertical_{prefix}_bar.png")
            vs_th.save(folder / f"vertical_{prefix}_thumb.png")
            hs_bar.save(folder / f"horizontal_{prefix}_bar.png")
            hs_th.save(folder / f"horizontal_{prefix}_thumb.png")


def main():
    CUSTOM_DIR.mkdir(parents=True, exist_ok=True)

    # Dialogue & Nameboxes (Normal & Horror)
    tb_norm = _aa_rounded_panel(1740, 224, 18, "#0d121aea", "#080c12f4", "#f3c96948", "#ffe5a333")
    tb_norm.save(CUSTOM_DIR / "textbox_normal.png")

    tb_horr = _aa_rounded_panel(1740, 224, 18, "#16080df0", "#0b0407f6", "#e6394666", "#ff758238")
    tb_horr.save(CUSTOM_DIR / "textbox_horror.png")

    nb_norm = _aa_rounded_panel(260, 54, 12, "#151d28f5", "#0e141df5", "#f3c96975", "#ffe5a335", left_accent_hex="#f3c969", accent_inset=(10, 11), accent_w=4)
    nb_norm.save(CUSTOM_DIR / "namebox_normal.png")

    nb_horr = _aa_rounded_panel(260, 54, 12, "#220b12f5", "#14060bf5", "#e6394688", "#ff758238", left_accent_hex="#e63946", accent_inset=(10, 11), accent_w=4)
    nb_horr.save(CUSTOM_DIR / "namebox_horror.png")

    # Panels & Cards
    _aa_rounded_panel(400, 300, 20, "#101620ee", "#0a0f16f5", "#f3c96944", "#ffe5a330").save(CUSTOM_DIR / "panel_glass.png")
    _aa_rounded_panel(400, 300, 20, "#17090ef2", "#0d0508f6", "#e6394658", "#ff758233").save(CUSTOM_DIR / "panel_horror.png")

    _aa_rounded_panel(320, 120, 14, "#161e2ae6", "#111722eb", "#94a3b82e", "#ffffff16").save(CUSTOM_DIR / "card_surface.png")
    _aa_rounded_panel(320, 120, 14, "#10261ee6", "#0b1b15ee", "#34d39966", "#6ee7b726").save(CUSTOM_DIR / "card_active.png")
    _aa_rounded_panel(320, 120, 14, "#0d121ad8", "#090d13de", "#47556926").save(CUSTOM_DIR / "card_locked.png")
    _aa_rounded_panel(320, 120, 14, "#220d13eb", "#17080df0", "#e6394655", "#ff758224").save(CUSTOM_DIR / "card_horror.png")

    # Navigation Buttons
    _aa_rounded_panel(420, 74, 14, "#2c2112eb", "#1b140cf2", "#f3c969b8", "#ffe5a358", left_accent_hex="#f3c969", accent_inset=(12, 14), accent_w=4).save(CUSTOM_DIR / "btn_nav_primary_idle.png")
    _aa_rounded_panel(420, 74, 14, "#44331af5", "#2b1f0ff5", "#ffe5a3ee", "#ffffff78", left_accent_hex="#ffe5a3", accent_inset=(12, 14), accent_w=5).save(CUSTOM_DIR / "btn_nav_primary_hover.png")

    _aa_rounded_panel(356, 58, 12, "#121822cc", "#0d121ad8", "#94a3b828").save(CUSTOM_DIR / "btn_nav_idle.png")
    _aa_rounded_panel(356, 58, 12, "#1d2636e6", "#141b28ee", "#f3c96980", "#ffe5a328", left_accent_hex="#f3c969", accent_inset=(10, 12), accent_w=4).save(CUSTOM_DIR / "btn_nav_hover.png")
    _aa_rounded_panel(356, 58, 12, "#262116ea", "#19150ef2", "#f3c969aa", "#ffe5a340", left_accent_hex="#ffe5a3", accent_inset=(10, 11), accent_w=5).save(CUSTOM_DIR / "btn_nav_selected.png")

    # Choice Buttons (Normal & Horror)
    _aa_rounded_panel(1060, 68, 14, "#121824e2", "#0c111aeb", "#cbd5e136", "#ffffff18").save(CUSTOM_DIR / "btn_choice_idle.png")
    _aa_rounded_panel(1060, 68, 14, "#242016ee", "#18160ff4", "#f3c969cc", "#ffe5a345", left_accent_hex="#f3c969", right_accent_hex="#f3c969", accent_inset=(14, 14), accent_w=4).save(CUSTOM_DIR / "btn_choice_hover.png")
    _aa_rounded_panel(1060, 68, 14, "#1a090fe5", "#11060aed", "#e639464d", "#ff75821c").save(CUSTOM_DIR / "btn_choice_horror_idle.png")
    _aa_rounded_panel(1060, 68, 14, "#301018f2", "#1f090ff6", "#ff6b78cc", "#ff9aa440", left_accent_hex="#ff6b78", right_accent_hex="#ff6b78", accent_inset=(14, 14), accent_w=4).save(CUSTOM_DIR / "btn_choice_horror_hover.png")

    # Pill, Danger, Success Buttons
    _aa_rounded_panel(220, 52, 12, "#161f2ce0", "#101722e8", "#94a3b840", "#ffffff18").save(CUSTOM_DIR / "btn_pill_idle.png")
    _aa_rounded_panel(220, 52, 12, "#232d3ef0", "#17202ef5", "#f3c969aa", "#ffe5a335").save(CUSTOM_DIR / "btn_pill_hover.png")

    _aa_rounded_panel(320, 56, 12, "#35121be6", "#230b12ee", "#e639467a", "#ff75822a").save(CUSTOM_DIR / "btn_danger_idle.png")
    _aa_rounded_panel(320, 56, 12, "#4f1926f2", "#351019f6", "#ff7582dd", "#ffb3ba40").save(CUSTOM_DIR / "btn_danger_hover.png")

    _aa_rounded_panel(320, 56, 12, "#112f24e6", "#0b2018ee", "#34d39970", "#6ee7b728").save(CUSTOM_DIR / "btn_success_idle.png")
    _aa_rounded_panel(320, 56, 12, "#184635f2", "#0f3024f6", "#6ee7b7d8", "#a7f3d040").save(CUSTOM_DIR / "btn_success_hover.png")

    # Circle Action Buttons
    _aa_circle_button(64, "#161e2be8", "#0e141ef0", "#f3c96958", "#ffe5a330").save(CUSTOM_DIR / "btn_circle_idle.png")
    _aa_circle_button(64, "#242c3cf4", "#18202df6", "#ffe5a3cc", "#ffffff55").save(CUSTOM_DIR / "btn_circle_hover.png")
    _aa_circle_button(64, "#220c12ec", "#14060af2", "#e6394670", "#ff758230").save(CUSTOM_DIR / "btn_circle_horror_idle.png")
    _aa_circle_button(64, "#38121cf5", "#220910f6", "#ff7582dd", "#ffb3ba55").save(CUSTOM_DIR / "btn_circle_horror_hover.png")

    # Rounded HUD Vital Bars (290x26)
    _aa_rounded_panel(290, 26, 13, "#070b11d8", "#0b111ad8", "#ffffff24").save(CUSTOM_DIR / "hud_bar_bg.png")
    _aa_rounded_panel(290, 26, 13, "#3b82f6", "#1d4ed8", "#93c5fd88", "#ffffff44").save(CUSTOM_DIR / "hud_bar_stress_low.png")
    _aa_rounded_panel(290, 26, 13, "#f59e0b", "#b45309", "#fde68a88", "#ffffff44").save(CUSTOM_DIR / "hud_bar_stress_mid.png")
    _aa_rounded_panel(290, 26, 13, "#ef4444", "#991b1b", "#fca5a588", "#ffffff44").save(CUSTOM_DIR / "hud_bar_stress_high.png")
    _aa_rounded_panel(290, 26, 13, "#10b981", "#047857", "#6ee7b788", "#ffffff44").save(CUSTOM_DIR / "hud_bar_hunger_ok.png")
    _aa_rounded_panel(290, 26, 13, "#f59e0b", "#b45309", "#fde68a88", "#ffffff44").save(CUSTOM_DIR / "hud_bar_hunger_mid.png")
    _aa_rounded_panel(290, 26, 13, "#ef4444", "#991b1b", "#fca5a588", "#ffffff44").save(CUSTOM_DIR / "hud_bar_hunger_low.png")

    # Atmospheric Overlays & Exam Paper
    _make_scrim_main_menu().save(CUSTOM_DIR / "scrim_main_menu.png")
    _make_vignette_horror().save(CUSTOM_DIR / "vignette_horror.png")
    _make_exam_paper().save(CUSTOM_DIR / "exam_paper_bg.png")

    # Supersampled 32x32 Icons & Stock GUI Chrome
    _draw_icons()
    _generate_stock_gui_chrome()
    print("Generated all Editorial Winter Noir UI assets successfully.")


if __name__ == "__main__":
    main()
