## Navigation & Main Menu screens
init offset = -1

## Main and Game Menu Screens
################################################################################

## Navigation screen ###########################################################
##
## This screen is included in the main and game menus, and provides navigation
## to other menus, and to start the game.

screen navigation(from_main_menu=False):

    if from_main_menu:

        vbox:
            style_prefix "navigation"
            xalign 0.0
            spacing 12

            textbutton _("Bắt đầu chơi"):
                action Start()
                xsize 400
                ysize 72
                padding (28, 12, 24, 12)
                idle_background Frame("gui/custom/btn_nav_primary_idle.png", Borders(20, 14, 20, 14))
                hover_background Frame("gui/custom/btn_nav_primary_hover.png", Borders(20, 14, 20, 14))
                text_font "fonts/Lora-Bold.ttf"
                text_size 29
                text_bold True
                text_xalign 0.0
                text_color "#fff7db"
                text_hover_color "#ffffff"

            null height 4

            textbutton _("Tải game"):
                action ShowMenu("load")
                xsize 360
                ysize 54
                padding (26, 10, 20, 10)
                text_font gui.interface_text_font
                text_size 23
                text_xalign 0.0

            textbutton _("Thành tựu"):
                action ShowMenu("achievements_screen")
                xsize 360
                ysize 54
                padding (26, 10, 20, 10)
                text_font gui.interface_text_font
                text_size 23
                text_xalign 0.0

            textbutton _("Cài đặt"):
                action ShowMenu("preferences")
                xsize 360
                ysize 54
                padding (26, 10, 20, 10)
                text_font gui.interface_text_font
                text_size 23
                text_xalign 0.0

            if renpy.variant("pc"):
                textbutton _("Thoát"):
                    action Quit(confirm=False)
                    xsize 360
                    ysize 54
                    padding (26, 10, 20, 10)
                    text_font gui.interface_text_font
                    text_size 23
                    text_xalign 0.0

    elif not main_menu:

        vbox:
            style_prefix "navigation"
            xpos 38
            ypos 492
            yanchor 0.5
            spacing 10

            textbutton _("Lịch sử thoại") action ShowMenu("history")

            textbutton _("Lưu game") action ShowMenu("save")

            textbutton _("Tải game") action ShowMenu("load")

            textbutton _("Cài đặt") action ShowMenu("preferences")

            textbutton _("Thành tựu") action ShowMenu("achievements_screen")

            if _in_replay:

                textbutton _("Kết thúc Replay") action EndReplay(confirm=True)

            else:

                textbutton _("Về Menu chính") action MainMenu()

            textbutton _("Thông tin") action ShowMenu("about")

            if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

                ## Help isn't necessary or relevant to mobile devices.
                textbutton _("Hướng dẫn") action ShowMenu("help")

            if renpy.variant("pc"):

                ## The quit button is banned on iOS and unnecessary on Android and
                ## Web.
                textbutton _("Thoát game") action Quit(confirm=True)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    xsize 316
    ysize 54
    padding (24, 10, 18, 10)
    idle_background Frame("gui/custom/btn_nav_idle.png", Borders(18, 14, 18, 14))
    hover_background Frame("gui/custom/btn_nav_hover.png", Borders(18, 14, 18, 14))
    selected_background Frame("gui/custom/btn_nav_selected.png", Borders(18, 14, 18, 14))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style navigation_button_text:
    properties gui.text_properties("navigation_button")
    font gui.interface_text_font
    size 22
    color "#d8e2ea"
    hover_color "#ffe5a3"
    selected_color "#f3c969"
    yalign 0.5


## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu
    default menu_hover_gh = False
    default menu_hover_info = False
    default menu_hover_help = False

    add gui.main_menu_background

    ## Scrim chuyển sắc trái sang trong suốt: giữ rõ bức ảnh kỷ niệm của CLB ở bên phải
    add "gui/custom/scrim_main_menu.png"

    ## Cụm Tiêu đề + Menu điều hướng căn trái theo bố cục biên tập hiện đại
    vbox:
        xpos 96
        yalign 0.46
        xsize 580
        spacing 34

        if gui.show_name:
            vbox:
                xalign 0.0
                spacing 4

                text _("THPT QUỐC HỌC QUY NHƠN  •  25.12.2026") font "fonts/Merriweather-Bold.ttf" size 15 kerning 2 color "#f3c969e0"
                null height 10
                text "Cây thông, kỳ thi" font "fonts/Lora-Bold.ttf" size 48 kerning 1 color "#f8fafc" bold True outlines [(2, "#060a10cc", 0, 0)] substitute False
                text "và" font "fonts/Lora-Italic.ttf" size 25 color "#cbd5e1" outlines [(1, "#060a10cc", 0, 0)] substitute False
                text "GIÁNG SINH" font "fonts/Lora-Bold.ttf" size 78 kerning 8 color "#ffd166" bold True outlines [(3, "#060a10cc", 0, 0)] substitute False
                null height 16
                add Solid("#f3c969cc") xsize 400 ysize 2

        use navigation(from_main_menu=True)

    ## Cụm nút Thông tin & Hướng dẫn gọn gàng ở góc dưới trái
    hbox:
        xpos 96
        ypos 954
        spacing 20

        hbox:
            spacing 10
            button:
                style "main_menu_sfx_button"
                alt _("Thông tin")
                action ShowMenu("about")
                xysize (64, 64)
                idle_background "gui/custom/btn_circle_idle.png"
                hover_background "gui/custom/btn_circle_hover.png"
                hovered SetScreenVariable("menu_hover_info", True)
                unhovered SetScreenVariable("menu_hover_info", False)
                yalign 0.5
                add "gui/custom/icon_info.png" xalign 0.5 yalign 0.5
            text _("Thông tin") font gui.interface_text_font size 17 color ("#ffe5a3" if menu_hover_info else "#e2e8f0") outlines [(1, "#060a10cc", 0, 0)] yalign 0.5

        hbox:
            spacing 10
            button:
                style "main_menu_sfx_button"
                alt _("Hướng dẫn")
                action ShowMenu("help")
                xysize (64, 64)
                idle_background "gui/custom/btn_circle_idle.png"
                hover_background "gui/custom/btn_circle_hover.png"
                hovered SetScreenVariable("menu_hover_help", True)
                unhovered SetScreenVariable("menu_hover_help", False)
                yalign 0.5
                add "gui/custom/icon_help.png" xalign 0.5 yalign 0.5
            text _("Hướng dẫn") font gui.interface_text_font size 17 color ("#ffe5a3" if menu_hover_help else "#e2e8f0") outlines [(1, "#060a10cc", 0, 0)] yalign 0.5

    ## Công tắc ngôn ngữ VN | EN dạng viên kính mờ ở góc trên phải
    frame:
        background Frame("gui/custom/panel_glass.png", Borders(16, 12, 16, 12))
        xalign 0.98
        ypos 28
        padding (14, 8)
        hbox:
            spacing 8
            add "gui/custom/icon_globe.png" yalign 0.5
            textbutton "VN":
                style "main_menu_sfx_button"
                action Language(None)
                padding (12, 5)
                idle_background None
                hover_background Frame("gui/custom/btn_pill_hover.png", Borders(10, 8, 10, 8))
                selected_background Frame("gui/custom/btn_nav_selected.png", Borders(10, 8, 10, 8))
                text_font "fonts/Merriweather-Bold.ttf"
                text_size 16
                text_color "#cbd5e1"
                text_hover_color "#ffe5a3"
                text_selected_color "#f3c969"
            text "|" size 16 color "#64748b" yalign 0.5 substitute False
            textbutton "EN":
                style "main_menu_sfx_button"
                action Language("english")
                padding (12, 5)
                idle_background None
                hover_background Frame("gui/custom/btn_pill_hover.png", Borders(10, 8, 10, 8))
                selected_background Frame("gui/custom/btn_nav_selected.png", Borders(10, 8, 10, 8))
                text_font "fonts/Merriweather-Bold.ttf"
                text_size 16
                text_color "#cbd5e1"
                text_hover_color "#ffe5a3"
                text_selected_color "#f3c969"

    ## Huy hiệu CLB & nút GitHub ở góc dưới phải
    hbox:
        xalign 0.98
        yalign 0.96
        spacing 14
        if menu_hover_gh:
            frame:
                background Frame("gui/custom/panel_glass.png", Borders(14, 10, 14, 10))
                yalign 0.5
                padding (14, 7)
                text "GitHub" font gui.interface_text_font size 16 color "#ffe5a3" substitute False
        else:
            frame:
                background Frame("gui/custom/panel_glass.png", Borders(14, 10, 14, 10))
                yalign 0.5
                padding (14, 7)
                text "AIoT × EPIC" font "fonts/Merriweather-Bold.ttf" size 15 color "#c7d0dc" substitute False
        button:
            style "main_menu_sfx_button"
            alt "GitHub"
            xysize (64, 64)
            idle_background "gui/custom/btn_circle_idle.png"
            hover_background "gui/custom/btn_circle_hover.png"
            action OpenURL("https://github.com/phameternity-coder/game_noel")
            hovered SetScreenVariable("menu_hover_gh", True)
            unhovered SetScreenVariable("menu_hover_gh", False)
            add "gui/custom/icon_github.png" xalign 0.5 yalign 0.5


style main_menu_sfx_button is button:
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
