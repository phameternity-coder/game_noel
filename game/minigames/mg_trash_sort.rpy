## Minigame Phân loại rác (khu tập kết rác Dãy C - PC4)
##  - 6 món rác: 3 vô cơ, 1 hữu cơ, 2 tái chế. Chọn món rồi bấm vào thùng để bỏ vào.
##  - Có thể bấm trực tiếp vào món nằm trong thùng để lấy ra lại trước khi xác nhận.
##  - Xác nhận đúng hết 6/6 => trả về True (mở sự kiện nhặt thẻ tên trong góc thùng rác).
##  - Sai bất kỳ món nào => trả về False (không có sự kiện thẻ tên).

init python:
    import random

    # (tên hiển thị, loại). Loại: "organic" = hữu cơ, "recycle" = tái chế, "inorganic" = vô cơ
    TRASH_ITEMS = [
        ("Vỏ chuối", "organic"),
        ("Chai nhựa", "recycle"),
        ("Giấy nháp cũ", "recycle"),
        ("Vỏ gói snack", "inorganic"),
        ("Khăn giấy bẩn", "inorganic"),
        ("Cục tẩy mòn", "inorganic"),
    ]

    # (loại, tiêu đề, mô tả gợi ý, màu thành thùng, màu nền trong, màu sáng hover)
    TRASH_BINS = [
        ("organic", "HỮU CƠ", "Thức ăn thừa, vỏ trái cây", "#22c55e", "#14532d", "#4ade80"),
        ("recycle", "TÁI CHẾ", "Giấy, nhựa, kim loại sạch", "#3b82f6", "#1e3a8a", "#60a5fa"),
        ("inorganic", "VÔ CƠ", "Rác còn lại, không tái chế được", "#94a3b8", "#27272a", "#cbd5e1"),
    ]

    _TRASH_PIXEL_ARTS = {
        "Vỏ chuối": (
            [
                "....YY..",
                "...YY...",
                "..YYYY..",
                ".YY.YYY.",
                "YY...YYY",
                "Y.....YY",
            ],
            {"Y": "#facc15"},
        ),
        "Chai nhựa": (
            [
                "...CC...",
                "...BB...",
                "..BBBB..",
                "..BWWB..",
                "..BBBB..",
                "..BBBB..",
                "..BBBB..",
            ],
            {"C": "#f8fafc", "B": "#38bdf8", "W": "#bae6fd"},
        ),
        "Giấy nháp cũ": (
            [
                ".PPPPPP.",
                ".PBBBBP.",
                ".PPPPPP.",
                ".PBBBBP.",
                ".PPPPPP.",
                ".PBBPPP.",
                ".PPPPPP.",
            ],
            {"P": "#f1f5f9", "B": "#64748b"},
        ),
        "Vỏ gói snack": (
            [
                "RRRRRRRR",
                ".ROOOOR.",
                ".ROYYOR.",
                ".ROOOOR.",
                ".RRRRRR.",
                "RRRRRRRR",
            ],
            {"R": "#ef4444", "O": "#fb923c", "Y": "#fef08a"},
        ),
        "Khăn giấy bẩn": (
            [
                "..TTTT..",
                ".TTBBTT.",
                "TTTTBTTT",
                ".TTTBBT.",
                "..TTTT..",
            ],
            {"T": "#f5f0e1", "B": "#a16207"},
        ),
        "Cục tẩy mòn": (
            [
                "..PPPP..",
                ".PPPPPP.",
                ".BBBBBB.",
                ".BBBBBB.",
                ".BBBB...",
            ],
            {"P": "#f472b6", "B": "#60a5fa"},
        ),
    }

    def _build_trash_icon(name, px=4):
        rows, pal = _TRASH_PIXEL_ARTS.get(
            name,
            ([".GGGG.", "GWWWWG", "GWWWWG", ".GGGG."], {"G": "#94a3b8", "W": "#e2e8f0"}),
        )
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
        return Fixed(*children, xysize=(w, h))

    _TRASH_ICON_CACHE = {}

    def get_trash_icon(name, px=4):
        key = (name, px)
        if key not in _TRASH_ICON_CACHE:
            _TRASH_ICON_CACHE[key] = _build_trash_icon(name, px)
        return _TRASH_ICON_CACHE[key]

    class CutawayTrashBinVisual(renpy.Displayable):
        """Vẽ mặt cắt thùng rác hình thang cân bỏ đáy lớn (miệng trên mở rộng, đáy dưới hẹp)."""

        def __init__(self, wall_col, fill_col, hover_col, highlighted=False):
            super(CutawayTrashBinVisual, self).__init__()
            self.wall_col = wall_col
            self.fill_col = fill_col
            self.hover_col = hover_col
            self.highlighted = bool(highlighted)
            self._solids = {}
            self._bin_cache = {}
            self.width = 360
            self.height = 264

        def _solid(self, col):
            d = self._solids.get(col)
            if d is None:
                d = Solid(col)
                self._solids[col] = d
            return d

        def _get_bin_disp(self, active_hl):
            key = bool(active_hl)
            disp = self._bin_cache.get(key)
            if disp is not None:
                return disp
            top_y, bot_y = 12, 254
            h = bot_y - top_y
            top_left, top_right = 14, 346
            inset = 36
            wall_t = 6
            wall_c = self.hover_col if key else self.wall_col
            fill_c = self.fill_col + ("9a" if key else "66")
            rim_c = "#f2c96b" if key else wall_c
            children = []
            for y in range(top_y, bot_y - 4, 2):
                t = (y - top_y) / float(h)
                lx = int(round(top_left + inset * t))
                rx = int(round(top_right - inset * t))
                inner_w = max(2, rx - lx - wall_t * 2)
                children.append(Transform(Solid(fill_c, xysize=(inner_w, 2)), xpos=lx + wall_t, ypos=y))
                children.append(Transform(Solid(wall_c, xysize=(wall_t, 2)), xpos=lx, ypos=y))
                children.append(Transform(Solid(wall_c, xysize=(wall_t, 2)), xpos=rx - wall_t, ypos=y))
            children.append(Transform(Solid(rim_c, xysize=(18, 6)), xpos=top_left - 6, ypos=top_y - 2))
            children.append(Transform(Solid(rim_c, xysize=(18, 6)), xpos=top_right - 12, ypos=top_y - 2))
            bot_left = top_left + inset
            bot_w = (top_right - inset) - bot_left
            children.append(Transform(Solid(wall_c, xysize=(bot_w, 7)), xpos=bot_left, ypos=bot_y - 6))
            children.append(Transform(Solid("#0b111a88", xysize=(max(2, bot_w - 16), 3)), xpos=bot_left + 8, ypos=bot_y - 9))
            fx = Fixed(*children, xysize=(self.width, self.height))
            disp = Flatten(fx) if "Flatten" in globals() else fx
            self._bin_cache[key] = disp
            return disp

        def visit(self):
            return list(self._solids.values()) + list(self._bin_cache.values())

        def set_highlighted(self, hl):
            val = bool(hl)
            if self.highlighted != val:
                self.highlighted = val
                renpy.redraw(self, 0)

        def render(self, width, height, st, at):
            r = renpy.Render(self.width, self.height)
            r.blit(renpy.render(self._get_bin_disp(self.highlighted), self.width, self.height, st, at), (0, 0))
            return r

    class TrashSortState(object):
        """Trạng thái minigame phân loại rác (hỗ trợ bỏ vào và lấy ra lại khỏi thùng)."""
        def __init__(self, seed=None):
            self.items = list(TRASH_ITEMS)
            rng = random.Random(seed) if seed is not None else random
            rng.shuffle(self.items)
            self.choice = [None] * len(self.items)
            self.selected = None
            self.submitted = False

        def select(self, idx):
            if self.submitted:
                return
            if 0 <= idx < len(self.choice) and self.choice[idx] is None:
                self.selected = None if self.selected == idx else idx

        def place(self, kind):
            if self.submitted or self.selected is None:
                return
            self.choice[self.selected] = kind
            self.selected = None

        def remove_item(self, idx):
            """Lấy lại một món rác từ trong thùng ra khay chọn (trả None để Function() không thoát screen)."""
            if self.submitted:
                return None
            if 0 <= idx < len(self.choice) and self.choice[idx] is not None:
                self.choice[idx] = None
                self.selected = None
            return None

        def items_in_bin(self, kind):
            return [(i, self.items[i]) for i in range(len(self.items)) if self.choice[i] == kind]

        def placed_count(self):
            return len([c for c in self.choice if c is not None])

        def bin_count(self, kind):
            return len([c for c in self.choice if c == kind])

        def done(self):
            return self.placed_count() == len(self.items)

        def submit(self):
            if self.done():
                self.submitted = True
            return None

        def correct_count(self):
            return sum(1 for i, item in enumerate(self.items) if self.choice[i] == item[1])

        def perfect(self):
            return self.done() and self.correct_count() == len(self.items)


