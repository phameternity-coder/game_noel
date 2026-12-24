## Top survival HUD (stress/hunger bars, clock & quick tools - 0px OMORI sketchbook)

screen survival_hud():
    zorder 50
    default hud_hover_tip = None
    default _clock_tick = 0
    default pin_hover_rid = None
    $ _is_horror = (phase == "horror")
    $ _is_phone_hud = ux_is_phone_ui()
    $ _hud_safe_x = ux_safe_inset_x()
    $ _hud_rm = ui_effective_reduce_motion(persistent.reduce_motion)
    $ _hud_bg = ui_panel_bg(phase, persistent.reduce_motion)
    $ sync_hud_stress_sfx(stress >= 80)
    on "hide" action Function(sync_hud_stress_sfx, False)

    if _is_horror and game_minutes >= 810 and not _hud_rm:
        timer 1.0 repeat True action SetScreenVariable("_clock_tick", (_clock_tick + 1) % 36)

    ## Phủ vignette nét mực rìa màn hình trong pha kinh dị
    if _is_horror:
        if (stress >= 75 or game_minutes >= 810) and not _hud_rm:
            add "gui/custom/vignette_sketch_horror.png" at horror_vignette_pulse
        else:
            add Transform("gui/custom/vignette_sketch_horror.png", alpha=0.68)

    $ _pin_suppressed = any(renpy.get_screen(_ms) for _ms in ("phone_screen", "choice", "stage_prompt_screen", "input"))
    $ _pin_showing = bool(map_pinned and not _pin_suppressed)

    ## Cảnh báo 06:30 trong pha kinh dị
    if _is_horror and game_minutes >= 810:
        $ _w630_hub = bool(_is_phone_hud and renpy.get_screen("room_explore_hub"))
        frame:
            style "hud_card_horror"
            xpos ((650 if _pin_showing else (38 if _w630_hub else 960)))
            xanchor ((0.0 if (_pin_showing or _w630_hub) else 0.5))
            ypos (140 if _is_phone_hud else 126)
            padding (26, 10)
            text _("CẢNH BÁO 06:30 - SẮP HẾT GIỜ! Hãy ra Cổng Chính nhập mã thoát trước 06:45!") font FONT_MONO_BOLD size (22 if _is_phone_hud else 19) color "#ffe49e" xalign 0.5 xmaximum ((640 if _pin_showing else 1250) if _w630_hub else (800 if _pin_showing else 1400))

    ## Trái: Bảng chỉ số sinh tồn 0px 2 hàng siêu gọn (cột cố định, 2 thanh thẳng tuyệt đối)
    frame:
        style ("hud_panel_horror" if _is_horror else "hud_panel")
        background _hud_bg
        xpos _hud_safe_x
        ypos 14
        xsize (484 if _is_phone_hud else 374)
        padding ((20, 13) if _is_phone_hud else (18, 11))

        vbox:
            spacing (7 if _is_phone_hud else 6)
            xfill True

            ## Stress (1 hàng)
            hbox:
                spacing 8
                frame:
                    background None
                    padding (0, 0)
                    xsize (100 if _is_phone_hud else 68)
                    yalign 0.5
                    text "STRESS" font FONT_MONO_BOLD size (24 if _is_phone_hud else 15) bold True color ("#ff8c99" if stress >= 80 else "#f7f4ee") outlines [(1, "#05070b", 0, 0)] yalign 0.5 substitute False

                $ _stress_bar = "gui/custom/hud_bar_stress_high.png" if stress >= 80 else ("gui/custom/hud_bar_stress_mid.png" if stress >= 65 else "gui/custom/hud_bar_stress_low.png")
                bar:
                    value StaticValue(stress, 100)
                    xsize (246 if _is_phone_hud else 206)
                    ysize (22 if _is_phone_hud else 18)
                    yalign 0.5
                    left_bar _stress_bar
                    right_bar "gui/custom/hud_bar_bg.png"

                frame:
                    background None
                    padding (0, 0)
                    xsize (72 if _is_phone_hud else 48)
                    yalign 0.5
                    text "{}%".format(stress) font FONT_MONO_BOLD size (24 if _is_phone_hud else 16) bold True color ("#ff6b78" if stress >= 80 else ("#f2c96b" if stress >= 65 else "#f7f4ee")) xalign 0.0 yalign 0.5 substitute False

            ## Hunger (1 hàng, thẳng cột tuyệt đối với Stress)
            hbox:
                spacing 8
                frame:
                    background None
                    padding (0, 0)
                    xsize (100 if _is_phone_hud else 68)
                    yalign 0.5
                    text "HUNGER" font FONT_MONO_BOLD size (24 if _is_phone_hud else 15) bold True color ("#ff8c99" if hunger <= 25 else "#f7f4ee") outlines [(1, "#05070b", 0, 0)] yalign 0.5 substitute False

                $ _hunger_bar = "gui/custom/hud_bar_hunger_low.png" if hunger <= 25 else ("gui/custom/hud_bar_hunger_mid.png" if hunger <= 45 else "gui/custom/hud_bar_hunger_ok.png")
                bar:
                    value StaticValue(hunger, 100)
                    xsize (246 if _is_phone_hud else 206)
                    ysize (22 if _is_phone_hud else 18)
                    yalign 0.5
                    left_bar _hunger_bar
                    right_bar "gui/custom/hud_bar_bg.png"

                frame:
                    background None
                    padding (0, 0)
                    xsize (72 if _is_phone_hud else 48)
                    yalign 0.5
                    text "{}%".format(hunger) font FONT_MONO_BOLD size (24 if _is_phone_hud else 16) bold True color ("#ff6b78" if hunger <= 25 else ("#f2c96b" if hunger <= 45 else "#86efac")) xalign 0.0 yalign 0.5 substitute False

    ## Giữa: Đồng hồ & Địa điểm hiện tại (rút gọn khoảng cách giữa 2 dòng)
    frame:
        style ("hud_panel_horror" if _is_horror else "hud_panel")
        background _hud_bg
        xalign 0.5
        ypos 14
        padding ((38, 10) if _is_phone_hud else (32, 9))
        vbox:
            spacing -6
            xalign 0.5
            hbox:
                spacing 10
                xalign 0.5
                $ _clk_txt = ee_clock_display(format_game_time(), phase, game_minutes, stress, _hud_rm, _clock_tick)
                text "{}".format(_clk_txt) font FONT_MONO_BOLD size (38 if _is_phone_hud else 34) color ("#ff6b78" if _is_horror else "#f2c96b") yalign 0.5 substitute False
                if _is_horror and stress >= 80:
                    text "[!]" font FONT_MONO_BOLD size (28 if _is_phone_hud else 26) color "#ef4444" yalign 0.5 at (ui_no_motion if _hud_rm else horror_vignette_pulse) substitute False
            $ cur_rname = get_loc_name(current_room)
            $ _dot_col = "#ef4444" if _is_horror else ("#93c5fd" if phase == "night" else "#f2c96b")
            hbox:
                spacing 8
                xalign 0.5
                text "■" font "DejaVuSans.ttf" size (14 if _is_phone_hud else 12) color _dot_col yalign 0.5 substitute False
                text "{}  ·  {}".format(__(get_phase_label()), cur_rname) font FONT_HAND_FALLBACK size (29 if _is_phone_hud else 25) color "#e6e1d6" yalign 0.5 substitute False

    ## Phải: 3 nút vuông có nhãn chữ rõ ràng (Điện thoại / Balo / Hít thở)
    $ _c_idle = "gui/custom/btn_tool_horror_idle.png" if _is_horror else "gui/custom/btn_tool_idle.png"
    $ _c_hover = "gui/custom/btn_tool_horror_hover.png" if _is_horror else "gui/custom/btn_tool_hover.png"
    $ _hud_t_sz = 26 if _is_phone_hud else 17

    hbox:
        xpos (1920 - _hud_safe_x)
        xanchor 1.0
        ypos 14
        spacing 10

        button:
            style "hud_circle_btn"
            alt _("Điện thoại")
            idle_background Frame(_c_idle, Borders(14, 14, 14, 14))
            hover_background Frame(_c_hover, Borders(14, 14, 14, 14))
            action [SetVariable("phone_open_app", "map" if _is_horror else "home"), Show("phone_screen")]
            hovered SetScreenVariable("hud_hover_tip", "phone")
            unhovered SetScreenVariable("hud_hover_tip", None)
            vbox:
                spacing 2
                xalign 0.5
                yalign 0.5
                add "gui/custom/icon_phone.png" xalign 0.5
                text _("Điện thoại") font FONT_HAND_FALLBACK size _hud_t_sz color "#f7f4ee" xalign 0.5 substitute False

        button:
            style "hud_circle_btn"
            alt _("Balo (Túi đồ)")
            idle_background Frame(_c_idle, Borders(14, 14, 14, 14))
            hover_background Frame(_c_hover, Borders(14, 14, 14, 14))
            action Show("inventory_screen")
            hovered SetScreenVariable("hud_hover_tip", "bag")
            unhovered SetScreenVariable("hud_hover_tip", None)
            vbox:
                spacing 2
                xalign 0.5
                yalign 0.5
                add "gui/custom/icon_backpack.png" xalign 0.5
                text _("Balo") font FONT_HAND_FALLBACK size _hud_t_sz color "#f7f4ee" xalign 0.5 substitute False

        button:
            style "hud_circle_btn"
            alt _("Hít thở sâu")
            idle_background Frame(_c_idle, Borders(14, 14, 14, 14))
            hover_background Frame(_c_hover, Borders(14, 14, 14, 14))
            insensitive_background Frame(Transform(_c_idle, alpha=0.35), Borders(14, 14, 14, 14))
            action (Function(breathe_deep) if stress > 0 else None)
            hovered SetScreenVariable("hud_hover_tip", "breathe")
            unhovered SetScreenVariable("hud_hover_tip", None)
            vbox:
                spacing 2
                xalign 0.5
                yalign 0.5
                add ("gui/custom/icon_wind.png" if stress > 0 else Transform("gui/custom/icon_wind.png", alpha=0.35)) xalign 0.5
                text _("Hít thở") font FONT_HAND_FALLBACK size _hud_t_sz color ("#f7f4ee" if stress > 0 else "#64748b") xalign 0.5 substitute False

    if hud_hover_tip and not _is_phone_hud:
        $ _tip_map = {"phone": __("Mở Điện thoại (Xem Bản đồ / Giải trí)"), "bag": __("Mở Balo ({}/{} ô)").format(get_inv_slot_count(), INV_MAX_SLOTS), "breathe": (__("Hít thở sâu (-5% Căng thẳng, +10 phút)") if stress > 0 else __("Bạn đang bình tĩnh"))}
        frame:
            background Frame("gui/custom/card_surface.png", Borders(14, 10, 14, 10))
            xpos 1898
            xanchor 1.0
            ypos 104
            padding (16, 8)
            text _tip_map.get(hud_hover_tip, "") font FONT_MONO_FALLBACK size 16 color "#ffe49e" substitute False

    if _pin_showing:
        use pinned_map_phone_widget(pin_hover_rid)
