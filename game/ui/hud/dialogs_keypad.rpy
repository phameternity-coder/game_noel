## Gate keypad, breathe dialog & stage prompt screens (0px OMORI Dossier)

screen gate_keypad_screen():
    modal True
    zorder 110
    default code = ""
    $ _kp_rm = ui_effective_reduce_motion(persistent.reduce_motion)
    $ _kp_bg = ui_panel_bg("horror", _kp_rm)

    key "K_ESCAPE" action Return(False)
    key "game_menu" action Return(False)
    key "K_BACKSPACE" action SetScreenVariable("code", code[:-1])
    key "K_RETURN" action If(code == "2512", Return(True), [Notify(__("Sai mật mã! Kiểm tra lại 4 chữ số trên màn hình.")), SetScreenVariable("code", "")])
    key "K_KP_ENTER" action If(code == "2512", Return(True), [Notify(__("Sai mật mã! Kiểm tra lại 4 chữ số trên màn hình.")), SetScreenVariable("code", "")])
    for _kd in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
        key "K_{}".format(_kd) action If(len(code) < 4, SetScreenVariable("code", code + _kd))
        key "K_KP{}".format(_kd) action If(len(code) < 4, SetScreenVariable("code", code + _kd))

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not _kp_rm else ui_no_motion):
        style "hud_panel_horror"
        background _kp_bg
        xalign 0.5
        yalign 0.5
        xsize 560
        padding (36, 30)

        vbox:
            spacing 16
            xalign 0.5

            text _("KHÓA CỔNG CHÍNH") font FONT_DISPLAY_FALLBACK size 32 color "#ff6b78" xalign 0.5
            text _("Bấm các số bên dưới (hoặc gõ bàn phím) để nhập mã 4 chữ số") font FONT_HAND_FALLBACK size 24 color "#a8b2bd" xalign 0.5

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
                textbutton _("Xóa"):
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
                    action If(code == "2512", Return(True), [Notify(__("Sai mật mã! Kiểm tra lại 4 chữ số trên màn hình.")), SetScreenVariable("code", "")])
                    xysize (132, 74)
                    text_size 27
                    text_xalign 0.5
                    text_yalign 0.5

            textbutton _("Quay lại (Esc)"):
                style "hud_btn_pill"
                action Return(False)
                xalign 0.5
                padding (32, 13)
                text_size 25


screen breathe_dialog_screen(line_text):
    modal True
    zorder 120
    $ _is_touch_dlg = ux_is_phone_ui()
    $ _dlg_y = 700 if _is_touch_dlg else 780
    $ _dlg_h = 276 if _is_touch_dlg else 238
    $ _dlg_rm = ui_effective_reduce_motion(persistent.reduce_motion)
    $ _dlg_bg = ui_textbox_bg(phase, stress, _dlg_rm)

    key "dismiss" action Hide("breathe_dialog_screen")
    key "K_ESCAPE" action Hide("breathe_dialog_screen")
    key "game_menu" action Hide("breathe_dialog_screen")

    button:
        xysize (1920, 1080)
        padding (0, 0)
        background None
        action Hide("breathe_dialog_screen")

        window:
            style "window"
            ypos _dlg_y
            ysize _dlg_h
            background (Transform(_dlg_bg, xysize=(1800, _dlg_h)) if _is_touch_dlg else _dlg_bg)

            window:
                style "namebox"
                background Frame(ui_namebox_bg(phase, persistent.reduce_motion), Borders(22, 12, 20, 12))
                text _("Bạn") style "say_label" color "#90e0ef"

            vbox:
                xpos gui.dialogue_xpos
                xsize (1680 if _is_touch_dlg else 1612)
                ypos 28
                spacing 10
                text __(line_text) style "say_dialogue" xpos 0 ypos 0 substitute False
                text (_("(Chạm màn hình để tiếp tục)") if _is_touch_dlg else _("(Click chuột hoặc bấm phím bất kỳ để tiếp tục)")) font FONT_MONO_FALLBACK size (24 if _is_touch_dlg else 20) color "#a8b2bd" xalign 1.0 substitute False


