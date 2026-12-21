## Minigame Lau bảng (khung 17h-19h): giữ chuột trái và kéo khăn để lau sạch nét bút
##  - mode "careful" (giặt kĩ):       khăn lau đến đâu sạch đến đó
##  - mode "rough"   (chỉ nhúng nước): phạm vi lau giảm 50%, kích thước khăn vẫn giữ nguyên
## Minigame chỉ lo phần chơi. Thời gian, stress vẫn do story gọi như cũ.
## Ảnh: images/minigames/wipe_board_dirty.webp (trước khi lau), wipe_board_clean.webp (sau khi lau)
## Giao diện dùng style mới của UI (hud_panel, hud_card, FONT_*), giống mg_push_table.

init python:
    import pygame
    import time

    WIPE_IMG_W = 1120       # kích thước bảng hiển thị (px). Ảnh gốc 1600x800 được thu nhỏ về cỡ này
    WIPE_IMG_H = 560
    WIPE_CELL = 14          # lưới ô vuông 14px để theo dõi vùng đã lau (80x40 ô)
    WIPE_TOWEL_W = 154      # kích thước khăn hiển thị
    WIPE_TOWEL_H = 98
    WIPE_GOAL = 1.0         # lau sạch 100% bảng mới hoàn thành
    WIPE_RANGE = {"careful": 1.0, "rough": 0.5}   # tỉ lệ phạm vi lau so với khăn

    class WipeGrid(object):
        """Lưới theo dõi ô nào đã lau. Thuần Python, không dính Ren'Py."""
        def __init__(self, w, h, cell):
            self.cell = cell
            self.cols = (w + cell - 1) // cell
            self.rows = (h + cell - 1) // cell
            self.cells = [bytearray(self.cols) for _ in range(self.rows)]
            self.count = 0
            self.total = self.cols * self.rows

        def wipe_rect(self, cx, cy, half_w, half_h):
            # Lau mọi ô có tâm nằm trong hình chữ nhật quanh (cx, cy)
            cell = self.cell
            c0 = max(0, int((cx - half_w) // cell))
            c1 = min(self.cols - 1, int((cx + half_w) // cell))
            r0 = max(0, int((cy - half_h) // cell))
            r1 = min(self.rows - 1, int((cy + half_h) // cell))
            for r in range(r0, r1 + 1):
                ycenter = (r + 0.5) * cell
                if abs(ycenter - cy) > half_h:
                    continue
                row = self.cells[r]
                for c in range(c0, c1 + 1):
                    if abs((c + 0.5) * cell - cx) <= half_w and not row[c]:
                        row[c] = 1
                        self.count += 1

        def wipe_line(self, x0, y0, x1, y1, half_w, half_h):
            # Lau dọc đường kéo chuột, chia nhỏ bước để kéo nhanh không bị sót
            dist = max(abs(x1 - x0), abs(y1 - y0))
            steps = max(1, int(dist / (self.cell / 2.0)))
            for i in range(steps + 1):
                t = i / float(steps)
                self.wipe_rect(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, half_w, half_h)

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
            touch_boost = 1.15 if self._touch else 1.0
            self.half_w = WIPE_TOWEL_W * r * touch_boost / 2.0
            self.half_h = WIPE_TOWEL_H * r * touch_boost / 2.0
            self.towel_outer = Solid("#1d4ed8aa", xysize=(WIPE_TOWEL_W, WIPE_TOWEL_H))
            self.towel_inner = Solid("#93c5fdd0", xysize=(int(self.half_w * 2), int(self.half_h * 2)))
            self.hint_cell = Solid("#f2c96bcc", xysize=(WIPE_CELL, WIPE_CELL))
            self._last_motion_redraw = 0.0
            self._last_pct_ui = -1
            self._last_ui_sync = 0.0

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

            # Gợi ý nhẹ các ô phấn còn sót khi đạt >= 96% để lau đủ 100% dễ dàng hơn
            if 0.96 <= self.grid.progress() < 1.0:
                hc_r = renpy.render(self.hint_cell, cell, cell, st, at)
                for r in range(self.grid.rows):
                    row = self.grid.cells[r]
                    if 0 not in row:
                        continue
                    for c in range(self.grid.cols):
                        if not row[c]:
                            rv.blit(hc_r, (c * cell, r * cell))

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
            inside = (0 <= x < WIPE_IMG_W and 0 <= y < WIPE_IMG_H)
            self.pos = (x, y) if inside else None
            if inside and self.pressing:
                if self.last is None:
                    self.grid.wipe_rect(x, y, self.half_w, self.half_h)
                else:
                    self.grid.wipe_line(self.last[0], self.last[1], x, y, self.half_w, self.half_h)
                self.last = (x, y)
            elif not inside:
                self.last = None
            now = time.monotonic()
            pct = int(self.grid.progress() * 100)
            if pct != self._last_pct_ui and (force_redraw or now - self._last_ui_sync >= 0.14):
                self._last_pct_ui = pct
                self._last_ui_sync = now
                renpy.restart_interaction()
            _low_wb = ("ux_is_low_perf_device" in globals() and ux_is_low_perf_device()) or ("ux_is_mobile_web" in globals() and ux_is_mobile_web())
            if force_redraw or not _low_wb:
                renpy.redraw(self, 0)
            elif now - self._last_motion_redraw >= 0.033:
                self._last_motion_redraw = now
                renpy.redraw(self, 0)

        def event(self, ev, x, y, st):
            inside = (0 <= x < WIPE_IMG_W and 0 <= y < WIPE_IMG_H)
            near = (-48 <= x < WIPE_IMG_W + 48 and -48 <= y < WIPE_IMG_H + 48)
            if ev.type == pygame.MOUSEBUTTONDOWN and getattr(ev, "button", 1) == 1 and near:
                self.pressing = True
                self.last = None
                self._move(x, y, force_redraw=True)
            elif ev.type == pygame.MOUSEBUTTONUP and getattr(ev, "button", 1) == 1:
                self.pressing = False
                self.last = None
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

    def wipe_tick():
        return None


screen wipe_board_screen(mode):
    modal True
    zorder 95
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
                text (_("Khăn chỉ nhúng qua loa nên chỉ lau được vùng sáng ở giữa khăn. Chạm và kéo để lau!") if _is_t_wb else _("Khăn chỉ nhúng qua loa nên chỉ lau được vùng sáng ở giữa khăn. Giữ chuột trái và kéo!")) font FONT_HAND_FALLBACK size (29 if _is_t_wb else 25) color "#fca5a5" xalign 0.5 text_align 0.5 substitute False

            frame:
                style "hud_card_locked"
                xalign 0.5
                padding (10, 10)
                add board

            $ pct = int(board.grid.progress() * 100)
            $ goal_pct = int(WIPE_GOAL * 100)
            $ bar_w = 720 if _is_t_wb else 600
            $ fill_w = max(1, min(bar_w - 4, int((bar_w - 4) * board.grid.progress() / WIPE_GOAL)))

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
                text "{}: {}% ({} {}%)".format(__("Đã lau"), pct, __("cần"), goal_pct) font FONT_MONO_BOLD size (27 if _is_t_wb else 22) color "#f7f4ee" substitute False


label run_wipe_board_minigame(mode="careful"):
    $ renpy.call_screen("wipe_board_screen", mode)
    $ renpy.notify(_("Bảng đã sạch bóng!"))
    return
