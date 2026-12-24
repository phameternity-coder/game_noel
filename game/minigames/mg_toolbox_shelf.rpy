## Minigame Giai đoạn 2: Xếp cả 3 hộp dụng cụ STEM (1, 2, 3) lên đúng ngăn kệ tủ
##  - Hỗ trợ cả Kéo-Thả (PC) lẫn Chạm-Chọn-Đặt (điện thoại).
##  - Thả sai ngăn sẽ nháy đỏ cảnh báo và đẩy hộp bật lại về khay.

init python:
    import random
    import time

    TS_W, TS_H = 1120, 420
    TS_SLOT_W, TS_SLOT_H = 306, 176
    TS_BOX_W, TS_BOX_H = 216, 114
    _BOX_COLORS = {1: ("#b45309", "#f59e0b"), 2: ("#1d4ed8", "#60a5fa"), 3: ("#047857", "#34d399")}

    class ShelfPuzzle(object):
        """Logic xếp cả 3 hộp (1, 2, 3) vào đúng ngăn tủ tương ứng."""
        def __init__(self, seed=None):
            self.labels = [1, 2, 3]
            rng = random.Random(seed) if seed is not None else random
            rng.shuffle(self.labels)
            self.placed = {1: None, 2: None, 3: None}
            self.mistakes = 0

        def drop(self, box_n, slot_idx):
            if box_n not in self.placed or not (0 <= slot_idx < 3):
                return False
            if self.labels[slot_idx] == box_n:
                self.placed[box_n] = slot_idx
                return True
            self.mistakes += 1
            return False

        def placed_count(self):
            return sum(1 for b in (1, 2, 3) if self.placed[b] is not None)

        def done(self):
            return self.placed_count() == 3