screen mystery_bear_use_screen():
    modal True
    zorder 130
    default elapsed = 0.0

    key "dismiss" action [Function(stop_sfx_safe, 0.05), Hide("mystery_bear_use_screen")]
    key "K_ESCAPE" action [Function(stop_sfx_safe, 0.05), Hide("mystery_bear_use_screen")]
    key "game_menu" action [Function(stop_sfx_safe, 0.05), Hide("mystery_bear_use_screen")]
    timer 0.1 repeat True action [SetScreenVariable("elapsed", elapsed + 0.1), If(elapsed >= 0.35 and not renpy.music.is_playing(channel="sound"), Hide("mystery_bear_use_screen"))]

    button:
        xysize (1920, 1080)
        padding (0, 0)
        background Solid("#05080fd0")
        action [Function(stop_sfx_safe, 0.05), Hide("mystery_bear_use_screen")]

        vbox:
            spacing 16
            xalign 0.5
            yalign 0.5
            $ _is_phone_bear = ux_is_phone_ui()
            add Transform(get_item_image_path("mystery_bear"), xysize=(440, 440), fit="contain") xalign 0.5
            text _("Gấu bông bí ẩn") font FONT_DISPLAY_FALLBACK size (38 if _is_phone_bear else 34) color "#f2c96b" xalign 0.5
            text (_("(Chạm màn hình để dừng phát)") if _is_phone_bear else _("(Click chuột để dừng phát)")) font FONT_MONO_FALLBACK size (24 if _is_phone_bear else 20) color "#a8b2bd" xalign 0.5 substitute False


screen stage_prompt_screen(prompt_fmt, choices, target_minutes):
    zorder 20
    default hovered_stage = 0
    $ _is_horror = (phase == "horror")
    $ _sp_rm = ui_effective_reduce_motion(persistent.reduce_motion)
    $ _is_phone_sp = ux_is_phone_ui()
    $ _sp_bg = ui_textbox_bg(phase, stress, _sp_rm)
    $ _hand_disp = ui_hand_cursor(_is_horror, _sp_rm, phase)

    if (game_minutes >= target_minutes or game_minutes >= 420 or pending_ending is not None) and not renpy.get_screen("breathe_dialog_screen") and not renpy.get_screen("inventory_screen") and not renpy.get_screen("mystery_bear_use_screen") and not renpy.get_screen("phone_map_screen") and not renpy.get_screen("phone_screen"):
        timer 0.01 action Return("time_up")

    $ _prompt_txt = prompt_fmt.format(cur=format_game_time())
    window:
        style "window"
        background (Transform(_sp_bg, xysize=(1800, 276)) if _is_phone_sp else _sp_bg)
        text _prompt_txt style "say_dialogue" substitute False

    vbox at (ui_choice_fade if not _sp_rm else ui_no_motion):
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


