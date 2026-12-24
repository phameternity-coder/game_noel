## Minigame Đẩy bàn 2D (Hybrid A + C): Sokoban phòng STEM + Thanh cân bằng / tiếng ồn
##  - mode "careful": Đẩy từng ô 1 + thanh cân bằng (ly nước) - không làm nghiêng nhận thưởng!
##  - mode "rough":   Đẩy trượt thẳng tới vách + thanh lực - bấm dồn dập gây rít sàn "KÉT!"

init python:
    import time

    PT_COLS = 6
    PT_ROWS = 4
    PT_CELL = 112
    PT_OBSTACLES = frozenset({(0, 0), (5, 0)})
    PT_TARGETS = frozenset({(0, 1), (5, 1), (5, 2)})
    PT_START_DESKS = ((1, 1), (3, 1), (3, 2))
    PT_START_PLAYER = (2, 2)
    PT_CAREFUL_SETTLE = 0.55
    PT_ROUGH_SCREECH_GAP = 0.35

    class PushTableState(object):
        def __init__(self, mode="rough"):
            self.mode = mode if mode in ("careful", "rough") else "rough"
            self.reset()

        def reset(self):
            self.player = PT_START_PLAYER
            self.desks = set(PT_START_DESKS)
            self.moves = 0
            self.pushes = 0
            self.stumbles = 0
            self.screeches = 0
            self.last_push_ts = -999.0
            self.status_msg = (
                __("Giữ vững ly nước: đẩy từng ô êm ái vào 3 ô xanh!")
                if self.mode == "careful"
                else __("Đẩy trượt nhanh vào 3 ô xanh - coi chừng làm rít sàn!")
            )
            self.flash_until = 0.0
            self.flash_color = "#f2c96b"

        def placed_count(self):
            return len(self.desks & PT_TARGETS)

        def done(self):
            return self.desks == PT_TARGETS

        def settle_time(self):
            return PT_CAREFUL_SETTLE if self.mode == "careful" else PT_ROUGH_SCREECH_GAP

        def remaining(self, now=None):
            cur = time.monotonic() if now is None else now
            if cur < self.last_push_ts:
                self.last_push_ts = -999.0
            return max(0.0, self.settle_time() - (cur - self.last_push_ts))

        def ready(self, now=None):
            return self.remaining(now=now) <= 0.0

        def _is_walkable(self, x, y):
            return 0 <= x < PT_COLS and 0 <= y < PT_ROWS and (x, y) not in PT_OBSTACLES

        def move(self, dx, dy, now=None):
            """Di chuyển người chơi (dx, dy) và đẩy bàn nếu có bàn ở ô trước mặt."""
            if self.done():
                return False
            cur = time.monotonic() if now is None else now
            px, py = self.player
            nx, ny = px + dx, py + dy
            if not self._is_walkable(nx, ny):
                return False

            if (nx, ny) not in self.desks:
                self.player = (nx, ny)
                self.moves += 1
                return True

            # Đang đẩy bàn ở (nx, ny)
            bx, by = nx + dx, ny + dy
            if not self._is_walkable(bx, by) or (bx, by) in self.desks:
                self.status_msg = __("Vướng tường hoặc bàn khác rồi!")
                return False

            gap = cur - self.last_push_ts
            if self.mode == "careful":
                self.desks.remove((nx, ny))
                self.desks.add((bx, by))
                self.player = (nx, ny)
                if self.pushes > 0 and gap < PT_CAREFUL_SETTLE:
                    self.stumbles += 1
                    self.status_msg = __("Sóng sánh! Ly nước suýt đổ ({} lần nghiêng).").format(self.stumbles)
                    self.flash_color = "#f59e0b"
                    self.flash_until = cur + 0.5
                else:
                    self.status_msg = __("Êm lắm! Đẩy tiếp nào ({}/3).").format(self.placed_count())
            else:
                # Đẩy trượt thẳng tới vách/bàn khác
                cx, cy = nx, ny
                while self._is_walkable(cx + dx, cy + dy) and (cx + dx, cy + dy) not in self.desks:
                    cx, cy = cx + dx, cy + dy
                self.desks.remove((nx, ny))
                self.desks.add((cx, cy))
                self.player = (nx, ny)
                if self.pushes > 0 and gap < PT_ROUGH_SCREECH_GAP:
                    self.screeches += 1
                    self.status_msg = __("KÉT-! Chân bàn rít vang hành lang ({} lần).").format(self.screeches)
                    self.flash_color = "#ef4444"
                    self.flash_until = cur + 0.6
                else:
                    self.status_msg = __("Trượt gọn! ({}/3 ô xanh).").format(self.placed_count())

            self.moves += 1
            self.pushes += 1
            self.last_push_ts = cur
            if "play_sfx_safe" in globals():
                play_sfx_safe("push_small" if self.mode == "careful" else "push_big")
            return True

        def tap_cell(self, cx, cy, now=None):
            px, py = self.player
            dx = cx - px
            dy = cy - py
            if abs(dx) + abs(dy) == 1:
                return self.move(dx, dy, now=now)
            if abs(dx) >= abs(dy) and dx != 0:
                return self.move(1 if dx > 0 else -1, 0, now=now)
            if dy != 0:
                return self.move(0, 1 if dy > 0 else -1, now=now)
            return False

        def result_dict(self):
            return {
                "mode": self.mode,
                "perfect": (self.mode == "careful" and self.stumbles == 0),
                "stumbles": self.stumbles,
                "screeches": self.screeches,
                "moves": self.moves,
                "pushes": self.pushes,
            }

    def push_table_step(st, dx, dy):
        st.move(dx, dy)
        if st.done():
            return st.result_dict()
        return None

    def push_table_tap(st, cx, cy):
        st.tap_cell(cx, cy)
        if st.done():
            return st.result_dict()
        return None

    def push_table_tick():
        return None


