init -1 python:
    import random
    import time

    SIMON_ROUND_LENGTHS = [3, 4, 5, 6, 7]

    class SimonSignalState(object):
        def __init__(self, max_mistakes=3, seed=None):
            self.max_mistakes = max_mistakes
            self.rng = random.Random(seed)
            self.round_idx = 0
            self.mistakes = 0
            self.sequence = []
            self.expected_pads = []
            self.input_pos = 0
            self.phase = "showing"
            self.show_idx = 0
            self.lit_pad = -1
            self.lit_decoy = False
            self.next_step_at = 0.0
            self.last_click_pad = -1
            self.last_click_col = None
            self.last_click_until = 0.0
            self.won = False
            self.failed = False
            self.status_msg = __("Quan sát thứ tự đèn phát sáng...")
            self.start_round(0, now=time.monotonic())

        def start_round(self, r_idx, now=None):
            cur = time.monotonic() if now is None else now
            self.round_idx = r_idx
            length = SIMON_ROUND_LENGTHS[r_idx]
            decoy_budget = 0 if r_idx < 2 else (1 if r_idx == 2 else 2)
            decoy_positions = set()
            if decoy_budget > 0:
                decoy_positions = set(self.rng.sample(range(length), decoy_budget))

            seq = []
            prev_pad = -1
            for i in range(length):
                choices = [p for p in range(9) if p != prev_pad]
                pad = self.rng.choice(choices)
                prev_pad = pad
                seq.append({"pad": pad, "decoy": (i in decoy_positions)})

            self.sequence = seq
            self.expected_pads = [item["pad"] for item in seq if not item["decoy"]]
            self.input_pos = 0
            self.phase = "showing"
            self.show_idx = 0
            self.lit_pad = seq[0]["pad"]
            self.lit_decoy = seq[0]["decoy"]
            flash_dur = max(0.36, 0.54 - r_idx * 0.04)
            self.next_step_at = cur + flash_dur
            if self.lit_decoy:
                self.status_msg = __("ĐỢT {}: Tín hiệu ĐỎ - BỎ QUA ô này!").format(r_idx + 1)
            else:
                self.status_msg = __("ĐỢT {}: Ghi nhớ các ô XANH/VÀNG...").format(r_idx + 1)

        def restart_game(self, now=None):
            self.mistakes = 0
            self.won = False
            self.failed = False
            self.last_click_pad = -1
            self.last_click_until = 0.0
            self.start_round(0, now=now)

        def step_tick(self, now=None):
            cur = time.monotonic() if now is None else now
            if cur >= self.last_click_until:
                self.last_click_pad = -1
            if self.won or self.failed:
                return
            if self.phase == "showing":
                if cur < self.next_step_at:
                    return
                if self.lit_pad != -1:
                    self.lit_pad = -1
                    self.lit_decoy = False
                    self.next_step_at = cur + 0.16
                    return
                self.show_idx += 1
                if self.show_idx >= len(self.sequence):
                    self.phase = "input"
                    self.status_msg = __("Đến lượt bạn! Nhấn {} tín hiệu hợp lệ (BỎ QUA nhiễu đỏ).").format(
                        len(self.expected_pads)
                    )
                    return
                item = self.sequence[self.show_idx]
                self.lit_pad = item["pad"]
                self.lit_decoy = item["decoy"]
                flash_dur = max(0.36, 0.54 - self.round_idx * 0.04)
                self.next_step_at = cur + flash_dur
                if self.lit_decoy:
                    self.status_msg = __("Cẩn thận! NHIỄU ĐỎ - tuyệt đối không bấm!")
            elif self.phase == "between":
                if cur >= self.next_step_at:
                    self.start_round(self.round_idx + 1, now=cur)

        def click_pad(self, idx, now=None):
            if self.won or self.failed or self.phase != "input":
                return False
            cur = time.monotonic() if now is None else now
            if self.input_pos >= len(self.expected_pads):
                return False
            target = self.expected_pads[self.input_pos]
            if idx == target:
                self.input_pos += 1
                self.last_click_pad = idx
                self.last_click_col = "#68c28e"
                self.last_click_until = cur + 0.22
                if self.input_pos >= len(self.expected_pads):
                    if self.round_idx + 1 >= len(SIMON_ROUND_LENGTHS):
                        self.won = True
                        self.phase = "won"
                        self.status_msg = __("ĐỒNG BỘ TỦ ĐIỆN HOÀN TẤT! Cả 5 đợt chuẩn xác!")
                    else:
                        self.phase = "between"
                        self.next_step_at = cur + 0.55
                        self.status_msg = __("Chuẩn xác đợt {}! Chuẩn bị đợt tiếp theo...").format(self.round_idx + 1)
                else:
                    self.status_msg = __("Đúng rồi ({}/{})...").format(self.input_pos, len(self.expected_pads))
                return True

            self.mistakes += 1
            self.last_click_pad = idx
            self.last_click_col = "#f87171"
            self.last_click_until = cur + 0.30
            if self.mistakes >= self.max_mistakes:
                self.failed = True
                self.phase = "failed"
                self.status_msg = __("Chập mạch 3 lần! Bấm Thử lại để khôi phục tủ điện.")
            else:
                self.status_msg = __("Sai tín hiệu ({}/{} lỗi)! Nhấn lại ô hợp lệ tiếp theo.").format(
                    self.mistakes, self.max_mistakes
                )
            return False


