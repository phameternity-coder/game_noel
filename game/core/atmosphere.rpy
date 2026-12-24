## PROGRESSIVE ATMOSPHERE, CHARACTER PALETTE Evolution & HORROR TEXTBOX FX
## Pure deterministic helpers (unit-testable without Ren'Py) + overlay & text tags.

init -1 python:

    CHAR_PALETTE = {
        "mc": {
            "names": ("Bạn", "You"),
            "morning": ("#ffe8a3", "#f2c96b"),
            "night": ("#e2e8f0", "#93c5fd"),
            "horror": ("#f2d0d4", "#fca5a5"),
            "panic": ("#ff7b89", "#ef4444"),
        },
        "gv": {
            "names": ("Thầy giáo", "Teacher"),
            "morning": ("#ffb703", "#f59e0b"),
            "night": ("#fbbf24", "#d97706"),
            "horror": ("#fb923c", "#ea580c"),
        },
        "ban": {
            "names": ("Bạn Cùng Bàn", "Classmate"),
            "morning": ("#7dd3fc", "#38bdf8"),
            "night": ("#93c5fd", "#60a5fa"),
            "horror": ("#93c5fd", "#64748b"),
        },
        "hs_moi": {
            "names": ("Học sinh nào đó", "Some Student"),
            "morning": ("#86efac", "#34d399"),
            "night": ("#86efac", "#34d399"),
            "horror": ("#86efac", "#34d399"),
        },
        "sys": {
            "names": ("Hệ Thống", "System"),
            "morning": ("#93c5fd", "#38bdf8"),
            "night": ("#93c5fd", "#60a5fa"),
            "horror": ("#f87171", "#dc2626"),
        },
    }

    _ATMO_FALLBACK_COLORS = (
        ("#a5f3fc", "#22d3ee"),
        ("#fcd34d", "#f59e0b"),
        ("#c4b5fd", "#8b5cf6"),
        ("#fdba74", "#f97316"),
        ("#86efac", "#10b981"),
    )

    def _is_ghost_speaker(who):
        if not who:
            return False
        s = str(who)
        if s == "ai_do_name" or "???" in s:
            return True
        return sum(1 for ch in s if 0x0300 <= ord(ch) <= 0x036F) >= 3

    def atmo_speaker_style(who, phase, stress):
        if who is None:
            return {"name_color": "#f4efe6", "bar_color": "#f2c96b", "bleed": False, "glitch": False}
        s = str(who)
        if _is_ghost_speaker(s):
            if phase == "horror":
                return {"name_color": "#ff1e38", "bar_color": "#dc2626", "bleed": True, "glitch": True}
            return {"name_color": "#ff4d6d", "bar_color": "#e63946", "bleed": True, "glitch": True}

        for cid, entry in CHAR_PALETTE.items():
            if s in entry["names"]:
                if cid == "mc" and phase == "horror" and stress >= 75:
                    nc, bc = entry["panic"]
                    return {"name_color": nc, "bar_color": bc, "bleed": True, "glitch": False}
                key = phase if phase in entry else ("night" if phase == "horror" else "morning")
                nc, bc = entry.get(key, entry["morning"])
                return {"name_color": nc, "bar_color": bc, "bleed": False, "glitch": False}

        # Extensible fallback for future cast added by the team
        idx = sum(ord(c) for c in s) % len(_ATMO_FALLBACK_COLORS)
        nc, bc = _ATMO_FALLBACK_COLORS[idx]
        if phase == "horror" and stress >= 80:
            return {"name_color": "#fca5a5", "bar_color": "#ef4444", "bleed": False, "glitch": False}
        return {"name_color": nc, "bar_color": bc, "bleed": False, "glitch": False}

    def _atmo_det_hash(text_val):
        return sum((i + 1) * ord(ch) for i, ch in enumerate(str(text_val or "")))

    def atmo_textbox_fx(phase, stress, hunger, who, what, game_minutes, reduce_motion, epilogue_calm):
        if epilogue_calm or phase in ("morning", "afternoon"):
            return {"bleed": None, "crack": False, "tremble": False}
        if phase == "night":
            trem = bool((not reduce_motion) and (stress >= 85 or hunger <= 15))
            return {"bleed": None, "crack": False, "tremble": trem}

        # Horror phase: deterministic ink/blood smears, fractures & tension shiver
        is_ghost = _is_ghost_speaker(who)
        low = str(what or "").lower()
        strong_kw = (
            "máu", "axit", "h2so4", "mãi mãi", "bàn tay lạnh", "nhơm nhớp", "nổ tung", "đỏ sẫm",
            "blood", "acid", "forever", "cold hand", "explode", "crimson",
        )
        soft_kw = (
            "bóng ma", "tiếng khóc", "lạnh", "rùng mình", "sương đỏ", "tiếng thét", "bước chân", "nhòe đi", "phụ đạo", "nguyền",
            "ghost", "crying", "cold", "shiver", "red mist", "scream", "footstep", "blur", "remedial", "curse",
        )

        bleed = None
        if is_ghost or stress >= 80 or game_minutes >= 810 or any(k in low for k in strong_kw):
            bleed = "b"
        elif stress >= 60 or any(k in low for k in soft_kw) or (_atmo_det_hash(what) % 3 == 0):
            bleed = "a"

        crack = bool(stress >= 80 or hunger <= 20 or is_ghost or game_minutes >= 810)
        tremble = bool((not reduce_motion) and (stress >= 75 or hunger <= 20 or is_ghost))
        return {"bleed": bleed, "crack": crack, "tremble": tremble}

    def _atmo_tag_shk(tag, argument, contents):
        out = []
        raw_rm = bool(getattr(getattr(store, "persistent", None), "reduce_motion", False))
        fn_erm = globals().get("ui_effective_reduce_motion", None)
        use_static = bool(fn_erm(raw_rm)) if callable(fn_erm) else (
            raw_rm or bool(callable(globals().get("ux_is_low_perf_device")) and ux_is_low_perf_device())
        )
        in_hist = bool("renpy" in globals() and hasattr(renpy, "get_screen") and renpy.get_screen("history"))
        sz = 32 if in_hist else (gui.text_size if "gui" in globals() else 42)
        fnt = FONT_HAND_FALLBACK if "FONT_HAND_FALLBACK" in globals() else "DejaVuSans.ttf"
        for kind, val in contents:
            if kind == renpy.TEXT_TEXT:
                disp = Text(val, style="default", font=fnt, size=sz, color="#ff6b78", bold=True, outlines=[], substitute=False)
                if not use_static and "ui_word_jitter" in globals():
                    disp = At(disp, ui_word_jitter)
                out.append((renpy.TEXT_DISPLAYABLE, disp))
            else:
                out.append((kind, val))
        return out

    def _atmo_tag_imp(tag, argument, contents):
        return [(renpy.TEXT_TAG, "b"), (renpy.TEXT_TAG, "u")] + list(contents) + [(renpy.TEXT_TAG, "/u"), (renpy.TEXT_TAG, "/b")]

    def _atmo_tag_redacted(tag, argument, contents):
        return [(renpy.TEXT_TAG, "s"), (renpy.TEXT_TAG, "color=#94a3b8")] + list(contents) + [(renpy.TEXT_TAG, "/color"), (renpy.TEXT_TAG, "/s")]

    if "config" in globals():
        config.custom_text_tags["shk"] = _atmo_tag_shk
        config.custom_text_tags["imp"] = _atmo_tag_imp
        config.custom_text_tags["redacted"] = _atmo_tag_redacted
        if "atmosphere_overlay" not in config.overlay_screens:
            config.overlay_screens.append("atmosphere_overlay")


