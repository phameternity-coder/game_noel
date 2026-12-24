## Minigame Dán poster lên bảng gỗ (18h30-22h00): kéo thả cả 3 tấm poster đặt vào bảng ở giữa
##  - mode "careful" (Dán cẩn thận): keo 2 mặt, không lộ dấu băng keo trên poster.
##  - mode "tape"    (Dùng băng dính): hiện các dải băng dính mờ ở góc trên mỗi poster.
##  - Story gọi: call run_pin_poster_minigame(mode) ("careful" hoặc "tape").

init python:
    import pygame
    import time

    POSTER_CANVAS_W = 1140
    POSTER_CANVAS_H = 620
    POSTER_BOARD_W = 465
    POSTER_BOARD_H = 620
    POSTER_BOARD_X = (POSTER_CANVAS_W - POSTER_BOARD_W) // 2  # 337 (giữa màn hình)
    POSTER_TRAY_X = POSTER_BOARD_X + POSTER_BOARD_W + 24      # 826 (bên phải bảng)
    POSTER_TRAY_W = POSTER_CANVAS_W - POSTER_TRAY_X           # 314

    # Vùng mặt gỗ bên trong khung viền của poster_board_bg.webp (465x620)
    POSTER_INNER_RECT = (64, 46, 399, 574)
    # Vùng huy hiệu tròn phía trên giữa bảng gỗ (không cho dán đè lên)
    POSTER_BADGE_RECT = (198, 78, 266, 146)
    POSTER_W = 124
    POSTER_H = 175

    POSTER_DEFS = (
        ("p1", "Sớ A Di Đà Phật", "images/minigames/poster_1.webp", -2.2),
        ("p2", "VEX IQ Nhận Diện Màu", "images/minigames/poster_2.webp", 1.8),
        ("p3", "Nội Quy Chung CLB", "images/minigames/poster_3.webp", -1.4),
    )
    POSTER_META = {pid: (title, img, tilt) for pid, title, img, tilt in POSTER_DEFS}

    def _rects_overlap(a, b, pad=0):
        ax0, ay0, ax1, ay1 = a
        bx0, by0, bx1, by1 = b
        return not (ax1 + pad <= bx0 or bx1 + pad <= ax0 or ay1 + pad <= by0 or by1 + pad <= ay0)

    class PinPosterState(object):
        """Logic thuần Python cho minigame dán 3 poster lên bảng gỗ."""

        def __init__(self, mode="careful"):
            self.mode = mode if mode in ("careful", "tape") else "careful"
            self.placed = {}       # pid -> (bx, by) theo tọa độ cục bộ trên bảng (0..465, 0..620)
            self.order = []        # thứ tự đã dán để hỗ trợ Gỡ gần nhất
            self.selected = None   # pid đang chạm chọn (dùng cho cả click/touch)

        def clamp_to_board(self, bx, by):
            ix0, iy0, ix1, iy1 = POSTER_INNER_RECT
            cx = max(ix0, min(ix1 - POSTER_W, int(round(bx))))
            cy = max(iy0, min(iy1 - POSTER_H, int(round(by))))
            return cx, cy

        def can_place(self, pid, bx, by):
            if pid not in POSTER_META:
                return False
            ix0, iy0, ix1, iy1 = POSTER_INNER_RECT
            if bx < ix0 or by < iy0 or bx + POSTER_W > ix1 or by + POSTER_H > iy1:
                return False
            cand = (bx, by, bx + POSTER_W, by + POSTER_H)
            if _rects_overlap(cand, POSTER_BADGE_RECT, pad=0):
                return False
            for opid, (ox, oy) in self.placed.items():
                if opid == pid:
                    continue
                if _rects_overlap(cand, (ox, oy, ox + POSTER_W, oy + POSTER_H), pad=4):
                    return False
            return True

        def place(self, pid, bx, by):
            if not self.can_place(pid, bx, by):
                return False
            self.placed[pid] = (int(round(bx)), int(round(by)))
            if pid in self.order:
                self.order.remove(pid)
            self.order.append(pid)
            self.selected = None
            return True

        def remove(self, pid):
            if pid in self.placed:
                del self.placed[pid]
            if pid in self.order:
                self.order.remove(pid)

        def undo_last(self):
            if self.order:
                last_pid = self.order.pop()
                self.placed.pop(last_pid, None)
                return last_pid
            return None

        def ui_undo_last(self):
            self.undo_last()
            return None

        def done(self):
            return len(self.placed) == len(POSTER_DEFS)

    _POSTER_IMG_CACHE = {}
    _POSTER_SOLID_CACHE = {}

    def _poster_solid(col):
        d = _POSTER_SOLID_CACHE.get(col)
        if d is None:
            d = Solid(col)
            _POSTER_SOLID_CACHE[col] = d
        return d

    def get_poster_image(pid, w, h):
        key = (pid, w, h)
        if key not in _POSTER_IMG_CACHE:
            _, img_path, _ = POSTER_META[pid]
            _POSTER_IMG_CACHE[key] = Transform(img_path, size=(w, h))
        return _POSTER_IMG_CACHE[key]

    def _draw_tape_strips(rv, px, py, w, h, st, at):
        """Vẽ băng keo mờ trực tiếp ở 2 góc trên và mép dưới của poster (tọa độ chính xác tuyệt đối)."""
        s1 = _poster_solid("#fef3c7cc")
        s2 = _poster_solid("#fde68a88")
        for step in range(11):
            tx = px - 5 + step * 2
            ty = py + 15 - step * 2
            rv.blit(renpy.render(s1, 18, 4, st, at), (tx, ty))
            rv.blit(renpy.render(s2, 14, 2, st, at), (tx + 2, ty + 1))
        for step in range(11):
            tx = px + w - 13 - step * 2
            ty = py + 15 - step * 2
            rv.blit(renpy.render(s1, 18, 4, st, at), (tx, ty))
            rv.blit(renpy.render(s2, 14, 2, st, at), (tx + 2, ty + 1))
        bx = px + (w - 38) // 2
        by = py + h - 7
        rv.blit(renpy.render(s1, 38, 10, st, at), (bx, by))
        rv.blit(renpy.render(s2, 34, 6, st, at), (bx + 2, by + 2))

    def draw_poster_at(rv, pid, px, py, w, h, mode, placed_view, st, at):
        rv.blit(renpy.render(_poster_solid("#04060a66"), w, h, st, at), (px + 3, py + 3))
        rv.blit(renpy.render(_poster_solid("#e2e8f0"), w, h, st, at), (px, py))
        img_disp = get_poster_image(pid, w - 4, h - 4)
        rv.blit(renpy.render(img_disp, w - 4, h - 4, st, at), (px + 2, py + 2))
        if placed_view and mode == "tape":
            _draw_tape_strips(rv, px, py, w, h, st, at)

    class PinPosterCanvas(renpy.Displayable):
        """Bố cục: Cột thông tin trái | Bảng gỗ giữa | 3 Poster bên phải."""

        def __init__(self, state, **kwargs):
            super(PinPosterCanvas, self).__init__(**kwargs)
            self.st_obj = state
            self.board_bg = Transform("images/minigames/poster_board_bg.webp", size=(POSTER_BOARD_W, POSTER_BOARD_H))
            self.drag_pid = None
            self.drag_offset = (POSTER_W // 2, POSTER_H // 2)
            self.mouse = (0, 0)
            self.feedback_msg = ""
            self._last_drag_redraw = 0.0
            self._t_cache = {}
            self.tray_rects = self._build_tray_rects()

        def _tx(self, key, txt, font, size, color, **kw):
            c = self._t_cache.get(key)
            if c is None or c[0] != txt:
                c = (txt, Text(txt, font=font, size=size, color=color, **kw))
                self._t_cache[key] = c
            return c[1]

        def visit(self):
            return [self.board_bg] + list(_POSTER_IMG_CACHE.values()) + list(_POSTER_SOLID_CACHE.values()) + [v[1] for v in self._t_cache.values()]

        def _build_tray_rects(self):
            rects = {}
            card_w = POSTER_TRAY_W - 28
            card_h = 166
            start_y = 66
            for idx, (pid, _, _, _) in enumerate(POSTER_DEFS):
                rects[pid] = (POSTER_TRAY_X + 14, start_y + idx * (card_h + 14), card_w, card_h)
            return rects

        def _in_rect(self, x, y, rect):
            rx, ry, rw, rh = rect
            return rx <= x <= rx + rw and ry <= y <= ry + rh

        def _in_board_area(self, x, y):
            return POSTER_BOARD_X <= x <= POSTER_BOARD_X + POSTER_BOARD_W and 0 <= y <= POSTER_BOARD_H

        def _candidate_board_pos(self, mx, my, pid):
            ox, oy = self.drag_offset
            raw_bx = (mx - POSTER_BOARD_X) - ox
            raw_by = my - oy
            return self.st_obj.clamp_to_board(raw_bx, raw_by)

        def _draw_left_panel(self, rv, st, at):
            pw = POSTER_BOARD_X - 24
            rv.blit(renpy.render(_poster_solid("#0b111ce8"), pw, POSTER_BOARD_H, st, at), (0, 0))
            rv.blit(renpy.render(_poster_solid("#f2c96b44"), pw, 2, st, at), (0, 0))
            rv.blit(renpy.render(_poster_solid("#f2c96b44"), pw, 2, st, at), (0, POSTER_BOARD_H - 2))
            rv.blit(renpy.render(_poster_solid("#f2c96b44"), 2, POSTER_BOARD_H, st, at), (0, 0))
            rv.blit(renpy.render(_poster_solid("#f2c96b44"), 2, POSTER_BOARD_H, st, at), (pw - 2, 0))

            t1 = self._tx("lhdr", __("CÁCH DÁN ĐANG CHỌN"), FONT_MONO_BOLD, 15, "#f2c96b")
            rv.blit(renpy.render(t1, pw - 28, 30, st, at), (16, 22))
            is_careful = (self.st_obj.mode == "careful")
            mode_title = __("Dán cẩn thận (Keo 2 mặt)") if is_careful else __("Dùng băng dính thường")
            mode_col = "#86efac" if is_careful else "#fde68a"
            t2 = self._tx("lmt", mode_title, FONT_HAND_FALLBACK, 24, mode_col, xmaximum=pw - 32)
            rv.blit(renpy.render(t2, pw - 32, 64, st, at), (16, 52))
            mode_desc = (__("Giấu keo phía sau, mặt poster sạch đẹp không lộ dấu băng dính.") if is_careful else __("Nhanh gọn nhưng trên mép poster sẽ hiện rõ các dải băng dính mờ."))
            t3 = self._tx("lmd", mode_desc, FONT_HAND_FALLBACK, 20, "#cbd5e1", xmaximum=pw - 32, line_spacing=4)
            rv.blit(renpy.render(t3, pw - 32, 110, st, at), (16, 116))
            rv.blit(renpy.render(_poster_solid("#f4efe622"), pw - 32, 1, st, at), (16, 228))
            prog_hdr = self._tx("lph", __("TIẾN ĐỘ TRÊN BẢNG"), FONT_MONO_BOLD, 15, "#f2c96b")
            rv.blit(renpy.render(prog_hdr, pw - 28, 30, st, at), (16, 246))
            y_cur = 282
            for pid, title, _, _ in POSTER_DEFS:
                placed = pid in self.st_obj.placed
                pt = self._tx(("lp", pid, placed), ("✓ " if placed else "• ") + __(title), FONT_HAND_FALLBACK, 21, ("#86efac" if placed else "#94a3b8"), xmaximum=pw - 32)
                rv.blit(renpy.render(pt, pw - 32, 36, st, at), (16, y_cur))
                y_cur += 36
            rv.blit(renpy.render(_poster_solid("#f4efe622"), pw - 32, 1, st, at), (16, 404))
            guide = self._tx("lgd", __("Kéo từng poster bên phải đặt lên bảng gỗ ở giữa.\nTránh đè lên huy hiệu trường và không xếp chồng lên nhau."), FONT_HAND_FALLBACK, 20, "#cbd5e1", xmaximum=pw - 32, line_spacing=4)
            rv.blit(renpy.render(guide, pw - 32, 130, st, at), (16, 420))
            if self.feedback_msg:
                ft = self._tx("lfb", self.feedback_msg, FONT_MONO_FALLBACK, 14, "#f87171", xmaximum=pw - 32)
                rv.blit(renpy.render(ft, pw - 32, 60, st, at), (16, 550))

        def _draw_right_tray(self, rv, st, at):
            rv.blit(renpy.render(_poster_solid("#0b111ce8"), POSTER_TRAY_W, POSTER_BOARD_H, st, at), (POSTER_TRAY_X, 0))
            rv.blit(renpy.render(_poster_solid("#f2c96b44"), POSTER_TRAY_W, 2, st, at), (POSTER_TRAY_X, 0))
            rv.blit(renpy.render(_poster_solid("#f2c96b44"), POSTER_TRAY_W, 2, st, at), (POSTER_TRAY_X, POSTER_BOARD_H - 2))
            rv.blit(renpy.render(_poster_solid("#f2c96b44"), 2, POSTER_BOARD_H, st, at), (POSTER_TRAY_X, 0))
            rv.blit(renpy.render(_poster_solid("#f2c96b44"), 2, POSTER_BOARD_H, st, at), (POSTER_CANVAS_W - 2, 0))
            hdr = self._tx("rhdr", __("3 TẤM POSTER"), FONT_MONO_BOLD, 16, "#f2c96b")
            hr = renpy.render(hdr, POSTER_TRAY_W - 20, 32, st, at)
            rv.blit(hr, (POSTER_TRAY_X + (POSTER_TRAY_W - hr.width) // 2, 20))
            for pid, title, _, _ in POSTER_DEFS:
                rx, ry, rw, rh = self.tray_rects[pid]
                is_placed = pid in self.st_obj.placed
                is_sel = (self.st_obj.selected == pid)
                is_drag = (self.drag_pid == pid)
                bd = "#4ade80" if is_sel else ("#334155" if is_placed else "#f2c96b77")
                bg = "#0f172acc" if is_placed else ("#162a3d" if is_sel else "#131b29")
                rv.blit(renpy.render(_poster_solid(bd), rw, rh, st, at), (rx, ry))
                rv.blit(renpy.render(_poster_solid(bg), rw - 4, rh - 4, st, at), (rx + 2, ry + 2))
                if not is_placed and not is_drag:
                    draw_poster_at(rv, pid, rx + 12, ry + (rh - 144) // 2, 102, 144, self.st_obj.mode, False, st, at)
                else:
                    slot_lbl = __("Đã dán\nlên bảng") if is_placed else __("Đang giữ...")
                    stxt = self._tx(("rs", pid, is_placed), slot_lbl, FONT_MONO_FALLBACK, 13, "#64748b", text_align=0.5)
                    sr = renpy.render(stxt, 100, 60, st, at)
                    rv.blit(sr, (rx + 14 + (100 - sr.width) // 2, ry + (rh - sr.height) // 2))
                nt = self._tx(("rnt", pid, is_placed), __(title), FONT_HAND_FALLBACK, 22, ("#86efac" if is_placed else "#ffe49e"), xmaximum=rw - 134)
                nt_r = renpy.render(nt, rw - 134, 90, st, at)
                rv.blit(nt_r, (rx + 124, ry + 24))
                sub_lbl = __("Chạm trên bảng để chỉnh") if is_placed else __("Kéo hoặc chạm để chọn")
                st2 = self._tx(("rst", pid, is_placed), sub_lbl, FONT_MONO_FALLBACK, 12, "#94a3b8", xmaximum=rw - 134)
                rv.blit(renpy.render(st2, rw - 134, 50, st, at), (rx + 124, ry + 28 + int(nt_r.get_size()[1]) + 6))

        def render(self, width, height, st, at):
            rv = renpy.Render(POSTER_CANVAS_W, POSTER_CANVAS_H)
            self._draw_left_panel(rv, st, at)

            # Bảng gỗ đặt ở chính giữa
            rv.blit(renpy.render(self.board_bg, POSTER_BOARD_W, POSTER_BOARD_H, st, at), (POSTER_BOARD_X, 0))

            # Khi đang kéo hoặc giữ poster, tô nhẹ vùng hợp lệ bên trong bảng + vùng huy hiệu cần tránh
            active_pid = self.drag_pid if self.drag_pid is not None else self.st_obj.selected
            if active_pid is not None:
                ix0, iy0, ix1, iy1 = POSTER_INNER_RECT
                bx0, by0, bx1, by1 = POSTER_BADGE_RECT
                rv.blit(renpy.render(_poster_solid("#f2c96b22"), ix1 - ix0, 2, st, at), (POSTER_BOARD_X + ix0, iy0))
                rv.blit(renpy.render(_poster_solid("#f2c96b22"), ix1 - ix0, 2, st, at), (POSTER_BOARD_X + ix0, iy1 - 2))
                rv.blit(renpy.render(_poster_solid("#ef444444"), bx1 - bx0, by1 - by0, st, at), (POSTER_BOARD_X + bx0, by0))

                if self._in_board_area(self.mouse[0], self.mouse[1]):
                    cbx, cby = self._candidate_board_pos(self.mouse[0], self.mouse[1], active_pid)
                    ok = self.st_obj.can_place(active_pid, cbx, cby)
                    hl_col = "#22c55e55" if ok else "#ef444466"
                    rv.blit(renpy.render(_poster_solid(hl_col), POSTER_W, POSTER_H, st, at), (POSTER_BOARD_X + cbx, cby))

            # Các poster đã dán lên bảng gỗ
            for pid in self.st_obj.order:
                if pid == self.drag_pid or pid not in self.st_obj.placed:
                    continue
                bx, by = self.st_obj.placed[pid]
                draw_poster_at(rv, pid, POSTER_BOARD_X + bx, by, POSTER_W, POSTER_H, self.st_obj.mode, True, st, at)

            self._draw_right_tray(rv, st, at)

            # Vẽ poster đang kéo theo chuột
            if self.drag_pid is not None:
                mx, my = self.mouse
                ox, oy = self.drag_offset
                draw_poster_at(rv, self.drag_pid, mx - ox, my - oy, POSTER_W, POSTER_H, self.st_obj.mode, True, st, at)

            return rv

        def _hit_placed_poster(self, x, y):
            lx = x - POSTER_BOARD_X
            for pid in reversed(self.st_obj.order):
                if pid not in self.st_obj.placed:
                    continue
                bx, by = self.st_obj.placed[pid]
                if bx <= lx <= bx + POSTER_W and by <= y <= by + POSTER_H:
                    return pid, lx - bx, y - by
            return None

        def event(self, ev, x, y, st):
            self.mouse = (int(x), int(y))

            if ev.type == pygame.MOUSEMOTION:
                if self.drag_pid is not None or self.st_obj.selected is not None:
                    if ("ux_is_low_perf_device" in globals() and ux_is_low_perf_device()) or ("ux_is_mobile_web" in globals() and ux_is_mobile_web()):
                        now = time.monotonic()
                        if now < self._last_drag_redraw or now - self._last_drag_redraw >= 0.033:
                            self._last_drag_redraw = now
                            renpy.redraw(self, 0)
                    else:
                        renpy.redraw(self, 0)
                return None

            if ev.type == pygame.MOUSEBUTTONDOWN and getattr(ev, "button", 0) == 3:
                hit = self._hit_placed_poster(x, y)
                if hit is not None:
                    self.st_obj.remove(hit[0])
                    self.feedback_msg = ""
                    renpy.redraw(self, 0)
                    renpy.restart_interaction()
                raise renpy.IgnoreEvent()
            if ev.type == pygame.MOUSEBUTTONUP and getattr(ev, "button", 0) == 3:
                raise renpy.IgnoreEvent()

            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                self.feedback_msg = ""
                for pid, rect in self.tray_rects.items():
                    if self._in_rect(x, y, rect) and pid not in self.st_obj.placed:
                        self.drag_pid = pid
                        self.drag_offset = (POSTER_W // 2, POSTER_H // 2)
                        renpy.redraw(self, 0)
                        return None

                if self.st_obj.selected is not None and self._in_board_area(x, y):
                    pid = self.st_obj.selected
                    self.drag_offset = (POSTER_W // 2, POSTER_H // 2)
                    cbx, cby = self._candidate_board_pos(x, y, pid)
                    if self.st_obj.place(pid, cbx, cby):
                        renpy.redraw(self, 0)
                        renpy.restart_interaction()
                        return None
                    else:
                        self.feedback_msg = __("Không dán đè lên huy hiệu hoặc poster khác!")
                        renpy.redraw(self, 0)
                        return None

                hit = self._hit_placed_poster(x, y)
                if hit is not None:
                    self.drag_pid, ox, oy = hit
                    self.drag_offset = (ox, oy)
                    renpy.redraw(self, 0)
                    return None

                # Trên cảm ứng: chạm thẳng lên bảng gỗ sẽ tự lấy poster chưa dán tiếp theo để ghim
                _is_t_pp = renpy.variant("touch") or ("ux_is_mobile_or_tablet" in globals() and ux_is_mobile_or_tablet())
                if _is_t_pp and self._in_board_area(x, y):
                    next_pid = None
                    for pid, _, _, _ in POSTER_DEFS:
                        if pid not in self.st_obj.placed:
                            next_pid = pid
                            break
                    if next_pid is not None:
                        self.drag_offset = (POSTER_W // 2, POSTER_H // 2)
                        cbx, cby = self._candidate_board_pos(x, y, next_pid)
                        if self.st_obj.place(next_pid, cbx, cby):
                            renpy.redraw(self, 0)
                            renpy.restart_interaction()
                            return None
                        self.feedback_msg = __("Không dán đè lên huy hiệu hoặc poster khác!")
                        renpy.redraw(self, 0)
                return None

            if ev.type == pygame.MOUSEBUTTONUP and ev.button == 1:
                if self.drag_pid is not None:
                    pid = self.drag_pid
                    self.drag_pid = None
                    if pid not in self.st_obj.placed and self._in_rect(x, y, self.tray_rects[pid]):
                        self.st_obj.selected = None if self.st_obj.selected == pid else pid
                    elif self._in_board_area(x, y):
                        cbx, cby = self._candidate_board_pos(x, y, pid)
                        if self.st_obj.place(pid, cbx, cby):
                            renpy.restart_interaction()
                        else:
                            self.feedback_msg = __("Vị trí vướng huy hiệu hoặc poster khác!")
                    elif x >= POSTER_TRAY_X and pid in self.st_obj.placed:
                        self.st_obj.remove(pid)
                        renpy.restart_interaction()
                    renpy.redraw(self, 0)
                    return None

            return None


screen pin_poster_screen(mode="careful"):
    modal True
    zorder 95
    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()

    default pp_state = PinPosterState(mode=mode)
    default pp_canvas = PinPosterCanvas(pp_state)

    $ _pp_cnt = len(pp_state.placed)
    $ _pp_ready = pp_state.done()
    $ _is_p_pp = ux_is_phone_ui()

    add Solid("#05080fd8")

    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "night"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize (1340 if _is_p_pp else 1216)
        padding (28, 20)

        vbox:
            spacing 10
            xalign 0.5

            hbox:
                xfill True
                vbox:
                    spacing 2
                    text _("DÁN POSTER LÊN BẢNG GỖ PHÒNG STEM") font FONT_DISPLAY_FALLBACK size (32 if _is_p_pp else 28) color "#f2c96b"
                    text "{} {}/3 poster".format(__("Đã dán:"), _pp_cnt) font FONT_MONO_FALLBACK size (20 if _is_p_pp else 15) color ("#86efac" if _pp_ready else "#fde68a") substitute False
                hbox:
                    spacing 10
                    xalign 1.0
                    yalign 0.5
                    textbutton _("Gỡ gần nhất"):
                        style "hud_btn_pill"
                        sensitive (_pp_cnt > 0)
                        action [Function(pp_state.ui_undo_last), Function(renpy.redraw, pp_canvas, 0)]
                        padding ((20, 12) if _is_p_pp else (16, 10))
                        yminimum (58 if _is_p_pp else 44)
                        text_size (24 if _is_p_pp else 21)
                    textbutton _("Hoàn thành"):
                        style "hud_btn_finish"
                        sensitive _pp_ready
                        action (Return(True) if _pp_ready else None)
                        padding ((28, 12) if _is_p_pp else (26, 10))
                        yminimum (58 if _is_p_pp else 44)
                        text_size (26 if _is_p_pp else 23)

            add pp_canvas xalign 0.5


label run_pin_poster_minigame(mode="careful"):
    $ _pp_ok = renpy.call_screen("pin_poster_screen", mode=mode)
    return
