## Giao diện HUD sinh tồn, Bản đồ điện thoại, Túi đồ, Thành tựu, Khám phá phòng & Bàn phím Cổng (WHITE CHALK / BLACK SPACE - 0px)

style hud_panel is frame:
    background Frame("gui/custom/panel_sketch_f0.png", Borders(28, 28, 28, 28))

style hud_panel_horror is frame:
    background Frame("gui/custom/panel_horror_f0.png", Borders(28, 28, 28, 28))

style hud_card is frame:
    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))

style hud_card_active is frame:
    background Frame("gui/custom/card_active.png", Borders(16, 16, 16, 16))

style hud_card_locked is frame:
    background Frame("gui/custom/card_locked.png", Borders(16, 16, 16, 16))

style hud_card_horror is frame:
    background Frame("gui/custom/card_horror.png", Borders(16, 16, 16, 16))

style hud_btn_pill is button:
    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(12, 8, 12, 8))
    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(12, 8, 12, 8))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style hud_btn_pill_text is button_text:
    font FONT_HAND_FALLBACK
    color "#f7f4ee"
    hover_color "#ffe49e"

style hud_btn_danger is button:
    idle_background Frame("gui/custom/btn_danger_idle.png", Borders(12, 8, 12, 8))
    hover_background Frame("gui/custom/btn_danger_hover.png", Borders(12, 8, 12, 8))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style hud_btn_danger_text is button_text:
    font FONT_HAND_FALLBACK
    color "#ffcbd1"
    hover_color "#ffffff"

style hud_btn_success is button:
    idle_background Frame("gui/custom/btn_success_idle.png", Borders(12, 8, 12, 8))
    hover_background Frame("gui/custom/btn_success_hover.png", Borders(12, 8, 12, 8))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style hud_btn_success_text is button_text:
    font FONT_HAND_FALLBACK
    color "#e2fced"
    hover_color "#ffffff"

style hud_btn_finish is button:
    idle_background Frame(Composite((48, 48), (0, 0), Solid("#14532d", xysize=(48, 48)), (2, 2), Solid("#16a34a", xysize=(44, 44))), Borders(4, 4, 4, 4))
    hover_background Frame(Composite((48, 48), (0, 0), Solid("#86efac", xysize=(48, 48)), (2, 2), Solid("#18211e", xysize=(44, 44))), Borders(4, 4, 4, 4))
    insensitive_background Frame(Composite((48, 48), (0, 0), Solid("#334155", xysize=(48, 48)), (2, 2), Solid("#0f172a", xysize=(44, 44))), Borders(4, 4, 4, 4))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style hud_btn_finish_text is button_text:
    font FONT_HAND_FALLBACK
    color "#ffffff"
    hover_color "#bbf7d0"
    insensitive_color "#64748b"
    outlines [(1, "#052e16d0", 0, 0)]
    bold True

style hud_btn_nav_target is hud_btn_pill:
    idle_background Frame("gui/custom/card_active.png", Borders(12, 8, 12, 8))
    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(12, 8, 12, 8))

style hud_btn_nav_target_text is hud_btn_pill_text:
    color "#7dd3fc"
    hover_color "#ffe49e"
    bold True

style hud_keypad_btn is hud_btn_pill:
    xysize (132, 74)

style hud_keypad_btn_text is hud_btn_pill_text:
    font FONT_MONO_BOLD
    size 32
    xalign 0.5
    yalign 0.5

style hud_circle_btn is button:
    xysize (94, 78)
    idle_background Frame("gui/custom/btn_tool_idle.png", Borders(14, 14, 14, 14))
    hover_background Frame("gui/custom/btn_tool_hover.png", Borders(14, 14, 14, 14))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style hud_circle_btn:
    variant "touch"
    xysize (118, 94)
