init -1 python:
    import math
    import random
    import time

    STEALTH_DURATION = 22.0
    STEALTH_BEAM_HALF = 0.095

    class StealthBreatheState(object):
        def __init__(self, duration=STEALTH_DURATION, max_mistakes=3, seed=None):
            self.duration = float(duration)
            self.max_mistakes = max_mistakes
            self.rng = random.Random(seed)
            self.reset_game(now=time.monotonic())

        def reset_game(self, now=None):
            cur = time.monotonic() if now is None else now
            self.elapsed = 0.0
            self.last_tick = cur
            self.player_x = 0.50
            self.beam_a = 0.14
            self.beam_b = 0.86
            self.mistakes = 0
            self.beam_grace_until = 0.0
            self.scan_state = "calm"
            self.scan_until = cur + self.rng.uniform(2.8, 4.2)
            self.held_breath = False
            self.moved_during_scan = False
            self.won = False
            self.failed = False
            self.status_msg = __("Dùng A/D né 2 tia quét đỏ; thấy ÁNH MẮT QUÉT thì bấm Space nín thở!")

        def step_move(self, direction, now=None):
            if self.won or self.failed:
                return
            self.player_x = max(0.05, min(0.95, self.player_x + direction * 0.085))
            if self.scan_state == "scan":
                self.moved_during_scan = True

        def hold_breath(self, now=None):
            if self.won or self.failed:
                return
            if self.scan_state == "scan":
                self.held_breath = True
                self.status_msg = __("Đang nín thở... Đừng nhúc nhích!")

        def step_tick(self, now=None):
            cur = time.monotonic() if now is None else now
            dt = min(0.05, max(0.0, cur - self.last_tick))
            self.last_tick = cur
            if self.won or self.failed or dt <= 0.0:
                return

            self.elapsed = min(self.duration, self.elapsed + dt)
            # 2 tia quet di chuyen doc hanh lang voi chu ky lech nhau
            self.beam_a = 0.5 + 0.43 * math.sin(self.elapsed * 1.45 - 1.1)
            self.beam_b = 0.5 + 0.43 * math.cos(self.elapsed * 1.05 + 0.4)

            # Va cham tia quet (khong phat kep trong luc grace)
            if cur >= self.beam_grace_until:
                hit_a = abs(self.player_x - self.beam_a) <= STEALTH_BEAM_HALF
                hit_b = abs(self.player_x - self.beam_b) <= STEALTH_BEAM_HALF
                if hit_a or hit_b:
                    self.beam_grace_until = cur + 0.90
                    self._add_mistake(__("Dính tia quét đỏ hành lang Dãy B!"))
                    if self.failed:
                        return

            # May trang thai anh mat quet dot ngot
            if self.scan_state == "calm":
                if cur >= self.scan_until:
                    self.scan_state = "warning"
                    self.scan_until = cur + 0.55
                    self.status_msg = __("CẢM GIÁC CÓ GÌ ĐÓ ĐANG NHÌN... CHUẨN BỊ!")
            elif self.scan_state == "warning":
                if cur >= self.scan_until:
                    self.scan_state = "scan"
                    self.scan_until = cur + 1.15
                    self.held_breath = False
                    self.moved_during_scan = False
                    self.status_msg = __("ÁNH MẮT QUÉT - BẤM NÍN THỞ NGAY! (Space)")
            elif self.scan_state == "scan":
                # Phai bam nin tho trong 0.65s dau hoac dung im
                scan_age = 1.15 - max(0.0, self.scan_until - cur)
                if self.moved_during_scan or (scan_age > 0.65 and not self.held_breath):
                    self.scan_state = "calm"
                    self.scan_until = cur + self.rng.uniform(2.6, 4.0)
                    self._add_mistake(__("Không kịp nín thở trước ánh mắt Dãy B!"))
                    if self.failed:
                        return
                elif cur >= self.scan_until:
                    self.scan_state = "calm"
                    self.scan_until = cur + self.rng.uniform(2.6, 4.0)
                    self.status_msg = __("Thoát ánh mắt! Tiếp tục né các tia quét!")

            if self.elapsed >= self.duration and not self.failed:
                self.won = True
                self.status_msg = __("VƯỢT QUA 22 GIÂY! Bạn lẻn thoát khỏi bóng tối Dãy B an toàn!")

        def _add_mistake(self, reason):
            self.mistakes += 1
            if self.mistakes >= self.max_mistakes:
                self.failed = True
                self.status_msg = __("BỊ PHÁT HIỆN QUÁ 3 LẦN! Tiếng bước chân ập tới - Thử lại ngay!")
            else:
                self.status_msg = "{} ({}/{})".format(reason, self.mistakes, self.max_mistakes)


