## Mobile & Touch screen/style variants (WHITE CHALK / BLACK SPACE 0px compatible)
init offset = -1

style pref_vbox:
    variant "medium"
    xsize 280

screen quick_menu():
    variant "touch"

    zorder 100

    $ _hide_quick_modal = any(renpy.get_screen(_ms) for _ms in ("phone_screen", "inventory_screen", "achievements_screen", "chrome_dino_browser_screen", "wipe_board_screen", "push_table_screen", "lockpick_screen", "ghost_heartbeat_screen", "gate_keypad_screen"))
    if quick_menu and not _hide_quick_modal:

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
    ypos 714
    ysize 262

style say_dialogue:
    variant "small"
    xsize 1612

style quick_menu_bar:
    variant "touch"
    xpos 96
    ypos 990
    padding (14, 7)
    background Frame(Solid("#0b0e10e8"), Borders(12, 8, 12, 8))

style quick_button:
    variant "touch"
    padding (18, 9)
    yminimum 46
    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(8, 6, 8, 6))
    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(8, 6, 8, 6))
    selected_background Frame("gui/custom/btn_sharp_hover.png", Borders(8, 6, 8, 6))
    insensitive_background Frame(Transform("gui/custom/btn_sharp_idle.png", alpha=0.45), Borders(8, 6, 8, 6))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style quick_button_text:
    variant "touch"
    font FONT_MONO_BOLD
    size 23
    color "#e6e1d6"
    hover_color "#ffe49e"
    selected_color "#f2c96b"
    insensitive_color "#64748b"

style hud_circle_btn:
    variant "touch"
    xysize (104, 86)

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


## ============================================================================
## 5-SECOND ROTATE-TO-LANDSCAPE HINT (ANDROID APK + WEB IOS/ANDROID/IPAD/TABLET)
## ============================================================================

transform ux_rotate_device_anim:
    anchor (0.5, 0.5)
    rotate 0
    pause 0.35
    easein_quad 0.85 rotate -90
    pause 0.95
    easeout_quad 0.45 rotate 0
    pause 0.2
    repeat

transform ux_rotate_device_static:
    anchor (0.5, 0.5)
    rotate -90

transform ux_rotate_bar_shrink:
    xzoom 1.0
    linear 5.0 xzoom 0.0

transform ux_rotate_fade_in:
    alpha 0.0
    ease 0.25 alpha 1.0

screen rotate_landscape_hint_screen():
    zorder 260
    timer 5.0 action Function(ux_dismiss_rotate_hint)
    $ _rm = persistent.reduce_motion

    button:
        background Solid("#05070acc")
        xfill True
        yfill True
        padding (0, 0)
        action Function(ux_dismiss_rotate_hint)

        frame:
            background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
            align (0.5, 0.5)
            xsize 680
            padding (34, 28)
            at (ui_no_motion if _rm else ux_rotate_fade_in)

            vbox:
                spacing 16
                xalign 0.5

                ## Biểu tượng thiết bị xoay ngang (vẽ bằng hình học sắc nét 0px)
                fixed:
                    xysize (140, 140)
                    xalign 0.5

                    fixed:
                        xysize (64, 104)
                        align (0.5, 0.5)
                        at (ux_rotate_device_static if _rm else ux_rotate_device_anim)
                        add Solid("#ede7dc", xysize=(64, 104))
                        add Solid("#0b111c", xysize=(54, 86)) align (0.5, 0.45)
                        add Solid("#f2c96b", xysize=(18, 4)) xalign 0.5 ypos 94

                text _("Xoay ngang màn hình") font FONT_DISPLAY_FALLBACK size 34 color "#f2c96b" xalign 0.5 text_align 0.5
                text _("Hãy xoay ngang điện thoại hoặc máy tính bảng để có trải nghiệm tốt nhất.") font FONT_HAND_FALLBACK size 24 color "#ede7dc" xalign 0.5 text_align 0.5 xmaximum 600

                ## Thanh đếm ngược 5 giây
                fixed:
                    xysize (420, 6)
                    xalign 0.5
                    add Solid("#334155", xysize=(420, 6))
                    add Solid("#f2c96b", xysize=(420, 6)) at (ui_no_motion if _rm else ux_rotate_bar_shrink)

                text _("Tự đóng sau 5 giây - chạm vào màn hình để ẩn ngay") font FONT_MONO_FALLBACK size 15 color "#94a3b8" xalign 0.5 text_align 0.5
