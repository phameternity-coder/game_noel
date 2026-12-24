## Minigame Lau bảng (khung 17h-19h): giữ chuột trái và kéo khăn để lau sạch nét bút
##  - mode "careful" (giặt kĩ):       phạm vi 100%, xác suất lau sạch 100% mỗi lần quét
##  - mode "rough"   (chỉ nhúng nước): phạm vi 55%, xác suất lau sạch 65% mỗi lần quét
## Cả 2 chế độ đều tính hoàn thành khi đạt 95% thực tế (hiển thị quy đổi lên 100%).
## Minigame chỉ lo phần chơi. Thời gian, stress vẫn do story gọi như cũ.
## Ảnh: images/minigames/wipe_board_dirty.webp (trước khi lau), wipe_board_clean.webp (sau khi lau)
## Giao diện dùng style mới của UI (hud_panel, hud_card, FONT_*), giống mg_push_table.

init python:
    import math
    import pygame
    import random
    import time

    WIPE_IMG_W = 1120       # kích thước bảng hiển thị (px). Ảnh gốc 1600x800 được thu nhỏ về cỡ này
    WIPE_IMG_H = 560
    WIPE_CELL = 14          # lưới ô vuông 14px để theo dõi vùng đã lau (80x40 ô)
    WIPE_TOWEL_W = 154      # kích thước khăn hiển thị
    WIPE_TOWEL_H = 98
    WIPE_GOAL = 0.95        # thực tế lau 95% là xong, UI quy đổi hiển thị 100%
    WIPE_RANGE = {"careful": 1.0, "rough": 0.55}  # tỉ lệ phạm vi lau so với khăn
    WIPE_PROB = {"careful": 1.0, "rough": 0.65}   # xác suất lau sạch mỗi ô mỗi lần quét
    WIPE_RETRY_COOLDOWN = 0.35                    # giãn cách tối thiểu trước khi tung xúc xắc lại 1 ô
    WIPE_HINT_THRESHOLD = 0.65                    # bắt đầu gợi ý sau 65%
    WIPE_HINT_IDLE_SEC = 5.0                      # sau 5s không lau được ô mới thì nháy gợi ý
    WIPE_HINT_BLINK_PERIOD = 0.8                  # mỗi nhịp fade vào/ra (0.8s)
    WIPE_HINT_BLINKS = 2                          # nhấp nháy 2 lần mỗi đợt
    WIPE_HINT_COLOR = "#a8740cd8"                 # vàng hổ phách tối hơn bản gốc

    def _make_rounded_hint_cell(cell, col):
        """Tạo ô vuông bo góc bằng các dải ngang không chồng lấn để alpha đều."""
        if "Composite" in globals():
            return Composite(
                (cell, cell),
                (2, 0), Solid(col, xysize=(cell - 4, 1)),
                (1, 1), Solid(col, xysize=(cell - 2, 1)),
                (0, 2), Solid(col, xysize=(cell, max(1, cell - 4))),
                (1, cell - 2), Solid(col, xysize=(cell - 2, 1)),
                (2, cell - 1), Solid(col, xysize=(cell - 4, 1)),
            )
        return Solid(col, xysize=(cell, cell))

    class WipeGrid(object):
        """Lưới theo dõi ô nào đã lau. Thuần Python, không dính Ren'Py."""
        def __init__(self, w, h, cell):
            self.cell = cell
            self.cols = (w + cell - 1) // cell
            self.rows = (h + cell - 1) // cell
            self.cells = [bytearray(self.cols) for _ in range(self.rows)]
            self.count = 0
            self.total = self.cols * self.rows

        def wipe_rect(self, cx, cy, half_w, half_h, prob=1.0, cooldowns=None, now=None):
            # Lau mọi ô có tâm nằm trong hình chữ nhật quanh (cx, cy); trả về số ô mới lau được
            cell = self.cell
            c0 = max(0, int((cx - half_w) // cell))
            c1 = min(self.cols - 1, int((cx + half_w) // cell))
            r0 = max(0, int((cy - half_h) // cell))
            r1 = min(self.rows - 1, int((cy + half_h) // cell))
            wiped = 0
            use_prob = (prob < 1.0)
            cur = 0.0 if (not use_prob or now is None) else now
            for r in range(r0, r1 + 1):
                ycenter = (r + 0.5) * cell
                if abs(ycenter - cy) > half_h:
                    continue
                row = self.cells[r]
                for c in range(c0, c1 + 1):
                    if abs((c + 0.5) * cell - cx) <= half_w and not row[c]:
                        if use_prob:
                            key = (r, c)
                            if cooldowns is not None:
                                prev_t = cooldowns.get(key)
                                if prev_t is not None and (cur - prev_t) < WIPE_RETRY_COOLDOWN:
                                    continue
                            if random.random() >= prob:
                                if cooldowns is not None:
                                    cooldowns[key] = cur
                                continue
                            if cooldowns is not None:
                                cooldowns.pop(key, None)
                        row[c] = 1
                        self.count += 1
                        wiped += 1
            return wiped

        def wipe_line(self, x0, y0, x1, y1, half_w, half_h, prob=1.0, cooldowns=None, now=None):
            # Lau dọc đường kéo chuột, chia nhỏ bước để kéo nhanh không bị sót
            dist = max(abs(x1 - x0), abs(y1 - y0))
            steps = max(1, int(dist / (self.cell / 2.0)))
            wiped = 0
            for i in range(steps + 1):
                t = i / float(steps)
                wiped += self.wipe_rect(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, half_w, half_h, prob=prob, cooldowns=cooldowns, now=now)
            return wiped

        def progress(self):
            return self.count / float(self.total)

    class WipeBoard(renpy.Displayable):
        def __init__(self, mode, **kwargs):
            super(WipeBoard, self).__init__(**kwargs)
            self.mode = mode if mode in WIPE_RANGE else "careful"
            size = (WIPE_IMG_W, WIPE_IMG_H)
            self.dirty = Transform("images/minigames/wipe_board_dirty.webp", size=size)
            self.clean = Transform("images/minigames/wipe_board_clean.webp", size=size)
            self.grid = WipeGrid(WIPE_IMG_W, WIPE_IMG_H, WIPE_CELL)
            self.pos = None         # vị trí khăn (None = chuột ngoài bảng)
            self.last = None        # vị trí lau lần trước (để nối đường kéo)
            self.pressing = False
            self._touch = bool(renpy.variant("touch") or ("ux_is_mobile_or_tablet" in globals() and ux_is_mobile_or_tablet()))
            r = WIPE_RANGE[self.mode]
            self.wipe_prob = WIPE_PROB[self.mode]
            self._cell_cooldowns = {}
            touch_boost = 1.15 if self._touch else 1.0
            self.half_w = WIPE_TOWEL_W * r * touch_boost / 2.0
            self.half_h = WIPE_TOWEL_H * r * touch_boost / 2.0
            self.towel_outer = Solid("#1d4ed8aa", xysize=(WIPE_TOWEL_W, WIPE_TOWEL_H))
            self.towel_inner = Solid("#93c5fdd0", xysize=(int(self.half_w * 2), int(self.half_h * 2)))
            self.hint_cell = _make_rounded_hint_cell(WIPE_CELL, WIPE_HINT_COLOR)
            now = time.monotonic()
            self.last_progress_time = now
            self.hint_anim_start = None
            self._last_motion_redraw = 0.0
            self._last_pct_ui = -1
            self._last_ui_sync = 0.0
            self._redraw_step = (1.0 / 30.0) if (("ux_is_low_perf_device" in globals() and ux_is_low_perf_device()) or ("ux_is_mobile_web" in globals() and ux_is_mobile_web())) else 0

        def _hint_blink_alpha(self, now):
            """Trả về (alpha, next_redraw_delay) cho gợi ý ô vàng tối nhấp nháy 2 lần mượt mà."""
            prog = self.grid.progress()
            if prog < WIPE_HINT_THRESHOLD or prog >= WIPE_GOAL:
                self.hint_anim_start = None
                return 0.0, None
            total_dur = WIPE_HINT_BLINK_PERIOD * WIPE_HINT_BLINKS
            if self.hint_anim_start is None:
                idle = now - self.last_progress_time
                if idle >= WIPE_HINT_IDLE_SEC:
                    self.hint_anim_start = now
                else:
                    return 0.0, max(0.1, min(0.5, WIPE_HINT_IDLE_SEC - idle))
            elapsed = now - self.hint_anim_start
            if elapsed >= total_dur:
                self.hint_anim_start = None
                self.last_progress_time = now
                return 0.0, 0.5
            phase = (elapsed % WIPE_HINT_BLINK_PERIOD) / WIPE_HINT_BLINK_PERIOD
            alpha = 0.5 - 0.5 * math.cos(2.0 * math.pi * phase)
            return alpha, self._redraw_step

        def render(self, width, height, st, at):
            rv = renpy.Render(WIPE_IMG_W, WIPE_IMG_H)
            dirty_r = renpy.render(self.dirty, WIPE_IMG_W, WIPE_IMG_H, st, at)
            clean_r = renpy.render(self.clean, WIPE_IMG_W, WIPE_IMG_H, st, at)
            rv.blit(dirty_r, (0, 0))

            # Chỗ đã lau: bỏ qua nhanh hàng trống và gộp các ô liền nhau để vẽ nhanh trên Mobile
            cell = WIPE_CELL
            for r in range(self.grid.rows):
                row = self.grid.cells[r]
                if 1 not in row:
                    continue
                c = 0
                while c < self.grid.cols:
                    if row[c]:
                        start = c
                        while c < self.grid.cols and row[c]:
                            c += 1
                        x0 = start * cell
                        y0 = r * cell
                        w0 = min(c * cell, WIPE_IMG_W) - x0
                        h0 = min(cell, WIPE_IMG_H - y0)
                        rv.blit(clean_r.subsurface((x0, y0, w0, h0)), (x0, y0))
                    else:
                        c += 1

            # Gợi ý ô phấn sót khi đạt >= 65% và đứng yên không lau thêm ô nào trong 5s (nháy mượt 2 lần)
            hint_alpha, next_redraw = self._hint_blink_alpha(time.monotonic())
            if hint_alpha > 0.02:
                hc_r = renpy.render(Transform(self.hint_cell, alpha=hint_alpha), cell, cell, st, at)
                for r in range(self.grid.rows):
                    row = self.grid.cells[r]
                    if 0 not in row:
                        continue
                    for c in range(self.grid.cols):
                        if not row[c]:
                            rv.blit(hc_r, (c * cell, r * cell))
            if next_redraw is not None:
                renpy.redraw(self, next_redraw)

            # Cái khăn: viền ngoài là cả tấm khăn, ô sáng ở giữa là vùng thật sự lau được
            if self.pos is not None:
                px, py = self.pos
                outer = renpy.render(self.towel_outer, WIPE_TOWEL_W, WIPE_TOWEL_H, st, at)
                rv.blit(outer, (px - WIPE_TOWEL_W / 2.0, py - WIPE_TOWEL_H / 2.0))
                iw = int(self.half_w * 2)
                ih = int(self.half_h * 2)
                inner = renpy.render(self.towel_inner, iw, ih, st, at)
                rv.blit(inner, (px - self.half_w, py - self.half_h))
            return rv

        def _move(self, x, y, force_redraw=False):
            now = time.monotonic()
            inside = (0 <= x < WIPE_IMG_W and 0 <= y < WIPE_IMG_H)
            self.pos = (x, y) if inside else None
            wiped = 0
            if inside and self.pressing:
                if self.last is None:
                    wiped = self.grid.wipe_rect(x, y, self.half_w, self.half_h, prob=self.wipe_prob, cooldowns=self._cell_cooldowns, now=now)
                else:
                    wiped = self.grid.wipe_line(self.last[0], self.last[1], x, y, self.half_w, self.half_h, prob=self.wipe_prob, cooldowns=self._cell_cooldowns, now=now)
                self.last = (x, y)
            elif not inside:
                self.last = None
            if wiped > 0:
                self.last_progress_time = now
                self.hint_anim_start = None
            pct = min(100, int((self.grid.progress() / WIPE_GOAL) * 100))
            if pct != self._last_pct_ui and (force_redraw or now < self._last_ui_sync or now - self._last_ui_sync >= 0.14):
                self._last_pct_ui = pct
                self._last_ui_sync = now
                renpy.restart_interaction()
            _low_wb = self._redraw_step > 0
            if force_redraw or not _low_wb:
                renpy.redraw(self, 0)
            elif now < self._last_motion_redraw or now - self._last_motion_redraw >= 0.033:
                self._last_motion_redraw = now
                renpy.redraw(self, 0)

        def event(self, ev, x, y, st):
            inside = (0 <= x < WIPE_IMG_W and 0 <= y < WIPE_IMG_H)
            near = (-48 <= x < WIPE_IMG_W + 48 and -48 <= y < WIPE_IMG_H + 48)
            if ev.type == pygame.MOUSEBUTTONDOWN and getattr(ev, "button", 1) == 1 and near:
                self.pressing = True
                self.last = None
                self._cell_cooldowns.clear()
                self._move(x, y, force_redraw=True)
            elif ev.type == pygame.MOUSEBUTTONUP and getattr(ev, "button", 1) == 1:
                self.pressing = False
                self.last = None
                self._cell_cooldowns.clear()
                if self._touch:
                    self.pos = None
                    renpy.redraw(self, 0)
            elif ev.type == pygame.MOUSEMOTION:
                if not self.pressing and inside and getattr(ev, "buttons", (0,)) and ev.buttons[0]:
                    self.pressing = True
                self._move(x, y)
            if self.grid.progress() >= WIPE_GOAL:
                return True     # kết thúc call_screen
            return None

        def visit(self):
            return [self.dirty, self.clean, self.towel_outer, self.towel_inner, self.hint_cell]


screen wipe_board_screen(mode):
    modal True
    zorder 95
    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()
    default board = WipeBoard(mode)
    $ _is_t_wb = ux_is_phone_ui() or renpy.variant("touch")

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "morning"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize (1340 if _is_t_wb else 1250)
        padding ((44, 28) if _is_t_wb else (44, 30))

        vbox:
            spacing 14
            xalign 0.5

            if mode == "careful":
                text _("Lau bảng bằng khăn đã giặt sạch") font FONT_DISPLAY_FALLBACK size (40 if _is_t_wb else 34) color "#f2c96b" xalign 0.5
                text (_("Chạm và kéo khăn trên bảng: lau đến đâu sạch đến đó!") if _is_t_wb else _("Giữ chuột trái và kéo khăn: lau đến đâu sạch đến đó!")) font FONT_HAND_FALLBACK size (30 if _is_t_wb else 25) color "#86efac" xalign 0.5 substitute False
            else:
                text _("Lau bảng bằng khăn còn dính phấn") font FONT_DISPLAY_FALLBACK size (40 if _is_t_wb else 34) color "#f2c96b" xalign 0.5
                text (_("Khăn nhúng qua loa nên vùng lau nhỏ hơn và dễ sót phấn (cần lau kỹ hơn). Chạm và kéo để lau!") if _is_t_wb else _("Khăn nhúng qua loa nên vùng lau nhỏ hơn và dễ sót phấn (cần lau kỹ hơn). Giữ chuột trái và kéo!")) font FONT_HAND_FALLBACK size (29 if _is_t_wb else 25) color "#fca5a5" xalign 0.5 text_align 0.5 substitute False

            frame:
                style "hud_card_locked"
                xalign 0.5
                padding (10, 10)
                add board

            $ pct = min(100, int((board.grid.progress() / WIPE_GOAL) * 100))
            $ bar_w = 720 if _is_t_wb else 600
            $ fill_w = max(1, min(bar_w - 4, int((bar_w - 4) * min(1.0, board.grid.progress() / WIPE_GOAL))))

            fixed:
                xsize bar_w
                ysize (22 if _is_t_wb else 18)
                xalign 0.5
                add Frame("gui/custom/hud_bar_bg.png", Borders(4, 2, 4, 2)) xysize (bar_w, 22 if _is_t_wb else 18)
                add Solid("#4ade80", xysize=(fill_w, 16 if _is_t_wb else 12)) xpos 2 ypos 3

            frame:
                style "hud_card"
                padding (24, 10)
                xalign 0.5
                text "{}: {}%".format(__("Đã lau"), pct) font FONT_MONO_BOLD size (27 if _is_t_wb else 22) color "#f7f4ee" substitute False


label run_wipe_board_minigame(mode="careful"):
    $ renpy.call_screen("wipe_board_screen", mode)
    $ renpy.notify(_("Bảng đã sạch bóng!"))
    return