init python:
    import pygame

    class ToolboxShelfBoard(_TBBase):
        def __init__(self, **kwargs):
            super(ToolboxShelfBoard, self).__init__(**kwargs)
            self.puz = ShelfPuzzle()
            self.status = "idle"
            self.status_detail = (0, 0)
            self.drag_box = None
            self.selected_box = None
            self.down_pos = (0, 0)
            self.moved = False
            self.off = (0, 0)
            self.mouse = (0, 0)
            self.wrong_slot = None
            self.wrong_until = 0.0
            self._last_drag_redraw = 0.0
            self._touch = bool(renpy.variant("touch") or ("ux_is_mobile_or_tablet" in globals() and ux_is_mobile_or_tablet()))
            self._drag_thresh = 24 if self._touch else 8
            self.slot_x0 = (TS_W - 3 * TS_SLOT_W - 2 * 56) // 2
            self.slot_y = 32
            font = getattr(store, "FONT_MONO_BOLD", None)
            self.slot_text = [Text(__("NGĂN {}").format(lab), size=26, color="#f2c96b", **({"font": font} if font else {})) for lab in self.puz.labels]
            self.box_text = {b: Text(__("HỘP {}").format(b), size=26, color="#ffffff", **({"font": font} if font else {})) for b in (1, 2, 3)}

        def visit(self):
            return super(ToolboxShelfBoard, self).visit() + list(self.slot_text) + list(self.box_text.values())

        def slot_rect(self, i):
            return (self.slot_x0 + i * (TS_SLOT_W + 56), self.slot_y, TS_SLOT_W, TS_SLOT_H)

        def home_pos(self, b):
            idx = b - 1
            x0 = (TS_W - 3 * TS_BOX_W - 2 * 64) // 2
            return (x0 + idx * (TS_BOX_W + 64), TS_H - TS_BOX_H - 22)

        def box_origin(self, b):
            if self.drag_box == b:
                return (self.mouse[0] - self.off[0], self.mouse[1] - self.off[1])
            s_idx = self.puz.placed[b]
            if s_idx is not None:
                sx, sy, sw, sh = self.slot_rect(s_idx)
                return (sx + (sw - TS_BOX_W) / 2.0, sy + sh - TS_BOX_H - 12)
            return self.home_pos(b)

        def _draw_box(self, rv, b, st, at):
            bx, by = self.box_origin(b)
            c_dark, c_bright = _BOX_COLORS[b]
            is_act = (self.drag_box == b or self.selected_box == b)
            self._blit_solid(rv, "#94a3b8", 82, 12, bx + (TS_BOX_W - 82) // 2, by - 10, st, at)
            self._blit_solid(rv, "#0b111a", 54, 7, bx + (TS_BOX_W - 54) // 2, by - 5, st, at)
            if is_act:
                self._blit_solid(rv, "#fef08a", TS_BOX_W + 6, TS_BOX_H + 6, bx - 3, by - 3, st, at)
            self._blit_solid(rv, c_dark, TS_BOX_W, TS_BOX_H, bx, by, st, at)
            self._blit_solid(rv, c_bright, TS_BOX_W, 24, bx, by, st, at)
            self._blit_solid(rv, "#cbd5e1", 20, 12, bx + 28, by + 18, st, at)
            self._blit_solid(rv, "#cbd5e1", 20, 12, bx + TS_BOX_W - 48, by + 18, st, at)
            t = renpy.render(self.box_text[b], TS_BOX_W, TS_BOX_H, st, at)
            tw, th = t.get_size()
            rv.blit(t, (bx + (TS_BOX_W - tw) / 2.0, by + (TS_BOX_H - th) / 2.0 + 10))

        def render(self, width, height, st, at):
            rv = renpy.Render(TS_W, TS_H)
            now = time.monotonic()
            if self.wrong_until > 0.0 and now + 2.0 < self.wrong_until:
                self.wrong_until = 0.0
            err_rem = 0.0
            self._blit_solid(rv, "#334155", 3 * TS_SLOT_W + 148, TS_SLOT_H + 34, self.slot_x0 - 18, self.slot_y - 16, st, at)
            self._blit_solid(rv, "#0f172a", 3 * TS_SLOT_W + 136, TS_SLOT_H + 22, self.slot_x0 - 12, self.slot_y - 10, st, at)
            for i in range(3):
                sx, sy, sw, sh = self.slot_rect(i)
                is_done = any(self.puz.placed[b] == i for b in (1, 2, 3))
                is_err = (self.wrong_slot == i and now < self.wrong_until)
                if is_err:
                    err_rem = max(err_rem, self.wrong_until - now)
                b_col = "#22c55e" if is_done else ("#ef4444" if is_err else "#f2c96b")
                in_col = "#122c20" if is_done else ("#3b0d14" if is_err else "#162030")
                self._blit_solid(rv, b_col, sw + 6, sh + 6, sx - 3, sy - 3, st, at)
                self._blit_solid(rv, in_col, sw, sh, sx, sy, st, at)
                self._blit_solid(rv, "#475569", sw, 8, sx, sy + sh - 8, st, at)
                t = renpy.render(self.slot_text[i], sw, sh, st, at)
                tw, _ = t.get_size()
                rv.blit(t, (sx + (sw - tw) / 2.0, sy + 10))
            for b in (1, 2, 3):
                if b != self.drag_box:
                    self._draw_box(rv, b, st, at)
            if self.drag_box is not None:
                self._draw_box(rv, self.drag_box, st, at)
            if err_rem > 0.0:
                renpy.redraw(self, max(0.02, err_rem))
            return rv

        def _hit_box(self, x, y):
            pad = 16 if self._touch else 0
            for b in (1, 2, 3):
                if self.puz.placed[b] is not None:
                    continue
                bx, by = self.box_origin(b)
                if bx - pad <= x < bx + TS_BOX_W + pad and by - pad <= y < by + TS_BOX_H + pad:
                    return b
            return None

        def _hit_slot(self, cx, cy):
            pad = 16 if self._touch else 0
            for i in range(3):
                sx, sy, sw, sh = self.slot_rect(i)
                if sx - pad <= cx < sx + sw + pad and sy - pad <= cy < sy + sh + pad:
                    return i
            return None

        def _try_drop_into_slot(self, b, slot_i):
            if self.puz.drop(b, slot_i):
                self.status = "ok"
                self.selected_box = None
                self.wrong_slot = None
            else:
                self.status = "wrong"
                self.status_detail = (b, self.puz.labels[slot_i])
                self.wrong_slot = slot_i
                self.wrong_until = time.monotonic() + 0.85
            renpy.restart_interaction()

        def event(self, ev, x, y, st):
            if self.puz.done():
                return None
            if ev.type == pygame.MOUSEMOTION:
                self.mouse = (x, y)
                if self.drag_box is not None and (abs(x - self.down_pos[0]) > self._drag_thresh or abs(y - self.down_pos[1]) > self._drag_thresh):
                    self.moved = True
                if self.drag_box is not None:
                    if ("ux_is_low_perf_device" in globals() and ux_is_low_perf_device()) or ("ux_is_mobile_web" in globals() and ux_is_mobile_web()):
                        now = time.monotonic()
                        if now < self._last_drag_redraw or now - self._last_drag_redraw >= 0.033:
                            self._last_drag_redraw = now
                            renpy.redraw(self, 0)
                    else:
                        renpy.redraw(self, 0)
            elif ev.type == pygame.MOUSEBUTTONDOWN and getattr(ev, "button", 1) == 1:
                self.mouse = (x, y)
                self.down_pos = (x, y)
                self.moved = False
                hb = self._hit_box(x, y)
                if hb is not None:
                    bx, by = self.box_origin(hb)
                    self.drag_box = hb
                    self.off = (x - bx, y - by)
                    self.status = "idle"
                    renpy.redraw(self, 0)
                elif self.selected_box is not None:
                    si = self._hit_slot(x, y)
                    if si is not None:
                        self._try_drop_into_slot(self.selected_box, si)
                        renpy.redraw(self, 0)
            elif ev.type == pygame.MOUSEBUTTONUP and getattr(ev, "button", 1) == 1 and self.drag_box is not None:
                self.mouse = (x, y)
                b = self.drag_box
                if self.moved:
                    bx, by = self.box_origin(b)
                    si = self._hit_slot(bx + TS_BOX_W / 2.0, by + TS_BOX_H / 2.0)
                    if si is not None:
                        self._try_drop_into_slot(b, si)
                else:
                    self.selected_box = None if self.selected_box == b else b
                self.drag_box = None
                renpy.redraw(self, 0)
            return None


screen toolbox_shelf_screen():
    modal True
    zorder 95
    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()
    default board = ToolboxShelfBoard()
    $ _is_p_ts = ux_is_phone_ui()

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "morning"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize (1340 if _is_p_ts else 1240)
        padding ((42, 26) if _is_p_ts else (40, 26))

        vbox:
            spacing 12
            xalign 0.5

            text _("Xếp 3 hộp dụng cụ lên kệ tủ") font FONT_DISPLAY_FALLBACK size (38 if _is_p_ts else 32) color "#f2c96b" xalign 0.5
            text _("Kéo-thả hoặc chạm chọn từng hộp (1, 2, 3) đặt vào đúng ngăn đánh số tương ứng.") font FONT_HAND_FALLBACK size (28 if _is_p_ts else 23) color "#86efac" xalign 0.5

            frame:
                style "hud_card_locked"
                xalign 0.5
                padding (10, 10)
                add board

            if board.puz.done():
                text _("Tuyệt vời! Cả 3 hộp dụng cụ đã gọn gàng trên kệ!") font FONT_HAND_FALLBACK size (32 if _is_p_ts else 27) color "#86efac" xalign 0.5
                textbutton _("HOÀN TẤT"):
                    style "hud_btn_finish"
                    action Return(True)
                    xalign 0.5
                    padding ((68, 18) if _is_p_ts else (54, 13))
                    yminimum (78 if _is_p_ts else 56)
                    text_font FONT_MONO_BOLD
                    text_size (32 if _is_p_ts else 25)
            elif board.status == "wrong":
                $ _wb, _ws = board.status_detail
                text __("Không thả được! Hộp {} phải vào Ngăn {}, không phải Ngăn {}!").format(_wb, _wb, _ws) font FONT_HAND_FALLBACK size (29 if _is_p_ts else 25) color "#fca5a5" xalign 0.5 substitute False
            else:
                text "{}: {}/3".format(__("Đã xếp lên kệ"), board.puz.placed_count()) font FONT_MONO_BOLD size (27 if _is_p_ts else 22) color "#cbd5e1" xalign 0.5 substitute False


label run_toolbox_shelf_minigame:
    $ renpy.call_screen("toolbox_shelf_screen")
    return
