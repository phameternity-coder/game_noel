## Giao diện HUD sinh tồn, Bản đồ điện thoại, Túi đồ, Thành tựu, Khám phá phòng & Bàn phím Cổng

style hud_panel is frame:
    background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))

style hud_btn_pill is button:
    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(12, 10, 12, 10))
    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(12, 10, 12, 10))

style hud_btn_pill_text is button_text:
    color "#f3efe6"
    hover_color "#ffe094"

style hud_btn_danger is button:
    idle_background Frame("gui/custom/btn_danger_idle.png", Borders(12, 10, 12, 10))
    hover_background Frame("gui/custom/btn_danger_hover.png", Borders(12, 10, 12, 10))

style hud_btn_danger_text is button_text:
    color "#ffe094"
    hover_color "#ffffff"

style hud_btn_success is button:
    idle_background Frame("gui/custom/btn_success_idle.png", Borders(12, 10, 12, 10))
    hover_background Frame("gui/custom/btn_success_hover.png", Borders(12, 10, 12, 10))

style hud_btn_success_text is button_text:
    color "#f3efe6"
    hover_color "#ffffff"

style hud_keypad_btn is hud_btn_pill:
    xysize (120, 68)

style hud_keypad_btn_text is hud_btn_pill_text:
    size 28
    xalign 0.5
    yalign 0.5
