## Top survival HUD (stress/hunger bars, clock & quick tools)

screen survival_hud():
    zorder 50
    default hud_hover_tip = None

    ## Cảnh báo 06:30 trong pha kinh dị
    if phase == "horror" and game_minutes >= 810:
        frame:
            background "#591824e6"
            xalign 0.5
            ypos 104
            padding (24, 7)
            text "CẢNH BÁO 06:30 — SẮP HẾT GIỜ! Hãy nhập mã thoát ra Cổng Chính trước 06:45!" size 20 color "#ffe094" bold True xalign 0.5 substitute False

    ## Trái: Thanh Stress & Hunger (nền sau trong suốt, chữ nằm bên trong thanh)
    vbox:
        xpos 24
        ypos 14
        spacing 8

        fixed:
            xysize (290, 32)
            bar:
                value StaticValue(stress, 100)
                xsize 290
                ysize 32
                left_bar Solid("#b91c1c" if stress >= 80 else ("#b45309" if stress >= 65 else "#1d4ed8"))
                right_bar Solid("#09111abf")
            hbox:
                xpos 14
                xsize 262
                yalign 0.5
                text "STRESS" size 15 color "#ffffff" bold True outlines [(2, "#04080ee6", 0, 0)] yalign 0.5 substitute False
                text "{}%".format(stress) size 16 color ("#fde047" if stress >= 65 else "#ffffff") bold True outlines [(2, "#04080ee6", 0, 0)] xalign 1.0 yalign 0.5 substitute False

        fixed:
            xysize (290, 32)
            bar:
                value StaticValue(hunger, 100)
                xsize 290
                ysize 32
                left_bar Solid("#b91c1c" if hunger <= 25 else ("#b45309" if hunger <= 45 else "#15803d"))
                right_bar Solid("#09111abf")
            hbox:
                xpos 14
                xsize 262
                yalign 0.5
                text "HUNGER" size 15 color "#ffffff" bold True outlines [(2, "#04080ee6", 0, 0)] yalign 0.5 substitute False
                text "{}%".format(hunger) size 16 color ("#fde047" if hunger <= 25 else "#ffffff") bold True outlines [(2, "#04080ee6", 0, 0)] xalign 1.0 yalign 0.5 substitute False

    ## Giữa: Khung duy nhất che nhẹ nền (Dòng 1: Giờ căn giữa, Dòng 2: Buổi + Địa điểm căn giữa)
    frame:
        style "hud_panel"
        xalign 0.5
        ypos 12
        padding (28, 10)
        vbox:
            spacing 3
            xalign 0.5
            text "{}".format(format_game_time()) size 28 color "#f5c469" bold True xalign 0.5 substitute False
            $ cur_rname = get_loc_name(current_room)
            text "{}  •  {} ({})".format(get_phase_label(), cur_rname, current_room) size 18 color "#e2e8f0" xalign 0.5 substitute False

    ## Phải: 3 nút tròn Icon (Điện thoại / Balo / Gió thổi) — không khung che, di chuột hiện tên
    hbox:
        xpos 1896
        xanchor 1.0
        ypos 14
        spacing 12

        button:
            xysize (64, 64)
            idle_background "gui/custom/btn_circle_idle.png"
            hover_background "gui/custom/btn_circle_hover.png"
            action Show("phone_map_screen", allow_travel=False)
            hovered SetScreenVariable("hud_hover_tip", "phone")
            unhovered SetScreenVariable("hud_hover_tip", None)
            add "gui/custom/icon_phone.png" xalign 0.5 yalign 0.5

        button:
            xysize (64, 64)
            idle_background "gui/custom/btn_circle_idle.png"
            hover_background "gui/custom/btn_circle_hover.png"
            action Show("inventory_screen")
            hovered SetScreenVariable("hud_hover_tip", "bag")
            unhovered SetScreenVariable("hud_hover_tip", None)
            add "gui/custom/icon_backpack.png" xalign 0.5 yalign 0.5

        button:
            xysize (64, 64)
            idle_background "gui/custom/btn_circle_idle.png"
            hover_background "gui/custom/btn_circle_hover.png"
            insensitive_background Transform("gui/custom/btn_circle_idle.png", alpha=0.35)
            action (Function(breathe_deep) if stress > 0 else None)
            hovered SetScreenVariable("hud_hover_tip", "breathe")
            unhovered SetScreenVariable("hud_hover_tip", None)
            add ("gui/custom/icon_wind.png" if stress > 0 else Transform("gui/custom/icon_wind.png", alpha=0.35)) xalign 0.5 yalign 0.5

    if hud_hover_tip:
        $ _tip_map = {"phone": "Điện thoại (Bản đồ)", "bag": "Balo (Túi đồ)", "breathe": "Hít thở (-5% Stress, +10 phút)"}
        frame:
            background "#0b1218eb"
            xpos 1896
            xanchor 1.0
            ypos 84
            padding (14, 7)
            text _tip_map.get(hud_hover_tip, "") size 17 color "#ffe094" bold True substitute False
