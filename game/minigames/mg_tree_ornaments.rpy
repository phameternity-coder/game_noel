## Minigame Gắn quả châu và chuông lên cây thông (22h00-00h00)
##  - Rút ngẫu nhiên 7 màu quả châu (đỏ, vàng, lục, xanh da trời, lam, chàm, tím) + chuông từ thùng carton.
##  - 5 món: +10p, 0% Stress | 6-10 món: +13p, -2% Stress | >10 món: +15p, -5% Stress (ẩn bảng mốc khi chơi).
##  - Story gọi: call run_tree_ornaments_minigame

init python:
    import pygame
    import random
    import time

    TREE_CANVAS_W = 1140
    TREE_CANVAS_H = 600
    TREE_WIN_W = 900
    TREE_WIN_H = 600
    TREE_BOX_X = 920
    TREE_BOX_W = 220

    TREE_ORN_MIN = 5
    TREE_ORN_MAX = 24
    TREE_ORN_PX = 4
    TREE_CX = 450

    # 4 tầng tán lá tam giác/hình thang cân: (y_top, y_bot, half_w_top, half_w_bot)
    TREE_TIERS = (
        (64, 188, 6, 102),
        (164, 304, 36, 158),
        (274, 424, 66, 214),
        (392, 520, 96, 266),
    )

    _BAUBLE_ROWS = [
        "....YYYY....", ".....YY.....", "...BBBBBB...", "..BBLLLLBB..",
        ".BBLLWWLLBB.", ".BBLLLLLLBB.", ".BBBBBBBBBB.", "..BDDDDDDB..",
        "..BDDDDDDB..", "...BBBBBB...",
    ]
    _BELL_ROWS = [
        "....RRRR....", "...RRYYRR...", "....YYYY....", "...YYYYYY...",
        "..YYLLYYYY..", "..YYLLYYYY..", ".YYYYYYYYYY.", ".YYDDDDDDYY.",
        "YYYYYYYYYYYY", "....BBBB....",
    ]

    def _make_bauble_art(label, dark, base, light):
        return (label, _BAUBLE_ROWS, {
            "Y": "#facc15", "D": dark, "B": base, "L": light, "W": "#ffffff",
        })

    TREE_ORNAMENT_DEFS = {
        "red": _make_bauble_art("Quả châu Đỏ", "#991b1b", "#ef4444", "#fca5a5"),
        "yellow": _make_bauble_art("Quả châu Vàng", "#b45309", "#facc15", "#fef08a"),
        "green": _make_bauble_art("Quả châu Lục", "#166534", "#22c55e", "#86efac"),
        "sky": _make_bauble_art("Quả châu Xanh trời", "#0369a1", "#38bdf8", "#bae6fd"),
        "blue": _make_bauble_art("Quả châu Lam", "#1e40af", "#3b82f6", "#93c5fd"),
        "indigo": _make_bauble_art("Quả châu Chàm", "#3730a3", "#6366f1", "#a5b4fc"),
        "purple": _make_bauble_art("Quả châu Tím", "#6b21a8", "#a855f7", "#e9d5ff"),
        "bell": ("Chuông Vàng Noel", _BELL_ROWS, {
            "R": "#ef4444", "Y": "#facc15", "L": "#fef08a", "D": "#d97706", "B": "#92400e",
        }),
    }
    TREE_ORN_IDS = tuple(TREE_ORNAMENT_DEFS.keys())
    _ORN_SPRITE_CACHE = {}

    def get_ornament_sprite(oid, px=TREE_ORN_PX):
        key = (oid, px)
        if key in _ORN_SPRITE_CACHE:
            return _ORN_SPRITE_CACHE[key]
        _, rows, pal = TREE_ORNAMENT_DEFS.get(oid, TREE_ORNAMENT_DEFS["red"])
        h = len(rows) * px
        w = (len(rows[0]) if rows else 0) * px
        children = []
        for ry, row in enumerate(rows):
            x = 0
            n = len(row)
            while x < n:
                ch = row[x]
                if ch in pal:
                    start = x
                    while x < n and row[x] == ch:
                        x += 1
                    children.append(Transform(Solid(pal[ch], xysize=((x - start) * px, px)), xpos=start * px, ypos=ry * px))
                else:
                    x += 1
        _ORN_SPRITE_CACHE[key] = (Fixed(*children, xysize=(w, h)), w, h)
        return _ORN_SPRITE_CACHE[key]

    def calc_tree_ornaments_outcome(count):
        """Trả về (phút, stress_delta, mô tả bậc) theo số quả châu/chuông đã gắn."""
        n = 0 if isinstance(count, bool) or not isinstance(count, int) else count
        if n > 10:
            return 15, -5, __("Lung linh sắc màu")
        if n >= 6:
            return 13, -2, __("Cân đối rực rỡ")
        return 10, 0, __("Gọn gàng vừa đủ")

    class TreeOrnamentsState(object):
        """Trạng thái logic thuần Python cho minigame gắn quả châu và chuông."""

        def __init__(self, seed=None):
            self.rng = random.Random(seed) if seed is not None else random
            self.placed = []
            self.next_item = self._pick_random_item(exclude=None)

        def _pick_random_item(self, exclude=None):
            pool = [oid for oid in TREE_ORN_IDS if oid != exclude]
            return self.rng.choice(pool if pool else TREE_ORN_IDS)

        def is_on_tree(self, x, y, pad=12):
            for (y0, y1, hw0, hw1) in TREE_TIERS:
                if (y0 + pad) <= y <= (y1 - pad):
                    t = (y - y0) / float(y1 - y0)
                    hw = hw0 + (hw1 - hw0) * t
                    if abs(x - TREE_CX) <= max(0.0, hw - pad):
                        return True
            return False

        def can_finish(self):
            return len(self.placed) >= TREE_ORN_MIN

        def is_full(self):
            return len(self.placed) >= TREE_ORN_MAX

        def place_from_box(self, x, y):
            if self.is_full() or not self.is_on_tree(x, y):
                return False
            oid = self.next_item
            self.placed.append({"id": oid, "x": int(round(x)), "y": int(round(y))})
            self.next_item = self._pick_random_item(exclude=oid)
            return True

        def move_placed(self, idx, x, y):
            if not (0 <= idx < len(self.placed)) or not self.is_on_tree(x, y):
                return False
            self.placed[idx]["x"] = int(round(x))
            self.placed[idx]["y"] = int(round(y))
            return True

        def remove_placed(self, idx):
            if 0 <= idx < len(self.placed):
                return self.placed.pop(idx)
            return None

        def undo_last(self):
            if self.placed:
                return self.placed.pop()
            return None

        def ui_undo_last(self):
            self.undo_last()
            return None

        def find_placed_at(self, x, y, radius=24):
            r2 = radius * radius
            for idx in range(len(self.placed) - 1, -1, -1):
                item = self.placed[idx]
                dx = item["x"] - x
                dy = item["y"] - y
                if dx * dx + dy * dy <= r2:
                    return idx
            return None

    class TreeOrnamentsCanvas(renpy.Displayable):
        """Canvas gồm Cây thông Noel (900x600) bên trái và Thùng đồ trang trí carton nâu bên phải."""

        def __init__(self, state, **kwargs):
            super(TreeOrnamentsCanvas, self).__init__(**kwargs)
            self.st_obj = state
            self.drag_mode = None
            self.holding_from_box = False
            self.mouse = (0, 0)
            self.feedback_msg = ""
            self._solids = {}
            self._last_drag_redraw = 0.0
            self._touch = bool(renpy.variant("touch") or ("ux_is_mobile_or_tablet" in globals() and ux_is_mobile_or_tablet()))
            self.box_rect = (TREE_BOX_X + 20, 168, TREE_BOX_W - 40, 184)
            self.reroll_rect = (TREE_BOX_X + 20, 412, TREE_BOX_W - 40, 56 if self._touch else 46)
            self._t_hdr = Text(__("THÙNG TRANG TRÍ"), font=FONT_MONO_BOLD, size=18, color="#f2c96b")
            self._t_sub = Text(__("Chạm tán cây để treo ngay hoặc kéo từ thùng") if self._touch else __("Kéo quả châu/chuông từ thùng lên tán cây"), font=FONT_HAND_FALLBACK, size=20, color="#cbd5e1", text_align=0.5, xmaximum=TREE_BOX_W - 28)
            self._t_tag = Text("NOEL · TREE", font=FONT_MONO_BOLD, size=14, color="#6b3410")
            self._t_full = Text(__("ĐÃ ĐẠT TỐI ĐA\n24 MÓN"), font=FONT_MONO_BOLD, size=15, color="#86efac", text_align=0.5)
            self._t_reroll = Text(__("Bốc mẫu khác"), font=FONT_MONO_BOLD, size=16, color="#7dd3fc")
            self._t_name_cache = None
            self._tree_bg_cache = {}

        def _solid(self, col):
            d = self._solids.get(col)
            if d is None:
                d = Solid(col)
                self._solids[col] = d
            return d

        def visit(self):
            lst = list(self._solids.values()) + list(self._tree_bg_cache.values()) + [self._t_hdr, self._t_sub, self._t_tag, self._t_full, self._t_reroll]
            if self._t_name_cache: lst.append(self._t_name_cache[1])
            for spr, _, _ in _ORN_SPRITE_CACHE.values():
                lst.append(spr)
            return lst

        def _in_rect(self, x, y, rect):
            rx, ry, rw, rh = rect
            return rx <= x <= rx + rw and ry <= y <= ry + rh

        def _get_tree_backdrop(self, highlight_canopy=False):
            key = bool(highlight_canopy)
            disp = self._tree_bg_cache.get(key)
            if disp is not None:
                return disp
            ch = [
                Solid("#0b1322", xysize=(TREE_WIN_W, TREE_WIN_H)),
                Transform(Solid("#132038", xysize=(TREE_WIN_W - 80, TREE_WIN_H - 60)), xpos=40, ypos=20),
                Transform(Solid("#2b1e16", xysize=(TREE_WIN_W, 74)), xpos=0, ypos=TREE_WIN_H - 74),
                Transform(Solid("#7f1d1d", xysize=(360, 28)), xpos=TREE_CX - 180, ypos=TREE_WIN_H - 54),
                Transform(Solid("#b91c1c", xysize=(320, 16)), xpos=TREE_CX - 160, ypos=TREE_WIN_H - 48),
                Transform(Solid("#5c2d0c", xysize=(56, 52)), xpos=TREE_CX - 28, ypos=514),
                Transform(Solid("#78350f", xysize=(42, 48)), xpos=TREE_CX - 21, ypos=516),
                Transform(Solid("#991b1b", xysize=(116, 44)), xpos=TREE_CX - 58, ypos=548),
                Transform(Solid("#dc2626", xysize=(106, 36)), xpos=TREE_CX - 53, ypos=552),
                Transform(Solid("#facc15", xysize=(122, 6)), xpos=TREE_CX - 61, ypos=546),
            ]
            tier_cols = (("#14532d", "#166534"), ("#14532d", "#15803d"), ("#0f4725", "#166534"), ("#0c3b1e", "#15803d"))
            for tidx, (y0, y1, hw0, hw1) in enumerate(TREE_TIERS):
                edge_c, fill_c = tier_cols[tidx]
                span = float(y1 - y0)
                for y in range(y0, y1, 4):
                    hw = int(round(hw0 + (hw1 - hw0) * ((y - y0) / span)))
                    ch.append(Transform(Solid(edge_c, xysize=(hw * 2, 4)), xpos=TREE_CX - hw, ypos=y))
                    if hw > 6:
                        ch.append(Transform(Solid(fill_c, xysize=((hw - 5) * 2, 4)), xpos=TREE_CX - hw + 5, ypos=y))
                    if highlight_canopy and (y - y0) % 12 == 0 and hw > 8:
                        ch.append(Transform(Solid("#86efacaa", xysize=(4, 4)), xpos=TREE_CX - hw + 2, ypos=y))
                        ch.append(Transform(Solid("#86efacaa", xysize=(4, 4)), xpos=TREE_CX + hw - 6, ypos=y))
            fx = Fixed(*ch, xysize=(TREE_WIN_W, TREE_WIN_H))
            disp = Flatten(fx) if "Flatten" in globals() else fx
            self._tree_bg_cache[key] = disp
            return disp

        def _draw_tree_backdrop(self, rv, st, at, highlight_canopy=False):
            rv.blit(renpy.render(self._get_tree_backdrop(highlight_canopy), TREE_WIN_W, TREE_WIN_H, st, at), (0, 0))

        def _draw_crate_panel(self, rv, st, at):
            rv.blit(renpy.render(self._solid("#0b111ce8"), TREE_BOX_W, TREE_CANVAS_H, st, at), (TREE_BOX_X, 0))
            rv.blit(renpy.render(self._solid("#f2c96b55"), TREE_BOX_W, 2, st, at), (TREE_BOX_X, 0))
            rv.blit(renpy.render(self._solid("#f2c96b55"), TREE_BOX_W, 2, st, at), (TREE_BOX_X, TREE_CANVAS_H - 2))
            rv.blit(renpy.render(self._solid("#f2c96b55"), 2, TREE_CANVAS_H, st, at), (TREE_BOX_X, 0))

            hr = renpy.render(self._t_hdr, TREE_BOX_W - 20, 40, st, at)
            rv.blit(hr, (TREE_BOX_X + (TREE_BOX_W - hr.width) // 2, 22))
            sr = renpy.render(self._t_sub, TREE_BOX_W - 28, 70, st, at)
            rv.blit(sr, (TREE_BOX_X + (TREE_BOX_W - sr.width) // 2, 54))

            bx = TREE_BOX_X + 30
            bw = TREE_BOX_W - 60
            body_y, body_h, mouth_h = 222, 124, 26

            # Thùng bìa carton nâu nhìn thẳng mặt trước, nắp đang mở
            rv.blit(renpy.render(self._solid("#78350f"), bw - 6, mouth_h + 4, st, at), (bx + 3, body_y - mouth_h - 2))
            rv.blit(renpy.render(self._solid("#361504"), bw - 12, mouth_h, st, at), (bx + 6, body_y - mouth_h))
            rv.blit(renpy.render(self._solid("#854d0e"), 14, 34, st, at), (bx - 12, body_y - 16))
            rv.blit(renpy.render(self._solid("#b46927"), 10, 28, st, at), (bx - 9, body_y - 13))
            rv.blit(renpy.render(self._solid("#854d0e"), 14, 34, st, at), (bx + bw - 2, body_y - 16))
            rv.blit(renpy.render(self._solid("#b46927"), 10, 28, st, at), (bx + bw - 1, body_y - 13))

            if not self.st_obj.is_full() and self.drag_mode != "box" and not self.holding_from_box:
                cur_oid = self.st_obj.next_item
                spr, sw, sh = get_ornament_sprite(cur_oid, px=6)
                rv.blit(renpy.render(spr, sw, sh, st, at), (bx + (bw - sw) // 2, body_y - (sh // 2) - 4))

            outer_bd = "#4ade80" if self.holding_from_box else "#4a2107"
            rv.blit(renpy.render(self._solid(outer_bd), bw, body_h, st, at), (bx, body_y))
            rv.blit(renpy.render(self._solid("#9c5a25"), bw - 6, body_h - 6, st, at), (bx + 3, body_y + 3))
            rv.blit(renpy.render(self._solid("#d18f52"), bw - 6, 5, st, at), (bx + 3, body_y + 3))
            rv.blit(renpy.render(self._solid("#783f12"), bw - 6, 12, st, at), (bx + 3, body_y + body_h - 15))

            lbl_w, lbl_h = 108, 36
            lbl_x, lbl_y = bx + (bw - lbl_w) // 2, body_y + 44
            rv.blit(renpy.render(self._solid("#5c2d0c"), lbl_w, lbl_h, st, at), (lbl_x, lbl_y))
            rv.blit(renpy.render(self._solid("#f5ead8"), lbl_w - 4, lbl_h - 4, st, at), (lbl_x + 2, lbl_y + 2))
            btr = renpy.render(self._t_tag, lbl_w - 8, lbl_h - 6, st, at)
            rv.blit(btr, (lbl_x + (lbl_w - btr.width) // 2, lbl_y + (lbl_h - btr.height) // 2))

            if self.st_obj.is_full():
                fr = renpy.render(self._t_full, bw - 12, 50, st, at)
                rv.blit(fr, (bx + (bw - fr.width) // 2, body_y + body_h + 14))
            else:
                cur_oid = self.st_obj.next_item
                if self._t_name_cache is None or self._t_name_cache[0] != cur_oid:
                    oname = TREE_ORNAMENT_DEFS[cur_oid][0]
                    self._t_name_cache = (cur_oid, Text(__(oname), font=FONT_HAND_FALLBACK, size=22, color="#ffe49e", text_align=0.5, xmaximum=TREE_BOX_W - 24))
                ntr = renpy.render(self._t_name_cache[1], TREE_BOX_W - 24, 42, st, at)
                rv.blit(ntr, (TREE_BOX_X + (TREE_BOX_W - ntr.width) // 2, body_y + body_h + 16))

            rx, ry, rw, rh = self.reroll_rect
            rv.blit(renpy.render(self._solid("#334155"), rw, rh, st, at), (rx, ry))
            rv.blit(renpy.render(self._solid("#0f172a"), rw - 2, rh - 2, st, at), (rx + 1, ry + 1))
            rr = renpy.render(self._t_reroll, rw, rh, st, at)
            rv.blit(rr, (rx + (rw - rr.width) // 2, ry + (rh - rr.height) // 2))

            if self.feedback_msg:
                ft = Text(self.feedback_msg, font=FONT_MONO_FALLBACK, size=14, color="#f87171", text_align=0.5, xmaximum=TREE_BOX_W - 24)
                fr2 = renpy.render(ft, TREE_BOX_W - 24, 60, st, at)
                rv.blit(fr2, (TREE_BOX_X + (TREE_BOX_W - fr2.width) // 2, 488))

        def render(self, width, height, st, at):
            rv = renpy.Render(TREE_CANVAS_W, TREE_CANVAS_H)
            holding = (self.drag_mode is not None) or self.holding_from_box
            self._draw_tree_backdrop(rv, st, at, highlight_canopy=holding)

            for idx, item in enumerate(self.st_obj.placed):
                if self.drag_mode == ("placed", idx):
                    continue
                spr, sw, sh = get_ornament_sprite(item["id"], TREE_ORN_PX)
                rv.blit(renpy.render(spr, sw, sh, st, at), (item["x"] - sw // 2, item["y"] - sh // 2))

            self._draw_crate_panel(rv, st, at)

            active_oid = None
            if self.drag_mode == "box":
                active_oid = self.st_obj.next_item
            elif isinstance(self.drag_mode, tuple) and self.drag_mode[0] == "placed":
                pidx = self.drag_mode[1]
                if 0 <= pidx < len(self.st_obj.placed):
                    active_oid = self.st_obj.placed[pidx]["id"]
            elif self.holding_from_box and 0 <= self.mouse[0] <= TREE_WIN_W:
                active_oid = self.st_obj.next_item

            if active_oid is not None:
                spr, sw, sh = get_ornament_sprite(active_oid, TREE_ORN_PX)
                mx, my = self.mouse
                rv.blit(renpy.render(spr, sw, sh, st, at), (mx - sw // 2, my - sh // 2))
            return rv

        def event(self, ev, x, y, st):
            self.mouse = (int(x), int(y))

            if ev.type == pygame.MOUSEMOTION:
                if self.drag_mode is not None or self.holding_from_box:
                    if ("ux_is_low_perf_device" in globals() and ux_is_low_perf_device()) or ("ux_is_mobile_web" in globals() and ux_is_mobile_web()):
                        now = time.monotonic()
                        if now < self._last_drag_redraw or now - self._last_drag_redraw >= 0.033:
                            self._last_drag_redraw = now
                            renpy.redraw(self, 0)
                    else:
                        renpy.redraw(self, 0)
                return None

            _grab_r = 36 if self._touch else 24

            if ev.type == pygame.MOUSEBUTTONDOWN and getattr(ev, "button", 0) == 3:
                pidx = self.st_obj.find_placed_at(x, y, radius=_grab_r)
                if pidx is not None:
                    self.st_obj.remove_placed(pidx)
                    self.feedback_msg = ""
                    renpy.redraw(self, 0)
                    renpy.restart_interaction()
                raise renpy.IgnoreEvent()
            if ev.type == pygame.MOUSEBUTTONUP and getattr(ev, "button", 0) == 3:
                raise renpy.IgnoreEvent()

            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                self.feedback_msg = ""
                if self._in_rect(x, y, self.reroll_rect) and not self.st_obj.is_full():
                    self.st_obj.next_item = self.st_obj._pick_random_item(exclude=self.st_obj.next_item)
                    renpy.redraw(self, 0)
                    renpy.restart_interaction()
                    return None

                if self._in_rect(x, y, self.box_rect):
                    if self.st_obj.is_full():
                        self.feedback_msg = __("Đã đạt tối đa 24 món!")
                    else:
                        self.drag_mode = "box"
                    renpy.redraw(self, 0)
                    return None

                if self.holding_from_box:
                    if self.st_obj.place_from_box(x, y):
                        self.holding_from_box = False
                        renpy.redraw(self, 0)
                        renpy.restart_interaction()
                        return None
                    elif 0 <= x < TREE_WIN_W and 0 <= y < TREE_WIN_H:
                        self.feedback_msg = __("Hãy treo lên phần tán lá cây thông!")
                        renpy.redraw(self, 0)
                        return None

                pidx = self.st_obj.find_placed_at(x, y, radius=_grab_r)
                if pidx is not None:
                    self.drag_mode = ("placed", pidx)
                    renpy.redraw(self, 0)
                    return None
                # Trên cảm ứng: chạm thẳng lên tán lá cây thông để treo ngay
                if self._touch and not self.st_obj.is_full() and 0 <= x < TREE_WIN_W and 0 <= y < TREE_WIN_H:
                    if self.st_obj.place_from_box(x, y):
                        renpy.redraw(self, 0)
                        renpy.restart_interaction()
                        return None
                    self.feedback_msg = __("Hãy chạm lên phần tán lá cây thông!")
                    renpy.redraw(self, 0)
                return None

            if ev.type == pygame.MOUSEBUTTONUP and ev.button == 1:
                if self.drag_mode == "box":
                    self.drag_mode = None
                    if self._in_rect(x, y, self.box_rect):
                        self.holding_from_box = not self.holding_from_box
                    elif self.st_obj.place_from_box(x, y):
                        self.holding_from_box = False
                        renpy.restart_interaction()
                    elif 0 <= x < TREE_WIN_W and 0 <= y < TREE_WIN_H:
                        self.feedback_msg = __("Hãy thả đúng vào tán lá cây thông!")
                    renpy.redraw(self, 0)
                    return None

                if isinstance(self.drag_mode, tuple) and self.drag_mode[0] == "placed":
                    pidx = self.drag_mode[1]
                    self.drag_mode = None
                    if not self.st_obj.move_placed(pidx, x, y) and x >= TREE_BOX_X:
                        self.st_obj.remove_placed(pidx)
                        renpy.restart_interaction()
                    renpy.redraw(self, 0)
                    return None

            return None


screen tree_ornaments_screen():
    modal True
    zorder 95
    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()

    default to_state = TreeOrnamentsState()
    default to_canvas = TreeOrnamentsCanvas(to_state)

    $ _to_cnt = len(to_state.placed)
    $ _to_ready = to_state.can_finish()
    $ _is_p_to = ux_is_phone_ui()

    add Solid("#05080fd8")

    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "night"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize (1340 if _is_p_to else 1216)
        padding (28, 20)

        vbox:
            spacing 10
            xalign 0.5

            hbox:
                xfill True
                vbox:
                    spacing 2
                    text _("GẮN QUẢ CHÂU VÀ CHUÔNG CÂY THÔNG") font FONT_DISPLAY_FALLBACK size (32 if _is_p_to else 28) color "#f2c96b"
                    if _to_ready:
                        text "{} {}/{} ({})".format(__("Đã gắn:"), _to_cnt, TREE_ORN_MAX, __("Đủ điều kiện hoàn thành")) font FONT_MONO_FALLBACK size (20 if _is_p_to else 15) color "#86efac" substitute False
                    else:
                        text "{} {}/{} ({})".format(__("Đã gắn:"), _to_cnt, TREE_ORN_MIN, __("cần tối thiểu 5 món")) font FONT_MONO_FALLBACK size (20 if _is_p_to else 15) color "#fde68a" substitute False
                hbox:
                    spacing 10
                    xalign 1.0
                    yalign 0.5
                    textbutton _("Gỡ gần nhất"):
                        style "hud_btn_pill"
                        sensitive (_to_cnt > 0)
                        action [Function(to_state.ui_undo_last), Function(renpy.redraw, to_canvas, 0)]
                        padding ((18, 12) if _is_p_to else (16, 10))
                        yminimum (58 if _is_p_to else 44)
                        text_size (24 if _is_p_to else 21)
                    textbutton _("Hoàn thành"):
                        style "hud_btn_finish"
                        sensitive _to_ready
                        action (Return(_to_cnt) if _to_ready else None)
                        padding ((28, 12) if _is_p_to else (26, 10))
                        yminimum (58 if _is_p_to else 44)
                        text_size (26 if _is_p_to else 23)

            add to_canvas xalign 0.5

            $ _to_tip = _("Mẹo: Chạm thẳng lên tán lá để treo ngay, hoặc kéo từ thùng; bấm 'Bốc mẫu khác' dưới thùng để đổi mẫu.") if _is_p_to else _("Mẹo: Kéo quả châu/chuông từ thùng treo lên tán cây; kéo lại để chỉnh vị trí, chuột phải hoặc kéo về thùng để gỡ.")
            text _to_tip font FONT_HAND_FALLBACK size (24 if _is_p_to else 20) color "#94a3b8" xalign 0.5 substitute False


label run_tree_ornaments_minigame:
    $ _to_count = renpy.call_screen("tree_ornaments_screen")
    if isinstance(_to_count, bool) or not isinstance(_to_count, int):
        $ _to_count = TREE_ORN_MIN
    $ _to_mins, _to_stress, _to_tier = calc_tree_ornaments_outcome(_to_count)
    $ add_time(_to_mins, passive_hunger=False)
    if _to_stress != 0:
        $ change_stress(_to_stress)
        mc "Trang trí xong [_to_count] quả châu & chuông lên cây thông ([_to_tier])! (+[_to_mins] phút, [_to_stress]%% Stress)"
    else:
        mc "Gắn xong [_to_count] quả châu & chuông lên cây thông rồi (+[_to_mins] phút)."
    call check_vital_jump from _call_check_vital_jump_9
    return
