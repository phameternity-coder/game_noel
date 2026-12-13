init python:
    import math
    import time

    class PushTableState(object):
        def __init__(self, mode="rough"):
            self.mode = mode
            self.count = 0
            self.target = 8 if mode == "careful" else 12
            self.last_tick = time.monotonic()

            # Careful mode: giu thang bang mat ban trong vung xanh (-0.35 .. +0.35)
            self.tilt = 0.0
            self.tilt_vel = 0.24
            self.cooldown_until = 0.0

            # Rough mode: con tro da day dao dong + vung ngot dich nhe moi nhip
            self.cursor = 0.15
            self.cursor_dir = 1
            self.cursor_speed = 1.45
            self.sweet_center = 0.52
            self.stumble_until = 0.0

            self.feedback = (
                __("Giữ thăng bằng bằng A/D (hoặc nút trái/phải) vào vùng xanh rồi bấm Đẩy!")
                if mode == "careful"
                else __("Canh kim vào vùng XANH rồi bấm Space để lấy đà đẩy mạnh!")
            )
            self.feedback_color = "#a8b2bd"

        def done(self):
            return self.count >= self.target

        def ready(self, now=None):
            cur = time.monotonic() if now is None else now
            if self.mode == "careful":
                return cur >= self.cooldown_until
            return cur >= self.stumble_until

        def step_tick(self, now=None):
            if self.done():
                return
            cur = time.monotonic() if now is None else now
            dt = min(0.06, max(0.0, cur - self.last_tick))
            self.last_tick = cur
            if dt <= 0.0:
                return

            if self.mode == "careful":
                wobble = 0.55 * math.sin(cur * 2.1 + self.count * 0.9)
                self.tilt_vel += (wobble + (0.28 if self.tilt >= 0 else -0.28)) * dt
                self.tilt_vel = max(-0.85, min(0.85, self.tilt_vel))
                self.tilt += self.tilt_vel * dt
                if self.tilt > 1.0:
                    self.tilt = 1.0
                    self.tilt_vel = -abs(self.tilt_vel) * 0.5
                elif self.tilt < -1.0:
                    self.tilt = -1.0
                    self.tilt_vel = abs(self.tilt_vel) * 0.5
            else:
                if cur < self.stumble_until:
                    return
                self.cursor, self.cursor_dir = _step_timing_cursor(
                    self.cursor, self.cursor_dir, self.cursor_speed * dt
                )

        def nudge(self, direction):
            if self.mode != "careful" or self.done():
                return
            self.tilt = max(-1.0, min(1.0, self.tilt + direction * 0.24))
            self.tilt_vel *= 0.35

        def eval_rough_zone(self):
            dist = abs(self.cursor - self.sweet_center)
            if dist <= 0.14:
                return "green"
            if dist <= 0.28:
                return "yellow"
            return "red"

        def press(self, now=None):
            if self.done():
                return False
            cur = time.monotonic() if now is None else now
            if not self.ready(now=cur):
                return False

            if self.mode == "careful":
                if abs(self.tilt) <= 0.35:
                    self.count = min(self.target, self.count + 1)
                    self.cooldown_until = cur + 0.25
                    self.tilt_vel = 0.42 if (self.count % 2 == 0) else -0.42
                    self.feedback = __("Vững tay! ({}/{})").format(self.count, self.target)
                    self.feedback_color = "#68c28e"
                    return True
                self.count = max(0, self.count - 1)
                self.cooldown_until = cur + 0.45
                self.feedback = __("Nghiêng bàn! Trượt lùi 1 nhịp.")
                self.feedback_color = "#f87171"
                return False

            zone = self.eval_rough_zone()
            if zone == "green":
                self.count = min(self.target, self.count + 2)
                self.sweet_center = 0.28 + ((self.count * 0.19) % 0.48)
                self.feedback = __("Trúng đà đẩy mạnh! +2 lực đẩy.")
                self.feedback_color = "#68c28e"
                return True
            if zone == "yellow":
                self.count = min(self.target, self.count + 1)
                self.feedback = __("Đẩy được +1 nhịp!")
                self.feedback_color = "#f2c96b"
                return True
            self.count = max(0, self.count - 1)
            self.stumble_until = cur + 0.55
            self.feedback = __("Vướng gạch sàn! Khựng lại 0.5s (-1 nhịp).")
            self.feedback_color = "#f87171"
            return False


