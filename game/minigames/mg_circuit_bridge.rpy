init -1 python:
    import random

    CIRCUIT_N = 1
    CIRCUIT_E = 2
    CIRCUIT_S = 4
    CIRCUIT_W = 8
    CIRCUIT_DIRS = [
        (-1, 0, CIRCUIT_N, CIRCUIT_S),
        (0, 1, CIRCUIT_E, CIRCUIT_W),
        (1, 0, CIRCUIT_S, CIRCUIT_N),
        (0, -1, CIRCUIT_W, CIRCUIT_E),
    ]

    def circuit_rotate_mask(mask, steps=1):
        res = int(mask)
        for _ in range(steps % 4):
            nxt = 0
            if res & CIRCUIT_N:
                nxt |= CIRCUIT_E
            if res & CIRCUIT_E:
                nxt |= CIRCUIT_S
            if res & CIRCUIT_S:
                nxt |= CIRCUIT_W
            if res & CIRCUIT_W:
                nxt |= CIRCUIT_N
            res = nxt
        return res

    class CircuitGrid(object):
        def __init__(self, size=5, max_moves=22, seed=None):
            self.size = size
            self.max_moves = max_moves
            self.rng = random.Random(seed)
            self.masks = [[0] * size for _ in range(size)]
            self.locked = [[False] * size for _ in range(size)]
            self.moves = 0
            self.won = False
            self.lost = False
            self.powered = set()
            self.status_msg = __("Xoay các đoạn dây để nối Nguồn (trái trên) tới Đèn (phải dưới)!")
            self.reset_board()

        def _build_winding_path(self):
            # Tao duong di tu (0,0) -> (size-1, size-1) co uon luon ngau nhien
            n = self.size
            path = [(0, 0)]
            visited = {(0, 0)}
            r, c = 0, 0
            for _ in range(40):
                if (r, c) == (n - 1, n - 1):
                    break
                cands = []
                for dr, dc, _d, _o in CIRCUIT_DIRS:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in visited:
                        # Uu tien nhe tien ve (n-1, n-1) nhung van cho re ngang
                        weight = 3 if (dr > 0 or dc > 0) else 1
                        cands.extend([(nr, nc)] * weight)
                if not cands:
                    return None
                nr, nc = self.rng.choice(cands)
                path.append((nr, nc))
                visited.add((nr, nc))
                r, c = nr, nc
            if path[-1] != (n - 1, n - 1) or len(path) < (2 * n - 1):
                return None
            return path

        def reset_board(self):
            n = self.size
            path = None
            for _attempt in range(30):
                path = self._build_winding_path()
                if path:
                    break
            if not path:
                path = [(0, c) for c in range(n)] + [(r, n - 1) for r in range(1, n)]

            masks = [[0] * n for _ in range(n)]
            for idx, (r, c) in enumerate(path):
                if idx == 0:
                    masks[r][c] |= CIRCUIT_W
                else:
                    pr, pc = path[idx - 1]
                    for dr, dc, dbit, _opp in CIRCUIT_DIRS:
                        if (r + dr, c + dc) == (pr, pc):
                            masks[r][c] |= dbit
                if idx == len(path) - 1:
                    masks[r][c] |= CIRCUIT_E
                else:
                    nr, nc = path[idx + 1]
                    for dr, dc, dbit, _opp in CIRCUIT_DIRS:
                        if (r + dr, c + dc) == (nr, nc):
                            masks[r][c] |= dbit

            # Them nhanh phu T-junction ngau nhien va lap day o trong bang day gia
            filler = [5, 10, 3, 6, 12, 9, 7, 11, 13, 14]
            for r in range(n):
                for c in range(n):
                    if masks[r][c] == 0:
                        masks[r][c] = self.rng.choice(filler)
                    elif (r, c) not in ((0, 0), (n - 1, n - 1)) and self.rng.random() < 0.25:
                        extra = self.rng.choice((CIRCUIT_N, CIRCUIT_E, CIRCUIT_S, CIRCUIT_W))
                        masks[r][c] |= extra

            self.locked = [[False] * n for _ in range(n)]
            self.locked[0][0] = True
            self.locked[n - 1][n - 1] = True

            # Xao tron goc xoay cac o khong khoa sao cho ban dau chua noi thong
            for r in range(n):
                for c in range(n):
                    if not self.locked[r][c]:
                        masks[r][c] = circuit_rotate_mask(masks[r][c], self.rng.randint(1, 3))

            self.masks = masks
            self.moves = 0
            self.won = False
            self.lost = False
            self.compute_powered()
            # Neu vo tinh da thong san, xoay them 1 o giua duong
            if (n - 1, n - 1) in self.powered and len(path) > 2:
                mr, mc = path[len(path) // 2]
                self.masks[mr][mc] = circuit_rotate_mask(self.masks[mr][mc], 1)
                self.compute_powered()
            self.status_msg = __("Xoay các đoạn dây để nối Nguồn (trái trên) tới Đèn (phải dưới)!")

        def compute_powered(self):
            n = self.size
            powered = {(0, 0)}
            queue = [(0, 0)]
            while queue:
                r, c = queue.pop(0)
                m = self.masks[r][c]
                for dr, dc, dbit, opp in CIRCUIT_DIRS:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in powered:
                        if (m & dbit) and (self.masks[nr][nc] & opp):
                            powered.add((nr, nc))
                            queue.append((nr, nc))
            self.powered = powered
            return powered

        def rotate_tile(self, r, c):
            if self.won or self.lost or self.locked[r][c]:
                return False
            self.masks[r][c] = circuit_rotate_mask(self.masks[r][c], 1)
            self.moves += 1
            self.compute_powered()
            if (self.size - 1, self.size - 1) in self.powered:
                self.won = True
                self.status_msg = __("MẠCH THÔNG! Đèn dãy phòng Tin học đã sáng trở lại!")
            elif self.moves >= self.max_moves:
                self.lost = True
                self.status_msg = __("Quá {} lượt xoay - cầu chì vừa ngắt! Bấm Thử lại nhé.").format(self.max_moves)
            else:
                self.status_msg = __("Còn {} lượt xoay.").format(self.max_moves - self.moves)
            return True


screen circuit_bridge_screen(st):
    modal True
    zorder 93

    default _cb_phase = getattr(store, "phase", "morning")
    $ _panel_bg = ui_panel_bg(_cb_phase, persistent.reduce_motion)

    key "K_ESCAPE" action Return(False)
    key "K_r" action Function(st.reset_board)

    add "#04070cd8"

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel"
        background Frame(_panel_bg, Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 760
        padding (36, 26)

        vbox:
            spacing 14
            xalign 0.5

            text _("GHÉP MẠCH ĐÈN PHÒNG TIN (5x5)") font FONT_DISPLAY_FALLBACK size 30 color "#f2c96b" xalign 0.5
            text _("Độ khó: Trung bình  |  Bấm vào ô để xoay 90 độ, dẫn điện từ Nguồn tới Đèn") font FONT_HAND_FALLBACK size 20 color "#a8b2bd" xalign 0.5

            hbox:
                spacing 28
                xalign 0.5
                text __("Lượt xoay: {}/{}").format(st.moves, st.max_moves) font FONT_MONO_BOLD size 19 color ("#f87171" if st.moves >= st.max_moves - 4 else "#e6edf3") substitute False
                text __("Độ phủ nguồn: {}/25 ô").format(len(st.powered)) font FONT_MONO_BOLD size 19 color "#68c28e" substitute False

            ## Luoi mach 5x5 + nhan NGUON & DEN
            hbox:
                spacing 10
                xalign 0.5
                text _("NGUỒN >") font FONT_MONO_BOLD size 15 color "#f2c96b" ypos 32

                vbox:
                    spacing 6
                    for r in range(st.size):
                        hbox:
                            spacing 6
                            for c in range(st.size):
                                $ _m = st.masks[r][c]
                                $ _is_pow = (r, c) in st.powered
                                $ _is_lock = st.locked[r][c]
                                $ _wire_col = "#f2c96b" if (r, c) == (4, 4) and st.won else ("#68c28e" if _is_pow else "#64748b")
                                $ _tile_bg = "#2b2415" if _is_lock else ("#142a22" if _is_pow else "#141c27")
                                $ _tile_hv = "#1d382d" if not _is_lock else _tile_bg
                                button:
                                    action Function(st.rotate_tile, r, c)
                                    xysize (80, 80)
                                    padding (0, 0)
                                    background _tile_bg
                                    hover_background _tile_hv
                                    fixed:
                                        xysize (80, 80)
                                        add Solid("#334155") xpos 0 ypos 0 xsize 80 ysize 2
                                        add Solid("#334155") xpos 0 ypos 78 xsize 80 ysize 2
                                        add Solid("#334155") xpos 0 ypos 0 xsize 2 ysize 80
                                        add Solid("#334155") xpos 78 ypos 0 xsize 2 ysize 80
                                        add Solid(_wire_col) xpos 32 ypos 32 xsize 16 ysize 16
                                        if _m & CIRCUIT_N:
                                            add Solid(_wire_col) xpos 34 ypos 0 xsize 12 ysize 40
                                        if _m & CIRCUIT_E:
                                            add Solid(_wire_col) xpos 40 ypos 34 xsize 40 ysize 12
                                        if _m & CIRCUIT_S:
                                            add Solid(_wire_col) xpos 34 ypos 40 xsize 12 ysize 40
                                        if _m & CIRCUIT_W:
                                            add Solid(_wire_col) xpos 0 ypos 34 xsize 40 ysize 12

                text __("> ĐÈN") font FONT_MONO_BOLD size 15 color ("#f2c96b" if st.won else "#94a3b8") ypos 388

            text st.status_msg font FONT_HAND_FALLBACK size 21 color ("#68c28e" if st.won else ("#f87171" if st.lost else "#e6edf3")) xalign 0.5 substitute False

            hbox:
                spacing 16
                xalign 0.5
                if st.won:
                    textbutton _("Nhận thưởng & Rời đi"):
                        style "hud_btn_pill"
                        action Return(True)
                        padding (28, 12)
                        text_size 23
                        text_color "#68c28e"
                else:
                    textbutton _("Xáo lại bàn mới (R)"):
                        style "hud_btn_pill"
                        action Function(st.reset_board)
                        padding (22, 12)
                        text_size 21
                    textbutton _("Quay lại"):
                        style "hud_btn_pill"
                        action Return(False)
                        padding (26, 12)
                        text_size 21


label run_circuit_bridge_minigame:
    $ _cb_st = CircuitGrid()
    call screen circuit_bridge_screen(_cb_st)
    $ _cb_ok = bool(_return)
    $ add_time(5, passive_hunger=False)
    if _cb_ok:
        if mark_minigame_cleared("circuit_r37"):
            $ give_item("cheat_sheet", 1)
            $ change_stress(-10)
            $ renpy.notify(__("Thông mạch Phòng Tin! Nhận +1 Phao cứu sinh và -10% Căng thẳng."))
        else:
            $ change_stress(-3)
            $ renpy.notify(__("Hệ thống điện Phòng Tin hoạt động ổn định (-3% Căng thẳng)."))
    call check_vital_jump
    return
