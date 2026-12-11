## Help, Confirm, Skip Indicator & Notify screens
init offset = -1

## Help screen #################################################################

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Hướng dẫn"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 16
            xsize 1320

            hbox:
                spacing 12

                textbutton _("Bàn phím") action SetScreenVariable("device", "keyboard")
                textbutton _("Chuột") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Tay cầm") action SetScreenVariable("device", "gamepad")

            add Solid("#94a3b828") xsize 1320 ysize 1

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen help_row(key_label, desc_text):
    frame:
        background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
        padding (22, 14)
        xfill True
        hbox:
            spacing 24
            frame:
                background Frame("gui/custom/card_locked.png", Borders(12, 10, 12, 10))
                padding (16, 8)
                xsize 300
                yalign 0.5
                text key_label font "fonts/Merriweather-Bold.ttf" size 20 color "#f3c969" xalign 0.5 text_align 0.5
            text desc_text font gui.interface_text_font size 22 color "#e2e8f0" yalign 0.5


screen keyboard_help():

    use help_row(_("Enter / Z / X"), _("Chuyển sang lời thoại tiếp theo hoặc bấm nút."))
    use help_row(_("Space"), _("Chuyển lời thoại mà không chọn đáp án."))
    use help_row(_("Phím mũi tên"), _("Di chuyển qua các nút trên giao diện."))
    use help_row(_("Escape"), _("Mở menu trò chơi."))
    use help_row(_("Ctrl"), _("Giữ để tua nhanh lời thoại."))
    use help_row(_("Tab"), _("Bật / tắt chế độ tua nhanh."))
    use help_row(_("Page Up / Lăn lên"), _("Quay lại lời thoại trước đó."))
    use help_row(_("Page Down / Lăn xuống"), _("Đi tiếp tới lời thoại sau."))
    use help_row("H", _("Ẩn / hiện giao diện."))
    use help_row("S", _("Chụp ảnh màn hình."))
    use help_row("V", _("Bật / tắt {a=https://www.renpy.org/l/voicing}đọc hỗ trợ{/a}."))
    use help_row("Shift+A", _("Mở menu trợ năng."))


screen mouse_help():

    use help_row(_("Chuột trái"), _("Chuyển sang lời thoại tiếp theo hoặc bấm nút."))
    use help_row(_("Chuột giữa"), _("Ẩn / hiện giao diện."))
    use help_row(_("Chuột phải"), _("Mở menu trò chơi."))
    use help_row(_("Cuộn lên"), _("Quay lại lời thoại trước đó."))
    use help_row(_("Cuộn xuống"), _("Đi tiếp tới lời thoại sau."))


screen gamepad_help():

    use help_row(_("Right Trigger\nA/Bottom Button"), _("Advances dialogue and activates the interface."))
    use help_row(_("Left Trigger\nLeft Shoulder"), _("Rolls back to earlier dialogue."))
    use help_row(_("Right Shoulder"), _("Rolls forward to later dialogue."))
    use help_row(_("D-Pad, Sticks"), _("Navigate the interface."))
    use help_row(_("Start, Guide, B/Right Button"), _("Accesses the game menu."))
    use help_row(_("Y/Top Button"), _("Hides the user interface."))

    textbutton _("Calibrate") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    padding (24, 10)
    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(12, 10, 12, 10))
    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(12, 10, 12, 10))
    selected_background Frame("gui/custom/btn_nav_selected.png", Borders(12, 10, 12, 10))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style help_button_text:
    properties gui.text_properties("help_button")
    font gui.interface_text_font
    size 21
    color "#c7d0dc"
    hover_color "#ffe5a3"
    selected_color "#f3c969"

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0


################################################################################
## Additional screens
################################################################################


## Confirm screen ##############################################################

screen confirm(message, yes_action, no_action):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):

        vbox:
            xalign .5
            yalign .5
            spacing 28
            xsize 660

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            add Solid("#f3c96944") xsize 480 ysize 1 xalign 0.5

            hbox:
                xalign 0.5
                spacing 48

                textbutton _("Có"):
                    action yes_action
                    xsize 200
                    ysize 54
                    idle_background Frame("gui/custom/btn_nav_primary_idle.png", Borders(14, 12, 14, 12))
                    hover_background Frame("gui/custom/btn_nav_primary_hover.png", Borders(14, 12, 14, 12))
                    text_color "#fff7db"
                    text_hover_color "#ffffff"
                    text_xalign 0.5

                textbutton _("Không"):
                    action no_action
                    xsize 200
                    ysize 54
                    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
                    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
                    text_color "#e2e8f0"
                    text_hover_color "#ffe5a3"
                    text_xalign 0.5

    ## Right-click and escape answer "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))
    padding (48, 38)
    xalign .5
    yalign .5

style confirm_prompt_text:
    font "fonts/Lora-Bold.ttf"
    size 28
    color "#f8fafc"
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style confirm_button_text:
    properties gui.text_properties("confirm_button")
    font gui.interface_text_font
    size 22


## Skip indicator screen #######################################################

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("Đang tua")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    xpos 368
    ypos 18
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding (26, 10, 20, 10)

style skip_text:
    font gui.interface_text_font
    size gui.notify_text_size
    color "#ffe5a3"

style skip_triangle:
    ## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE
    ## glyph in it.
    font "DejaVuSans.ttf"


## Notify screen ###############################################################

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at (ui_no_motion if persistent.reduce_motion else notify_appear):
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    xpos 24
    ypos 126

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding (26, 10, 24, 10)

style notify_text:
    properties gui.text_properties("notify")
    font gui.interface_text_font
    color "#f5f1e8"