screen push_table_screen(st):
    modal True
    zorder 92

    default _pt_phase = getattr(store, "phase", "morning")
    $ _panel_bg = ui_panel_bg(_pt_phase, persistent.reduce_motion)

    timer 0.025 repeat True action [Function(st.step_tick), If(st.done(), Return(True))]

    key "K_SPACE" action [Function(st.press), If(st.done(), Return(True))]
    key "K_RETURN" action [Function(st.press), If(st.done(), Return(True))]
    if st.mode == "careful":
        key "K_LEFT" action Function(st.nudge, -1)
        key "K_a" action Function(st.nudge, -1)
        key "K_RIGHT" action Function(st.nudge, 1)
        key "K_d" action Function(st.nudge, 1)

    add "#030508c8"

    frame:
        style "hud_panel"
        background Frame(_panel_bg, Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 760
        padding (40, 32)

        vbox:
            spacing 16
            xfill True

            text (__("BƯNG BÀN CẨN THẬN") if st.mode == "careful" else __("ĐẨY BÀN QUA SÀN GẠCH")) font FONT_DISPLAY_FALLBACK size 30 color "#f2c96b" xalign 0.5
            text (__("Giữ thước cân bằng trong vùng XANH (-35% .. +35%) rồi bấm Space!") if st.mode == "careful" else __("Canh kim vào vùng XANH để đẩy +2, tránh vùng ĐỎ gây vấp sàn!")) font FONT_HAND_FALLBACK size 21 color "#cbd5e1" xalign 0.5

            hbox:
                xfill True
                text (__("Tiến độ: {}/{}").format(st.count, st.target)) font FONT_MONO_BOLD size 19 color "#ffffff" substitute False
                if st.mode == "careful":
                    text (__("Độ nghiêng: {:+.0f}%").format(st.tilt * 100)) font FONT_MONO_BOLD size 18 color ("#68c28e" if abs(st.tilt) <= 0.35 else "#f87171") xalign 1.0 substitute False

            bar value st.count range st.target xfill True ysize 22 left_bar "#68c28e" right_bar "#1c2530"

            if st.mode == "careful":
                fixed:
                    xsize 660
                    ysize 62
                    xalign 0.5
                    add Solid("#221216") xpos 0 ypos 14 xsize 660 ysize 34
                    add Solid("#4d1d24") xpos 10 ypos 16 xsize 640 ysize 30
                    add Solid("#1e462f") xpos 214 ypos 14 xsize 231 ysize 34
                    add Solid("#68c28e") xpos 328 ypos 12 xsize 4 ysize 38
                    $ _bubble_x = int(((st.tilt + 1.0) * 0.5) * 636)
                    $ _bubble_col = "#86efac" if abs(st.tilt) <= 0.35 else "#f87171"
                    add Solid(_bubble_col) xpos _bubble_x ypos 8 xsize 24 ysize 46

                hbox:
                    spacing 14
                    xalign 0.5
                    textbutton _("< Nghiêng trái (A)"):
                        style "hud_btn_pill"
                        action Function(st.nudge, -1)
                        padding (20, 12)
                        text_size 21
                    textbutton _("ĐẨY NHỊP (Space)"):
                        style "hud_btn_pill"
                        action [Function(st.press), If(st.done(), Return(True))]
                        padding (24, 12)
                        text_size 21
                        text_color "#f2c96b"
                    textbutton _("Nghiêng phải (D) >"):
                        style "hud_btn_pill"
                        action Function(st.nudge, 1)
                        padding (20, 12)
                        text_size 21
            else:
                fixed:
                    xsize 660
                    ysize 62
                    xalign 0.5
                    $ _yel_x = int(max(0.0, st.sweet_center - 0.28) * 660)
                    $ _yel_end = int(min(1.0, st.sweet_center + 0.28) * 660)
                    $ _grn_x = int(max(0.0, st.sweet_center - 0.14) * 660)
                    $ _grn_end = int(min(1.0, st.sweet_center + 0.14) * 660)
                    add Solid("#5a1d24") xpos 0 ypos 14 xsize 660 ysize 34
                    add Solid("#6e5318") xpos _yel_x ypos 14 xsize max(4, _yel_end - _yel_x) ysize 34
                    add Solid("#226842") xpos _grn_x ypos 12 xsize max(4, _grn_end - _grn_x) ysize 38
                    $ _pin_x = int(st.cursor * 646)
                    add Solid("#ffffff") xpos _pin_x ypos 6 xsize 14 ysize 50

                textbutton _("ĐẨY MẠNH! (Space / Click)"):
                    style "hud_btn_pill"
                    action [Function(st.press), If(st.done(), Return(True))]
                    xalign 0.5
                    padding (36, 14)
                    yminimum 54
                    text_size 23
                    text_color ("#68c28e" if st.ready() else "#f87171")

            text st.feedback font FONT_HAND_FALLBACK size 21 color st.feedback_color xalign 0.5 substitute False


label run_push_table_minigame(mode="rough"):
    $ _pt_st = PushTableState(mode)
    call screen push_table_screen(_pt_st)
    return
