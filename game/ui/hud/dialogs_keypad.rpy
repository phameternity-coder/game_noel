## Gate keypad, breathe dialog & stage prompt screens (0px OMORI Dossier)

screen gate_keypad_screen():
    modal True
    zorder 110
    default code = ""
    $ _kp_bg = ui_panel_bg("horror", persistent.reduce_motion)

    key "K_ESCAPE" action Return(False)
    key "K_BACKSPACE" action SetScreenVariable("code", code[:-1])
    key "K_RETURN" action If(code == "2512", Return(True), [Notify("Sai mã số! Kiểm tra lại mã ở thanh HUD."), SetScreenVariable("code", "")])
    key "K_KP_ENTER" action If(code == "2512", Return(True), [Notify("Sai mã số! Kiểm tra lại mã ở thanh HUD."), SetScreenVariable("code", "")])
    for _kd in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
        key "K_{}".format(_kd) action If(len(code) < 4, SetScreenVariable("code", code + _kd))
        key "K_KP{}".format(_kd) action If(len(code) < 4, SetScreenVariable("code", code + _kd))

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel_horror"
        background Frame(_kp_bg, Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 560
        padding (36, 30)

        vbox:
            spacing 16
            xalign 0.5

            text "KHÓA CỔNG CHÍNH" font FONT_DISPLAY_FALLBACK size 32 color "#ff6b78" xalign 0.5 substitute False
            text "Bấm các số bên dưới (hoặc gõ bàn phím) để nhập mã 4 chữ số" font FONT_HAND_FALLBACK size 24 color "#a8b2bd" xalign 0.5 substitute False

            $ padded = (code + "••••")[:4]
            hbox:
                spacing 14
                xalign 0.5
                for idx in range(4):
                    $ ch = padded[idx]
                    $ filled = idx < len(code)
                    frame:
                        style ("hud_card_active" if filled else "hud_card_horror")
                        xysize (82, 84)
                        padding (0, 0)
                        text ch font FONT_MONO_BOLD size 38 color ("#ffe49e" if filled else "#64748b") xalign 0.5 yalign 0.5 substitute False

            grid 3 4:
                spacing 12
                xalign 0.5
                for d in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
                    textbutton d:
                        style "hud_keypad_btn"
                        action If(len(code) < 4, SetScreenVariable("code", code + d))
                textbutton "Xóa":
                    style "hud_btn_danger"
                    action SetScreenVariable("code", code[:-1])
                    xysize (132, 74)
                    text_size 27
                    text_color "#f7f4ee"
                    text_xalign 0.5
                    text_yalign 0.5
                textbutton "0":
                    style "hud_keypad_btn"
                    action If(len(code) < 4, SetScreenVariable("code", code + "0"))
                textbutton "OK":
                    style "hud_btn_success"
                    action If(code == "2512", Return(True), [Notify("Sai mã số! Kiểm tra lại mã ở thanh HUD."), SetScreenVariable("code", "")])
                    xysize (132, 74)
                    text_size 27
                    text_xalign 0.5
                    text_yalign 0.5

            textbutton "Quay lại (Esc)":
                style "hud_btn_pill"
                action Return(False)
                xalign 0.5
                padding (32, 13)
                text_size 25


screen breathe_dialog_screen(line_text):
    modal True
    zorder 120

    key "dismiss" action Hide("breathe_dialog_screen")

    button:
        xysize (1920, 1080)
        padding (0, 0)
        background None
        action Hide("breathe_dialog_screen")

        window:
            style "window"
            background ui_textbox_bg(phase, stress, persistent.reduce_motion)

            window:
                style "namebox"
                background Frame(ui_namebox_bg(phase, persistent.reduce_motion), Borders(22, 12, 20, 12))
                text "Bạn" style "say_label" color "#90e0ef" substitute False

            text line_text style "say_dialogue" substitute False

            text "[Click hoặc bấm Space/Z để tiếp tục]" font FONT_MONO_FALLBACK size 20 color "#a8b2bd" xpos 1684 xanchor 1.0 ypos 192 substitute False


screen stage_prompt_screen(prompt_fmt, choices, target_minutes):
    zorder 20
    default hovered_stage = 0
    $ _is_horror = (phase == "horror")
    $ _hand_disp = ui_hand_cursor(_is_horror, persistent.reduce_motion, phase)

    if (game_minutes >= target_minutes or game_minutes >= 420 or pending_ending is not None) and not renpy.get_screen("breathe_dialog_screen") and not renpy.get_screen("inventory_screen") and not renpy.get_screen("phone_map_screen") and not renpy.get_screen("phone_screen"):
        timer 0.01 action Return("time_up")

    $ _prompt_txt = prompt_fmt.format(cur=format_game_time())
    window:
        style "window"
        background ui_textbox_bg(phase, stress, persistent.reduce_motion)
        text _prompt_txt style "say_dialogue" substitute False

    vbox at (ui_choice_fade if not persistent.reduce_motion else ui_no_motion):
        style_prefix "choice"
        for idx, (label_txt, ret_val) in enumerate(choices):
            $ _is_hov = (hovered_stage == idx)
            $ _idle_img = "gui/custom/btn_choice_horror_idle.png" if _is_horror else "gui/custom/btn_choice_idle.png"
            $ _hov_img = "gui/custom/btn_choice_horror_hover.png" if _is_horror else "gui/custom/btn_choice_hover.png"
            hbox:
                spacing 12
                xalign 0.5
                fixed:
                    xysize (48, 70)
                    yalign 0.5
                    if _is_hov:
                        add _hand_disp xalign 0.5 yalign 0.5 at (ui_no_motion if persistent.reduce_motion else ui_hand_bob)
                textbutton label_txt:
                    substitute False
                    action Return(ret_val)
                    hovered SetScreenVariable("hovered_stage", idx)
                    idle_background Frame(_hov_img if _is_hov else _idle_img, Borders(18, 12, 18, 12))
                    hover_background Frame(_hov_img, Borders(18, 12, 18, 12))
                    text_color ("#ff8c99" if (_is_hov and _is_horror) else ("#ffe49e" if _is_hov else "#f7f4ee"))
                    text_hover_color ("#ff8c99" if _is_horror else "#ffe49e")
                fixed:
                    xysize (48, 70)
