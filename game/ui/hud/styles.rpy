## Giao diện HUD sinh tồn, Bản đồ điện thoại, Túi đồ, Thành tựu, Khám phá phòng & Bàn phím Cổng

style hud_panel is frame:
    background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))

style hud_panel_horror is frame:
    background Frame("gui/custom/panel_horror.png", Borders(24, 24, 24, 24))

style hud_card is frame:
    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))

style hud_card_active is frame:
    background Frame("gui/custom/card_active.png", Borders(16, 16, 16, 16))

style hud_card_locked is frame:
    background Frame("gui/custom/card_locked.png", Borders(16, 16, 16, 16))

style hud_card_horror is frame:
    background Frame("gui/custom/card_horror.png", Borders(16, 16, 16, 16))

style hud_btn_pill is button:
    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style hud_btn_pill_text is button_text:
    font gui.interface_text_font
    color "#f5f1e8"
    hover_color "#ffe5a3"

style hud_btn_danger is button:
    idle_background Frame("gui/custom/btn_danger_idle.png", Borders(14, 12, 14, 12))
    hover_background Frame("gui/custom/btn_danger_hover.png", Borders(14, 12, 14, 12))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style hud_btn_danger_text is button_text:
    font gui.interface_text_font
    color "#ffd6da"
    hover_color "#ffffff"

style hud_btn_success is button:
    idle_background Frame("gui/custom/btn_success_idle.png", Borders(14, 12, 14, 12))
    hover_background Frame("gui/custom/btn_success_hover.png", Borders(14, 12, 14, 12))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style hud_btn_success_text is button_text:
    font gui.interface_text_font
    color "#e2fced"
    hover_color "#ffffff"

style hud_btn_nav_target is hud_btn_pill:
    idle_background Frame("gui/custom/btn_nav_selected.png", Borders(12, 10, 12, 10))
    hover_background Frame("gui/custom/btn_nav_hover.png", Borders(12, 10, 12, 10))

style hud_btn_nav_target_text is hud_btn_pill_text:
    color "#7dd3fc"
    hover_color "#ffe5a3"
    bold True

style hud_keypad_btn is hud_btn_pill:
    xysize (120, 68)

style hud_keypad_btn_text is hud_btn_pill_text:
    size 28
    xalign 0.5
    yalign 0.5

style hud_circle_btn is button:
    xysize (64, 64)
    idle_background "gui/custom/btn_circle_idle.png"
    hover_background "gui/custom/btn_circle_hover.png"
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"
