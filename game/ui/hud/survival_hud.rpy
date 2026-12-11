## Top survival HUD (stress/hunger bars, clock & quick tools)

screen survival_hud():
    zorder 50
    default hud_hover_tip = None
    $ _is_horror = (phase == "horror")

    ## Phủ vignette nhẹ ở rìa màn hình trong pha kinh dị
    if _is_horror:
        if (stress >= 75 or game_minutes >= 810) and not persistent.reduce_motion:
            add "gui/custom/vignette_horror.png" at horror_vignette_pulse
        else:
            add Transform("gui/custom/vignette_horror.png", alpha=0.68)

    ## Cảnh báo 06:30 trong pha kinh dị
    if _is_horror and game_minutes >= 810:
        frame:
            style "hud_card_horror"
            xalign 0.5
            ypos 104
            padding (24, 8)
            text "CẢNH BÁO 06:30 — SẮP HẾT GIỜ! Hãy nhập mã thoát ra Cổng Chính trước 06:45!" font "fonts/Merriweather-Bold.ttf" size 18 color "#ffe5a3" xalign 0.5 substitute False

    ## Trái: Viên nang chỉ số sinh tồn 1 dòng (Stress & Hunger thẳng hàng)
    frame:
        style ("hud_panel_horror" if _is_horror else "hud_panel")
        xpos 22
        ypos 14
        xsize 386
        padding (16, 11)

        vbox:
            spacing 9
            xfill True

            ## Stress (1 dòng)
            hbox:
                spacing 10
                xfill True
                frame:
                    background None
                    padding (0, 0)
                    xsize 74
                    yalign 0.5
                    text "STRESS" font "fonts/Merriweather-Bold.ttf" size 13 kerning 1 color ("#fda4af" if stress >= 80 else "#9aa6b5") yalign 0.5 substitute False

                $ _stress_bar = "gui/custom/hud_bar_stress_high.png" if stress >= 80 else ("gui/custom/hud_bar_stress_mid.png" if stress >= 65 else "gui/custom/hud_bar_stress_low.png")
                bar:
                    value StaticValue(stress, 100)
                    xsize 212
                    ysize 16
                    yalign 0.5
                    left_bar Frame(_stress_bar, Borders(7, 5, 7, 5))
                    right_bar Frame("gui/custom/hud_bar_bg.png", Borders(7, 5, 7, 5))

                text "{}%".format(stress) font "fonts/Merriweather-Bold.ttf" size 14 color ("#fca5a5" if stress >= 80 else ("#fde047" if stress >= 65 else "#f5f1e8")) xalign 1.0 yalign 0.5 substitute False

            ## Hunger (1 dòng, thẳng hàng tuyệt đối với Stress)
            hbox:
                spacing 10
                xfill True
                frame:
                    background None
                    padding (0, 0)
                    xsize 74
                    yalign 0.5
                    text "HUNGER" font "fonts/Merriweather-Bold.ttf" size 13 kerning 1 color ("#fca5a5" if hunger <= 25 else "#9aa6b5") yalign 0.5 substitute False

                $ _hunger_bar = "gui/custom/hud_bar_hunger_low.png" if hunger <= 25 else ("gui/custom/hud_bar_hunger_mid.png" if hunger <= 45 else "gui/custom/hud_bar_hunger_ok.png")
                bar:
                    value StaticValue(hunger, 100)
                    xsize 212
                    ysize 16
                    yalign 0.5
                    left_bar Frame(_hunger_bar, Borders(7, 5, 7, 5))
                    right_bar Frame("gui/custom/hud_bar_bg.png", Borders(7, 5, 7, 5))

                text "{}%".format(hunger) font "fonts/Merriweather-Bold.ttf" size 14 color ("#fca5a5" if hunger <= 25 else ("#fde047" if hunger <= 45 else "#86efac")) xalign 1.0 yalign 0.5 substitute False

    ## Giữa: Đồng hồ & Địa điểm hiện tại
    frame:
        style ("hud_panel_horror" if _is_horror else "hud_panel")
        xalign 0.5
        ypos 14
        padding (32, 10)
        vbox:
            spacing 3
            xalign 0.5
            text "{}".format(format_game_time()) font "fonts/Lora-Bold.ttf" size 30 color ("#ff8c99" if _is_horror else "#f3c969") bold True xalign 0.5 substitute False
            $ cur_rname = get_loc_name(current_room)
            $ _dot_col = "#ef4444" if _is_horror else ("#60a5fa" if phase == "night" else "#f59e0b")
            hbox:
                spacing 8
                xalign 0.5
                text "●" font "DejaVuSans.ttf" size 11 color _dot_col yalign 0.5 substitute False
                text "{}  ·  {} ({})".format(get_phase_label(), cur_rname, current_room) font gui.interface_text_font size 16 color "#e2e8f0" yalign 0.5 substitute False

    ## Phải: 3 nút tròn Icon (Điện thoại / Balo / Hít thở)
    $ _c_idle = "gui/custom/btn_circle_horror_idle.png" if _is_horror else "gui/custom/btn_circle_idle.png"
    $ _c_hover = "gui/custom/btn_circle_horror_hover.png" if _is_horror else "gui/custom/btn_circle_hover.png"

    hbox:
        xpos 1898
        xanchor 1.0
        ypos 14
        spacing 12

        button:
            style "hud_circle_btn"
            alt "Điện thoại"
            idle_background _c_idle
            hover_background _c_hover
            action [SetVariable("phone_open_app", "home"), Show("phone_screen")]
            hovered SetScreenVariable("hud_hover_tip", "phone")
            unhovered SetScreenVariable("hud_hover_tip", None)
            add "gui/custom/icon_phone.png" xalign 0.5 yalign 0.5

        button:
            style "hud_circle_btn"
            alt "Balo (Túi đồ)"
            idle_background _c_idle
            hover_background _c_hover
            action Show("inventory_screen")
            hovered SetScreenVariable("hud_hover_tip", "bag")
            unhovered SetScreenVariable("hud_hover_tip", None)
            add "gui/custom/icon_backpack.png" xalign 0.5 yalign 0.5

        button:
            style "hud_circle_btn"
            alt "Hít thở sâu"
            idle_background _c_idle
            hover_background _c_hover
            insensitive_background Transform(_c_idle, alpha=0.35)
            action (Function(breathe_deep) if stress > 0 else None)
            hovered SetScreenVariable("hud_hover_tip", "breathe")
            unhovered SetScreenVariable("hud_hover_tip", None)
            add ("gui/custom/icon_wind.png" if stress > 0 else Transform("gui/custom/icon_wind.png", alpha=0.35)) xalign 0.5 yalign 0.5

    if hud_hover_tip:
        $ _tip_map = {"phone": "Điện thoại", "bag": "Balo (Túi đồ)", "breathe": "Hít thở (-5% Stress, +10 phút)"}
        frame:
            background Frame("gui/custom/panel_horror.png" if _is_horror else "gui/custom/panel_glass.png", Borders(16, 12, 16, 12))
            xpos 1898
            xanchor 1.0
            ypos 86
            padding (16, 8)
            text _tip_map.get(hud_hover_tip, "") font gui.interface_text_font size 16 color "#ffe5a3" bold True substitute False

    if map_pinned and not renpy.get_screen("phone_screen"):
        use pinned_map_phone_widget