screen hud_tutorial_screen():
    modal True
    zorder 150
    default step_idx = 0

    key "K_ESCAPE" action Return(False)
    key "game_menu" action Return(False)
    key "K_LEFT" action If(step_idx > 0, SetScreenVariable("step_idx", step_idx - 1), NullAction())
    key "K_RIGHT" action If(step_idx < 3, SetScreenVariable("step_idx", step_idx + 1), Return(True))
    key "K_SPACE" action If(step_idx < 3, SetScreenVariable("step_idx", step_idx + 1), Return(True))
    key "K_RETURN" action If(step_idx < 3, SetScreenVariable("step_idx", step_idx + 1), Return(True))

    python:
        _is_t_tut = ux_is_phone_ui() or renpy.variant("touch")
        _tut_steps = [
            {
                "rect": (30, 8, 496, 114) if _is_t_tut else (14, 8, 390, 88),
                "title": __("1/4 - CHỈ SỐ SINH TỒN"),
                "body": __("Đây là Độ căng thẳng (Stress) và Độ no (Hunger) của bạn. Hãy giữ Stress dưới 100% và Hunger trên 0% để không gục ngã giữa đêm."),
                "arrow": "up",
                "arrow_pos": (278, 128) if _is_t_tut else (209, 102),
                "card_pos": (28, 178 if _is_t_tut else 152, 0.0, 0.0),
            },
            {
                "rect": (640, 8, 640, 102),
                "title": __("2/4 - ĐỒNG HỒ & ĐỊA ĐIỂM"),
                "body": __("Theo dõi khung giờ và vị trí hiện tại. Cố gắng hoàn thành mọi việc trực nhật trước 00:00!"),
                "arrow": "up",
                "arrow_pos": (960, 116),
                "card_pos": (960, 166, 0.5, 0.0),
            },
            {
                "rect": (1500, 8, 390, 108) if _is_t_tut else (1584, 6, 324, 96),
                "title": __("3/4 - CÔNG CỤ HỖ TRỢ"),
                "body": __("• Điện thoại: Mở Bản đồ, Ảnh và giải trí.\n• Balo: Xem vật phẩm hiện có và dùng thực phẩm.\n• Hít thở: Giảm 5% Căng thẳng (tốn 10 phút)."),
                "arrow": "up",
                "arrow_pos": (1695, 122) if _is_t_tut else (1746, 108),
                "card_pos": (1890, 172 if _is_t_tut else 158, 1.0, 0.0),
            },
            {
                "rect": (42, 976, 1292, 90) if _is_t_tut else (84, 1010, 980, 56),
                "title": __("4/4 - GHI CHÚ & PHÍM TẮT"),
                "body": (__("• Ghi chú (hoặc Cài đặt -> Ghi chú): Thông tin những mẩu giấy bạn vô tình nhặt được.\n• Thao tác: Chạm màn hình để đọc tiếp, dùng thanh nút bên dưới để Lùi, Lịch sử, Tua hoặc Lưu game. Xem thêm chi tiết ở mục Hướng dẫn.") if _is_t_tut else __("• Ghi chú (hoặc Esc -> Ghi chú): Thông tin những mẩu giấy bạn vô tình nhặt được.\n• Phím tắt: Click / bấm phím bất kỳ đọc tiếp, C mở Lịch sử, Tab để tua thoại, Esc mở Menu. Xem thêm chi tiết ở mục Hướng dẫn.")),
                "arrow": "down",
                "arrow_pos": (688, 938) if _is_t_tut else (900, 956),
                "card_pos": (110, 930 if _is_t_tut else 948, 0.0, 1.0),
            },
        ]
        _cur = _tut_steps[min(max(0, step_idx), 3)]
        _sx, _sy, _sw, _sh = _cur["rect"]
        _ax, _ay = _cur["arrow_pos"]
        _cx, _cy, _cax, _cay = _cur["card_pos"]

    ## 4 mảnh nền tối khoét sáng đúng vùng HUD đang giải thích
    if _sy > 0:
        add Solid("#03060cd2") xpos 0 ypos 0 xsize 1920 ysize _sy
    if (_sy + _sh) < 1080:
        add Solid("#03060cd2") xpos 0 ypos (_sy + _sh) xsize 1920 ysize (1080 - _sy - _sh)
    if _sx > 0:
        add Solid("#03060cd2") xpos 0 ypos _sy xsize _sx ysize _sh
    if (_sx + _sw) < 1920:
        add Solid("#03060cd2") xpos (_sx + _sw) ypos _sy xsize (1920 - _sx - _sw) ysize _sh

    ## Viền sáng vàng khoanh vùng spotlight
    add Solid("#f2c96b") xpos _sx ypos _sy xsize _sw ysize 3
    add Solid("#f2c96b") xpos _sx ypos (_sy + _sh - 3) xsize _sw ysize 3
    add Solid("#f2c96b") xpos _sx ypos _sy xsize 3 ysize _sh
    add Solid("#f2c96b") xpos (_sx + _sw - 3) ypos _sy xsize 3 ysize _sh

    ## Mũi tên chỉ thẳng vào vùng đang giải thích
    vbox:
        xpos _ax
        xanchor 0.5
        ypos _ay
        spacing -4
        if _cur["arrow"] == "up":
            text "▲" font "DejaVuSans.ttf" size 28 color "#f2c96b" xalign 0.5 substitute False
            add Solid("#f2c96b", xysize=(4, 24)) xalign 0.5
        else:
            add Solid("#f2c96b", xysize=(4, 24)) xalign 0.5
            text "▼" font "DejaVuSans.ttf" size 28 color "#f2c96b" xalign 0.5 substitute False

    ## Thẻ giải thích & nút điều hướng bước
    frame:
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "afternoon"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xpos _cx
        ypos _cy
        xanchor _cax
        yanchor _cay
        xsize (760 if _is_t_tut else 680)
        padding ((30, 24) if _is_t_tut else (28, 22))

        vbox:
            spacing 12
            xfill True

            text _cur["title"] font FONT_DISPLAY_FALLBACK size (28 if _is_t_tut else 25) color "#f2c96b" substitute False
            text _cur["body"] font FONT_HAND_FALLBACK size (26 if _is_t_tut else 24) color "#f7f4ee" line_spacing 5 xmaximum (700 if _is_t_tut else 624) substitute False

            hbox:
                spacing 12
                xfill True

                textbutton _("Bỏ qua"):
                    style "hud_btn_pill"
                    action Return(False)
                    padding ((22, 12) if _is_t_tut else (18, 9))
                    text_size (21 if _is_t_tut else 18)
                    text_color "#94a3b8"

                hbox:
                    spacing 10
                    xalign 1.0
                    if step_idx > 0:
                        textbutton _("← Trước"):
                            style "hud_btn_pill"
                            action SetScreenVariable("step_idx", step_idx - 1)
                            padding ((24, 12) if _is_t_tut else (20, 9))
                            text_size (22 if _is_t_tut else 19)
                    if step_idx < 3:
                        textbutton _("Tiếp theo →"):
                            style "hud_btn_success"
                            action SetScreenVariable("step_idx", step_idx + 1)
                            padding ((26, 12) if _is_t_tut else (22, 9))
                            text_size (22 if _is_t_tut else 19)
                    else:
                        textbutton _("Bắt đầu trực nhật!"):
                            style "hud_btn_success"
                            action Return(True)
                            padding ((26, 12) if _is_t_tut else (22, 9))
                            text_size (22 if _is_t_tut else 19)


