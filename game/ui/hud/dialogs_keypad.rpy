## Gate keypad, breathe dialog & stage prompt screens

screen gate_keypad_screen():
    modal True
    zorder 110
    default code = ""

    add Solid("#000000cc")

    frame:
        style "hud_panel"
        xalign 0.5
        yalign 0.5
        xsize 540
        padding (32, 28)

        vbox:
            spacing 18
            xalign 0.5

            text "KHÓA CỔNG CHÍNH" size 30 color "#f5c469" bold True xalign 0.5 substitute False
            text "Nhập mã số 4 chữ số thu thập từ 4 môn bắt buộc" size 20 color "#9fb0bd" xalign 0.5 substitute False

            frame:
                background "#070c11"
                padding (20, 14)
                xfill True
                $ padded = (code + "____")[:4]
                text "[{}]  [{}]  [{}]  [{}]".format(padded[0], padded[1], padded[2], padded[3]) size 36 color "#8ecae6" bold True xalign 0.5 substitute False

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
                    text_size 22
                    text_color "#f3efe6"
                    text_xalign 0.5
                    text_yalign 0.5
                textbutton "0":
                    style "hud_keypad_btn"
                    action If(len(code) < 4, SetScreenVariable("code", code + "0"))
                textbutton "OK":
                    style "hud_btn_success"
                    action If(code == "2512", Return(True), [Notify("Sai mã số! Kiểm tra lại mã ở thanh HUD."), SetScreenVariable("code", "")])
                    xysize (120, 68)
                    text_size 24
                    text_xalign 0.5
                    text_yalign 0.5

            textbutton "Quay lại":
                style "hud_btn_pill"
                action Return(False)
                xalign 0.5
                padding (24, 10)
                text_size 22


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

            window:
                style "namebox"
                text "Bạn" style "say_label" color "#90e0ef" substitute False

            text line_text style "say_dialogue" substitute False

            text "[Click hoặc bấm Space/Z để tiếp tục]" size 19 color "#9fb0bd" xpos 1680 xanchor 1.0 ypos 174 substitute False


screen stage_prompt_screen(prompt_fmt, choices, target_minutes):
    zorder 20

    if (game_minutes >= target_minutes or game_minutes >= 420 or pending_ending is not None) and not renpy.get_screen("breathe_dialog_screen") and not renpy.get_screen("inventory_screen") and not renpy.get_screen("phone_map_screen"):
        timer 0.01 action Return("time_up")

    $ _prompt_txt = prompt_fmt.format(cur=format_game_time())
    window:
        style "window"
        text _prompt_txt style "say_dialogue" substitute False

    vbox:
        style_prefix "choice"
        for label_txt, ret_val in choices:
            textbutton label_txt:
                substitute False
                action Return(ret_val)
