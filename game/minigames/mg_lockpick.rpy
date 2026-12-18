## Minigame Phá khóa Phòng Bộ môn (R38) - 4 vòng đồng tâm thu nhỏ dần

init -1 python:
    import math
    import random
    import time

    LOCKPICK_ARCS = [32.0, 26.0, 21.0, 16.5]
    LOCKPICK_SPEEDS = [125.0, 150.0, 175.0, 200.0]
    LOCKPICK_RADII = [224.0, 182.0, 140.0, 98.0]
    LOCKPICK_TICKS = [116, 96, 80, 72]
    LOCKPICK_TICK_SIZES = [(7, 12), (7, 12), (6, 11), (5, 9)]

    class LockDialVisual(renpy.Displayable):
        def __init__(self, state):
            super(LockDialVisual, self).__init__()
            self.state = state
            self.size = 500
            self._solids = {}

        def _solid(self, col):
            d = self._solids.get(col)
            if d is None:
                d = Solid(col)
                self._solids[col] = d
            return d

        def visit(self):
            return list(self._solids.values())

        def render(self, width, height, st, at):
            r = renpy.Render(self.size, self.size)
            cx, cy = self.size // 2, self.size // 2
            now = time.monotonic()

            if self.state.won:
                visible_upto = 3
            else:
                visible_upto = min(self.state.pin_idx, 3)

            # Vẽ các vòng đã qua (làm mờ) và vòng hiện tại (sáng rõ) bên trong
            for p_idx in range(visible_upto + 1):
                is_done = self.state.won or (p_idx < self.state.pin_idx)
                rad_r = LOCKPICK_RADII[p_idx]
                n_ticks = LOCKPICK_TICKS[p_idx]
                norm_sz, gold_sz = LOCKPICK_TICK_SIZES[p_idx]
                t_deg = self.state.target_degs[p_idx]
                arc = LOCKPICK_ARCS[p_idx]

                if is_done:
                    col_track = "#2b423855"
                    col_zone = "#68c28e58"
                    col_center = "#86efac66"
                    norm_sz = max(3, norm_sz - 1)
                    gold_sz = max(5, gold_sz - 2)
                else:
                    col_track = "#3b4c63"
                    col_zone = "#f2c96b"
                    col_center = "#fef08a"

                r_track = renpy.render(self._solid(col_track), norm_sz, norm_sz, st, at)
                r_zone = renpy.render(self._solid(col_zone), gold_sz, gold_sz, st, at)
                r_center = renpy.render(self._solid(col_center), gold_sz + 2, gold_sz + 2, st, at)

                step_deg = 360.0 / float(n_ticks)
                for k in range(n_ticks):
                    deg = k * step_deg
                    diff = abs(((deg - t_deg + 180.0) % 360.0) - 180.0)
                    in_zone = diff <= arc
                    is_core = diff <= (step_deg * 0.65)
                    rad = math.radians(deg - 90.0)
                    if is_core:
                        sz = gold_sz + 2
                        tile = r_center
                    elif in_zone:
                        sz = gold_sz
                        tile = r_zone
                    else:
                        sz = norm_sz
                        tile = r_track
                    px = int(cx + rad_r * math.cos(rad) - (sz // 2))
                    py = int(cy + rad_r * math.sin(rad) - (sz // 2))
                    r.blit(tile, (px, py))

            # Tâm trục ở giữa + trạng thái phản hồi
            if self.state.won:
                hub_col = "#68c28e"
            elif now < self.state.flash_ok_until:
                hub_col = "#68c28e"
            elif now < self.state.flash_err_until:
                hub_col = "#f87171"
            else:
                hub_col = "#475569"
            hub_r = renpy.render(self._solid(hub_col), 28, 28, st, at)
            r.blit(hub_r, (cx - 14, cy - 14))

            # Kim xoay chạm đúng bán kính của vòng đang mở khóa
            active_idx = 3 if self.state.won else min(self.state.pin_idx, 3)
            active_r = LOCKPICK_RADII[active_idx]
            n_rad = math.radians(self.state.needle_deg - 90.0)

            shaft_col = "#86efac" if self.state.won else "#e2e8f0"
            tip_col = "#68c28e" if self.state.won else ("#f87171" if now < self.state.flash_err_until else "#7cc5f8")
            dot_shaft = renpy.render(self._solid(shaft_col), 6, 6, st, at)
            dot_tip = renpy.render(self._solid(tip_col), 12, 12, st, at)

            n_steps = max(4, int((active_r - 22.0) / 6.0))
            for step in range(1, n_steps + 1):
                dist = 18.0 + step * ((active_r - 22.0) / float(n_steps))
                px = int(cx + dist * math.cos(n_rad) - 3)
                py = int(cy + dist * math.sin(n_rad) - 3)
                r.blit(dot_shaft, (px, py))
            tip_px = int(cx + (active_r - 2.0) * math.cos(n_rad) - 6)
            tip_py = int(cy + (active_r - 2.0) * math.sin(n_rad) - 6)
            r.blit(dot_tip, (tip_px, tip_py))
            return r

    class LockpickState(object):
        def __init__(self, max_misses=3, seed=None):
            self.max_misses = max_misses
            self.rng = random.Random(seed)
            self.dial_widget = None
            self.reset_game(now=time.monotonic())

        def get_widget(self):
            if self.dial_widget is None:
                self.dial_widget = LockDialVisual(self)
            return self.dial_widget

        def reset_game(self, now=None):
            cur = time.monotonic() if now is None else now
            self.pin_idx = 0
            self.misses = 0
            self.attempts = 0
            self.needle_deg = 0.0
            self.direction = 1
            self.won = False
            self.failed = False
            self.last_tick = cur
            self.last_ui_pick = 0.0
            self.flash_ok_until = 0.0
            self.flash_err_until = 0.0
            self.target_degs = [float(self.rng.randint(40, 320)) for _ in range(4)]
            self.next_reverse_at = cur + self.rng.uniform(1.15, 2.0)
            self.status_msg = __("Canh kim vào dải VÀNG rồi chạm vòng khóa hoặc bấm Space!")

        @property
        def target_deg(self):
            return self.target_degs[min(self.pin_idx, 3)]

        @target_deg.setter
        def target_deg(self, value):
            self.target_degs[min(self.pin_idx, 3)] = float(value) % 360.0

        def current_arc(self):
            idx = min(self.pin_idx, len(LOCKPICK_ARCS) - 1)
            return LOCKPICK_ARCS[idx]

        def current_speed(self):
            idx = min(self.pin_idx, len(LOCKPICK_SPEEDS) - 1)
            return LOCKPICK_SPEEDS[idx]

        def step_tick(self, now=None):
            cur = time.monotonic() if now is None else now
            dt = min(0.05, max(0.0, cur - self.last_tick))
            self.last_tick = cur
            if self.won or self.failed:
                return
            if cur >= self.next_reverse_at:
                self.direction *= -1
                self.next_reverse_at = cur + self.rng.uniform(1.05, 1.95)
            self.needle_deg = (self.needle_deg + self.direction * self.current_speed() * dt) % 360.0
            if self.dial_widget is not None:
                renpy.redraw(self.dial_widget, 0)

        def ui_attempt_pick(self):
            """Wrapper cho Ren'Py Function(): chống double-fire và luôn trả None để không thoát màn hình sớm."""
            cur = time.monotonic()
            if (cur - self.last_ui_pick) < 0.08:
                return None
            self.last_ui_pick = cur
            self.attempt_pick(now=cur)
            renpy.restart_interaction()
            return None

        def attempt_pick(self, now=None):
            if self.won or self.failed:
                return False
            cur = time.monotonic() if now is None else now
            self.attempts += 1
            diff = abs(((self.needle_deg - self.target_deg + 180.0) % 360.0) - 180.0)
            if diff <= self.current_arc():
                self.pin_idx += 1
                self.flash_ok_until = cur + 0.30
                if self.pin_idx >= 4:
                    self.won = True
                    self.status_msg = __("CÁCH! Cả 4 vòng khóa Phòng Bộ môn đã bật mở!")
                else:
                    self.direction *= -1
                    self.target_degs[self.pin_idx] = (self.needle_deg + self.rng.randint(85, 275)) % 360.0
                    self.next_reverse_at = cur + self.rng.uniform(1.0, 1.85)
                    self.status_msg = __("Mở xong vòng {}/4! Vòng trong nhỏ, hẹp và nhanh hơn!").format(self.pin_idx)
                if self.dial_widget is not None:
                    renpy.redraw(self.dial_widget, 0)
                return True

            self.misses += 1
            self.flash_err_until = cur + 0.35
            if self.pin_idx > 0:
                self.pin_idx -= 1
            if self.misses >= self.max_misses:
                self.failed = True
                self.status_msg = __("Gãy que dò khóa! Bấm Thử lại để dùng que dự phòng.")
            else:
                self.direction *= -1
                self.target_degs[self.pin_idx] = (self.needle_deg + self.rng.randint(85, 275)) % 360.0
                self.next_reverse_at = cur + self.rng.uniform(1.0, 1.85)
                self.status_msg = __("Trượt chốt! Rớt lại vòng {} ({}/{} lỗi).").format(self.pin_idx + 1, self.misses, self.max_misses)
            if self.dial_widget is not None:
                renpy.redraw(self.dial_widget, 0)
            return False


screen lockpick_screen(st):
    modal True
    zorder 93

    default _lp_phase = getattr(store, "phase", "morning")
    $ _panel_bg = ui_panel_bg(_lp_phase, persistent.reduce_motion)

    key "K_ESCAPE" action Return(st.won)
    if not st.won:
        key "K_r" action Function(st.reset_game)
    if st.won:
        key "K_RETURN" action Return(True)
    else:
        key "K_SPACE" action Function(st.ui_attempt_pick)
        key "K_RETURN" action Function(st.ui_attempt_pick)
    timer (0.033 if ("ux_is_mobile_web" in globals() and ux_is_mobile_web()) else 0.02) repeat True action Function(st.step_tick, _update_screens=False)

    add "#04070cd8"

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel"
        background Frame(_panel_bg, Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 840
        padding (34, 22)

        vbox:
            spacing 10
            xalign 0.5

            text _("PHÁ KHÓA PHÒNG BỘ MÔN") font FONT_DISPLAY_FALLBACK size 29 color "#f2c96b" xalign 0.5
            text _("Vượt 4 vòng đồng tâm thu nhỏ dần  |  Trượt sẽ rớt lại 1 vòng") font FONT_HAND_FALLBACK size 20 color "#fca5a5" xalign 0.5

            ## Thanh 4 vòng khóa
            hbox:
                spacing 12
                xalign 0.5
                for p_i in range(4):
                    $ _p_done = st.won or (p_i < st.pin_idx)
                    $ _p_cur = (p_i == st.pin_idx and not st.won and not st.failed)
                    frame:
                        xsize 128
                        padding (10, 7)
                        background ("#1e462f" if _p_done else ("#4a3811" if _p_cur else "#141c27"))
                        text __("Vòng {}").format(p_i + 1) font FONT_MONO_BOLD size 17 color ("#86efac" if _p_done else ("#f2c96b" if _p_cur else "#64748b")) xalign 0.5 substitute False

            hbox:
                spacing 28
                xalign 0.5
                text __("Tốc độ: {:.0f} deg/s").format(st.current_speed()) font FONT_MONO_BOLD size 18 color "#7cc5f8" substitute False
                text __("Dải vàng: ±{:.1f}°").format(st.current_arc()) font FONT_MONO_BOLD size 18 color "#f2c96b" substitute False
                text __("Gãy que: {}/{}").format(st.misses, st.max_misses) font FONT_MONO_BOLD size 18 color ("#f87171" if st.misses > 0 else "#e6edf3") substitute False

            button:
                xalign 0.5
                xysize (516, 516)
                padding (8, 8)
                background "#0b111ce0"
                hover_background "#0f172ae8"
                action (Function(st.ui_attempt_pick) if (not st.won and not st.failed) else NullAction())
                add st.get_widget() xalign 0.5 yalign 0.5

            text st.status_msg font FONT_HAND_FALLBACK size 21 color ("#68c28e" if st.won else ("#f87171" if st.failed else "#e6edf3")) xalign 0.5 substitute False

            hbox:
                spacing 16
                xalign 0.5
                if st.won:
                    textbutton _("Đóng"):
                        style "hud_btn_finish"
                        action Return(True)
                        padding (44, 14)
                        text_size 24
                else:
                    if st.failed:
                        textbutton _("Thử que khóa mới (R)"):
                            style "hud_btn_pill"
                            action Function(st.reset_game)
                            padding (30, 14)
                            text_size 23
                            text_color "#f2c96b"
                    else:
                        textbutton _("MỞ CHỐT! (Space)"):
                            style "hud_btn_pill"
                            action Function(st.ui_attempt_pick)
                            padding (46, 15)
                            yminimum 62
                            text_size 25
                            text_color "#f2c96b"
                    textbutton _("Quay lại"):
                        style "hud_btn_pill"
                        action Return(False)
                        padding (26, 14)
                        yminimum 60
                        text_size 22


label run_lockpick_minigame:
    $ _lp_st = LockpickState()
    call screen lockpick_screen(_lp_st)
    $ _lp_ok = bool(_return) or _lp_st.won
    if _lp_ok:
        $ add_time(5, passive_hunger=False)
        $ unlocked_rooms.add("R38")
        mc "Cạch! Cả 4 chốt ổ khóa Phòng Bộ môn đã bật mở! (+5 phút)"
    elif _lp_st.attempts > 0:
        $ add_time(5, passive_hunger=False)
        mc "Chưa phá được ổ khóa Phòng Bộ môn... (+5 phút)"
    call check_vital_jump from _call_check_vital_jump_5
    return
