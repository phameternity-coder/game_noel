## Navigation & Main Menu screens (OMORI Typographic Dossier - 0px borders)
init offset = -1

screen navigation(from_main_menu=False):

    default nav_hover = "01"
    $ _notes_unread = lore_has_unread()

    if from_main_menu:
        $ _unlocked_hidden = "hidden_end" in persistent.achievements
        $ _accent_col = "#ff6b78" if _unlocked_hidden else "#f2c96b"
        $ _hand_disp = ui_hand_cursor(_unlocked_hidden, persistent.reduce_motion)
        $ _rule_disp = ui_chalk_rule(_unlocked_hidden, persistent.reduce_motion)

        $ _mm_items = [("01", _("Bắt đầu chơi"), Start(), True), ("02", _("Tải game"), ShowMenu("load"), False), ("03", _("Thành tựu"), ShowMenu("achievements_screen"), False), ("04", _("Ghi chú"), ShowMenu("notes_screen"), False), ("05", _("Cài đặt"), ShowMenu("preferences"), False)]
        if renpy.variant("pc"):
            $ _mm_items.append(("06", _("Thoát"), Quit(confirm=False), False))

        vbox:
            xalign 0.0
            spacing 10

            for _code, _label, _act, _is_primary in _mm_items:
                $ _is_hov = (nav_hover == _code)
                button:
                    style "main_menu_typographic_btn"
                    action _act
                    hovered SetScreenVariable("nav_hover", _code)
                    xsize 500
                    ysize (74 if _is_primary else 62)
                    padding (0, 5)

                    vbox:
                        spacing 4
                        yalign 0.5
                        hbox:
                            spacing 14
                            fixed:
                                xysize (46, 36)
                                yalign 0.5
                                if _is_hov:
                                    add _hand_disp xalign 0.0 yalign 0.5 at (ui_no_motion if persistent.reduce_motion else ui_hand_bob)
                            text _code font FONT_MONO_BOLD size 19 color (_accent_col if (_is_hov or _is_primary) else "#64748b") outlines [(1, "#05070ae0", 0, 0)] yalign 0.5 substitute False
                            text _label font FONT_HAND_FALLBACK size (44 if _is_primary else 36) bold _is_primary color (_accent_col if _is_hov else ("#fff8e6" if _is_primary else "#e6e1d6")) outlines [(2, "#05070ae6", 0, 0)] yalign 0.5
                            if _code == "04" and _notes_unread:
                                add Solid("#ef4444", xysize=(11, 11)) yalign 0.5
                        if _is_hov:
                            add _rule_disp xsize 320 ysize 8 xpos 60
                        else:
                            null height 8

    elif not main_menu:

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

            if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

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
    default menu_hover_gh = False
    default menu_hover_info = False
    default menu_hover_help = False

    $ _mm_prof = ee_main_menu_profile(persistent.achievements)
    $ _dossier_tag = _mm_prof["tag"]
    $ _dossier_col = _mm_prof["color"]
    $ _title_accent = "#ff5c6a" if _mm_prof["red_accent"] else "#f2c96b"
    $ _title_rule = ui_chalk_rule(_mm_prof["red_accent"], persistent.reduce_motion)

    add gui.main_menu_background

    ## Scrim trái bảo toàn bức ảnh mưa CLB ở bên phải
    add "gui/custom/scrim_main_menu.png"

    ## Cụm Tiêu đề + Mục lục chữ trần căn trái
    vbox:
        xpos 88
        yalign 0.43
        xsize 620
        spacing 28

        if gui.show_name:
            vbox:
                xalign 0.0
                spacing 2

                text _dossier_tag font FONT_MONO_BOLD size 18 kerning 2 color _dossier_col outlines [(1, "#05070ae0", 0, 0)] substitute False
                null height 10
                text "Cây thông, kỳ thi" font FONT_HAND_FALLBACK size 60 color "#f7f4ee" bold True outlines [(2, "#05070ae6", 0, 0)] substitute False
                text "và" font "fonts/Lora-Italic.ttf" size 28 color "#cbd5e1" outlines [(1, "#05070ae0", 0, 0)] substitute False
                text "GIÁNG SINH" font FONT_DISPLAY_FALLBACK size 78 kerning 2 color _title_accent outlines [(3, "#05070af0", 0, 0)] substitute False
                null height 12
                add _title_rule xsize 440 ysize 10
                if _mm_prof["marginalia"]:
                    null height 4
                    text _mm_prof["marginalia"] font FONT_HAND_FALLBACK size 21 color ("#ff9aa6" if _mm_prof["red_accent"] else "#cbd5e1") outlines [(1, "#05070ae0", 0, 0)] substitute False

        use navigation(from_main_menu=True)

    ## Góc dưới trái: Thông tin & Hướng dẫn không viền hộp
    hbox:
        xpos 88
        ypos 950
        spacing 34

        button:
            style "main_menu_sfx_button"
            alt _("Thông tin")
            action ShowMenu("about")
            hovered SetScreenVariable("menu_hover_info", True)
            unhovered SetScreenVariable("menu_hover_info", False)
            padding (8, 6)
            hbox:
                spacing 12
                add "gui/custom/icon_info.png" yalign 0.5
                text _("Thông tin") font FONT_HAND_FALLBACK size 29 color ("#ffe49e" if menu_hover_info else "#e6e1d6") outlines [(2, "#05070ae6", 0, 0)] yalign 0.5

        button:
            style "main_menu_sfx_button"
            alt _("Hướng dẫn")
            action ShowMenu("help")
            hovered SetScreenVariable("menu_hover_help", True)
            unhovered SetScreenVariable("menu_hover_help", False)
            padding (8, 6)
            hbox:
                spacing 12
                add "gui/custom/icon_help.png" yalign 0.5
                text _("Hướng dẫn") font FONT_HAND_FALLBACK size 29 color ("#ffe49e" if menu_hover_help else "#e6e1d6") outlines [(2, "#05070ae6", 0, 0)] yalign 0.5

    ## Công tắc ngôn ngữ VN | EN dạng tem dossier 0px góc trên phải
    frame:
        background Frame("gui/custom/btn_sharp_idle.png", Borders(12, 8, 12, 8))
        xalign 0.98
        ypos 26
        padding (16, 10)
        hbox:
            spacing 10
            add "gui/custom/icon_globe.png" yalign 0.5
            textbutton "VN":
                style "main_menu_sfx_button"
                action Language(None)
                padding (10, 4)
                hover_background Solid("#f2c96b22")
                selected_background Solid("#f2c96b33")
                text_font FONT_MONO_BOLD
                text_size 19
                text_color "#cbd5e1"
                text_hover_color "#ffe49e"
                text_selected_color "#f2c96b"
            text "|" font FONT_MONO_FALLBACK size 18 color "#64748b" yalign 0.5 substitute False
            textbutton "EN":
                style "main_menu_sfx_button"
                action Language("english")
                padding (10, 4)
                hover_background Solid("#f2c96b22")
                selected_background Solid("#f2c96b33")
                text_font FONT_MONO_BOLD
                text_size 19
                text_color "#cbd5e1"
                text_hover_color "#ffe49e"
                text_selected_color "#f2c96b"

    ## Huy hiệu CLB & GitHub góc dưới phải (0px)
    hbox:
        xalign 0.98
        yalign 0.96
        spacing 14
        frame:
            background Frame("gui/custom/btn_sharp_idle.png", Borders(12, 8, 12, 8))
            yalign 0.5
            padding (16, 10)
            text ("GitHub" if menu_hover_gh else "[AIoT × EPIC]") font FONT_MONO_BOLD size 18 color ("#ffe49e" if menu_hover_gh else "#d5dde5") substitute False
        button:
            style "main_menu_sfx_button"
            alt "GitHub"
            xysize (52, 52)
            background None
            hover_background None
            action OpenURL("https://github.com/phameternity-coder/game_noel")
            hovered SetScreenVariable("menu_hover_gh", True)
            unhovered SetScreenVariable("menu_hover_gh", False)
            add "gui/custom/icon_github.png" xalign 0.5 yalign 0.5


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
