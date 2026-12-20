## Navigation & Main Menu screens (OMORI Typographic Dossier - 0px borders)
init offset = -1

screen navigation(from_main_menu=False):

    $ _notes_unread = lore_has_unread()

    if not main_menu and not from_main_menu:

        vbox:
            style_prefix "navigation"
            xpos 40
            ypos 520
            yanchor 0.5
            spacing 6

            textbutton _("Lịch sử thoại") action ShowMenu("history")

            textbutton _("Lưu game") action ShowMenu("save")

            textbutton _("Tải game") action ShowMenu("load")

            textbutton _("Cài đặt") action ShowMenu("preferences")

            textbutton _("Thành tựu") action ShowMenu("achievements_screen")

            textbutton (_("Ghi chú (!)") if _notes_unread else _("Ghi chú")) action ShowMenu("notes_screen")

            if _in_replay:

                textbutton _("Kết thúc Replay") action EndReplay(confirm=True)

            else:

                textbutton _("Về Menu chính") action MainMenu()

            textbutton _("Thông tin") action ShowMenu("about")

            textbutton _("Hướng dẫn") action ShowMenu("help")

            if renpy.variant("pc"):

                textbutton _("Thoát game") action Quit(confirm=True)


style main_menu_typographic_btn is button:
    background None
    hover_background None
    selected_background None
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    xsize 340
    ysize 56
    padding (18, 8, 14, 8)
    idle_background None
    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(12, 8, 12, 8))
    selected_background Frame("gui/custom/btn_sharp_hover.png", Borders(12, 8, 12, 8))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style navigation_button_text:
    properties gui.text_properties("navigation_button")
    font FONT_HAND_FALLBACK
    size 31
    color "#d5dde5"
    hover_color "#ffe49e"
    selected_color "#f2c96b"
    yalign 0.5