screen simon_signal_screen(st):
    modal True
    zorder 93

    default _sm_phase = getattr(store, "phase", "morning")
    $ _panel_bg = ui_panel_bg(_sm_phase, persistent.reduce_motion)

    key "K_ESCAPE" action Return(False)
    key "K_r" action Function(st.restart_game)
    timer 0.04 repeat True action Function(st.step_tick)

    add "#04070cd8"

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel"
        background Frame(_panel_bg, Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 740
        padding (36, 26)

        vbox:
            spacing 14
            xalign 0.5

            text _("TỦ ĐIỆN MA TRẬN SÂN BÓNG (3x3)") font FONT_DISPLAY_FALLBACK size 30 color "#f2c96b" xalign 0.5
            text _("Độ khó: Trung bình - Khó  |  Ghi nhớ thứ tự ô sáng, BỎ QUA mọi tín hiệu ĐỎ!") font FONT_HAND_FALLBACK size 20 color "#a8b2bd" xalign 0.5

            hbox:
                spacing 28
                xalign 0.5
                text __("Đợt: {}/5").format(st.round_idx + 1) font FONT_MONO_BOLD size 19 color "#7cc5f8" substitute False
                text __("Sai sót: {}/{}").format(st.mistakes, st.max_mistakes) font FONT_MONO_BOLD size 19 color ("#f87171" if st.mistakes > 0 else "#e6edf3") substitute False

            if st.lit_decoy and st.phase == "showing":
                text _("!! NHIỄU ĐỎ - BỎ QUA !!") font FONT_MONO_BOLD size 20 color "#f87171" xalign 0.5
            else:
                text (__("Đang phát mẫu...") if st.phase == "showing" else (__("Nhập tín hiệu ({}/{})").format(st.input_pos, len(st.expected_pads)) if st.phase == "input" else " ")) font FONT_MONO_BOLD size 18 color "#fde68a" xalign 0.5 substitute False

            vbox:
                spacing 10
                xalign 0.5
                for r in range(3):
                    hbox:
                        spacing 10
                        for c in range(3):
                            $ _idx = r * 3 + c
                            $ _is_lit = (st.lit_pad == _idx)
                            $ _is_clk = (st.last_click_pad == _idx)
                            if _is_lit:
                                $ _pbg = "#991b1b" if st.lit_decoy else "#b47d19"
                            elif _is_clk:
                                $ _pbg = "#1e5638" if st.last_click_col == "#68c28e" else "#7f1d1d"
                            else:
                                $ _pbg = "#141d2b"
                            button:
                                action Function(st.click_pad, _idx)
                                sensitive (st.phase == "input")
                                xysize (112, 112)
                                padding (0, 0)
                                background _pbg
                                hover_background ("#233349" if st.phase == "input" else _pbg)
                                fixed:
                                    xysize (112, 112)
                                    add Solid("#f87171" if (_is_lit and st.lit_decoy) else ("#f2c96b" if _is_lit else "#334155")) xpos 0 ypos 0 xsize 112 ysize 3
                                    add Solid("#f87171" if (_is_lit and st.lit_decoy) else ("#f2c96b" if _is_lit else "#334155")) xpos 0 ypos 109 xsize 112 ysize 3
                                    text "{}".format(_idx + 1) font FONT_MONO_BOLD size 24 color ("#ffffff" if _is_lit else "#64748b") xalign 0.5 yalign 0.5 substitute False

            text st.status_msg font FONT_HAND_FALLBACK size 21 color ("#68c28e" if st.won else ("#f87171" if st.failed else "#e6edf3")) xalign 0.5 substitute False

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
                    textbutton _("Thử lại (R)"):
                        style "hud_btn_pill"
                        action Function(st.restart_game)
                        padding (22, 12)
                        text_size 21
                    textbutton _("Quay lại"):
                        style "hud_btn_pill"
                        action Return(False)
                        padding (26, 12)
                        text_size 21


label run_simon_signal_minigame:
    $ _sm_st = SimonSignalState()
    call screen simon_signal_screen(_sm_st)
    $ _sm_ok = bool(_return)
    $ add_time(5, passive_hunger=False)
    if _sm_ok:
        if mark_minigame_cleared("simon_pt4"):
            $ give_item("tea", 1)
            $ give_item("cheat_sheet", 1)
            $ renpy.notify(__("Đồng bộ tủ điện thành công! Nhận +1 Bình trà nóng và +1 Phao cứu sinh."))
        else:
            $ change_stress(-5)
            $ renpy.notify(__("Đèn sân bóng chuyền vẫn ổn định (-5% Căng thẳng)."))
    call check_vital_jump
    return
