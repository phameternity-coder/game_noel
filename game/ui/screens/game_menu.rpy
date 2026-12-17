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
                        text _("Ghi chú lề vở: Click / bấm phím bất kỳ để đọc tiếp · C sổ thoại · Ngôi sao sạch bụi phản chiếu sự thật.") font FONT_MONO_FALLBACK size 19 color "#94a3b8" yalign 0.5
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

    use file_slots(_("Tải game"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Trang {}"), auto=_("Lưu tự động"), quick=_("Lưu nhanh"))

    use game_menu(title):

        fixed:

            ## This ensures the input will get the enter event before any of the
            ## buttons do.
            order_reverse True

            ## The page name, which can be edited by clicking on a button.
            button:
                style "page_label"

                key_events True
                xalign 0.5
                ypos 8
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## The grid of file slots.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.48

                spacing 22

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action FileAction(slot)
                        padding (15, 15, 15, 14)

                        has vbox
                        spacing 2

                        fixed:
                            xsize 384
                            ysize 216
                            xalign 0.5
                            add FileScreenshot(slot) xalign 0.5 yalign 0.5
                            add "gui/custom/tape_strip.png" xalign 0.5 ypos -8

                        null height 1

                        text FileTime(slot, format=_("{#file_time}%d/%m/%Y, %H:%M"), empty=_("Ô trống")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## Buttons to access other pages.
            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 0.96
                spacing 10

                hbox:
                    xalign 0.5

                    spacing 8

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}A") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}Q") action FilePage("quick")

                    ## range(1, 10) gives the numbers from 1 to 9.
                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("Đồng bộ lên"):
                            action UploadSync()
                            xalign 0.5
                    else:
                        textbutton _("Đồng bộ về"):
                            action DownloadSync()
                            xalign 0.5
                $ _save_footer = ee_save_footer_note(phase, stress)
                if _save_footer:
                    text _save_footer font FONT_MONO_FALLBACK size 18 color "#ff8c99" xalign 0.5 substitute False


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
