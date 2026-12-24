## Game Menu, About, Save, Load & File Slots screens
init offset = -1

## Game Menu screen ############################################################

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    $ _cur_phase = "morning" if main_menu else getattr(store, "phase", "morning")
    $ _is_horror = (not main_menu) and (_cur_phase == "horror")
    $ _sidebar_bg = ui_panel_bg(_cur_phase, persistent.reduce_motion)
    $ _rule_disp = ui_chalk_rule(_is_horror, persistent.reduce_motion, _cur_phase)

    if main_menu:
        add gui.main_menu_background
        add Solid("#060a10d8")
    else:
        add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Reserve space for the navigation sidebar.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

    ## Sidebar sổ phác thảo 0px bên trái chứa tiêu đề, điều hướng & nút Quay lại
    frame:
        style "game_menu_sidebar"
        background Frame(_sidebar_bg, Borders(28, 28, 28, 28))

    vbox:
        xpos 44
        ypos 46
        spacing 12
        label title text_color ("#ff6b78" if _is_horror else "#f2c96b")
        add _rule_disp xsize 332 ysize 8

    use navigation

    textbutton _("Quay lại"):
        style "return_button"
        xsize 340
        ysize 60
        padding (22, 12)
        idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(12, 8, 12, 8))
        hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(12, 8, 12, 8))
        text_font FONT_HAND_FALLBACK
        text_size 30
        text_color "#e6e1d6"
        text_hover_color "#ffe49e"
        text_xalign 0.5
        action Return()

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_sidebar is empty
style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_sidebar:
    xpos 24
    ypos 24
    xsize 384
    ysize 1032
    background Frame("gui/custom/panel_sketch_f0.png", Borders(28, 28, 28, 28))

style game_menu_outer_frame:
    top_padding 40
    bottom_padding 40

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 30
    right_margin 30
    top_margin 12

style game_menu_viewport:
    xsize 1410

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 16

style game_menu_label:
    ysize 74

style game_menu_label_text:
    font FONT_DISPLAY_FALLBACK
    size 40
    color gui.accent_color
    outlines [(2, "#05070ae0", 0, 0)]
    yalign 0.5

style return_button:
    xpos 44
    yalign 1.0
    yoffset -44


## About screen ################################################################

screen about():

    tag menu
    on "hide" action Function(ee_reset_peek, "about")

    use game_menu(_("Thông tin"), scroll="viewport"):

        style_prefix "about"

        vbox:
            spacing 20
            xsize 1200

            frame:
                background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                padding (32, 28)
                xfill True
                vbox:
                    spacing 12
                    label "[config.name!t]"
                    text _("Phiên bản [config.version!t]") font FONT_MONO_BOLD size 21 color "#f2c96b"

                    add Solid("#f4efe628") xsize 1136 ysize 1

                    if gui.about:
                        text "[gui.about!t]" font FONT_HAND_FALLBACK size 30 color "#f7f4ee" line_spacing 6

                    null height 4
                    hbox:
                        xfill True
                        text _("Ghi chú lề vở: Click / bấm phím bất kỳ để đọc tiếp · C sổ thoại · Ngôi sao sạch bụi phản chiếu sự thật.") font FONT_MONO_FALLBACK size 19 color "#94a3b8" xmaximum 960 yalign 0.5
                        textbutton _("// Gấp góc"):
                            xalign 1.0
                            yalign 0.5
                            padding (10, 4)
                            idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(8, 6, 8, 6))
                            hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(8, 6, 8, 6))
                            action Function(ee_toggle_peek, "about")
                            text_font FONT_MONO_BOLD
                            text_size 15
                            text_idle_color "#f2c96b"
                            text_hover_color "#ffffff"
                    if ee_is_peek("about"):
                        text ee_about_peek_note(persistent.achievements) font FONT_HAND_FALLBACK size 22 color "#ff9aa6" substitute False

            frame:
                background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                padding (32, 24)
                xfill True
                text _("Phát triển bằng {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]") font FONT_MONO_FALLBACK size 20 color "#a8b2bd" line_spacing 5


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    font FONT_DISPLAY_FALLBACK
    size 38
    color "#f7f4ee"


