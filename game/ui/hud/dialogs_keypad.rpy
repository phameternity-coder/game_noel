## Gate keypad, breathe dialog & stage prompt screens

screen gate_keypad_screen():
    modal True
    zorder 110
    default code = ""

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
        xalign 0.5
        yalign 0.5
        xsize 520
        padding (34, 28)

        vbox:
            spacing 18
            xalign 0.5

            text "KHÓA CỔNG CHÍNH" font "fonts/Lora-Bold.ttf" size 28 color "#ff8c99" bold True xalign 0.5 substitute False
            text "Nhập mã số 4 chữ số thu thập từ 4 môn bắt buộc" size 18 color "#9aa6b5" xalign 0.5 substitute False

            $ padded = (code + "••••")[:4]
            hbox:
                spacing 14
                xalign 0.5
                for idx in range(4):
                    $ ch = padded[idx]
                    $ filled = idx < len(code)
                    frame:
                        style ("hud_card_active" if filled else "hud_card_horror")
                        xysize (72, 76)
                        padding (0, 0)
                        text ch font "fonts/Merriweather-Bold.ttf" size 34 color ("#ffe5a3" if filled else "#64748b") xalign 0.5 yalign 0.5 substitute False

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
                    xysize (120, 68)
                    text_size 21
                    text_color "#f5f1e8"
                    text_xalign 0.5
                    text_yalign 0.5
                textbutton "0":
                    style "hud_keypad_btn"
                    action If(len(code) < 4, SetScreenVariable("code", code + "0"))
                textbutton "OK":
                    style "hud_btn_success"
                    action If(code == "2512", Return(True), [Notify("Sai mã số! Kiểm tra lại mã ở thanh HUD."), SetScreenVariable("code", "")])
                    xysize (120, 68)
                    text_size 23
                    text_xalign 0.5
                    text_yalign 0.5

            textbutton "Quay lại (Esc)":
                style "hud_btn_pill"
                action Return(False)
                xalign 0.5
                padding (26, 10)
                text_size 20


screen breathe_dialog_screen(line_text):
    modal True
    zorder 120
    $ _is_horror = (phase == "horror")

    key "dismiss" action Hide("breathe_dialog_screen")

    button:
        xysize (1920, 1080)
        padding (0, 0)
        background None
        action Hide("breathe_dialog_screen")

        window:
            style "window"
            background Frame("gui/custom/textbox_horror.png" if _is_horror else "gui/custom/textbox_normal.png", Borders(28, 28, 28, 28))

            window:
                style "namebox"
                background Frame("gui/custom/namebox_horror.png" if _is_horror else "gui/custom/namebox_normal.png", Borders(20, 12, 20, 12))
                text "Bạn" style "say_label" color "#90e0ef" substitute False

            text line_text style "say_dialogue" substitute False

            text "[Click hoặc bấm Space/Z để tiếp tục]" font gui.interface_text_font size 17 color "#9aa6b5" xpos 1684 xanchor 1.0 ypos 176 substitute False


screen stage_prompt_screen(prompt_fmt, choices, target_minutes):
    zorder 20
    $ _is_horror = (phase == "horror")

    if (game_minutes >= target_minutes or game_minutes >= 420 or pending_ending is not None) and not renpy.get_screen("breathe_dialog_screen") and not renpy.get_screen("inventory_screen") and not renpy.get_screen("phone_map_screen") and not renpy.get_screen("phone_screen"):
        timer 0.01 action Return("time_up")

    $ _prompt_txt = prompt_fmt.format(cur=format_game_time())
    window:
        style "window"
        background Frame("gui/custom/textbox_horror.png" if _is_horror else "gui/custom/textbox_normal.png", Borders(28, 28, 28, 28))
        text _prompt_txt style "say_dialogue" substitute False

    vbox at (ui_choice_fade if not persistent.reduce_motion else ui_no_motion):
        style_prefix "choice"
        for label_txt, ret_val in choices:
            textbutton label_txt:
                substitute False
                action Return(ret_val)
                idle_background Frame("gui/custom/btn_choice_horror_idle.png" if _is_horror else "gui/custom/btn_choice_idle.png", Borders(24, 16, 24, 16))
                hover_background Frame("gui/custom/btn_choice_horror_hover.png" if _is_horror else "gui/custom/btn_choice_hover.png", Borders(24, 16, 24, 16))
                text_hover_color ("#ffd2d7" if _is_horror else "#ffe5a3")
