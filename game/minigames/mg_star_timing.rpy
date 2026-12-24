## Minigame thanh Timing (lắp thân cây thông 3 bước & gắn sao)

init python:
    import time

    def _eval_timing_hit(pos, green_half, yellow_half):
        dist = abs(pos - 0.5)
        if dist <= green_half:
            return "green"
        if dist <= yellow_half:
            return "yellow"
        return "red"

    def _step_timing_cursor(pos, direction, speed):
        nxt = pos + direction * speed
        if nxt >= 1.0:
            return 1.0, -1
        if nxt <= 0.0:
            return 0.0, 1
        return nxt, direction

    class TimingBarState(object):
        def __init__(self, speed, green_half, yellow_half):
            self.pos = 0.0
            self.direction = 1
            self.speed = float(speed)
            self.green_half = float(green_half)
            self.yellow_half = float(yellow_half)
            self.last_tick = time.monotonic()

        def step(self, now=None):
            cur = time.monotonic() if now is None else now
            dt = min(0.08, max(0.0, cur - self.last_tick))
            self.last_tick = cur
            scale = dt / 0.02
            self.pos, self.direction = _step_timing_cursor(self.pos, self.direction, self.speed * scale)

        def eval_hit(self):
            return _eval_timing_hit(self.pos, self.green_half, self.yellow_half)

        def commit_hit(self, now=None):
            self.step(now=now)
            return self.eval_hit()

    class TimingBarVisual(getattr(renpy, "Displayable", object)):
        TRACK_W = 900
        TRACK_H = 76

        def __init__(self, st_obj):
            super(TimingBarVisual, self).__init__()
            self.st_obj = st_obj
            self._solids = {}
            self._redraw_step = (1.0 / 30.0) if (("ux_is_low_perf_device" in globals() and ux_is_low_perf_device()) or ("ux_is_mobile_web" in globals() and ux_is_mobile_web())) else 0

        def _solid(self, col):
            d = self._solids.get(col)
            if d is None:
                d = Solid(col)
                self._solids[col] = d
            return d

        def visit(self):
            return list(self._solids.values())

        def render(self, width, height, st, at):
            self.st_obj.step()
            tw = self.TRACK_W
            yw = int(tw * self.st_obj.yellow_half * 2)
            gw = int(tw * self.st_obj.green_half * 2)
            nx = max(0, min(tw - 12, int(self.st_obj.pos * tw) - 6))
            r = renpy.Render(tw, self.TRACK_H)
            r.blit(renpy.render(self._solid("#b91c1c"), tw, 50, st, at), (0, 13))
            r.blit(renpy.render(self._solid("#d97706"), yw, 50, st, at), ((tw - yw) // 2, 13))
            r.blit(renpy.render(self._solid("#16a34a"), gw, 50, st, at), ((tw - gw) // 2, 13))
            r.blit(renpy.render(self._solid("#f3c96988"), 2, 66, st, at), (tw // 2 - 1, 5))
            r.blit(renpy.render(self._solid("#020617"), 12, 76, st, at), (nx, 0))
            r.blit(renpy.render(self._solid("#fffbeb"), 6, 70, st, at), (nx + 3, 3))
            renpy.redraw(self, self._redraw_step)
            return r

screen timing_bar_screen(title, step_num, total_steps, speed, green_half, yellow_half, fails):
    modal True
    zorder 95
    default t_state = TimingBarState(speed, green_half, yellow_half)
    default t_vis = TimingBarVisual(t_state)
    $ _is_t_tm = ux_is_phone_ui() or renpy.variant("touch")

    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()
    key "K_SPACE" action Function(t_state.commit_hit)

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "morning"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize (1340 if _is_t_tm else 1060)
        padding ((48, 36) if _is_t_tm else (44, 34))

        vbox:
            spacing 18
            xalign 0.5

            text __(title) font FONT_DISPLAY_FALLBACK size (42 if _is_t_tm else 34) color "#f2c96b" xalign 0.5 substitute False

            ## Hàng chỉ báo bước & số lỗi đỏ
            hbox:
                spacing 20
                xalign 0.5
                frame:
                    style "hud_card"
                    padding (20, 10)
                    yalign 0.5
                    text "{} {}/{}".format(__("Bước"), step_num, total_steps) font FONT_MONO_BOLD size (26 if _is_t_tm else 19) color "#f7f4ee" substitute False

                frame:
                    style "hud_card"
                    padding (20, 10)
                    yalign 0.5
                    hbox:
                        spacing 8
                        text _("Lỗi đỏ:") font FONT_MONO_BOLD size (25 if _is_t_tm else 18) color "#d5dde5" yalign 0.5
                        if total_steps > 1:
                            for f_i in range(3):
                                add Solid("#ef4444" if f_i < fails else "#334155", xysize=(24, 16)) yalign 0.5
                            text "{}/3".format(fails) font FONT_MONO_BOLD size (25 if _is_t_tm else 18) color ("#ff8c99" if fails > 0 else "#a8b2bd") yalign 0.5 substitute False
                        else:
                            text "{}".format(fails) font FONT_MONO_BOLD size (25 if _is_t_tm else 18) color ("#ff8c99" if fails > 0 else "#a8b2bd") yalign 0.5 substitute False

            text (_("Chạm trực tiếp vào thanh hoặc nút CHỐT! khi vạch sáng vào vùng XANH LÁ") if _is_t_tm else _("Canh vạch sáng vào vùng XANH LÁ ở giữa rồi bấm chuột vào nút CHỐT! (hoặc phím Space)")) font FONT_HAND_FALLBACK size (31 if _is_t_tm else 25) color "#86efac" xalign 0.5 text_align 0.5 substitute False

            ## Thanh Timing rộng 900px bọc viền tối (chạm thẳng vào thanh cũng chốt được)
            button:
                style "hud_card_locked"
                xalign 0.5
                padding (16, 16)
                action Function(t_state.commit_hit)
                add t_vis

            hbox:
                spacing 16
                xalign 0.5
                frame:
                    style "hud_card"
                    padding (16, 10)
                    text _("■ Xanh: Hoàn thành") font FONT_HAND_FALLBACK size (28 if _is_t_tm else 24) color "#86efac"
                frame:
                    style "hud_card"
                    padding (16, 10)
                    text _("■ Vàng: Lệch nhẹ (Thử lại)") font FONT_HAND_FALLBACK size (28 if _is_t_tm else 24) color "#f2c96b"
                frame:
                    style "hud_card"
                    padding (16, 10)
                    text _("■ Đỏ: Trượt (+10% Căng thẳng)") font FONT_HAND_FALLBACK size (28 if _is_t_tm else 24) color "#ff8c99"

            textbutton (_("CHỐT!") if _is_t_tm else _("CHỐT! (Phím Space)")):
                style "hud_btn_success"
                action Function(t_state.commit_hit)
                xalign 0.5
                padding ((92, 22) if _is_t_tm else (56, 18))
                yminimum (94 if _is_t_tm else 64)
                text_font FONT_MONO_BOLD
                text_size (36 if _is_t_tm else 26)

label run_tree_timing_minigame(mode="tree"):
    if mode == "tree":
        $ _step = 1
        $ _fails = 0
        while _step <= 3:
            python:
                _spd = 0.014 + (_step - 1) * 0.006
                _gh = 0.095 - (_step - 1) * 0.018
                _yh = 0.22 - (_step - 1) * 0.03
                _title = "{} {}".format(__("Lắp thân cây thông (Phần"), "{})".format(_step))
            $ _hit = renpy.call_screen(
                "timing_bar_screen",
                title=_title,
                step_num=_step,
                total_steps=3,
                speed=_spd,
                green_half=_gh,
                yellow_half=_yh,
                fails=_fails,
            )
            if _hit == "green":
                # Sửa: passive_hunger=True để hunger/stress tự thay đổi theo khung giờ
                $ add_time(10, passive_hunger=True)
                $ renpy.notify("{} {} (+10 {})".format(__("Chuẩn xác! Xong phần"), _step, __("phút")))
                $ _step += 1
                $ _fails = 0
            elif _hit == "yellow":
                $ renpy.notify(__("Hơi lệch! Thử canh lại nhé."))
            else:
                $ change_stress(10)
                $ _fails += 1
                if not persistent.reduce_motion:
                    show layer master at stress_shake_light
                call check_vital_jump from _call_check_vital_jump_7
                if _fails >= 3:
                    # Sửa: trượt đỏ 3 lần thì làm lại từ phần 1 (theo thiết kế gốc)
                    mc "Trượt 3 lần liên tiếp rồi... Tán cây bị lỏng, phải tháo ra lắp lại từ phần 1!"
                    $ _fails = 0
                    $ _step = 1
    else:
        $ _star_done = False
        $ _fails = 0
        while not _star_done:
            $ _hit = renpy.call_screen(
                "timing_bar_screen",
                title=__("Gắn ngôi sao lên đỉnh cây thông"),
                step_num=1,
                total_steps=1,
                speed=0.024,
                green_half=0.065,
                yellow_half=0.17,
                fails=_fails,
            )
            if _hit == "green":
                # Sửa: passive_hunger=True
                $ add_time(10, passive_hunger=True)
                $ _star_done = True
            elif _hit == "yellow":
                $ renpy.notify(__("Tay hơi run trên thang! Thử lại nào."))
            else:
                $ change_stress(10)
                $ _fails += 1
                call check_vital_jump from _call_check_vital_jump_8

    return