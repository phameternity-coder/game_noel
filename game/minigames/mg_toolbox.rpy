## Minigame Sắp xếp hộp dụng cụ (khung 19h-22h30), lặp 3 lần cho 3 hộp.
##  - Giai đoạn 1 "Xếp đồ vào hộp": kéo các mảnh đồ robot (như xếp hình) vào hộp cho KÍN, không chồng nhau.
##      Kéo bằng chuột trái, xoay mảnh bằng chuột phải hoặc phím R.
##  - Giai đoạn 2 "Xếp hộp vào kệ": kéo hộp số n vào đúng ngăn kệ số n (thứ tự ngăn xáo ngẫu nhiên).
## Story gọi: call run_toolbox_pack_minigame(n)  rồi  call run_toolbox_shelf_minigame(n)   (n = 1, 2, 3)
## Thời gian, stress do story tính như cũ. Chưa có ảnh texture: mỗi mảnh vẽ bằng ô màu, thay ảnh sau được.

init python:
    import random

    # Bố cục hộp: mỗi chữ cái là một mảnh ghép. Các mảnh ghép khít đúng hộp, nên luôn giải được.
    TOOLBOX_LAYOUTS = {
        1: ["AABB",
            "ACCB",
            "DDCB"],
        2: ["AAABB",
            "CADDB",
            "CCDEE"],
        3: ["AABBB",
            "ACCDB",
            "ECDDF",
            "EEEFF"],
    }

    # chữ cái -> (tên đồ robot, màu ô, màu sáng ở giữa ô)
    TOOLBOX_PARTS = {
        "A": ("Bánh răng", "#d97706", "#fbbf24"),
        "B": ("Động cơ", "#2563eb", "#60a5fa"),
        "C": ("Cảm biến", "#059669", "#34d399"),
        "D": ("Pin", "#7c3aed", "#a78bfa"),
        "E": ("Cánh tay robot", "#dc2626", "#f87171"),
        "F": ("Bo mạch", "#0891b2", "#22d3ee"),
    }

    class PackPuzzle(object):
        """Logic xếp hình vào hộp. Thuần Python, không dính Ren'Py."""
        def __init__(self, layout_rows):
            self.rows = len(layout_rows)
            self.cols = len(layout_rows[0])
            cells = {}
            for y, row in enumerate(layout_rows):
                for x, ch in enumerate(row):
                    cells.setdefault(ch, []).append((x, y))
            self.ids = sorted(cells)
            self.base = {}          # hướng gốc của từng mảnh (lúc khít hộp)
            self.anchor = {}        # vị trí đặt đúng trong hộp (dùng để kiểm tra/gợi ý)
            self.cells = {}         # hướng hiện tại
            self.pos = {}           # None = đang ở khay, (gx, gy) = đã đặt trong hộp
            for pid in self.ids:
                self.anchor[pid] = (min(c[0] for c in cells[pid]), min(c[1] for c in cells[pid]))
                self.base[pid] = self._norm(cells[pid])
                c = self.base[pid]
                for _ in range(random.randint(1, 3)):   # xoay ngẫu nhiên để phải tự xoay lại
                    c = self._rot(c)
                self.cells[pid] = c
                self.pos[pid] = None

        @staticmethod
        def _norm(cells):
            mx = min(c[0] for c in cells)
            my = min(c[1] for c in cells)
            return sorted((c[0] - mx, c[1] - my) for c in cells)

        def _rot(self, cells):
            return self._norm([(-y, x) for (x, y) in cells])

        def rotate(self, pid):
            self.cells[pid] = self._rot(self.cells[pid])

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
                if cx < 0 or cy < 0 or cx >= self.cols or cy >= self.rows:
                    return False
                if (cx, cy) in occ:
                    return False
            return True

        def place(self, pid, gx, gy):
            self.pos[pid] = (gx, gy)

        def remove(self, pid):
            self.pos[pid] = None

        def filled(self):
            return len(self.occupied())

        def total(self):
            return self.rows * self.cols

        def done(self):
            return self.filled() == self.total()

    class ShelfPuzzle(object):
        """Logic xếp hộp số n vào ngăn kệ số n."""
        def __init__(self, n):
            self.n = n
            self.labels = [1, 2, 3]
            random.shuffle(self.labels)     # thứ tự ngăn trên kệ xáo ngẫu nhiên
            self.placed = None              # chỉ số ngăn đã đặt đúng
            self.mistakes = 0

        def drop(self, slot_idx):
            if self.labels[slot_idx] == self.n:
                self.placed = slot_idx
                return True
            self.mistakes += 1
            return False

        def done(self):
            return self.placed is not None