## Load and Save screens #######################################################

screen save():

    tag menu

    use file_slots(_("Lưu game"))


screen load():

    tag menu

    use file_slots(_("Tiếp tục chơi"))


screen file_slots(title):
    on "show" action Function(ux_refresh_save_cache, True)

    $ _fs_mob = ux_is_phone_ui()
    $ _is_save_mode = (CurrentScreenName() == "save")
    $ _row_w = 1320 if _fs_mob else 1280
    $ _latest_slot = ux_latest_save_slot()

    use game_menu(title, scroll="viewport", spacing=(18 if _fs_mob else 14)):

        vbox:
            spacing (18 if _fs_mob else 14)
            xsize _row_w

            ## Thẻ đầu: Lưu nhanh 1 chạm (màn Lưu) hoặc Tiếp tục mới nhất (màn Tải)
            frame:
                background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                padding ((28, 22) if _fs_mob else (24, 18))
                xsize _row_w

                hbox:
                    spacing 20
                    xfill True
                    yalign 0.5

                    vbox:
                        spacing 6
                        xmaximum (780 if _fs_mob else 820)
                        yalign 0.5
                        if _is_save_mode:
                            text _("Lưu nhanh tiến trình hiện tại") font FONT_DISPLAY_FALLBACK size (32 if _fs_mob else 26) color "#f2c96b"
                            if ux_slot_exists("quick-1"):
                                text "{}: {} · {}".format(__("Bản lưu nhanh"), ux_slot_time_text("quick-1"), ux_slot_desc_text("quick-1")) font FONT_HAND_FALLBACK size (25 if _fs_mob else 21) color "#e6e1d6" substitute False
                            else:
                                text _("Chạm nút bên phải để lưu ngay vào Bản lưu nhanh.") font FONT_HAND_FALLBACK size (25 if _fs_mob else 21) color "#cbd5e1"
                        else:
                            text _("Chơi tiếp từ bản lưu mới nhất") font FONT_DISPLAY_FALLBACK size (32 if _fs_mob else 26) color "#f2c96b"
                            if _latest_slot:
                                text "{} · {}".format(ux_slot_time_text(_latest_slot), ux_slot_desc_text(_latest_slot)) font FONT_HAND_FALLBACK size (25 if _fs_mob else 21) color "#e6e1d6" substitute False
                            else:
                                text _("Chưa có bản lưu nào.") font FONT_HAND_FALLBACK size (25 if _fs_mob else 21) color "#94a3b8"

                    if _is_save_mode:
                        button:
                            style "main_menu_sfx_button"
                            xalign 1.0
                            yalign 0.5
                            xsize (340 if _fs_mob else 280)
                            yminimum (78 if _fs_mob else 62)
                            padding (22, 12)
                            background Solid("#f2c96b")
                            hover_background Solid("#ffe49e")
                            action Function(ux_quick_save_now)
                            text _("Lưu nhanh ngay") font FONT_MONO_BOLD size (28 if _fs_mob else 20) color "#0b111c" xalign 0.5 yalign 0.5
                    elif _latest_slot:
                        button:
                            style "main_menu_sfx_button"
                            xalign 1.0
                            yalign 0.5
                            xsize (340 if _fs_mob else 280)
                            yminimum (78 if _fs_mob else 62)
                            padding (22, 12)
                            background Solid("#f2c96b")
                            hover_background Solid("#ffe49e")
                            action ux_continue_latest_action()
                            text _("Tiếp tục chơi") font FONT_MONO_BOLD size (28 if _fs_mob else 20) color "#0b111c" xalign 0.5 yalign 0.5

            ## 4 ô lưu thủ công rộng rãi, dễ bấm trên điện thoại & PC
            for _snum in SIMPLE_MANUAL_SLOTS:
                $ _sid = "1-{}".format(_snum)
                $ _s_exists = ux_slot_exists(_sid)
                frame:
                    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                    padding ((22, 18) if _fs_mob else (20, 14))
                    xsize _row_w
                    yminimum (166 if _fs_mob else 148)

                    hbox:
                        spacing (24 if _fs_mob else 20)
                        xfill True
                        yalign 0.5

                        frame:
                            background Solid("#090d14")
                            padding (4, 4)
                            xysize (232, 134)
                            yalign 0.5
                            if _s_exists:
                                add FileScreenshot(_sid, slot=True) xysize (224, 126) align (0.5, 0.5)
                            else:
                                text _("TRỐNG") font FONT_MONO_BOLD size 22 color "#475569" align (0.5, 0.5)

                        vbox:
                            spacing 6
                            xmaximum (680 if _fs_mob else 690)
                            yalign 0.5
                            text __("Ô {}").format(_snum) font FONT_DISPLAY_FALLBACK size (34 if _fs_mob else 26) color ("#f2c96b" if _s_exists else "#94a3b8") substitute False
                            text ux_slot_time_text(_sid) font FONT_MONO_FALLBACK size (28 if _fs_mob else 19) color ("#e6e1d6" if _s_exists else "#64748b") substitute False
                            text ux_slot_desc_text(_sid) font FONT_HAND_FALLBACK size (28 if _fs_mob else 22) color ("#ffe49e" if _s_exists else "#64748b") substitute False

                        hbox:
                            spacing 12
                            xalign 1.0
                            yalign 0.5
                            if _is_save_mode:
                                textbutton _("Lưu"):
                                    xsize (176 if _fs_mob else 146)
                                    yminimum (72 if _fs_mob else 56)
                                    padding (18, 10)
                                    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(10, 8, 10, 8))
                                    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(10, 8, 10, 8))
                                    text_font FONT_MONO_BOLD
                                    text_size (28 if _fs_mob else 21)
                                    text_color "#f2c96b"
                                    text_hover_color "#ffe49e"
                                    text_xalign 0.5
                                    action (Confirm(__("Ghi đè bản lưu hiện có ở Ô {}?").format(_snum), Function(ux_save_manual_slot, _snum)) if _s_exists else Function(ux_save_manual_slot, _snum))
                            else:
                                textbutton _("Tải"):
                                    xsize (176 if _fs_mob else 146)
                                    yminimum (72 if _fs_mob else 56)
                                    padding (18, 10)
                                    sensitive _s_exists
                                    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(10, 8, 10, 8))
                                    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(10, 8, 10, 8))
                                    insensitive_background Frame(Transform("gui/custom/btn_sharp_idle.png", alpha=0.35), Borders(10, 8, 10, 8))
                                    text_font FONT_MONO_BOLD
                                    text_size (28 if _fs_mob else 21)
                                    text_color "#f2c96b"
                                    text_hover_color "#ffe49e"
                                    text_insensitive_color "#64748b"
                                    text_xalign 0.5
                                    action FileLoad(_sid, confirm=(not main_menu), slot=True)

                            if _s_exists:
                                textbutton _("Xóa"):
                                    xsize (128 if _fs_mob else 110)
                                    yminimum (72 if _fs_mob else 56)
                                    padding (14, 10)
                                    idle_background Frame("gui/custom/card_horror.png", Borders(10, 8, 10, 8))
                                    hover_background Frame("gui/custom/btn_danger_hover.png", Borders(10, 8, 10, 8))
                                    text_font FONT_MONO_BOLD
                                    text_size (24 if _fs_mob else 19)
                                    text_color "#ff9aa6"
                                    text_hover_color "#ffffff"
                                    text_xalign 0.5
                                    action Confirm(__("Xóa bản lưu ở Ô {}?").format(_snum), Function(ux_delete_save_slot, _sid))

            ## Bản lưu nhanh & Bản lưu tự động trực tiếp trên màn Tải (không cần tìm trang A/Q)
            if not _is_save_mode and (ux_slot_exists("quick-1") or ux_slot_exists("auto-1")):
                vbox:
                    spacing 10
                    xsize _row_w
                    text _("Lưu nhanh & Tự động") font FONT_MONO_BOLD size (24 if _fs_mob else 19) color "#94a3b8"
                    for _sp_id, _sp_lbl in (("quick-1", __("Bản lưu nhanh")), ("auto-1", __("Bản lưu tự động"))):
                        if ux_slot_exists(_sp_id):
                            frame:
                                background Frame("gui/custom/card_surface.png", Borders(14, 14, 14, 14))
                                padding (22, 14)
                                xsize _row_w
                                hbox:
                                    spacing 20
                                    xfill True
                                    yalign 0.5
                                    vbox:
                                        spacing 4
                                        xmaximum 900
                                        text _sp_lbl font FONT_DISPLAY_FALLBACK size (27 if _fs_mob else 23) color "#93c5fd" substitute False
                                        text "{} · {}".format(ux_slot_time_text(_sp_id), ux_slot_desc_text(_sp_id)) font FONT_HAND_FALLBACK size (24 if _fs_mob else 20) color "#e6e1d6" substitute False
                                    textbutton _("Tải"):
                                        xalign 1.0
                                        yalign 0.5
                                        xsize (176 if _fs_mob else 146)
                                        yminimum (68 if _fs_mob else 52)
                                        idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(10, 8, 10, 8))
                                        hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(10, 8, 10, 8))
                                        text_font FONT_MONO_BOLD
                                        text_size (25 if _fs_mob else 20)
                                        text_color "#f2c96b"
                                        text_xalign 0.5
                                        action FileLoad(_sp_id, confirm=(not main_menu), slot=True)

            if renpy.variant("web"):
                text _("Trên Web (itch.io): Bản lưu được giữ trong bộ nhớ trình duyệt hiện tại. Nên dùng cùng 1 trình duyệt và tránh tab ẩn danh.") font FONT_HAND_FALLBACK size (23 if _fs_mob else 18) color "#94a3b8" xalign 0.5 text_align 0.5

            $ _save_footer = ee_save_footer_note(phase, stress)
            if _save_footer:
                text _save_footer font FONT_MONO_FALLBACK size (22 if _fs_mob else 18) color "#ff8c99" xalign 0.5 substitute False


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 42
    ypadding 12
    xalign 0.5
    background Frame("gui/custom/card_surface.png", Borders(14, 10, 14, 10))

style page_label_text:
    font FONT_DISPLAY_FALLBACK
    size 28
    color "#f2c96b"
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")
    padding (18, 10)
    yminimum 48
    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(10, 8, 10, 8))
    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(10, 8, 10, 8))
    selected_background Frame("gui/custom/btn_sharp_hover.png", Borders(10, 8, 10, 8))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style page_button_text:
    properties gui.text_properties("page_button")
    font FONT_MONO_BOLD
    size 22
    color "#d5dde5"
    hover_color "#ffe49e"
    selected_color "#f2c96b"

style slot_button:
    properties gui.button_properties("slot_button")
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style slot_button_text:
    properties gui.text_properties("slot_button")
    font FONT_HAND_FALLBACK
    size 22

style slot_time_text:
    font FONT_MONO_FALLBACK
    size 18
    color "#1a1d24"
    hover_color "#0b0e10"
    selected_color "#0b0e10"
    xalign 0.5

style slot_name_text:
    font FONT_HAND_FALLBACK
    size 25
    color "#991b1b"
    hover_color "#7f1d1d"
    selected_color "#7f1d1d"
    xalign 0.5
