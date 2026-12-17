## Mobile & Touch screen/style variants (WHITE CHALK / BLACK SPACE 0px compatible)
init offset = -1

style pref_vbox:
    variant "medium"
    xsize 280

screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        frame:
            style "quick_menu_bar"
            hbox:
                spacing 12
                style_prefix "quick"

                textbutton _("Lùi") action Rollback()
                textbutton _("Lịch sử") action ShowMenu("history")
                textbutton _("Tua") action Skip() alternate Skip(fast=True, confirm=True)
                textbutton _("Tự động") action Preference("auto-forward", "toggle")
                textbutton _("Lưu") action ShowMenu("save")
                textbutton _("Cài đặt") action ShowMenu("preferences")
                button:
                    style "quick_button"
                    action ShowMenu("notes_screen")
                    hbox:
                        spacing 6
                        yalign 0.5
                        text _("Ghi chú") style "quick_button_text" yalign 0.5
                        if lore_has_unread():
                            add Solid("#ef4444", xysize=(9, 9)) yalign 0.5


style window:
    variant "small"
    xsize 1740
    xalign 0.5
    ypos 700
    ysize 320

style say_dialogue:
    variant "small"
    xsize 1612

style quick_menu_bar:
    variant "touch"
    xpos 96
    ypos 1012
    padding (12, 6)
    background Frame(Solid("#0b0e10e8"), Borders(12, 8, 12, 8))

style quick_button:
    variant "touch"
    padding (16, 8)
    yminimum 44
    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(8, 6, 8, 6))
    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(8, 6, 8, 6))
    selected_background Frame("gui/custom/btn_sharp_hover.png", Borders(8, 6, 8, 6))
    insensitive_background Frame(Transform("gui/custom/btn_sharp_idle.png", alpha=0.45), Borders(8, 6, 8, 6))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style quick_button_text:
    variant "touch"
    font FONT_MONO_BOLD
    size 22
    color "#e6e1d6"
    hover_color "#ffe49e"
    selected_color "#f2c96b"
    insensitive_color "#64748b"

style game_menu_viewport:
    variant "small"
    xsize 1280

style pref_vbox:
    variant "small"
    xsize 280

style slider_vbox:
    variant "small"
    xsize 590

style slider_slider:
    variant "small"
    xsize 460
