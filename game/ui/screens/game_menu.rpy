## Game Menu, About, Save, Load & File Slots screens
init offset = -1

## Game Menu screen ############################################################

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
        add Solid("#060a10d8")
    else:
        add gui.game_menu_background

    ## Sidebar kính mờ bên trái chứa tiêu đề màn hình, menu điều hướng & nút Quay lại
    frame:
        style "game_menu_sidebar"

    vbox:
        xpos 44
        ypos 48
        spacing 12
        label title
        add Solid("#f3c96988") xsize 304 ysize 2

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

    use navigation

    textbutton _("Quay lại"):
        style "return_button"
        xsize 316
        ysize 52
        padding (22, 10)
        idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
        hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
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
    xsize 356
    ysize 1032
    background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))

style game_menu_outer_frame:
    top_padding 40
    bottom_padding 40

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 396
    yfill True

style game_menu_content_frame:
    left_margin 36
    right_margin 36
    top_margin 12

style game_menu_viewport:
    xsize 1420

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 16

style game_menu_label:
    ysize 70

style game_menu_label_text:
    font "fonts/Lora-Bold.ttf"
    size 40
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos 44
    yalign 1.0
    yoffset -44


## About screen ################################################################

screen about():

    tag menu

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
                    text _("Phiên bản [config.version!t]") size 20 color "#f3c969"

                    add Solid("#94a3b828") xsize 1136 ysize 1

                    if gui.about:
                        text "[gui.about!t]" size 24 color "#e2e8f0" line_spacing 6

            frame:
                background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                padding (32, 24)
                xfill True
                text _("Phát triển bằng {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]") size 20 color "#9aa6b5" line_spacing 5


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    font "fonts/Lora-Bold.ttf"
    size 34
    color "#f8fafc"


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

                        has vbox
                        spacing 6

                        add FileScreenshot(slot) xalign 0.5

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


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 36
    ypadding 10
    xalign 0.5
    background Frame("gui/custom/card_surface.png", Borders(14, 10, 14, 10))

style page_label_text:
    font "fonts/Lora-Bold.ttf"
    size 26
    color "#f3c969"
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")
    padding (16, 8)
    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(10, 8, 10, 8))
    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(10, 8, 10, 8))
    selected_background Frame("gui/custom/btn_nav_selected.png", Borders(10, 8, 10, 8))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style page_button_text:
    properties gui.text_properties("page_button")
    font gui.interface_text_font
    size 20
    color "#c7d0dc"
    hover_color "#ffe5a3"
    selected_color "#f3c969"

style slot_button:
    properties gui.button_properties("slot_button")
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style slot_button_text:
    properties gui.text_properties("slot_button")
    font gui.interface_text_font
    size 18

style slot_time_text:
    color "#e2e8f0"

style slot_name_text:
    color "#f3c969"
