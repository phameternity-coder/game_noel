init -1 python:
    import math
    import random
    import time

    LOCKPICK_ARCS = [22.0, 17.0, 13.0, 9.5]
    LOCKPICK_SPEEDS = [150.0, 185.0, 225.0, 265.0]

    class LockDialVisual(renpy.Displayable):
        def __init__(self, state):
            super(LockDialVisual, self).__init__()
            self.state = state
            self.size = 320

        def render(self, width, height, st, at):
            r = renpy.Render(self.size, self.size)
            cx, cy = 160, 160
            target = self.state.target_deg
            arc = self.state.current_arc()

            # 60 vach vong ngoai; to vang vung muc tieu
            tick_normal = Solid("#334155")
            tick_gold = Solid("#f2c96b")
            tick_r_norm = renpy.render(tick_normal, 6, 6, st, at)
            tick_r_gold = renpy.render(tick_gold, 9, 9, st, at)

            for k in range(60):
                deg = k * 6.0
                diff = abs(((deg - target + 180.0) % 360.0) - 180.0)
                in_zone = diff <= arc
                rad = math.radians(deg - 90.0)
                rad_r = 126.0
                px = int(cx + rad_r * math.cos(rad) - (4 if in_zone else 3))
                py = int(cy + rad_r * math.sin(rad) - (4 if in_zone else 3))
                r.blit(tick_r_gold if in_zone else tick_r_norm, (px, py))

            # Tam truc o giua + trang thai phan hoi
            now = time.monotonic()
            hub_col = "#68c28e" if now < self.state.flash_ok_until else ("#f87171" if now < self.state.flash_err_until else "#475569")
            hub_r = renpy.render(Solid(hub_col), 24, 24, st, at)
            r.blit(hub_r, (cx - 12, cy - 12))

            # Kim xoay do chot
            n_rad = math.radians(self.state.needle_deg - 90.0)
            dot_shaft = renpy.render(Solid("#e2e8f0"), 7, 7, st, at)
            dot_tip = renpy.render(Solid("#7cc5f8"), 11, 11, st, at)
            for step in range(4, 21):
                dist = step * 5.8
                px = int(cx + dist * math.cos(n_rad) - 3)
                py = int(cy + dist * math.sin(n_rad) - 3)
                r.blit(dot_shaft, (px, py))
            tip_px = int(cx + 122.0 * math.cos(n_rad) - 5)
            tip_py = int(cy + 122.0 * math.sin(n_rad) - 5)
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
            self.needle_deg = 0.0
            self.direction = 1
            self.won = False
            self.failed = False
            self.last_tick = cur
            self.flash_ok_until = 0.0
            self.flash_err_until = 0.0
            self.target_deg = float(self.rng.randint(35, 325))
            self.next_reverse_at = cur + self.rng.uniform(1.1, 2.0)
            self.status_msg = __("Canh kim vào dải VÀNG rồi bấm Space để bẩy từng chốt (4 chốt)!")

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
                self.next_reverse_at = cur + self.rng.uniform(1.0, 1.9)
            self.needle_deg = (self.needle_deg + self.direction * self.current_speed() * dt) % 360.0
            if self.dial_widget is not None:
                renpy.redraw(self.dial_widget, 0)

        def attempt_pick(self, now=None):
            if self.won or self.failed:
                return False
            cur = time.monotonic() if now is None else now
            diff = abs(((self.needle_deg - self.target_deg + 180.0) % 360.0) - 180.0)
            if diff <= self.current_arc():
                self.pin_idx += 1
                self.flash_ok_until = cur + 0.30
                if self.pin_idx >= 4:
                    self.won = True
                    self.status_msg = __("CÁCH! Cả 4 chốt ổ khóa tủ đồ Dãy C đã bật mở!")
                else:
                    self.direction *= -1
                    self.target_deg = (self.needle_deg + self.rng.randint(85, 275)) % 360.0
                    self.next_reverse_at = cur + self.rng.uniform(0.95, 1.75)
                    self.status_msg = __("Mở xong chốt {}! Chốt kế nhanh và hẹp hơn!").format(self.pin_idx)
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
                self.status_msg = __("Trượt chốt! Rớt 1 nấc ({}/{} lỗi).").format(self.misses, self.max_misses)
            if self.dial_widget is not None:
                renpy.redraw(self.dial_widget, 0)
            return False


