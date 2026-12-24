## Minigame Trang trí cửa sổ (18h30-22h00): kéo thả sticker ngẫu nhiên từ thùng lên 4 ô kính
##  - Tối thiểu 5 sticker, tối đa 30 sticker/cửa sổ.
##  - 5-9 cái: +10 phút, 0% Hunger | 10-19 cái: +15 phút, -5% Hunger, -5% Stress | >=20 cái: +20 phút, -10% Hunger, -10% Stress.
##  - Story gọi: call run_decor_window_minigame(side) (side=1 hoặc 2).

init python:
    import pygame
    import random
    import time

    DECOR_CANVAS_W = 1140
    DECOR_CANVAS_H = 600
    DECOR_WIN_W = 900
    DECOR_WIN_H = 600
    DECOR_BOX_X = 920
    DECOR_BOX_W = 220

    DECOR_MIN_STICKERS = 5
    DECOR_MAX_STICKERS = 30
    DECOR_STICKER_PX = 4

    # 4 ô kính dọc tương ứng với 4 cánh cửa sổ trên ảnh window_decor_bg.webp (900x600)
    DECOR_WINDOW_PANES = (
        (150, 188, 244, 548),
        (308, 188, 396, 548),
        (512, 188, 608, 548),
        (670, 188, 762, 548),
    )

    DECOR_STICKER_ART = {
        "snowflake": ("Bông tuyết băng", [
            ".....CC.....", "..C..WW..C..", "...C.CC.C...", ".C.CCCCCC.C.",
            "..CCWWWWCC..", "CWWCWBBWCWWC", "..CCWWWWCC..", ".C.CCCCCC.C.",
            "...C.CC.C...", "..C..WW..C..", ".....CC.....",
        ], {"C": "#7dd3fc", "W": "#f0f9ff", "B": "#38bdf8"}),
        "tree": ("Cây thông Noel", [
            ".....YY.....", "....YYYY....", ".....GG.....", "....GGGG....",
            "...GGRGGG...", "..GGGGGGYG..", "...GGBGGG...", "..GGGGRGGG..",
            ".GGGGGGGGGG.", "....BBBB....", "....BBBB....",
        ], {"Y": "#fde047", "G": "#22c55e", "R": "#ef4444", "B": "#92400e"}),
        "star": ("Ngôi sao vàng", [
            ".....YY.....", ".....YY.....", "....YLLY....", ".YYYYLLYYYY.",
            "..YYLLLLYY..", "...YLLLLYY..", "...YLYYLY...", "..YY....YY..", ".YY......YY.",
        ], {"Y": "#f59e0b", "L": "#fef08a"}),
        "santa_hat": ("Mũ Ông già Noel", [
            "......RRR...", ".....RRRRR..", "....RRRRRRR.", "...RRRRRRRWW",
            "..RRRRRRRRWW", "..RRRRRRRR..", ".WWWWWWWWWW.", "WWWWWWWWWWWW",
        ], {"R": "#ef4444", "W": "#f8fafc"}),
        "candy_cane": ("Kẹo gậy Noel", [
            "...RRRR...", "..RRWWRR..", ".RR....WW.", ".WW....RR.", ".......WW.",
            ".......RR.", ".......WW.", ".......RR.", ".......WW.", ".......RR.",
        ], {"R": "#ef4444", "W": "#f8fafc"}),
        "gift": ("Hộp quà Giáng sinh", [
            "..RR..RR..", "...RRRR...", ".YYYYRYYYY.", ".YYYYRYYYY.", ".RRRRRRRRR.",
            ".YYYYRYYYY.", ".YYYYRYYYY.", ".YYYYRYYYY.", ".YYYYRYYYY.",
        ], {"Y": "#f59e0b", "R": "#ef4444"}),
        "chip": ("Vi mạch STEM", [
            "..Y.Y.Y.Y..", ".DDDDDDDDD.", "YDCBBBBBCDY", ".DBBCCCBBDD", "YDBCCWCCBDY",
            ".DBBCCCBBDD", "YDCBBBBBCDY", ".DDDDDDDDD.", "..Y.Y.Y.Y..",
        ], {"D": "#1e293b", "B": "#0284c7", "C": "#38bdf8", "W": "#e0f2fe", "Y": "#facc15"}),
        "robot": ("Robot mini", [
            ".....RR.....", ".....SS.....", "..SSSSSSSS..", ".SSDDDDDDSS.", ".SDCCDDCCDS.",
            ".SDDDDDDDDS.", ".SDDWWWWWDDS", "..SSSSSSSS..", "...SS..SS...",
        ], {"R": "#ef4444", "S": "#94a3b8", "D": "#0f172a", "C": "#38bdf8", "W": "#f472b6"}),
        "led": ("Đèn LED Noel", [
            "....SSSS....", "...GGGGGG...", "..GGWWWWGG..", "..GGWLLWGG..", "..GGWWWWGG..",
            "...GGGGGG...", "....SSSS....", "....SS.SS...", "....SS.SS...",
        ], {"S": "#cbd5e1", "G": "#22c55e", "W": "#bbf7d0", "L": "#ffffff"}),
        "cat_noel": ("Mèo Noel cute", [
            "...RRRR.....", "..RRRRRR....", ".WWWWWWWW...", ".WWDDDDWW...",
            ".WWDWWWDWW..", ".WWWWPWWWW..", "..WWWWWWW...",
        ], {"R": "#ef4444", "W": "#f8fafc", "D": "#1e293b", "P": "#f472b6"}),
    }

    DECOR_STICKER_IDS = tuple(DECOR_STICKER_ART.keys())
    _DECOR_SPRITE_CACHE = {}

    def get_decor_sticker_sprite(sid, px=DECOR_STICKER_PX):
        key = (sid, px)
        if key in _DECOR_SPRITE_CACHE:
            return _DECOR_SPRITE_CACHE[key]
        _, rows, pal = DECOR_STICKER_ART.get(sid, DECOR_STICKER_ART["star"])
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
                    children.append(
                        Transform(
                            Solid(pal[ch], xysize=((x - start) * px, px)),
                            xpos=start * px,
                            ypos=ry * px,
                        )
                    )
                else:
                    x += 1
        disp = Fixed(*children, xysize=(w, h))
        _DECOR_SPRITE_CACHE[key] = (disp, w, h)
        return _DECOR_SPRITE_CACHE[key]

    def calc_decor_window_outcome(count):
        """Trả về (phút, hunger_delta, stress_delta, mô tả bậc) theo số sticker đã dán."""
        try:
            n = int(count)
        except (TypeError, ValueError):
            n = DECOR_MIN_STICKERS
        if n >= 20:
            return 20, -10, -10, __("Rực rỡ lung linh")
        if n >= 10:
            return 15, -5, -5, __("Chỉn chu sinh động")
        return 10, 0, 0, __("Vừa đủ tiêu chuẩn")

    class DecorWindowState(object):
        """Trạng thái logic thuần Python cho minigame dán sticker lên 4 ô kính."""

        def __init__(self, seed=None):
            self.rng = random.Random(seed) if seed is not None else random
            self.placed = []
            self.next_sticker = self._pick_random_sticker(exclude=None)

        def _pick_random_sticker(self, exclude=None):
            pool = [sid for sid in DECOR_STICKER_IDS if sid != exclude]
            return self.rng.choice(pool if pool else DECOR_STICKER_IDS)

        def is_in_glass(self, x, y, pad=10):
            for (x0, y0, x1, y1) in DECOR_WINDOW_PANES:
                if (x0 + pad) <= x <= (x1 - pad) and (y0 + pad) <= y <= (y1 - pad):
                    return True
            return False

        def can_finish(self):
            return len(self.placed) >= DECOR_MIN_STICKERS

        def is_full(self):
            return len(self.placed) >= DECOR_MAX_STICKERS

        def place_from_box(self, x, y):
            if self.is_full() or not self.is_in_glass(x, y):
                return False
            sid = self.next_sticker
            self.placed.append({"id": sid, "x": int(round(x)), "y": int(round(y))})
            self.next_sticker = self._pick_random_sticker(exclude=sid)
            return True

        def move_placed(self, idx, x, y):
            if not (0 <= idx < len(self.placed)) or not self.is_in_glass(x, y):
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

        def find_placed_at(self, x, y, radius=26):
            r2 = radius * radius
            for idx in range(len(self.placed) - 1, -1, -1):
                item = self.placed[idx]
                dx = item["x"] - x
                dy = item["y"] - y
                if dx * dx + dy * dy <= r2:
                    return idx
            return None

    class DecorWindowCanvas(renpy.Displayable):
        """Canvas gồm ảnh cửa sổ 4 cánh (900x600) bên trái và Thùng sticker ngẫu nhiên bên phải."""

        def __init__(self, state, **kwargs):
            super(DecorWindowCanvas, self).__init__(**kwargs)
            self.st_obj = state
            self.bg = Transform("images/minigames/window_decor_bg.webp", size=(DECOR_WIN_W, DECOR_WIN_H))
            self.drag_mode = None  # None | "box" | ("placed", idx)
            self.holding_from_box = False
            self.mouse = (0, 0)
            self.feedback_msg = ""
            self._solids = {}
            self._last_drag_redraw = 0.0
            self._touch = bool(renpy.variant("touch") or ("ux_is_mobile_or_tablet" in globals() and ux_is_mobile_or_tablet()))
            self.box_rect = (DECOR_BOX_X + 20, 168, DECOR_BOX_W - 40, 184)
            self.reroll_rect = (DECOR_BOX_X + 20, 412, DECOR_BOX_W - 40, 56 if self._touch else 46)
            self._t_hdr = Text(__("THÙNG STICKER"), font=FONT_MONO_BOLD, size=18, color="#f2c96b")
            self._t_sub = Text(__("Chạm kính để dán ngay hoặc kéo từ thùng") if self._touch else __("Kéo sticker từ thùng lên 4 ô kính"), font=FONT_HAND_FALLBACK, size=20, color="#cbd5e1", text_align=0.5, xmaximum=DECOR_BOX_W - 28)
            self._t_tag = Text("NOEL · STEM", font=FONT_MONO_BOLD, size=14, color="#6b3410")
            self._t_full = Text(__("ĐÃ ĐẠT TỐI ĐA\n30 STICKER"), font=FONT_MONO_BOLD, size=15, color="#86efac", text_align=0.5)
            self._t_reroll = Text(__("Bốc mẫu khác"), font=FONT_MONO_BOLD, size=16, color="#7dd3fc")
            self._t_name_cache = None

        def _solid(self, col):
            d = self._solids.get(col)
            if d is None:
                d = Solid(col)
                self._solids[col] = d
            return d

        def visit(self):
            txts = [self._t_hdr, self._t_sub, self._t_tag, self._t_full, self._t_reroll]
            if self._t_name_cache: txts.append(self._t_name_cache[1])
            return [self.bg] + list(self._solids.values()) + [v[0] for v in _DECOR_SPRITE_CACHE.values()] + txts

        def _in_rect(self, x, y, rect):
            rx, ry, rw, rh = rect
            return rx <= x <= rx + rw and ry <= y <= ry + rh

        def render(self, width, height, st, at):
            rv = renpy.Render(DECOR_CANVAS_W, DECOR_CANVAS_H)
            # Nền cửa sổ 4 cánh
            rv.blit(renpy.render(self.bg, DECOR_WIN_W, DECOR_WIN_H, st, at), (0, 0))

            # Highlight 4 khung kính khi đang cầm/kéo sticker để người chơi dễ căn
            holding = (self.drag_mode is not None) or self.holding_from_box
            if holding:
                mx, my = self.mouse
                over_any = self.st_obj.is_in_glass(mx, my)
                for (x0, y0, x1, y1) in DECOR_WINDOW_PANES:
                    over_this = (x0 + 10 <= mx <= x1 - 10 and y0 + 10 <= my <= y1 - 10)
                    col = "#22c55e38" if over_this else ("#7dd3fc24" if over_any else "#fde04720")
                    pw, ph = x1 - x0, y1 - y0
                    rv.blit(renpy.render(self._solid(col), pw, ph, st, at), (x0, y0))
                    bcol = "#4ade80cc" if over_this else "#7dd3fc88"
                    rv.blit(renpy.render(self._solid(bcol), pw, 2, st, at), (x0, y0))
                    rv.blit(renpy.render(self._solid(bcol), pw, 2, st, at), (x0, y1 - 2))
                    rv.blit(renpy.render(self._solid(bcol), 2, ph, st, at), (x0, y0))
                    rv.blit(renpy.render(self._solid(bcol), 2, ph, st, at), (x1 - 2, y0))

            # Sticker đã dán lên 4 tấm kính
            for idx, item in enumerate(self.st_obj.placed):
                if self.drag_mode == ("placed", idx):
                    continue
                spr, sw, sh = get_decor_sticker_sprite(item["id"], DECOR_STICKER_PX)
                rv.blit(renpy.render(spr, sw, sh, st, at), (item["x"] - sw // 2, item["y"] - sh // 2))

            # Panel Thùng sticker bên phải
            rv.blit(renpy.render(self._solid("#0b111ce8"), DECOR_BOX_W, DECOR_CANVAS_H, st, at), (DECOR_BOX_X, 0))
            rv.blit(renpy.render(self._solid("#f2c96b55"), DECOR_BOX_W, 2, st, at), (DECOR_BOX_X, 0))
            rv.blit(renpy.render(self._solid("#f2c96b55"), DECOR_BOX_W, 2, st, at), (DECOR_BOX_X, DECOR_CANVAS_H - 2))
            rv.blit(renpy.render(self._solid("#f2c96b55"), 2, DECOR_CANVAS_H, st, at), (DECOR_BOX_X, 0))

            hr = renpy.render(self._t_hdr, DECOR_BOX_W - 20, 40, st, at)
            rv.blit(hr, (DECOR_BOX_X + (DECOR_BOX_W - hr.width) // 2, 22))
            sr = renpy.render(self._t_sub, DECOR_BOX_W - 28, 70, st, at)
            rv.blit(sr, (DECOR_BOX_X + (DECOR_BOX_W - sr.width) // 2, 54))

            # Hộp bìa carton màu nâu nhìn thẳng mặt trước, nắp đang mở với 1 sticker nhô nửa trên
            bx = DECOR_BOX_X + 30
            bw = DECOR_BOX_W - 60
            body_y = 222
            body_h = 124
            mouth_h = 26

            # 1. Thành trong miệng hộp tối màu & 2 cánh nắp mở sang hai bên
            rv.blit(renpy.render(self._solid("#78350f"), bw - 6, mouth_h + 4, st, at), (bx + 3, body_y - mouth_h - 2))
            rv.blit(renpy.render(self._solid("#361504"), bw - 12, mouth_h, st, at), (bx + 6, body_y - mouth_h))
            # Cánh nắp trái & phải mở loe nhẹ ra hai bên
            rv.blit(renpy.render(self._solid("#854d0e"), 14, 34, st, at), (bx - 12, body_y - 16))
            rv.blit(renpy.render(self._solid("#b46927"), 10, 28, st, at), (bx - 9, body_y - 13))
            rv.blit(renpy.render(self._solid("#854d0e"), 14, 34, st, at), (bx + bw - 2, body_y - 16))
            rv.blit(renpy.render(self._solid("#b46927"), 10, 28, st, at), (bx + bw - 1, body_y - 13))

            # 2. Sticker đang thò nửa trên ra khỏi miệng hộp (nửa dưới chìm sau thành hộp trước)
            if not self.st_obj.is_full() and self.drag_mode != "box" and not self.holding_from_box:
                cur_sid = self.st_obj.next_sticker
                spr, sw, sh = get_decor_sticker_sprite(cur_sid, px=6)
                sx = bx + (bw - sw) // 2
                sy = body_y - (sh // 2) - 4
                rv.blit(renpy.render(spr, sw, sh, st, at), (sx, sy))

            # 3. Mặt trước thân hộp màu nâu (đè lên nửa dưới sticker)
            outer_bd = "#4ade80" if self.holding_from_box else "#4a2107"
            rv.blit(renpy.render(self._solid(outer_bd), bw, body_h, st, at), (bx, body_y))
            rv.blit(renpy.render(self._solid("#9c5a25"), bw - 6, body_h - 6, st, at), (bx + 3, body_y + 3))
            # Viền sáng gờ bìa miệng hộp & bóng cạnh dưới
            rv.blit(renpy.render(self._solid("#d18f52"), bw - 6, 5, st, at), (bx + 3, body_y + 3))
            rv.blit(renpy.render(self._solid("#783f12"), bw - 6, 12, st, at), (bx + 3, body_y + body_h - 15))
            # Nhãn giấy dán chính giữa thân hộp
            lbl_w, lbl_h = 108, 36
            lbl_x = bx + (bw - lbl_w) // 2
            lbl_y = body_y + 44
            rv.blit(renpy.render(self._solid("#5c2d0c"), lbl_w, lbl_h, st, at), (lbl_x, lbl_y))
            rv.blit(renpy.render(self._solid("#f5ead8"), lbl_w - 4, lbl_h - 4, st, at), (lbl_x + 2, lbl_y + 2))
            btr = renpy.render(self._t_tag, lbl_w - 8, lbl_h - 6, st, at)
            rv.blit(btr, (lbl_x + (lbl_w - btr.width) // 2, lbl_y + (lbl_h - btr.height) // 2))

            if self.st_obj.is_full():
                fr = renpy.render(self._t_full, bw - 12, 50, st, at)
                rv.blit(fr, (bx + (bw - fr.width) // 2, body_y + body_h + 14))
            else:
                cur_sid = self.st_obj.next_sticker
                if self._t_name_cache is None or self._t_name_cache[0] != cur_sid:
                    sname = DECOR_STICKER_ART[cur_sid][0]
                    self._t_name_cache = (cur_sid, Text(__(sname), font=FONT_HAND_FALLBACK, size=22, color="#ffe49e", text_align=0.5, xmaximum=DECOR_BOX_W - 24))
                ntr = renpy.render(self._t_name_cache[1], DECOR_BOX_W - 24, 42, st, at)
                rv.blit(ntr, (DECOR_BOX_X + (DECOR_BOX_W - ntr.width) // 2, body_y + body_h + 16))

            rx, ry, rw, rh = self.reroll_rect
            rv.blit(renpy.render(self._solid("#334155"), rw, rh, st, at), (rx, ry))
            rv.blit(renpy.render(self._solid("#0f172a"), rw - 2, rh - 2, st, at), (rx + 1, ry + 1))
            rr = renpy.render(self._t_reroll, rw, rh, st, at)
            rv.blit(rr, (rx + (rw - rr.width) // 2, ry + (rh - rr.height) // 2))

            if self.feedback_msg:
                ft = Text(self.feedback_msg, font=FONT_MONO_FALLBACK, size=14, color="#f87171", text_align=0.5, xmaximum=DECOR_BOX_W - 24)
                fr2 = renpy.render(ft, DECOR_BOX_W - 24, 60, st, at)
                rv.blit(fr2, (DECOR_BOX_X + (DECOR_BOX_W - fr2.width) // 2, 488))

            # Vẽ sticker đang kéo theo con trỏ chuột
            if self.drag_mode == "box":
                spr, sw, sh = get_decor_sticker_sprite(self.st_obj.next_sticker, DECOR_STICKER_PX)
                mx, my = self.mouse
                rv.blit(renpy.render(spr, sw, sh, st, at), (mx - sw // 2, my - sh // 2))
            elif isinstance(self.drag_mode, tuple) and self.drag_mode[0] == "placed":
                pidx = self.drag_mode[1]
                if 0 <= pidx < len(self.st_obj.placed):
                    spr, sw, sh = get_decor_sticker_sprite(self.st_obj.placed[pidx]["id"], DECOR_STICKER_PX)
                    mx, my = self.mouse
                    rv.blit(renpy.render(spr, sw, sh, st, at), (mx - sw // 2, my - sh // 2))
            elif self.holding_from_box and 0 <= self.mouse[0] <= DECOR_WIN_W:
                spr, sw, sh = get_decor_sticker_sprite(self.st_obj.next_sticker, DECOR_STICKER_PX)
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
                            self._last_drag_redraw = now; renpy.redraw(self, 0)
                    else:
                        renpy.redraw(self, 0)
                return None
            _grab_r = 36 if self._touch else 26
            if ev.type == pygame.MOUSEBUTTONDOWN and getattr(ev, "button", 0) == 3:
                pidx = self.st_obj.find_placed_at(x, y, radius=_grab_r)
                if pidx is not None:
                    self.st_obj.remove_placed(pidx); self.feedback_msg = ""
                    renpy.redraw(self, 0); renpy.restart_interaction()
                raise renpy.IgnoreEvent()
            if ev.type == pygame.MOUSEBUTTONUP and getattr(ev, "button", 0) == 3:
                raise renpy.IgnoreEvent()
            if ev.type == pygame.MOUSEBUTTONDOWN and getattr(ev, "button", 1) == 1:
                self.feedback_msg = ""
                if self._in_rect(x, y, self.reroll_rect) and not self.st_obj.is_full():
                    self.st_obj.next_sticker = self.st_obj._pick_random_sticker(exclude=self.st_obj.next_sticker)
                    renpy.redraw(self, 0); renpy.restart_interaction()
                    return None
                if self._in_rect(x, y, self.box_rect):
                    if self.st_obj.is_full():
                        self.feedback_msg = __("Đã đạt tối đa 30 sticker!")
                    else:
                        self.drag_mode = "box"
                    renpy.redraw(self, 0)
                    return None
                if self.holding_from_box:
                    if self.st_obj.place_from_box(x, y):
                        self.holding_from_box = False; renpy.redraw(self, 0); renpy.restart_interaction()
                        return None
                    if 0 <= x < DECOR_WIN_W and 0 <= y < DECOR_WIN_H:
                        self.feedback_msg = __("Hãy dán đúng lên 4 ô kính cửa sổ!"); renpy.redraw(self, 0)
                        return None
                pidx = self.st_obj.find_placed_at(x, y, radius=_grab_r)
                if pidx is not None:
                    self.drag_mode = ("placed", pidx); renpy.redraw(self, 0)
                    return None
                if self._touch and not self.st_obj.is_full() and 0 <= x < DECOR_WIN_W and 0 <= y < DECOR_WIN_H:
                    if self.st_obj.place_from_box(x, y):
                        renpy.redraw(self, 0); renpy.restart_interaction()
                        return None
                    self.feedback_msg = __("Hãy chạm đúng vào 4 ô kính cửa sổ!"); renpy.redraw(self, 0)
                return None
            if ev.type == pygame.MOUSEBUTTONUP and getattr(ev, "button", 1) == 1:
                if self.drag_mode == "box":
                    self.drag_mode = None
                    if self._in_rect(x, y, self.box_rect):
                        self.holding_from_box = not self.holding_from_box
                    elif self.st_obj.place_from_box(x, y):
                        self.holding_from_box = False; renpy.restart_interaction()
                    elif 0 <= x < DECOR_WIN_W and 0 <= y < DECOR_WIN_H:
                        self.feedback_msg = __("Hãy thả đúng lên 4 ô kính!")
                    renpy.redraw(self, 0)
                    return None
                if isinstance(self.drag_mode, tuple) and self.drag_mode[0] == "placed":
                    pidx = self.drag_mode[1]; self.drag_mode = None
                    if not self.st_obj.move_placed(pidx, x, y) and x >= DECOR_BOX_X:
                        self.st_obj.remove_placed(pidx); renpy.restart_interaction()
                    renpy.redraw(self, 0)
                    return None
            return None


screen decor_window_screen(side=1):
    modal True
    zorder 95
    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()

    default dw_state = DecorWindowState()
    default dw_canvas = DecorWindowCanvas(dw_state)

    $ _dw_cnt = len(dw_state.placed)
    $ _dw_ready = dw_state.can_finish()
    $ _dw_side_lbl = __("Góc trái (1/2)") if side == 1 else __("Góc phải (2/2)")
    $ _is_p_dw = ux_is_phone_ui()

    add Solid("#05080fd8")

    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "night"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize (1340 if _is_p_dw else 1216)
        padding (28, 20)

        vbox:
            spacing 10
            xalign 0.5

            hbox:
                xfill True
                vbox:
                    spacing 2
                    text "{}: {}".format(__("TRANG TRÍ CỬA SỔ PHÒNG STEM"), _dw_side_lbl) font FONT_DISPLAY_FALLBACK size (32 if _is_p_dw else 28) color "#f2c96b" substitute False
                    if _dw_ready:
                        text "{} {}/{} ({})".format(__("Đã dán:"), _dw_cnt, DECOR_MAX_STICKERS, __("Đủ điều kiện hoàn thành")) font FONT_MONO_FALLBACK size (20 if _is_p_dw else 15) color "#86efac" substitute False
                    else:
                        text "{} {}/{} ({})".format(__("Đã dán:"), _dw_cnt, DECOR_MIN_STICKERS, __("cần tối thiểu 5 sticker")) font FONT_MONO_FALLBACK size (20 if _is_p_dw else 15) color "#fde68a" substitute False
                hbox:
                    spacing 10
                    xalign 1.0
                    yalign 0.5
                    textbutton _("Gỡ gần nhất"):
                        style "hud_btn_pill"
                        sensitive (_dw_cnt > 0)
                        action [Function(dw_state.ui_undo_last), Function(renpy.redraw, dw_canvas, 0)]
                        padding ((18, 12) if _is_p_dw else (16, 10))
                        yminimum (58 if _is_p_dw else 44)
                        text_size (24 if _is_p_dw else 21)
                    textbutton _("Hoàn thành"):
                        style "hud_btn_finish"
                        sensitive _dw_ready
                        action (Return(_dw_cnt) if _dw_ready else None)
                        padding ((28, 12) if _is_p_dw else (26, 10))
                        yminimum (58 if _is_p_dw else 44)
                        text_size (26 if _is_p_dw else 23)

            add dw_canvas xalign 0.5

            $ _dw_tip = _("Mẹo: Chạm thẳng lên 4 ô kính để dán ngay, hoặc kéo sticker; bấm 'Bốc mẫu khác' dưới thùng để đổi mẫu.") if _is_p_dw else _("Mẹo: Kéo sticker từ thùng dán lên 4 ô kính; kéo lại sticker trên kính để chỉnh vị trí, chuột phải hoặc kéo về thùng để gỡ.")
            text _dw_tip font FONT_HAND_FALLBACK size (24 if _is_p_dw else 20) color "#94a3b8" xalign 0.5 substitute False


label run_decor_window_minigame(side=1):
    $ _dw_count = renpy.call_screen("decor_window_screen", side=side)
    if isinstance(_dw_count, bool) or not isinstance(_dw_count, int):
        $ _dw_count = DECOR_MIN_STICKERS
    $ _dw_mins, _dw_h, _dw_s, _dw_tier = calc_decor_window_outcome(_dw_count)
    $ add_time(_dw_mins, passive_hunger=True)
    if _dw_h != 0:
        $ change_hunger(_dw_h)
    if _dw_s != 0:
        $ change_stress(_dw_s)
    $ duty_done.add("decor_window_{}".format(side))
    if _dw_s != 0:
        mc "Trang trí xong cửa sổ với [_dw_count] sticker ([_dw_tier])! (+[_dw_mins] phút, [_dw_h]%% Hunger, [_dw_s]%% Stress)"
    else:
        mc "Dán xong [_dw_count] sticker lên cửa sổ góc này rồi (+[_dw_mins] phút)."
    call check_vital_jump from _call_check_vital_jump_4
    return