screen main_menu():

    tag menu
    on "show" action [Function(play_main_menu_bgm_if_active), Function(ux_on_main_menu_show)]
    default mm_hover = ""
    default menu_hover_social = ""
    default menu_hover_info = False
    default menu_hover_help = False
    default menu_hover_credits = False

    $ _mm_prof = ee_main_menu_profile(persistent.achievements)
    $ _credit_replay_mode = ee_credits_replay_mode(persistent.achievements)
    $ _dossier_tag = _mm_prof["tag"]
    $ _dossier_col = _mm_prof["color"]
    $ _rm = persistent.reduce_motion
    $ _unlocked_hidden = _mm_prof["red_accent"]
    $ _title_accent = "#ff5c6a" if _unlocked_hidden else "#f2c96b"
    $ _title_rule = ui_chalk_rule(_unlocked_hidden, _rm)
    $ _sweep_col = "#ff5c6a" if _unlocked_hidden else "#f2c96b"
    $ _sweep_primary_col = "#ff4757" if _unlocked_hidden else "#f5c451"
    $ _hov_ink = "#0b111c"
    $ _echo_col = "#fff8e6" if _unlocked_hidden else "#b91c1c"
    $ _hand_disp = ui_hand_cursor(_unlocked_hidden, _rm)
    $ _notes_unread = lore_has_unread()
    $ _is_phone_mm = ux_is_phone_ui()
    $ _has_save_mm = ux_has_any_save()
    $ _mm_w = 560 if _is_phone_mm else 460
    if _has_save_mm:
        $ _mm_items = [("01", _("Tiếp tục chơi"), ux_continue_latest_action(), True), ("02", _("Bắt đầu mới"), Start(), False), ("03", _("Tải game"), ShowMenu("load"), False), ("04", _("Thành tựu"), ShowMenu("achievements_screen"), False), ("05", _("Ghi chú"), ShowMenu("notes_screen"), False), ("06", _("Cài đặt"), ShowMenu("preferences"), False)]
        if renpy.variant("pc"):
            $ _mm_items.append(("07", _("Thoát"), Quit(confirm=False), False))
    else:
        $ _mm_items = [("01", _("Bắt đầu chơi"), Start(), True), ("02", _("Tải game"), ShowMenu("load"), False), ("03", _("Thành tựu"), ShowMenu("achievements_screen"), False), ("04", _("Ghi chú"), ShowMenu("notes_screen"), False), ("05", _("Cài đặt"), ShowMenu("preferences"), False)]
        if renpy.variant("pc"):
            $ _mm_items.append(("06", _("Thoát"), Quit(confirm=False), False))

    add gui.main_menu_background

    ## Scrim trái (tăng nhẹ độ tương phản vùng chữ, bảo toàn ảnh mưa CLB bên phải)
    add "gui/custom/scrim_main_menu.png"
    add "gui/custom/scrim_main_menu.png" alpha 0.45

    ## Cụm Tiêu đề + Mục lục chữ trần căn trái
    vbox:
        xpos 88
        yalign 0.42
        xsize (700 if _is_phone_mm else 620)
        spacing 26

        if gui.show_name:
            vbox:
                xalign 0.0
                spacing 0

                text _dossier_tag font FONT_MONO_BOLD size (20 if _is_phone_mm else 17) kerning 2 color _dossier_col outlines [(1, "#05070ae0", 0, 0)] substitute False
                null height 10
                text "Cây thông, kỳ thi &" font FONT_HAND_FALLBACK size (54 if _is_phone_mm else 48) color "#ede7dc" bold True outlines [(2, "#05070ae6", 0, 0)] substitute False
                text "GIÁNG SINH" font FONT_DISPLAY_FALLBACK size (90 if _is_phone_mm else 82) kerning 2 color _title_accent yoffset -8 outlines [(3, "#05070af0", 0, 0)] substitute False
                null height 4
                add _title_rule xsize (470 if _is_phone_mm else 430) ysize 9

        vbox:
            xalign 0.0
            spacing 6

            for _code, _label, _act, _is_primary in _mm_items:
                $ _is_hov = (mm_hover == _code)
                $ _btn_h = (80 if _is_primary else 70) if _is_phone_mm else (68 if _is_primary else 58)
                $ _lbl_sz = (50 if _is_primary else 44) if _is_phone_mm else (40 if _is_primary else 35)
                $ _rule_w = max(120, min(420 if _is_phone_mm else 340, int(len(_label) * (22 if _is_primary else 18)) + 16))
                button:
                    style "main_menu_typographic_btn"
                    action _act
                    hovered SetScreenVariable("mm_hover", _code)
                    unhovered SetScreenVariable("mm_hover", "")
                    xsize _mm_w
                    ysize _btn_h
                    padding (0, 0)

                    fixed:
                        xysize (_mm_w, _btn_h)
                        if _is_hov:
                            add Solid(_sweep_primary_col if _is_primary else _sweep_col, xysize=(_mm_w, _btn_h)) at (ui_no_motion if _rm else (ui_mm_sweep_bg_primary if _is_primary else ui_mm_sweep_bg))
                            if _is_primary:
                                if not _rm:
                                    add Solid("#ffffffaa", xysize=(76, _btn_h)) yalign 0.5 at ui_mm_primary_shine
                                add Solid("#0b111c", xysize=(7, _btn_h)) xalign 0.0 yalign 0.5 at (ui_no_motion if _rm else ui_mm_left_bar_in)
                                add Solid("#fff8e6dd", xysize=(_mm_w, 2)) at (ui_no_motion if _rm else ui_mm_sweep_bg_primary)
                                add Solid("#fff8e6dd", xysize=(_mm_w, 2)) yoffset (_btn_h - 2) at (ui_no_motion if _rm else ui_mm_sweep_bg_primary)

                        vbox:
                            spacing 3
                            xpos 10
                            yalign 0.5
                            at ((ui_mm_item_hover_static if _is_hov else ui_mm_item_idle_static) if _rm else (ui_mm_item_hover if _is_hov else ui_mm_item_idle))
                            hbox:
                                spacing 12
                                fixed:
                                    xysize (42, 34)
                                    yalign 0.5
                                    if _is_hov:
                                        add _hand_disp xalign 0.0 yalign 0.5 at (ui_no_motion if _rm else ui_mm_hand_in)
                                text _code font FONT_MONO_BOLD size (21 if _is_phone_mm else 18) color (_hov_ink if _is_hov else "#b6afa2") outlines ([] if _is_hov else [(1, "#05070ae0", 0, 0)]) yalign 0.5 substitute False
                                if _is_primary and _is_hov and not _rm:
                                    fixed:
                                        xsize (380 if _is_phone_mm else 325)
                                        ysize (54 if _is_phone_mm else 48)
                                        yalign 0.5
                                        text _label font FONT_HAND_FALLBACK size _lbl_sz bold True color _echo_col yalign 0.5 at ui_mm_primary_echo
                                        text _label font FONT_HAND_FALLBACK size _lbl_sz bold True color _hov_ink yalign 0.5 at ui_mm_primary_glitch
                                else:
                                    text _label font FONT_HAND_FALLBACK size _lbl_sz bold _is_primary color (_hov_ink if _is_hov else "#ede7dc") outlines ([] if _is_hov else [(2, "#05070ae6", 0, 0)]) yalign 0.5
                                if _code == "04" and _notes_unread:
                                    add Solid("#ef4444", xysize=(10, 10)) yalign 0.5
                            if _is_hov:
                                add Solid("#0b111ccc", xsize=_rule_w, ysize=4) xpos 54 at (ui_no_motion if _rm else ui_mm_rule_draw)
                            else:
                                null height 4

    ## Góc dưới trái: Thông tin & Hướng dẫn đồng bộ chữ trần căn cùng trục xpos 88
    hbox:
        xpos 88
        ypos 958
        spacing 28

        button:
            style "main_menu_sfx_button"
            alt _("Thông tin")
            action ShowMenu("about")
            hovered SetScreenVariable("menu_hover_info", True)
            unhovered SetScreenVariable("menu_hover_info", False)
            padding ((16, 12) if _is_phone_mm else (4, 6))
            at (ui_no_motion if _rm else (ui_mm_sub_hover if menu_hover_info else ui_mm_sub_idle))
            hbox:
                spacing 9
                add "gui/custom/icon_info.png" zoom (1.08 if _is_phone_mm else 0.82) yalign 0.5
                text _("Thông tin") font FONT_HAND_FALLBACK size (34 if _is_phone_mm else 23) color (_title_accent if menu_hover_info else "#ede7dc") outlines [(1, "#05070ae6", 0, 0)] yalign 0.5

        if _credit_replay_mode is not None:
            button:
                style "main_menu_sfx_button"
                alt _("Xem lại Credit")
                action ShowMenu("credits_replay_screen", mode=_credit_replay_mode)
                hovered SetScreenVariable("menu_hover_credits", True)
                unhovered SetScreenVariable("menu_hover_credits", False)
                padding ((16, 12) if _is_phone_mm else (4, 6))
                at (ui_no_motion if _rm else (ui_mm_sub_hover if menu_hover_credits else ui_mm_sub_idle))
                hbox:
                    spacing 9
                    fixed:
                        xysize (28, 28)
                        yalign 0.5
                        $ _cr_ico_col = "#ff5c6a" if _credit_replay_mode == "hidden" else "#f2c96b"
                        add Solid("#ede7dc", xysize=(24, 2)) xpos 2 ypos 4
                        add Solid("#ede7dc", xysize=(24, 2)) xpos 2 ypos 22
                        add Solid("#ede7dc", xysize=(2, 20)) xpos 2 ypos 4
                        add Solid("#ede7dc", xysize=(2, 20)) xpos 24 ypos 4
                        add Solid(_cr_ico_col, xysize=(14, 2)) xpos 7 ypos 10
                        add Solid("#ede7dc", xysize=(10, 2)) xpos 9 ypos 14
                        add Solid("#ede7dc", xysize=(14, 2)) xpos 7 ypos 18
                    text _("Credits") font FONT_HAND_FALLBACK size (34 if _is_phone_mm else 23) color (_title_accent if menu_hover_credits else "#ede7dc") outlines [(1, "#05070ae6", 0, 0)] yalign 0.5

        button:
            style "main_menu_sfx_button"
            alt _("Hướng dẫn")
            action ShowMenu("help")
            hovered SetScreenVariable("menu_hover_help", True)
            unhovered SetScreenVariable("menu_hover_help", False)
            padding ((16, 12) if _is_phone_mm else (4, 6))
            at (ui_no_motion if _rm else (ui_mm_sub_hover if menu_hover_help else ui_mm_sub_idle))
            hbox:
                spacing 9
                add "gui/custom/icon_help.png" zoom (1.08 if _is_phone_mm else 0.82) yalign 0.5
                text _("Hướng dẫn") font FONT_HAND_FALLBACK size (34 if _is_phone_mm else 23) color (_title_accent if menu_hover_help else "#ede7dc") outlines [(1, "#05070ae6", 0, 0)] yalign 0.5

        if giveaway_has_pending_unsent():
            button:
                style "main_menu_sfx_button"
                alt _("Gửi lại Giveaway")
                action [Function(giveaway_load_pending_for_retry), Show("giveaway_form_screen")]
                padding ((16, 12) if _is_phone_mm else (8, 6))
                text _("★ Gửi Giveaway") font FONT_HAND_FALLBACK size (34 if _is_phone_mm else 23) color "#86efac" outlines [(1, "#05070ae6", 0, 0)] yalign 0.5

    ## Công tắc ngôn ngữ VN | EN dạng hộp dossier 0px góc trên phải
    frame:
        background Frame("gui/custom/btn_sharp_idle.png", Borders(12, 8, 12, 8))
        xalign 0.98
        ypos 26
        ysize (66 if _is_phone_mm else 48)
        padding ((18, 8) if _is_phone_mm else (14, 6))
        hbox:
            spacing 8
            yalign 0.5
            add "gui/custom/icon_globe.png" zoom (1.08 if _is_phone_mm else 0.86) yalign 0.5
            textbutton "VN":
                style "main_menu_sfx_button"
                action Language(None)
                padding ((12, 6) if _is_phone_mm else (8, 2))
                hover_background Solid("#f2c96b22")
                selected_background Solid("#f2c96b33")
                text_font FONT_MONO_BOLD
                text_size (28 if _is_phone_mm else 18)
                text_color "#ede7dc"
                text_hover_color _title_accent
                text_selected_color _title_accent
            text "|" font FONT_MONO_FALLBACK size (26 if _is_phone_mm else 17) color "#b6afa2" yalign 0.5 substitute False
            textbutton "EN":
                style "main_menu_sfx_button"
                action Language("english")
                padding ((12, 6) if _is_phone_mm else (8, 2))
                hover_background Solid("#f2c96b22")
                selected_background Solid("#f2c96b33")
                text_font FONT_MONO_BOLD
                text_size (28 if _is_phone_mm else 18)
                text_color "#ede7dc"
                text_hover_color _title_accent
                text_selected_color _title_accent

    ## Góc dưới phải: Dãy icon trần Github / Itch.io (hover phóng to + popup phía trên) + watermark bên dưới
    $ _mm_socials = [("github", "Github", "gui/custom/icon_github.png", "https://github.com/phameternity-coder/game_noel"), ("itchio", "Itch.io", "gui/custom/icon_itchio.png", "https://epic-qhqn.itch.io/caythong_kythi_va_giangsinh")]
    vbox:
        xalign 0.98
        yalign 0.96
        spacing 10

        hbox:
            xalign 1.0
            spacing 16

            for _s_id, _s_tip, _s_img, _s_url in _mm_socials:
                $ _s_hov = (menu_hover_social == _s_id)
                fixed:
                    xysize (72, 72)
                    if _s_hov:
                        frame:
                            background Frame("gui/custom/btn_sharp_idle.png", Borders(10, 6, 10, 6))
                            padding (12, 5)
                            xalign 0.5
                            ypos -4
                            yanchor 1.0
                            text _s_tip font FONT_MONO_BOLD size 15 color _title_accent outlines [(1, "#05070ae0", 0, 0)] substitute False
                    button:
                        style "main_menu_sfx_button"
                        alt _s_tip
                        xysize (72, 72)
                        padding (0, 0)
                        action OpenURL(_s_url)
                        hovered SetScreenVariable("menu_hover_social", _s_id)
                        unhovered SetScreenVariable("menu_hover_social", "")
                        add Transform(_s_img, xysize=(64, 64), fit="contain", matrixcolor=TintMatrix(_title_accent if _s_hov else "#ede7dc")) align (0.5, 0.5) at (ui_no_motion if _rm else (ui_mm_icon_hover if _s_hov else ui_mm_icon_idle))

        frame:
            background Frame("gui/custom/btn_sharp_idle.png", Borders(12, 8, 12, 8))
            padding (14, 6)
            xalign 1.0
            text "AIoT × EPIC 2.0" font FONT_MONO_BOLD size (20 if _is_phone_mm else 17) kerning 1 color "#ede7dc" outlines [(1, "#05070ae0", 0, 0)] substitute False


style main_menu_sfx_button is button:
    background None
    hover_background None
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True
    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")