screen trash_sort_screen():
    modal True
    zorder 95
    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()
    default st = TrashSortState()
    default hover_bin = None
    default bin_vis = {k: CutawayTrashBinVisual(wc, fc, hc, False) for k, _, _, wc, fc, hc in TRASH_BINS}
    $ _is_t_ts = ux_is_phone_ui() or renpy.variant("touch")

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "morning"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize (1380 if _is_t_ts else 1240)
        padding (36, 24)

        vbox:
            spacing 14
            xalign 0.5

            text _("PHÂN LOẠI RÁC TẠI KHU DÃY C") font FONT_DISPLAY_FALLBACK size (37 if _is_t_ts else 31) color "#f2c96b" xalign 0.5
            text _("Chọn món rác rồi bấm vào thùng đúng loại. Bấm món trong thùng để lấy ra lại nếu nhầm!") font FONT_HAND_FALLBACK size (27 if _is_t_ts else 21) color "#cbd5e1" xalign 0.5

            hbox:
                spacing 18
                xalign 0.5
                frame:
                    style "hud_card"
                    padding (18, 7)
                    text "{}: {}/{}".format(__("Đã xếp"), st.placed_count(), len(st.items)) font FONT_MONO_BOLD size 19 color "#f7f4ee" substitute False
                if not st.submitted:
                    if st.selected is not None:
                        frame:
                            style "hud_card_active"
                            padding (18, 7)
                            text "{}: {} -> {}".format(__("Đang cầm"), __(st.items[st.selected][0]), __("Bấm thùng để thả")) font FONT_MONO_BOLD size 18 color "#ffe49e" substitute False
                    elif st.done():
                        frame:
                            style "hud_card_active"
                            padding (18, 7)
                            text _("Đã xếp đủ 6/6! Kiểm tra lại hoặc bấm Xác nhận.") font FONT_MONO_BOLD size 18 color "#86efac"

            if st.submitted:
                frame:
                    style ("hud_card_active" if st.perfect() else "hud_card_horror")
                    padding (40, 32)
                    xalign 0.5
                    xsize 760
                    vbox:
                        spacing 16
                        xalign 0.5
                        if st.perfect():
                            text _("Hoàn hảo! Món nào cũng vào đúng thùng.") font FONT_HAND_FALLBACK size 29 color "#86efac" xalign 0.5
                        else:
                            text _("Có món bị bỏ nhầm thùng mất rồi...") font FONT_HAND_FALLBACK size 29 color "#fca5a5" xalign 0.5
                        text "{}: {}/{}".format(__("Phân loại chuẩn"), st.correct_count(), len(st.items)) font FONT_MONO_BOLD size 23 color "#f7f4ee" xalign 0.5 substitute False
                        textbutton _("TIẾP TỤC"):
                            style "hud_btn_finish"
                            action Return(st.perfect())
                            xalign 0.5
                            padding (56, 15)
                            yminimum 58
                            text_font FONT_MONO_BOLD
                            text_size 24
            else:
                ## Hàng 6 món rác ở khay trên
                hbox:
                    spacing 12
                    xalign 0.5
                    for i, item in enumerate(st.items):
                        $ _iname = item[0]
                        if st.choice[i] is None:
                            $ _is_sel = (st.selected == i)
                            button:
                                style ("hud_btn_nav_target" if _is_sel else "hud_btn_pill")
                                xsize 182
                                ysize 102
                                padding (10, 10)
                                action Function(st.select, i)
                                vbox:
                                    spacing 7
                                    xalign 0.5
                                    yalign 0.5
                                    add get_trash_icon(_iname, 4) xalign 0.5
                                    text __(_iname) font FONT_HAND_FALLBACK size (24 if _is_t_ts else 20) color ("#ffe49e" if _is_sel else "#f7f4ee") xalign 0.5 text_align 0.5 xmaximum 172 substitute False
                        else:
                            frame:
                                background "#0a0f1866"
                                xsize 182
                                ysize 102
                                padding (8, 8)
                                text _("Đã vào thùng") font FONT_MONO_FALLBACK size (18 if _is_t_ts else 13) color "#475569" xalign 0.5 yalign 0.5

                ## 3 thùng rác mặt cắt hình thang cân bỏ đáy lớn (\_/)
                hbox:
                    spacing 22
                    xalign 0.5
                    for kind, title, desc, w_col, f_col, h_col in TRASH_BINS:
                        $ _bin_items = st.items_in_bin(kind)
                        $ _bin_hl = (st.selected is not None and (hover_bin == kind or _is_t_ts))
                        $ bin_vis[kind].set_highlighted(_bin_hl)
                        vbox:
                            spacing 8
                            xsize 360

                            fixed:
                                xsize 360
                                ysize 264

                                add bin_vis[kind]

                                ## Vùng bấm của thùng rác (cho phép thả món đang cầm vào thùng)
                                button:
                                    xsize 360
                                    ysize 264
                                    background None
                                    hover_background None
                                    action Function(st.place, kind)
                                    hovered SetScreenVariable("hover_bin", kind)
                                    unhovered SetScreenVariable("hover_bin", None)
                                    null

                                ## Các món đã bỏ vào bên trong lòng thùng (nếu đang cầm món thì thả vào thùng; nếu không thì bấm trực tiếp để lấy ra)
                                if _bin_items:
                                    vpgrid:
                                        cols 2
                                        spacing (4 if _is_t_ts else 6)
                                        xalign 0.5
                                        ypos (18 if _is_t_ts else 24)
                                        for b_idx, b_item in _bin_items:
                                            button:
                                                style "hud_btn_pill"
                                                xsize (116 if _is_t_ts else 108)
                                                ysize (66 if _is_t_ts else 64)
                                                padding (4, 3)
                                                hovered SetScreenVariable("hover_bin", kind)
                                                unhovered SetScreenVariable("hover_bin", None)
                                                action If(st.selected is not None, Function(st.place, kind), Function(st.remove_item, b_idx))
                                                vbox:
                                                    spacing 2
                                                    xalign 0.5
                                                    yalign 0.5
                                                    add get_trash_icon(b_item[0], 3) xalign 0.5
                                                    text __(b_item[0]) font FONT_HAND_FALLBACK size (16 if _is_t_ts else 14) color "#f8fafc" xalign 0.5 text_align 0.5 xmaximum (108 if _is_t_ts else 98) substitute False
                                else:
                                    text (_("+ Thả vào đây") if st.selected is not None else _("(Trống)")) font FONT_HAND_FALLBACK size (24 if _is_t_ts else 18) color ("#ffe49e" if _bin_hl else "#94a3b8aa") xalign 0.5 yalign 0.5 substitute False

                            ## Biển nhãn dưới đáy thùng
                            frame:
                                style "hud_card"
                                xfill True
                                padding (12, 8)
                                vbox:
                                    spacing 2
                                    xalign 0.5
                                    hbox:
                                        spacing 8
                                        xalign 0.5
                                        add Solid(w_col, xysize=(10, 10)) yalign 0.5
                                        text __(title) font FONT_MONO_BOLD size (25 if _is_t_ts else 21) color h_col yalign 0.5 substitute False
                                        text "({})".format(len(_bin_items)) font FONT_MONO_BOLD size (21 if _is_t_ts else 17) color "#f2c96b" yalign 0.5 substitute False

                ## Nút xác nhận chỉ cho bấm khi đã xếp đủ 6/6 món
                textbutton (_("XÁC NHẬN PHÂN LOẠI") if st.done() else _("Xếp đủ {}/{} món để xác nhận").format(st.placed_count(), len(st.items))):
                    style "hud_btn_finish"
                    sensitive st.done()
                    action Function(st.submit)
                    substitute False
                    xalign 0.5
                    padding ((56, 16) if _is_t_ts else (44, 13))
                    yminimum (76 if _is_t_ts else 54)
                    text_font FONT_MONO_BOLD
                    text_size (28 if _is_t_ts else 21)


## Trả về True nếu phân loại đúng hết, False nếu có sai. Story đọc kết quả qua _return.
label run_trash_sort_minigame:
    $ _trash_ok = renpy.call_screen("trash_sort_screen")
    return _trash_ok
