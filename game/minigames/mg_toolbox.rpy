## Minigame Sắp xếp hộp dụng cụ (19h-22h): ghép xong 3 hộp rồi xếp cả 3 hộp lên kệ tủ
##  - Hỗ trợ cả Kéo-Thả (PC) lẫn Chạm-Chọn-Đặt (điện thoại); bỏ hoàn toàn xoay chuột phải.
##  - Story gọi: call run_toolbox_pack_minigame(n) (n=1,2,3) rồi call run_toolbox_shelf_minigame

init python:
    import random
    import time

    TOOLBOX_LAYOUTS = {
        1: ["AABB", "ACCB", "DDCB"],
        2: ["AAABB", "CADDB", "CCDEE"],
        3: ["AABBB", "ACCDB", "ECDDF", "EEEFF"],
    }

    # chữ cái -> (tên đồ robot, màu chính, màu sáng, icon pixel 5x5)
    TOOLBOX_PARTS = {
        "A": ("Bánh răng", "#d97706", "#fbbf24", [".#.#.", "#####", "#.#.#", "#####", ".#.#."]),
        "B": ("Động cơ", "#2563eb", "#60a5fa", ["#####", "#...#", "#.###", "#...#", "#####"]),
        "C": ("Cảm biến", "#059669", "#34d399", [".....", "##.##", "##.##", ".....", "#####"]),
        "D": ("Pin", "#7c3aed", "#a78bfa", ["..#..", ".###.", ".#.#.", ".###.", ".###."]),
        "E": ("Cánh tay robot", "#dc2626", "#f87171", ["#...#", ".#.#.", "..#..", "..#..", ".###."]),
        "F": ("Bo mạch", "#0891b2", "#22d3ee", [".#.#.", "#####", ".###.", "#####", ".#.#."]),
    }

    class PackPuzzle(object):
        """Logic xếp hình vào hộp (không xoay mảnh, luôn giải được 100%)."""
        def __init__(self, layout_rows, seed=None):
            self.rows = len(layout_rows)
            self.cols = len(layout_rows[0])
            cells = {}
            for y, row in enumerate(layout_rows):
                for x, ch in enumerate(row):
                    cells.setdefault(ch, []).append((x, y))
            self.ids = sorted(cells)
            self.tray_order = list(self.ids)
            rng = random.Random(seed) if seed is not None else random
            rng.shuffle(self.tray_order)
            self.base = {}
            self.cells = {}
            self.pos = {}
            for pid in self.ids:
                normed = self._norm(cells[pid])
                self.base[pid] = normed
                self.cells[pid] = list(normed)
                self.pos[pid] = None

        @staticmethod
        def _norm(cells):
            mx = min(c[0] for c in cells)
            my = min(c[1] for c in cells)
            return sorted((c[0] - mx, c[1] - my) for c in cells)

        def size(self, pid):
            c = self.cells[pid]
            return (max(p[0] for p in c) + 1, max(p[1] for p in c) + 1)

        def occupied(self, ignore=None):
            occ = {}
            for pid in self.ids:
                if pid == ignore or self.pos[pid] is None:
                    continue
                gx, gy = self.pos[pid]
                for (x, y) in self.cells[pid]:
                    occ[(gx + x, gy + y)] = pid
            return occ

        def fits(self, pid, gx, gy):
            occ = self.occupied(ignore=pid)
            for (x, y) in self.cells[pid]:
                cx, cy = gx + x, gy + y
                if cx < 0 or cy < 0 or cx >= self.cols or cy >= self.rows or (cx, cy) in occ:
                    return False
            return True

        def place(self, pid, gx, gy):
            self.pos[pid] = (gx, gy)

        def remove(self, pid):
            self.pos[pid] = None

        def reset_all(self):
            for pid in self.ids:
                self.pos[pid] = None
            return None

        def filled(self):
            return len(self.occupied())

        def total(self):
            return self.rows * self.cols

        def done(self):
            return self.filled() == self.total()