screen stealth_breathe_screen(st):
    modal True
    zorder 93

    default _sb_phase = getattr(store, "phase", "morning")
    $ _panel_bg = ui_panel_bg(_sb_phase, persistent.reduce_motion)

    key "K_ESCAPE" action Return(False)
    key "K_r" action Function(st.reset_game)
    key "K_LEFT" action Function(st.step_move, -1)
    key "K_a" action Function(st.step_move, -1)
    key "K_RIGHT" action Function(st.step_move, 1)
    key "K_d" action Function(st.step_move, 1)
    key "K_SPACE" action Function(st.hold_breath)
    timer 0.025 repeat True action Function(st.step_tick)

    add "#030408e0"

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel"
        background Frame(_panel_bg, Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 820
        padding (36, 26)

        vbox:
            spacing 14
            xfill True

            text _("NÍN THỞ VƯỢT BÓNG TỐI DÃY B") font FONT_DISPLAY_FALLBACK size 30 color "#f87171" xalign 0.5
            text _("Độ khó: Rất Khó  |  Né 2 tia quét đỏ + bấm Space nín thở trong 0.65s khi Ánh Mắt Quét!") font FONT_HAND_FALLBACK size 20 color "#cbd5e1" xalign 0.5

            hbox:
                xfill True
                text __("Sinh tồn: {:.1f}s / {:.0f}s").format(st.elapsed, st.duration) font FONT_MONO_BOLD size 19 color "#7cc5f8" substitute False
                text __("Bị lộ: {}/{}").format(st.mistakes, st.max_mistakes) font FONT_MONO_BOLD size 19 color ("#f87171" if st.mistakes > 0 else "#68c28e") xalign 1.0 substitute False

            bar value st.elapsed range st.duration xfill True ysize 18 left_bar "#7cc5f8" right_bar "#1c2530"

            ## Canh bao anh mat quet
            if st.scan_state == "scan":
                frame:
                    xfill True
                    padding (12, 10)
                    background ("#1e462f" if st.held_breath else "#7f1d1d")
                    text (__("ĐANG NÍN THỞ - ĐỨNG IM!") if st.held_breath else __("!! ÁNH MẮT QUÉT - BẤM SPACE NGAY !!")) font FONT_MONO_BOLD size 20 color ("#86efac" if st.held_breath else "#ffffff") xalign 0.5
            elif st.scan_state == "warning":
                frame:
                    xfill True
                    padding (12, 10)
                    background "#5a3d10"
                    text _("CẢM GIÁC ĐANG BỊ NHÌN... SẮP QUÉT!") font FONT_MONO_BOLD size 19 color "#f2c96b" xalign 0.5
            else:
                frame:
                    xfill True
                    padding (12, 10)
                    background "#111824"
                    text _("Hành lang tối om - giữ khoảng cách khỏi hai tia quét đỏ") font FONT_MONO_FALLBACK size 18 color "#94a3b8" xalign 0.5

            ## Hanh lang do quet (720 x 96)
            fixed:
                xsize 720
                ysize 96
                xalign 0.5
                add Solid("#0b1018") xpos 0 ypos 0 xsize 720 ysize 96
                add Solid("#334155") xpos 0 ypos 0 xsize 720 ysize 2
                add Solid("#334155") xpos 0 ypos 94 xsize 720 ysize 2

                $ _ba_x = int(max(0.0, st.beam_a - STEALTH_BEAM_HALF) * 720)
                $ _ba_w = int((STEALTH_BEAM_HALF * 2) * 720)
                add Solid("#991b1bc8") xpos _ba_x ypos 4 xsize _ba_w ysize 88

                $ _bb_x = int(max(0.0, st.beam_b - STEALTH_BEAM_HALF) * 720)
                $ _bb_w = int((STEALTH_BEAM_HALF * 2) * 720)
                add Solid("#b91c1cc8") xpos _bb_x ypos 4 xsize _bb_w ysize 88

                $ _px = int(st.player_x * 720) - 14
                $ _pcol = "#86efac" if st.held_breath and st.scan_state == "scan" else ("#7cc5f8")
                add Solid(_pcol) xpos _px ypos 24 xsize 28 ysize 48

            hbox:
                spacing 14
                xalign 0.5
                textbutton _("< Né trái (A)"):
                    style "hud_btn_pill"
                    action Function(st.step_move, -1)
                    padding (20, 12)
                    text_size 21
                textbutton _("NÍN THỞ! (Space)"):
                    style "hud_btn_pill"
                    action Function(st.hold_breath)
                    padding (26, 12)
                    text_size 22
                    text_color ("#f87171" if st.scan_state == "scan" and not st.held_breath else "#f2c96b")
                textbutton _("Né phải (D) >"):
                    style "hud_btn_pill"
                    action Function(st.step_move, 1)
                    padding (20, 12)
                    text_size 21

            text st.status_msg font FONT_HAND_FALLBACK size 21 color ("#68c28e" if st.won else ("#f87171" if st.failed else "#e6edf3")) xalign 0.5 substitute False

            hbox:
                spacing 16
                xalign 0.5
                if st.won:
                    textbutton _("Lẻn thoát & Nhận quà"):
                        style "hud_btn_pill"
                        action Return(True)
                        padding (28, 12)
                        text_size 23
                        text_color "#68c28e"
                elif st.failed:
                    textbutton _("Thử lại (R)"):
                        style "hud_btn_pill"
                        action Function(st.reset_game)
                        padding (26, 12)
                        text_size 22
                        text_color "#f2c96b"
                textbutton _("Quay lại"):
                    style "hud_btn_pill"
                    action Return(False)
                    padding (24, 12)
                    text_size 21


label run_stealth_breathe_minigame:
    $ _sb_st = StealthBreatheState()
    call screen stealth_breathe_screen(_sb_st)
    $ _sb_ok = bool(_return)
    $ add_time(5, passive_hunger=False)
    if _sb_ok:
        if mark_minigame_cleared("stealth_pb3"):
            $ give_item("coffee_candy", 2)
            $ change_stress(-25)
            $ unlock_achievement("steel_nerves")
            $ renpy.notify(__("Vượt bóng tối Dãy B! Nhận +2 Kẹo cà phê và -25% Căng thẳng."))
        else:
            $ change_stress(-8)
            $ renpy.notify(__("Bạn hít sâu trấn tĩnh lại giữa hành lang Dãy B (-8% Căng thẳng)."))
    call check_vital_jump
    return


label run_region_minigame(mg_id):
    if mg_id == "circuit_r37":
        call run_circuit_bridge_minigame
    elif mg_id == "simon_pt4":
        call run_simon_signal_minigame
    elif mg_id == "lockpick_pc3":
        call run_lockpick_minigame
    elif mg_id == "stealth_pb3":
        call run_stealth_breathe_minigame
    return
