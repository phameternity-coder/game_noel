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
            xalign 0.5
            spacing 14

            textbutton _("Bắt đầu chơi"):
                action Start()
                xalign 0.5
                xsize 460
                ysize 84
                padding (24, 14, 24, 14)
                idle_background Frame("gui/custom/btn_nav_selected.png", Borders(16, 12, 16, 12))
                hover_background Frame("gui/custom/btn_nav_hover.png", Borders(16, 12, 16, 12))
                text_font "fonts/Merriweather-Bold.ttf"
                text_size 31
                text_bold True
                text_xalign 0.5
                text_color "#ffe094"
                text_hover_color "#ffffff"

            null height 6

            textbutton _("Tải game"):
                action ShowMenu("load")
                xalign 0.5
                xsize 340
                ysize 56
                text_font "fonts/Merriweather-Regular.ttf"
                text_size 23
                text_xalign 0.5

            textbutton _("Thành tựu"):
                action ShowMenu("achievements_screen")
                xalign 0.5
                xsize 340
                ysize 56
                text_font "fonts/Merriweather-Regular.ttf"
                text_size 23
                text_xalign 0.5

            textbutton _("Cài đặt"):
                action ShowMenu("preferences")
                xalign 0.5
                xsize 340
                ysize 56
                text_font "fonts/Merriweather-Regular.ttf"
                text_size 23
                text_xalign 0.5

            if renpy.variant("pc"):
                textbutton _("Thoát"):
                    action Quit(confirm=False)
                    xalign 0.5
                    xsize 340
                    ysize 56
                    text_font "fonts/Merriweather-Regular.ttf"
                    text_size 23
                    text_xalign 0.5

    elif not main_menu:

        vbox:
            style_prefix "navigation"
            xpos 44
            ypos 500
            yanchor 0.5
            spacing 12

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
    xsize 332
    ysize 56
    padding (26, 11, 20, 11)
    idle_background Frame("gui/custom/btn_nav_idle.png", Borders(16, 12, 16, 12))
    hover_background Frame("gui/custom/btn_nav_hover.png", Borders(16, 12, 16, 12))
    selected_background Frame("gui/custom/btn_nav_selected.png", Borders(16, 12, 16, 12))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style navigation_button_text:
    properties gui.text_properties("navigation_button")
    size 25
    color "#d8e2ea"
    hover_color "#ffe094"
    selected_color "#f5c469"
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

    add gui.main_menu_background

    ## Lớp phủ tối nhẹ để chữ và nút bấm nổi bật mà vẫn rõ ảnh nền
    add Solid("#050a0e55")

    ## Căn giữa cả khối Tiêu đề + cụm nút theo chiều ngang lẫn chiều dọc màn hình
    vbox:
        xalign 0.5
        yalign 0.5
        spacing 54

        if gui.show_name:
            vbox:
                xalign 0.5
                xsize 1200
                spacing -10

                text "Cây thông, kỳ thi" font "fonts/Lora-Bold.ttf" size 52 kerning 2 color "#f8fafc" bold True outlines [(3, "#060a10", 0, 0)] xalign 0.5 substitute False
                text "và" font "fonts/Lora-Italic.ttf" size 24 color "#e2e8f0" outlines [(2, "#060a10", 0, 0)] xalign 0.5 substitute False
                text "GIÁNG SINH" font "fonts/Lora-Bold.ttf" size 86 kerning 14 color "#ffd166" bold True outlines [(4, "#060a10", 0, 0)] xalign 0.5 substitute False
                null height 26
                add Solid("#f5c469cc") xsize 660 ysize 2 xalign 0.5

        use navigation(from_main_menu=True)

    ## Nút tròn Thông tin & Hướng dẫn ở góc dưới trái (không phủ nền đằng sau)
    hbox:
        xpos 44
        ypos 946
        spacing 28

        vbox:
            spacing 5
            button:
                style "main_menu_sfx_button"
                action ShowMenu("about")
                xysize (64, 64)
                idle_background "gui/custom/btn_circle_idle.png"
                hover_background "gui/custom/btn_circle_hover.png"
                xalign 0.5
                add "gui/custom/icon_info.png" xalign 0.5 yalign 0.5
            text _("Thông tin") font "fonts/Merriweather-Regular.ttf" size 15 color "#f3efe6" outlines [(2, "#070b12e6", 0, 0)] xalign 0.5

        vbox:
            spacing 5
            button:
                style "main_menu_sfx_button"
                action ShowMenu("help")
                xysize (64, 64)
                idle_background "gui/custom/btn_circle_idle.png"
                hover_background "gui/custom/btn_circle_hover.png"
                xalign 0.5
                add "gui/custom/icon_help.png" xalign 0.5 yalign 0.5
            text _("Hướng dẫn") font "fonts/Merriweather-Regular.ttf" size 15 color "#f3efe6" outlines [(2, "#070b12e6", 0, 0)] xalign 0.5

    ## Công tắc ngôn ngữ VN | EN nhỏ gọn ở góc trên phải
    frame:
        background Frame("gui/custom/panel_glass.png", Borders(14, 10, 14, 10))
        xalign 0.985
        ypos 24
        padding (12, 6)
        hbox:
            spacing 6
            add "gui/custom/icon_globe.png" yalign 0.5
            textbutton "VN":
                style "main_menu_sfx_button"
                action Language(None)
                padding (10, 4)
                idle_background None
                hover_background Frame("gui/custom/btn_pill_hover.png", Borders(8, 6, 8, 6))
                selected_background Frame("gui/custom/btn_nav_selected.png", Borders(8, 6, 8, 6))
                text_font "fonts/Merriweather-Bold.ttf"
                text_size 16
                text_color "#cbd5e1"
                text_hover_color "#ffe094"
                text_selected_color "#f5c469"
            text "|" size 16 color "#64748b" yalign 0.5 substitute False
            textbutton "EN":
                style "main_menu_sfx_button"
                action Language("english")
                padding (10, 4)
                idle_background None
                hover_background Frame("gui/custom/btn_pill_hover.png", Borders(8, 6, 8, 6))
                selected_background Frame("gui/custom/btn_nav_selected.png", Borders(8, 6, 8, 6))
                text_font "fonts/Merriweather-Bold.ttf"
                text_size 16
                text_color "#cbd5e1"
                text_hover_color "#ffe094"
                text_selected_color "#f5c469"

    ## Nút GitHub ở góc dưới phải
    hbox:
        xalign 0.985
        yalign 0.965
        spacing 12
        if menu_hover_gh:
            frame:
                background "#0b1218eb"
                yalign 0.5
                padding (12, 6)
                text "GitHub" font "fonts/Merriweather-Regular.ttf" size 16 color "#ffe094" substitute False
        button:
            style "main_menu_sfx_button"
            xysize (64, 64)
            idle_background "gui/custom/btn_circle_idle.png"
            hover_background "gui/custom/btn_circle_hover.png"
            action OpenURL("https://github.com/phameternity-coder/game_noel")
            hovered SetScreenVariable("menu_hover_gh", True)
            unhovered SetScreenVariable("menu_hover_gh", None)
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