screen atmosphere_overlay():
    zorder 5
    $ _skip_motes = persistent.reduce_motion or getattr(renpy, "mobile", False) or (
        "ux_is_mobile_web" in globals() and ux_is_mobile_web()
    ) or (
        "ux_is_low_perf_device" in globals() and ux_is_low_perf_device()
    ) or any(
        renpy.get_screen(_ms)
        for _ms in (
            "chrome_dino_browser_screen", "phone_screen", "wipe_board_screen", "lockpick_screen",
            "ghost_heartbeat_screen", "credits_screen", "credits_replay_screen",
            "curse_quiz_screen", "pipe_piano_screen", "push_table_screen", "timing_bar_screen",
            "decor_window_screen", "pin_poster_screen", "toolbox_pack_screen",
            "toolbox_shelf_screen", "trash_sort_screen", "tree_ornaments_screen",
        )
    )
    if not main_menu and not epilogue_calm_text:
        if phase == "morning":
            add Solid("#fef3c70a")
            if not _skip_motes:
                add SnowBlossom("gui/custom/mote_warm.png", count=8, border=40, xspeed=(-14, 14), yspeed=(12, 26), start=1.5)
        elif phase == "afternoon":
            add Solid("#f59e0b12")
            if not _skip_motes:
                add SnowBlossom("gui/custom/mote_warm.png", count=8, border=40, xspeed=(-18, 18), yspeed=(14, 28), start=1.5)
        elif phase == "night":
            add Solid("#0f172a24")
            if not _skip_motes:
                add SnowBlossom("gui/custom/mote_cold.png", count=10, border=40, xspeed=(-12, 12), yspeed=(16, 32), start=1.5)
        elif phase == "horror":
            $ _h_alpha = min(90, 34 + int(max(0, stress) * 0.52))
            $ _h_hex = "#{:02x}{:02x}{:02x}{:02x}".format(22 if stress >= 60 else 10, 4, 8, _h_alpha)
            add Solid(_h_hex)
            if not _skip_motes:
                add SnowBlossom("gui/custom/mote_ash.png", count=14, border=40, xspeed=(-20, 20), yspeed=(-34, -14), start=1.5)