screen push_table_screen(st):
    modal True
    zorder 95
    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()

    if not st.ready():
        timer (0.10 if ("ux_is_low_perf_device" in globals() and ux_is_low_perf_device()) else 0.05) repeat True action Function(push_table_tick)

    key "K_LEFT" action Function(push_table_step, st, -1, 0)
    key "K_a" action Function(push_table_step, st, -1, 0)
    key "K_RIGHT" action Function(push_table_step, st, 1, 0)
    key "K_d" action Function(push_table_step, st, 1, 0)
    key "K_UP" action Function(push_table_step, st, 0, -1)
    key "K_w" action Function(push_table_step, st, 0, -1)
    key "K_DOWN" action Function(push_table_step, st, 0, 1)
    key "K_s" action Function(push_table_step, st, 0, 1)
    key "K_r" action Function(st.reset)

    add Solid("#05080fd6")

    $ _is_t_pt = ux_is_phone_ui() or renpy.variant("touch")
    $ _cs = PT_CELL
    $ _gw = PT_COLS * _cs
    $ _gh = PT_ROWS * _cs

    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "morning"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize (1360 if _is_t_pt else 1120)
        padding ((36, 24) if _is_t_pt else (34, 24))

        vbox:
            spacing 12
            xalign 0.5

            hbox:
                xfill True
                yalign 0.5
                vbox:
                    spacing 2
                    if st.mode == "careful":
                        text _("Bưng bàn cẩn thận (Giữ thăng bằng)") font FONT_DISPLAY_FALLBACK size (36 if _is_t_pt else 30) color "#f2c96b"
                    else:
                        text _("Đẩy bàn mạnh bạo (Trượt nhanh)") font FONT_DISPLAY_FALLBACK size (36 if _is_t_pt else 30) color "#f2c96b"
                    text st.status_msg font FONT_HAND_FALLBACK size (25 if _is_t_pt else 21) color ("#86efac" if st.mode == "careful" else "#fca5a5") substitute False
                hbox:
                    spacing 10
                    xalign 1.0
                    yalign 0.5
                    frame:
                        style "hud_card"
                        padding (16, 8)
                        text "{}/3".format(st.placed_count()) font FONT_MONO_BOLD size (26 if _is_t_pt else 21) color "#86efac" substitute False
                    textbutton _("Đặt lại"):
                        style "hud_btn_pill"
                        action Function(st.reset)
                        padding (16, 8)
                        yminimum (56 if _is_t_pt else 42)
                        text_size (22 if _is_t_pt else 18)

            ## Thanh cân bằng / tiếng ồn
            $ _mt_w = 560 if _is_t_pt else 480
            $ _ratio = max(0.05, min(1.0, 1.0 - (st.remaining() / max(0.01, st.settle_time()))))
            $ _mt_col = "#4ade80" if st.ready() else ("#f59e0b" if st.mode == "careful" else "#ef4444")
            hbox:
                spacing 12
                xalign 0.5
                yalign 0.5
                text (_("Ly nước:") if st.mode == "careful" else _("Độ ồn:")) font FONT_MONO_BOLD size (22 if _is_t_pt else 17) color "#e6e1d6" yalign 0.5
                fixed:
                    xsize _mt_w
                    ysize 18
                    yalign 0.5
                    add Frame("gui/custom/hud_bar_bg.png", Borders(4, 2, 4, 2)) xysize (_mt_w, 18)
                    add Solid(_mt_col, xysize=(int((_mt_w - 4) * _ratio), 12)) xpos 2 ypos 3
                text (_("VỮNG") if st.ready() else (_("LẮC...") if st.mode == "careful" else _("RÍT!"))) font FONT_MONO_BOLD size (20 if _is_t_pt else 16) color _mt_col yalign 0.5

            hbox:
                spacing (28 if _is_t_pt else 24)
                xalign 0.5
                yalign 0.5

                ## Mặt sàn phòng STEM 6x4 (ô gạch ca-rô Quốc Học + bảng đen phía trên)
                frame:
                    background Solid("#0b111c")
                    padding (10, 10)
                    vbox:
                        spacing 0
                        fixed:
                            xsize _gw
                            ysize 24
                            add Solid("#1e3a2f", xysize=(_gw - 160, 18)) xalign 0.5 ypos 2
                            add Solid("#92623a", xysize=(_gw - 160, 4)) xalign 0.5 ypos 20
                            text _("BẢNG ĐEN") font FONT_MONO_BOLD size 12 color "#cbd5e1aa" align (0.5, 0.45)

                        fixed:
                            xsize _gw
                            ysize _gh
                            for ry in range(PT_ROWS):
                                for rx in range(PT_COLS):
                                    $ _tile_col = "#2b303a" if (rx + ry) % 2 == 0 else "#232831"
                                    $ _is_tgt = (rx, ry) in PT_TARGETS
                                    $ _is_obs = (rx, ry) in PT_OBSTACLES
                                    $ _has_desk = (rx, ry) in st.desks
                                    $ _is_pl = (rx, ry) == st.player
                                    button:
                                        xpos (rx * _cs)
                                        ypos (ry * _cs)
                                        xysize (_cs, _cs)
                                        padding (0, 0)
                                        background Solid(_tile_col)
                                        hover_background Solid("#ffffff12")
                                        action Function(push_table_tap, st, rx, ry)
                                        if _is_obs:
                                            add Solid("#475569", xysize=(_cs - 10, _cs - 10)) align (0.5, 0.5)
                                            add Solid("#334155", xysize=(_cs - 20, _cs - 20)) align (0.5, 0.5)
                                            text _("KỆ") font FONT_MONO_BOLD size 18 color "#94a3b8" align (0.5, 0.5)
                                        elif _is_tgt:
                                            add Solid("#10b98138", xysize=(_cs - 8, _cs - 8)) align (0.5, 0.5)
                                            add Solid("#34d399cc", xysize=(_cs - 8, 3)) xalign 0.5 ypos 4
                                            add Solid("#34d399cc", xysize=(_cs - 8, 3)) xalign 0.5 ypos (_cs - 7)
                                            add Solid("#34d399cc", xysize=(3, _cs - 8)) xpos 4 yalign 0.5
                                            add Solid("#34d399cc", xysize=(3, _cs - 8)) xpos (_cs - 7) yalign 0.5
                                        if _has_desk:
                                            $ _d_top = "#4ade80" if _is_tgt else "#d49a5a"
                                            $ _d_body = "#166534" if _is_tgt else "#8b5a2b"
                                            fixed:
                                                xysize (_cs - 18, _cs - 22)
                                                align (0.5, 0.5)
                                                add Solid(_d_body, xysize=(_cs - 18, _cs - 22))
                                                add Solid(_d_top, xysize=(_cs - 18, 14)) ypos 0
                                                add Solid("#1f2937aa", xysize=(_cs - 18, 6)) ypos (_cs - 28)
                                                text ("OK" if _is_tgt else _("BÀN")) font FONT_MONO_BOLD size 22 color "#fef3c7" align (0.5, 0.55) substitute False
                                        elif _is_pl:
                                            fixed:
                                                xysize (56, 56)
                                                align (0.5, 0.5)
                                                add Solid("#f2c96b", xysize=(56, 56))
                                                add Solid("#0b111c", xysize=(46, 46)) align (0.5, 0.5)
                                                text _("BẠN") font FONT_MONO_BOLD size 15 color "#f2c96b" align (0.5, 0.5)

                ## Bảng nút điều hướng cảm ứng 4 hướng
                vbox:
                    spacing 10
                    xalign 0.5
                    yalign 0.5
                    textbutton "↑":
                        style "hud_btn_pill"
                        xysize ((104, 88) if _is_t_pt else (76, 64))
                        xalign 0.5
                        text_size 34
                        text_xalign 0.5
                        text_yalign 0.5
                        action Function(push_table_step, st, 0, -1)
                    hbox:
                        spacing 10
                        xalign 0.5
                        textbutton "←":
                            style "hud_btn_pill"
                            xysize ((104, 88) if _is_t_pt else (76, 64))
                            text_size 34
                            text_xalign 0.5
                            text_yalign 0.5
                            action Function(push_table_step, st, -1, 0)
                        textbutton "↓":
                            style "hud_btn_pill"
                            xysize ((104, 88) if _is_t_pt else (76, 64))
                            text_size 34
                            text_xalign 0.5
                            text_yalign 0.5
                            action Function(push_table_step, st, 0, 1)
                        textbutton "→":
                            style "hud_btn_pill"
                            xysize ((104, 88) if _is_t_pt else (76, 64))
                            text_size 34
                            text_xalign 0.5
                            text_yalign 0.5
                            action Function(push_table_step, st, 1, 0)
                    text (_("Chạm ô hoặc nút ↑↓←→") if _is_t_pt else _("WASD / ↑↓←→ · R đặt lại")) font FONT_MONO_FALLBACK size (18 if _is_t_pt else 15) color "#94a3b8" xalign 0.5


label run_push_table_minigame(mode="rough"):
    $ _pt_state = PushTableState(mode)
    $ _pt_res = renpy.call_screen("push_table_screen", _pt_state)
    $ _pt_state = None
    $ renpy.notify(__("Bàn ghế đã vào đúng chỗ!"))
    return _pt_res
