## Adaptive display, multi-aspect ratio guard & windowed presets (PC / Web / Mobile)
init -1 python:
    import pygame_sdl2 as _pg_sdl2

    config.gl_resize = True

    def ux_get_desktop_usable_size():
        """Trả về kích thước màn hình gốc khả dụng (trừ taskbar/titlebar), không bị kẹt theo cửa sổ đang thu nhỏ."""
        dw, dh = 1920, 1080
        try:
            if hasattr(_pg_sdl2.display, "get_display_bounds"):
                b = _pg_sdl2.display.get_display_bounds(0)
                if b and b[2] >= 320 and b[3] >= 240:
                    dw, dh = int(b[2]), int(b[3])
            elif hasattr(_pg_sdl2.display, "list_modes"):
                modes = _pg_sdl2.display.list_modes()
                if modes and modes != -1 and modes[0][0] >= 320 and modes[0][1] >= 240:
                    dw, dh = int(modes[0][0]), int(modes[0][1])
        except Exception:
            pass
        # Chừa khoảng an toàn cho taskbar và thanh tiêu đề cửa sổ trên Desktop
        usable_w = max(480, dw - 24)
        usable_h = max(270, dh - 84)
        return (usable_w, usable_h)

    def ux_compute_fit_window(usable_w, usable_h, scale=0.90):
        """Tính kích thước cửa sổ 16:9 tối ưu nằm gọn trong vùng khả dụng."""
        max_w = max(480, int(usable_w * scale))
        max_h = max(270, int(usable_h * scale))
        target_ratio = 16.0 / 9.0
        if (float(max_w) / max_h) > target_ratio:
            h = max_h
            w = int(round(h * target_ratio))
        else:
            w = max_w
            h = int(round(w / target_ratio))
        w = max(640, w - (w % 2))
        h = max(360, h - (h % 2))
        if w > usable_w or h > usable_h:
            if (float(usable_w) / usable_h) > target_ratio:
                h = usable_h - (usable_h % 2)
                w = int(round(h * target_ratio))
                w -= (w % 2)
            else:
                w = usable_w - (usable_w % 2)
                h = int(round(w / target_ratio))
                h -= (h % 2)
        return (max(320, w), max(180, h))

    def ux_get_window_metrics():
        """Đọc kích thước cửa sổ thực tế và phân loại tỷ lệ khung hình."""
        pw, ph = 1920, 1080
        try:
            cur = renpy.get_physical_size()
            if cur and cur[0] > 0 and cur[1] > 0:
                pw, ph = int(cur[0]), int(cur[1])
        except Exception:
            pass
        aspect = float(pw) / float(max(1, ph))
        if abs(aspect - (16.0 / 9.0)) < 0.06:
            rlabel = "16:9"
        elif abs(aspect - (16.0 / 10.0)) < 0.06:
            rlabel = "16:10"
        elif abs(aspect - (4.0 / 3.0)) < 0.06:
            rlabel = "4:3"
        elif abs(aspect - (3.0 / 2.0)) < 0.06:
            rlabel = "3:2"
        elif aspect > 2.05:
            rlabel = "21:9+"
        elif aspect < 0.95:
            tr = globals().get("_t", lambda s: s)
            rlabel = tr("Dọc")
        else:
            rlabel = "{:.2f}:1".format(aspect)
        return {
            "w": pw,
            "h": ph,
            "aspect": aspect,
            "ratio_label": rlabel,
            "is_wide_mismatch": abs(aspect - (16.0 / 9.0)) > 0.16,
            "is_compact": (pw < 1180 or ph < 660),
        }

    def ux_set_window_preset(target_w, target_h):
        """Đặt kích thước cửa sổ an toàn trong giới hạn màn hình hiện tại."""
        if not renpy.variant("pc"):
            return
        usable_w, usable_h = ux_get_desktop_usable_size()
        if target_w > usable_w or target_h > usable_h:
            w, h = ux_compute_fit_window(usable_w, usable_h, scale=0.92)
        else:
            w, h = int(target_w), int(target_h)
        _preferences.fullscreen = False
        _preferences.maximized = False
        try:
            renpy.set_physical_size((w, h))
        except Exception:
            pass
        renpy.restart_interaction()

    def ux_fit_window_to_screen():
        """Tự động co cửa sổ vừa khít màn hình hiện tại (tránh tràn taskbar hoặc lệch tỷ lệ)."""
        if not renpy.variant("pc"):
            return
        usable_w, usable_h = ux_get_desktop_usable_size()
        w, h = ux_compute_fit_window(usable_w, usable_h, scale=0.90)
        _preferences.fullscreen = False
        _preferences.maximized = False
        try:
            renpy.set_physical_size((w, h))
        except Exception:
            pass
        renpy.restart_interaction()

    def ux_guard_window_bounds():
        """Tự động chỉnh lại nếu cửa sổ đã lưu bị quá nhỏ hoặc vượt quá màn hình hiện tại."""
        if not renpy.variant("pc") or _preferences.fullscreen:
            return
        try:
            cur = renpy.get_physical_size()
            if not cur or cur[0] <= 0 or cur[1] <= 0:
                return
            usable_w, usable_h = ux_get_desktop_usable_size()
            if cur[0] < 480 or cur[1] < 270 or cur[0] > (usable_w + 36) or cur[1] > (usable_h + 64):
                w, h = ux_compute_fit_window(usable_w, usable_h, scale=0.90)
                renpy.set_physical_size((w, h))
        except Exception:
            pass

    if ux_guard_window_bounds not in config.start_callbacks:
        config.start_callbacks.append(ux_guard_window_bounds)
    if ux_guard_window_bounds not in config.after_load_callbacks:
        config.after_load_callbacks.append(ux_guard_window_bounds)