screen wipe_confirm_step1():
    modal True
    zorder 160

    key "K_ESCAPE" action Hide("wipe_confirm_step1")
    key "game_menu" action Hide("wipe_confirm_step1")

    add Solid("#05080fd8")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg("morning", persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 680
        padding (36, 28)

        vbox:
            spacing 16
            xfill True

            text _("XÁC NHẬN XÓA DỮ LIỆU") font FONT_DISPLAY_FALLBACK size 27 color "#f2c96b" xalign 0.5
            text _("Thao tác này sẽ xóa toàn bộ file lưu (Save), Thành tựu, Ghi chú đã mở và Kỷ lục để đưa game về trạng thái ban đầu.\n\nBạn có chắc chắn muốn tiếp tục không?") font FONT_HAND_FALLBACK size 24 color "#f7f4ee" line_spacing 5 xalign 0.5 text_align 0.5 xmaximum 608

            hbox:
                spacing 16
                xalign 0.5

                textbutton _("Hủy bỏ"):
                    style "hud_btn_pill"
                    action Hide("wipe_confirm_step1")
                    padding (28, 12)
                    text_size 21

                textbutton _("Tiếp tục xóa"):
                    style "hud_btn_danger"
                    action [Hide("wipe_confirm_step1"), Show("wipe_confirm_step2")]
                    padding (28, 12)
                    text_size 21


screen wipe_confirm_step2():
    modal True
    zorder 165
    default wait_secs = 5

    key "K_ESCAPE" action Hide("wipe_confirm_step2")
    key "game_menu" action Hide("wipe_confirm_step2")
    if wait_secs > 0:
        timer 1.0 repeat True action SetScreenVariable("wait_secs", wait_secs - 1)

    add Solid("#180205eb")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        background Solid("#dc2626")
        xalign 0.5
        yalign 0.5
        padding (3, 3)

        frame:
            style "hud_panel_horror"
            background Frame(ui_panel_bg("horror", persistent.reduce_motion), Borders(28, 28, 28, 28))
            xsize 700
            padding (36, 28)

            vbox:
                spacing 16
                xfill True

                hbox:
                    spacing 10
                    xalign 0.5
                    text "⚠" font "DejaVuSans.ttf" size 34 color "#ff5c6a" yalign 0.5 substitute False
                    text _("CẢNH BÁO NGUY HIỂM") font FONT_DISPLAY_FALLBACK size 29 color "#ff5c6a" yalign 0.5

                frame:
                    background Solid("#2b070dcc")
                    padding (20, 16)
                    xfill True
                    text _("Mọi ký ức, lời nguyền đã giải, hồ sơ ghi chú và toàn bộ file lưu sẽ bị XÓA VĨNH VIỄN và KHÔNG THỂ KHÔI PHỤC!\n\nSau khi xóa, game sẽ khởi động lại từ đầu.\nBẠN CÓ CHẮC CHẮN KHÔNG?") font FONT_HAND_FALLBACK size 24 color "#fecaca" line_spacing 5 xalign 0.5 text_align 0.5 xmaximum 588

                hbox:
                    spacing 16
                    xalign 0.5

                    textbutton _("Quay lại (Không xóa)"):
                        style "hud_btn_pill"
                        action Hide("wipe_confirm_step2")
                        padding (26, 12)
                        text_size 20

                    if wait_secs > 0:
                        textbutton __("CHỜ {}s ĐỂ XÁC NHẬN...").format(wait_secs):
                            action NullAction()
                            sensitive False
                            substitute False
                            padding (28, 12)
                            idle_background Solid("#3b0d14")
                            insensitive_background Solid("#3b0d14")
                            text_font FONT_MONO_BOLD
                            text_size 20
                            text_insensitive_color "#fca5a588"
                    else:
                        button:
                            action Function(wipe_all_game_data)
                            padding (28, 12)
                            idle_background Solid("#991b1b")
                            hover_background Solid("#ef4444")
                            hover_sound "audio/sfx/hover.ogg"
                            activate_sound "audio/sfx/click.ogg"
                            hbox:
                                spacing 8
                                xalign 0.5
                                yalign 0.5
                                text "⚠" font "DejaVuSans.ttf" size 21 color "#fef08a" yalign 0.5 substitute False
                                text _("XÓA VĨNH VIỄN NGAY!") font FONT_MONO_BOLD size 20 color "#ffffff" yalign 0.5