screen lockpick_screen(st):
    modal True
    zorder 93

    default _lp_phase = getattr(store, "phase", "morning")
    $ _panel_bg = ui_panel_bg(_lp_phase, persistent.reduce_motion)

    key "K_ESCAPE" action Return(False)
    key "K_r" action Function(st.reset_game)
    key "K_SPACE" action Function(st.attempt_pick)
    key "K_RETURN" action Function(st.attempt_pick)
    timer 0.02 repeat True action Function(st.step_tick)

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

            text _("PHÁ KHÓA TỦ ĐỒ DÃY C (4 CHỐT)") font FONT_DISPLAY_FALLBACK size 30 color "#f2c96b" xalign 0.5
            text _("Độ khó: Khó  |  Kim đảo chiều bất ngờ! Trượt sẽ rơi mất 1 chốt") font FONT_HAND_FALLBACK size 20 color "#f87171" xalign 0.5

            ## Thanh 4 chot khoa
            hbox:
                spacing 14
                xalign 0.5
                for p_i in range(4):
                    $ _p_done = (p_i < st.pin_idx)
                    $ _p_cur = (p_i == st.pin_idx and not st.won and not st.failed)
                    frame:
                        xsize 120
                        padding (10, 8)
                        background ("#1e462f" if _p_done else ("#4a3811" if _p_cur else "#141c27"))
                        text __("Chốt {}").format(p_i + 1) font FONT_MONO_BOLD size 17 color ("#86efac" if _p_done else ("#f2c96b" if _p_cur else "#64748b")) xalign 0.5 substitute False

            hbox:
                spacing 28
                xalign 0.5
                text __("Tốc độ: {:.0f} deg/s").format(st.current_speed()) font FONT_MONO_BOLD size 18 color "#7cc5f8" substitute False
                text __("Gãy que: {}/{}").format(st.misses, st.max_misses) font FONT_MONO_BOLD size 18 color ("#f87171" if st.misses > 0 else "#e6edf3") substitute False

            frame:
                xalign 0.5
                xysize (336, 336)
                padding (8, 8)
                background "#0b111ce0"
                add st.get_widget() xalign 0.5 yalign 0.5

            text st.status_msg font FONT_HAND_FALLBACK size 21 color ("#68c28e" if st.won else ("#f87171" if st.failed else "#e6edf3")) xalign 0.5 substitute False

            hbox:
                spacing 16
                xalign 0.5
                if st.won:
                    textbutton _("Mở tủ & Nhận đồ"):
                        style "hud_btn_pill"
                        action Return(True)
                        padding (28, 12)
                        text_size 23
                        text_color "#68c28e"
                elif st.failed:
                    textbutton _("Thử que khóa mới (R)"):
                        style "hud_btn_pill"
                        action Function(st.reset_game)
                        padding (26, 12)
                        text_size 22
                        text_color "#f2c96b"
                else:
                    textbutton _("MỞ CHỐT! (Space)"):
                        style "hud_btn_pill"
                        action Function(st.attempt_pick)
                        padding (30, 12)
                        text_size 23
                        text_color "#f2c96b"
                textbutton _("Quay lại"):
                    style "hud_btn_pill"
                    action Return(False)
                    padding (24, 12)
                    text_size 21


label run_lockpick_minigame:
    $ _lp_st = LockpickState()
    call screen lockpick_screen(_lp_st)
    $ _lp_ok = bool(_return)
    $ add_time(5, passive_hunger=False)
    if _lp_ok:
        if mark_minigame_cleared("lockpick_pc3"):
            $ give_item("earplugs", 1)
            $ give_item("bread", 1)
            $ give_item("candy", 2)
            $ renpy.notify(__("Cậy mở tủ Dãy C! Nhận +1 Tai nghe chống ồn, +1 Bánh mì, +2 Kẹo."))
        else:
            $ change_stress(-4)
            $ renpy.notify(__("Chiếc tủ Dãy C đã trống rỗng (-4% Căng thẳng)."))
    call check_vital_jump
    return