init python:
    import pygame

    TB_W = 1120             # kích thước vùng chơi giai đoạn 1
    TB_H = 520
    TB_CELL = 60
    TB_BOX_X = 50
    TB_TRAY_X = 410
    TB_SLOT_W = 236
    TB_SLOT_H = 250

    TS_W = 1120             # kích thước vùng chơi giai đoạn 2
    TS_H = 400
    TS_SLOT_W = 300
    TS_SLOT_H = 170
    TS_BOX_W = 200
    TS_BOX_H = 110

    class _TBBase(renpy.Displayable):
        def __init__(self, **kwargs):
            super(_TBBase, self).__init__(**kwargs)
            self.solids = {}

        def _blit_solid(self, rv, color, w, h, x, y, st, at):
            key = (color, int(w), int(h))
            s = self.solids.get(key)
            if s is None:
                s = Solid(color, xysize=(int(w), int(h)))
                self.solids[key] = s
            rv.blit(renpy.render(s, int(w), int(h), st, at), (x, y))

    class ToolboxPackBoard(_TBBase):
        def __init__(self, n, **kwargs):
            super(ToolboxPackBoard, self).__init__(**kwargs)
            self.puz = PackPuzzle(TOOLBOX_LAYOUTS[n])
            self.box_y = (TB_H - self.puz.rows * TB_CELL) // 2
            self.drag = None
            self.off = (0, 0)
            self.mouse = (0, 0)

        def home(self, pid):
            i = self.puz.ids.index(pid)
            w, h = self.puz.size(pid)
            sx = TB_TRAY_X + (i % 3) * TB_SLOT_W
            sy = (i // 3) * TB_SLOT_H
            return (sx + (TB_SLOT_W - w * TB_CELL) / 2.0, sy + (TB_SLOT_H - h * TB_CELL) / 2.0)

        def origin(self, pid):
            if pid == self.drag:
                return (self.mouse[0] - self.off[0], self.mouse[1] - self.off[1])
            if self.puz.pos[pid] is not None:
                gx, gy = self.puz.pos[pid]
                return (TB_BOX_X + gx * TB_CELL, self.box_y + gy * TB_CELL)
            return self.home(pid)

        def hit(self, x, y):
            for pid in self.puz.ids:
                ox, oy = self.origin(pid)
                for (cx, cy) in self.puz.cells[pid]:
                    if ox + cx * TB_CELL <= x < ox + (cx + 1) * TB_CELL and oy + cy * TB_CELL <= y < oy + (cy + 1) * TB_CELL:
                        return pid
            return None

        def _draw_piece(self, rv, pid, st, at):
            ox, oy = self.origin(pid)
            base = TOOLBOX_PARTS[pid][1]
            light = TOOLBOX_PARTS[pid][2]
            for (cx, cy) in self.puz.cells[pid]:
                x = ox + cx * TB_CELL
                y = oy + cy * TB_CELL
                self._blit_solid(rv, base, TB_CELL - 4, TB_CELL - 4, x + 2, y + 2, st, at)
                self._blit_solid(rv, light, TB_CELL - 24, TB_CELL - 24, x + 12, y + 12, st, at)

        def render(self, width, height, st, at):
            rv = renpy.Render(TB_W, TB_H)
            p = self.puz
            bw = p.cols * TB_CELL
            bh = p.rows * TB_CELL
            # Hộp: viền vàng + ô nền tối
            self._blit_solid(rv, "#f2c96b", bw + 12, bh + 12, TB_BOX_X - 6, self.box_y - 6, st, at)
            for gy in range(p.rows):
                for gx in range(p.cols):
                    self._blit_solid(rv, "#162030", TB_CELL - 2, TB_CELL - 2,
                                    TB_BOX_X + gx * TB_CELL + 1, self.box_y + gy * TB_CELL + 1, st, at)
            # Khay chứa mảnh
            self._blit_solid(rv, "#0b111a", TB_W - TB_TRAY_X + 10, TB_H, TB_TRAY_X - 10, 0, st, at)
            # Vẽ mảnh: không kéo trước, mảnh đang kéo sau cùng (nằm trên)
            for pid in p.ids:
                if pid != self.drag:
                    self._draw_piece(rv, pid, st, at)
            if self.drag is not None:
                self._draw_piece(rv, self.drag, st, at)
            return rv

        def _rotate_drag(self):
            pid = self.drag
            self.puz.rotate(pid)
            w, h = self.puz.size(pid)
            self.off = (w * TB_CELL / 2.0, h * TB_CELL / 2.0)   # giữ mảnh dính vào con trỏ

        def _drop(self):
            pid = self.drag
            ox = self.mouse[0] - self.off[0]
            oy = self.mouse[1] - self.off[1]
            gx = int(round((ox - TB_BOX_X) / float(TB_CELL)))
            gy = int(round((oy - self.box_y) / float(TB_CELL)))
            if self.puz.fits(pid, gx, gy):
                self.puz.place(pid, gx, gy)
            self.drag = None    # không đặt được thì mảnh tự về khay

        def event(self, ev, x, y, st):
            if self.puz.done():
                return None
            if ev.type == pygame.MOUSEMOTION:
                self.mouse = (x, y)
                if self.drag is not None:
                    renpy.redraw(self, 0)
            elif ev.type == pygame.MOUSEBUTTONDOWN:
                self.mouse = (x, y)
                if ev.button == 1 and self.drag is None:
                    pid = self.hit(x, y)
                    if pid is not None:
                        ox, oy = self.origin(pid)
                        self.puz.remove(pid)
                        self.drag = pid
                        self.off = (x - ox, y - oy)
                        renpy.redraw(self, 0)
                elif ev.button == 3:
                    if self.drag is not None:
                        self._rotate_drag()
                    else:
                        pid = self.hit(x, y)
                        if pid is not None and self.puz.pos[pid] is None:
                            self.puz.rotate(pid)
                    renpy.redraw(self, 0)
            elif ev.type == pygame.MOUSEBUTTONUP and ev.button == 1 and self.drag is not None:
                self.mouse = (x, y)
                self._drop()
                renpy.redraw(self, 0)
            elif ev.type == pygame.KEYDOWN and ev.key == pygame.K_r and self.drag is not None:
                self._rotate_drag()
                renpy.redraw(self, 0)
            return None

    class ToolboxShelfBoard(_TBBase):
        def __init__(self, n, **kwargs):
            super(ToolboxShelfBoard, self).__init__(**kwargs)
            self.puz = ShelfPuzzle(n)
            self.msg = ""
            self.drag = False
            self.off = (0, 0)
            self.mouse = (0, 0)
            self.slot_x0 = (TS_W - 3 * TS_SLOT_W - 2 * 60) // 2
            self.slot_y = 30
            self.home = ((TS_W - TS_BOX_W) / 2.0, TS_H - TS_BOX_H - 20)
            self.slot_text = []
            font = getattr(store, "FONT_MONO_BOLD", None)
            for lab in self.puz.labels:
                kw = {"size": 30, "color": "#f7f4ee"}
                if font:
                    kw["font"] = font
                self.slot_text.append(Text("NGĂN {}".format(lab), **kw))
            bkw = {"size": 30, "color": "#fef3c7"}
            if font:
                bkw["font"] = font
            self.box_text = Text("HỘP {}".format(n), **bkw)

        def slot_rect(self, i):
            return (self.slot_x0 + i * (TS_SLOT_W + 60), self.slot_y, TS_SLOT_W, TS_SLOT_H)

        def box_origin(self):
            if self.drag:
                return (self.mouse[0] - self.off[0], self.mouse[1] - self.off[1])
            if self.puz.placed is not None:
                sx, sy, sw, sh = self.slot_rect(self.puz.placed)
                return (sx + (sw - TS_BOX_W) / 2.0, sy + sh - TS_BOX_H - 12)
            return self.home

        def render(self, width, height, st, at):
            rv = renpy.Render(TS_W, TS_H)
            # Kệ: 3 ngăn
            for i in range(3):
                sx, sy, sw, sh = self.slot_rect(i)
                self._blit_solid(rv, "#f2c96b", sw + 8, sh + 8, sx - 4, sy - 4, st, at)
                self._blit_solid(rv, "#162030", sw, sh, sx, sy, st, at)
                t = renpy.render(self.slot_text[i], sw, sh, st, at)
                tw, th = t.get_size()
                rv.blit(t, (sx + (sw - tw) / 2.0, sy + 12))
            # Hộp
            bx, by = self.box_origin()
            self._blit_solid(rv, "#b47b44", TS_BOX_W, TS_BOX_H, bx, by, st, at)
            self._blit_solid(rv, "#7c4d25", TS_BOX_W, 22, bx, by, st, at)
            t = renpy.render(self.box_text, TS_BOX_W, TS_BOX_H, st, at)
            tw, th = t.get_size()
            rv.blit(t, (bx + (TS_BOX_W - tw) / 2.0, by + (TS_BOX_H - th) / 2.0 + 8))
            return rv

        def _inside_box(self, x, y):
            bx, by = self.box_origin()
            return bx <= x < bx + TS_BOX_W and by <= y < by + TS_BOX_H

        def _drop(self):
            bx, by = self.box_origin()
            cx = bx + TS_BOX_W / 2.0
            cy = by + TS_BOX_H / 2.0
            self.drag = False
            for i in range(3):
                sx, sy, sw, sh = self.slot_rect(i)
                if sx <= cx < sx + sw and sy <= cy < sy + sh:
                    if self.puz.drop(i):
                        self.msg = "ok"
                    else:
                        self.msg = "wrong"
                    return
            self.msg = ""

        def event(self, ev, x, y, st):
            if self.puz.done():
                return None
            if ev.type == pygame.MOUSEMOTION:
                self.mouse = (x, y)
                if self.drag:
                    renpy.redraw(self, 0)
            elif ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                self.mouse = (x, y)
                if self._inside_box(x, y):
                    bx, by = self.box_origin()
                    self.drag = True
                    self.off = (x - bx, y - by)
                    self.msg = ""
                    renpy.redraw(self, 0)
            elif ev.type == pygame.MOUSEBUTTONUP and ev.button == 1 and self.drag:
                self.mouse = (x, y)
                self._drop()
                renpy.redraw(self, 0)
            return None

    def toolbox_tick():
        # Chạy 10 lần/giây để chữ trạng thái được vẽ lại
        return None


screen toolbox_pack_screen(n):
    modal True
    zorder 95
    default board = ToolboxPackBoard(n)

    timer 0.1 repeat True action Function(toolbox_tick)

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "morning"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 1250
        padding (44, 30)

        vbox:
            spacing 12
            xalign 0.5

            text "{} {}/3".format(__("Xếp đồ vào hộp"), n) font FONT_DISPLAY_FALLBACK size 34 color "#f2c96b" xalign 0.5 substitute False
            text _("Kéo mảnh đồ robot vào hộp cho kín. Chuột phải hoặc phím R để xoay mảnh.") font FONT_HAND_FALLBACK size 25 color "#86efac" xalign 0.5

            hbox:
                spacing 22
                xalign 0.5
                for pid in board.puz.ids:
                    hbox:
                        spacing 8
                        add Solid(TOOLBOX_PARTS[pid][1], xysize=(20, 20)) yalign 0.5
                        text __(TOOLBOX_PARTS[pid][0]) font FONT_MONO_BOLD size 20 color "#f7f4ee" yalign 0.5 substitute False

            frame:
                style "hud_card_locked"
                xalign 0.5
                padding (10, 10)
                add board

            if board.puz.done():
                text _("Hộp đã đầy gọn gàng!") font FONT_HAND_FALLBACK size 28 color "#86efac" xalign 0.5
                textbutton _("TIẾP TỤC"):
                    style "hud_btn_success"
                    action Return(True)
                    xalign 0.5
                    padding (60, 14)
                    yminimum 60
                    text_font FONT_MONO_BOLD
                    text_size 27
                    text_color "#ffffff"
            else:
                frame:
                    style "hud_card"
                    padding (20, 8)
                    xalign 0.5
                    text "{}: {}/{}".format(__("Đã xếp"), board.puz.filled(), board.puz.total()) font FONT_MONO_BOLD size 22 color "#f7f4ee" substitute False


screen toolbox_shelf_screen(n):
    modal True
    zorder 95
    default board = ToolboxShelfBoard(n)

    timer 0.1 repeat True action Function(toolbox_tick)

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "morning"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 1250
        padding (44, 30)

        vbox:
            spacing 14
            xalign 0.5

            text "{} {}/3".format(__("Xếp hộp vào kệ"), n) font FONT_DISPLAY_FALLBACK size 34 color "#f2c96b" xalign 0.5 substitute False
            text "{} {} {} {}".format(__("Kéo hộp số"), n, __("vào đúng ngăn số"), n) font FONT_HAND_FALLBACK size 25 color "#86efac" xalign 0.5 substitute False

            frame:
                style "hud_card_locked"
                xalign 0.5
                padding (10, 10)
                add board

            if board.puz.done():
                text _("Hộp đã nằm đúng ngăn!") font FONT_HAND_FALLBACK size 28 color "#86efac" xalign 0.5
                textbutton _("TIẾP TỤC"):
                    style "hud_btn_success"
                    action Return(True)
                    xalign 0.5
                    padding (60, 14)
                    yminimum 60
                    text_font FONT_MONO_BOLD
                    text_size 27
                    text_color "#ffffff"
            elif board.msg == "wrong":
                text _("Sai ngăn rồi, xem lại số trên ngăn nhé!") font FONT_HAND_FALLBACK size 26 color "#fca5a5" xalign 0.5
            else:
                text _("Giữ chuột trái để kéo hộp.") font FONT_HAND_FALLBACK size 24 color "#cbd5e1" xalign 0.5


## Giai đoạn 1: xếp đồ vào hộp số n (n = 1, 2, 3)
label run_toolbox_pack_minigame(n=1):
    $ renpy.call_screen("toolbox_pack_screen", n)
    return

## Giai đoạn 2: xếp hộp số n vào ngăn kệ số n
label run_toolbox_shelf_minigame(n=1):
    $ renpy.call_screen("toolbox_shelf_screen", n)
    return