init -1 python:
    import pygame

    TB_W, TB_H, TB_CELL = 1120, 500, 58
    TB_BOX_X, TB_TRAY_X = 56, 404
    TB_SLOT_W, TB_SLOT_H = 236, 240

    class _TBBase(renpy.Displayable):
        def __init__(self, **kwargs):
            super(_TBBase, self).__init__(**kwargs)
            self.solids = {}

        def visit(self):
            return list(self.solids.values())

        def _blit_solid(self, rv, color, w, h, x, y, st, at):
            key = (color, int(w), int(h))
            s = self.solids.get(key)
            if s is None:
                s = Solid(color, xysize=(int(w), int(h)))
                self.solids[key] = s
            rv.blit(renpy.render(s, int(w), int(h), st, at), (int(x), int(y)))

    class ToolboxPackBoard(_TBBase):
        def __init__(self, n, **kwargs):
            super(ToolboxPackBoard, self).__init__(**kwargs)
            self.puz = PackPuzzle(TOOLBOX_LAYOUTS[n])
            self.box_y = (TB_H - self.puz.rows * TB_CELL) // 2 + 12
            self.drag = None
            self.drag_prev_pos = None
            self.selected = None
            self.off = (0, 0)
            self.down_pos = (0, 0)
            self.moved = False
            self.mouse = (0, 0)
            self._last_drag_redraw = 0.0
            self._touch = bool(renpy.variant("touch") or ("ux_is_mobile_or_tablet" in globals() and ux_is_mobile_or_tablet()))
            self._drag_thresh = 24 if self._touch else 8

        def home(self, pid):
            i = self.puz.tray_order.index(pid)
            w, h = self.puz.size(pid)
            sx = TB_TRAY_X + (i % 3) * TB_SLOT_W
            sy = (i // 3) * TB_SLOT_H + 10
            return (sx + (TB_SLOT_W - w * TB_CELL) / 2.0, sy + (TB_SLOT_H - h * TB_CELL) / 2.0)

        def origin(self, pid):
            if pid == self.drag:
                return (self.mouse[0] - self.off[0], self.mouse[1] - self.off[1])
            if self.puz.pos[pid] is not None:
                gx, gy = self.puz.pos[pid]
                return (TB_BOX_X + gx * TB_CELL, self.box_y + gy * TB_CELL)
            return self.home(pid)

        def hit(self, x, y, exact=False):
            pad = 0 if exact else (12 if self._touch else 0)
            for pid in self.puz.ids:
                ox, oy = self.origin(pid)
                for (cx, cy) in self.puz.cells[pid]:
                    if ox + cx * TB_CELL - pad <= x < ox + (cx + 1) * TB_CELL + pad and oy + cy * TB_CELL - pad <= y < oy + (cy + 1) * TB_CELL + pad:
                        return pid
            return None

        def _snap_grid(self, pid):
            if self.drag == pid:
                ox, oy = self.origin(pid)
                return (int(round((ox - TB_BOX_X) / float(TB_CELL))), int(round((oy - self.box_y) / float(TB_CELL))))
            gx = int((self.mouse[0] - TB_BOX_X) // TB_CELL)
            gy = int((self.mouse[1] - self.box_y) // TB_CELL)
            w, h = self.puz.size(pid)
            return (gx - w // 2, gy - h // 2)

        def _mouse_in_box(self):
            p = self.puz
            return (TB_BOX_X - 24 <= self.mouse[0] <= TB_BOX_X + p.cols * TB_CELL + 24) and (self.box_y - 24 <= self.mouse[1] <= self.box_y + p.rows * TB_CELL + 24)

        def _draw_piece(self, rv, pid, st, at):
            ox, oy = self.origin(pid)
            _, base, light, icon = TOOLBOX_PARTS[pid]
            hl = (pid == self.drag or pid == self.selected)
            cells = self.puz.cells[pid]
            for idx, (cx, cy) in enumerate(cells):
                x, y = ox + cx * TB_CELL, oy + cy * TB_CELL
                if hl:
                    self._blit_solid(rv, "#fef08a", TB_CELL - 2, TB_CELL - 2, x + 1, y + 1, st, at)
                self._blit_solid(rv, "#090d14", TB_CELL - 6, TB_CELL - 6, x + 3, y + 3, st, at)
                self._blit_solid(rv, base, TB_CELL - 8, TB_CELL - 8, x + 4, y + 4, st, at)
                self._blit_solid(rv, light, TB_CELL - 16, 5, x + 8, y + 7, st, at)
                if idx == 0:
                    for ry, rstr in enumerate(icon):
                        for rx, ch in enumerate(rstr):
                            if ch == "#":
                                self._blit_solid(rv, "#ffffffcc", 4, 4, x + 19 + rx * 4, y + 20 + ry * 4, st, at)

        def render(self, width, height, st, at):
            rv = renpy.Render(TB_W, TB_H)
            p = self.puz
            bw, bh = p.cols * TB_CELL, p.rows * TB_CELL
            # Khung hộp dụng cụ STEM (tay cầm + vỏ kim loại + lưới ô)
            self._blit_solid(rv, "#64748b", 120, 14, TB_BOX_X + (bw - 120) // 2, self.box_y - 28, st, at)
            self._blit_solid(rv, "#0f172a", 84, 8, TB_BOX_X + (bw - 84) // 2, self.box_y - 22, st, at)
            self._blit_solid(rv, "#475569", bw + 24, bh + 24, TB_BOX_X - 12, self.box_y - 12, st, at)
            self._blit_solid(rv, "#f2c96b", bw + 10, bh + 10, TB_BOX_X - 5, self.box_y - 5, st, at)
            self._blit_solid(rv, "#0d131d", bw, bh, TB_BOX_X, self.box_y, st, at)
            for gy in range(p.rows):
                for gx in range(p.cols):
                    self._blit_solid(rv, "#162030", TB_CELL - 4, TB_CELL - 4, TB_BOX_X + gx * TB_CELL + 2, self.box_y + gy * TB_CELL + 2, st, at)
            # Bóng mờ xem trước khi kéo hoặc chạm chọn đưa vào vùng hộp
            active_pid = self.drag if self.drag is not None else self.selected
            if active_pid is not None and self._mouse_in_box():
                gx, gy = self._snap_grid(active_pid)
                ok = p.fits(active_pid, gx, gy)
                ghost_c = "#22c55e88" if ok else "#ef444488"
                for (cx, cy) in p.cells[active_pid]:
                    tx, ty = gx + cx, gy + cy
                    if 0 <= tx < p.cols and 0 <= ty < p.rows:
                        self._blit_solid(rv, ghost_c, TB_CELL - 4, TB_CELL - 4, TB_BOX_X + tx * TB_CELL + 2, self.box_y + ty * TB_CELL + 2, st, at)
            # Khay linh kiện bên phải
            self._blit_solid(rv, "#0a0f17", TB_W - TB_TRAY_X + 6, TB_H - 12, TB_TRAY_X - 6, 6, st, at)
            self._blit_solid(rv, "#1e293b", TB_W - TB_TRAY_X + 6, 2, TB_TRAY_X - 6, 6, st, at)
            for pid in p.ids:
                if pid != self.drag:
                    self._draw_piece(rv, pid, st, at)
            if self.drag is not None:
                self._draw_piece(rv, self.drag, st, at)
            return rv

        def _try_place_selected(self, x, y):
            pid = self.selected
            if pid is None:
                return False
            gx, gy = self._snap_grid(pid)
            if self.puz.fits(pid, gx, gy):
                self.puz.place(pid, gx, gy)
                self.selected = None
                return True
            cx = int((x - TB_BOX_X) // TB_CELL)
            cy = int((y - self.box_y) // TB_CELL)
            for dx in (0, -1, 1, -2):
                for dy in (0, -1, 1):
                    if self.puz.fits(pid, cx + dx, cy + dy):
                        self.puz.place(pid, cx + dx, cy + dy)
                        self.selected = None
                        return True
            return False

        def reset_board(self):
            self.puz.reset_all()
            self.selected = None
            self.drag = None
            renpy.redraw(self, 0)
            renpy.restart_interaction()
            return None

        def event(self, ev, x, y, st):
            if self.puz.done():
                return None
            if ev.type == pygame.MOUSEMOTION:
                self.mouse = (x, y)
                if self.drag is not None and (abs(x - self.down_pos[0]) > self._drag_thresh or abs(y - self.down_pos[1]) > self._drag_thresh):
                    self.moved = True
                if self.drag is not None or self.selected is not None:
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
                pid = self.hit(x, y, exact=(self.selected is not None and self._mouse_in_box()))
                if pid is not None and not (self.selected is not None and self._mouse_in_box() and self.puz.pos[pid] is not None and pid != self.selected):
                    ox, oy = self.origin(pid)
                    self.drag_prev_pos = self.puz.pos[pid]
                    self.puz.remove(pid)
                    self.drag = pid
                    self.off = (x - ox, y - oy)
                    renpy.redraw(self, 0)
                    if self.drag_prev_pos is not None:
                        renpy.restart_interaction()
                elif self.selected is not None and self._mouse_in_box():
                    if self._try_place_selected(x, y):
                        renpy.restart_interaction()
                    elif pid is not None:
                        ox, oy = self.origin(pid)
                        self.drag_prev_pos = self.puz.pos[pid]
                        self.puz.remove(pid)
                        self.drag = pid
                        self.off = (x - ox, y - oy)
                        renpy.restart_interaction()
                    renpy.redraw(self, 0)
            elif ev.type == pygame.MOUSEBUTTONUP and getattr(ev, "button", 1) == 1 and self.drag is not None:
                self.mouse = (x, y)
                pid = self.drag
                changed = False
                if self.moved:
                    gx, gy = self._snap_grid(pid)
                    if self.puz.fits(pid, gx, gy):
                        self.puz.place(pid, gx, gy)
                        changed = True
                    elif self.drag_prev_pos is not None:
                        changed = True
                    self.selected = None
                else:
                    if self.drag_prev_pos is not None:
                        self.selected = pid
                        changed = True
                    else:
                        self.selected = None if self.selected == pid else pid
                self.drag = None
                renpy.redraw(self, 0)
                if changed:
                    renpy.restart_interaction()
            return None


screen toolbox_pack_screen(n):
    modal True
    zorder 95
    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()
    default board = ToolboxPackBoard(n)
    $ _is_p_tb = ux_is_phone_ui()

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "morning"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize (1340 if _is_p_tb else 1240)
        padding ((42, 26) if _is_p_tb else (40, 26))

        vbox:
            spacing 10
            xalign 0.5

            text "{} {}/3".format(__("Xếp đồ vào hộp"), n) font FONT_DISPLAY_FALLBACK size (38 if _is_p_tb else 32) color "#f2c96b" xalign 0.5 substitute False
            text _("Kéo-thả hoặc chạm chọn linh kiện rồi chạm vào hộp để xếp vừa khít.") font FONT_HAND_FALLBACK size (28 if _is_p_tb else 23) color "#86efac" xalign 0.5

            hbox:
                spacing 20
                xalign 0.5
                for pid in board.puz.ids:
                    hbox:
                        spacing 7
                        add Solid(TOOLBOX_PARTS[pid][1], xysize=(20, 20)) yalign 0.5
                        text __(TOOLBOX_PARTS[pid][0]) font FONT_MONO_BOLD size (22 if _is_p_tb else 18) color "#f7f4ee" yalign 0.5 substitute False

            frame:
                style "hud_card_locked"
                xalign 0.5
                padding (10, 10)
                add board

            hbox:
                spacing 16
                xalign 0.5
                if board.puz.done():
                    text _("Hộp đã đầy gọn gàng!") font FONT_HAND_FALLBACK size (32 if _is_p_tb else 26) color "#86efac" yalign 0.5
                    textbutton (_("TIẾP TỤC") if n == 3 else _("HỘP TIẾP THEO")):
                        style "hud_btn_finish"
                        action Return(True)
                        padding ((60, 16) if _is_p_tb else (48, 12))
                        yminimum (74 if _is_p_tb else 54)
                        text_font FONT_MONO_BOLD
                        text_size (30 if _is_p_tb else 24)
                else:
                    frame:
                        style "hud_card"
                        padding (22, 10)
                        yalign 0.5
                        text "{}: {}/{}".format(__("Đã xếp"), board.puz.filled(), board.puz.total()) font FONT_MONO_BOLD size (26 if _is_p_tb else 21) color "#f7f4ee" substitute False
                    textbutton _("Xếp lại từ đầu"):
                        style "hud_btn_pill"
                        action Function(board.reset_board)
                        padding ((30, 14) if _is_p_tb else (22, 9))
                        yminimum (66 if _is_p_tb else 44)
                        text_size (26 if _is_p_tb else 20)


label run_toolbox_pack_minigame(n=1):
    $ renpy.call_screen("toolbox_pack_screen", n)
    return
