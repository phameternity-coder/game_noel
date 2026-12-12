## Inventory & Achievements modal screens

screen inventory_screen():
    modal True
    zorder 100
    $ _is_horror = (phase == "horror")
    $ _inv_bg = ui_panel_bg(phase, persistent.reduce_motion)

    key "K_ESCAPE" action Hide("inventory_screen")

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style ("hud_panel_horror" if _is_horror else "hud_panel")
        background Frame(_inv_bg, Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 1240
        ysize 850
        padding (36, 28)

        vbox:
            spacing 16
            xfill True
            yfill True

            hbox:
                xfill True
                hbox:
                    spacing 12
                    yalign 0.5
                    add "gui/custom/icon_backpack.png" yalign 0.5
                    text _("TÚI ĐỒ & NHU YẾU PHẨM") font FONT_DISPLAY_FALLBACK size 32 color ("#ff6b78" if _is_horror else "#f2c96b") yalign 0.5
                textbutton _("Đóng (Esc)"):
                    style "hud_btn_pill"
                    action Hide("inventory_screen")
                    xalign 1.0
                    padding (24, 11)
                    text_size 25

            add Solid("#f4efe624") xsize 1168 ysize 1

            if len(found_hidden_items) > 0:
                vbox:
                    spacing 8
                    text "{} ({}/3)".format(__("VẬT PHẨM BÍ ẨN"), len(found_hidden_items)) font FONT_MONO_BOLD size 16 kerning 1 color "#f2c96b" substitute False

                    hbox:
                        spacing 12
                        for kid, klabel in HIDDEN_ITEM_LABELS.items():
                            $ got_it = kid in found_hidden_items
                            frame:
                                style ("hud_card_active" if got_it else "hud_card_locked")
                                padding (16, 10)
                                text ("[{}] {}".format(__("Đã có"), __(klabel)) if got_it else __("[Chưa tìm thấy] ???")) font FONT_HAND_FALLBACK size 23 color ("#86efac" if got_it else "#64748b") substitute False

            if _is_horror:
                $ _inv_note = (__("Ghi chú góc giấy: Ngôi sao trên cây thông vẫn còn bám bụi.") if not cleaned_star else (__("Ghi chú góc giấy: Còn mảnh ký ức bị rơi ở hành lang cũ ({}/3).").format(len(found_hidden_items)) if len(found_hidden_items) < 3 else (__("Ghi chú góc giấy: Nhịp tim quá bình thản... màn sương chưa mở.") if stress <= 65 else __("Ghi chú góc giấy: Mọi mảnh ghép đã đủ — hãy quay về gốc cây thông."))))
                text _inv_note font FONT_MONO_FALLBACK size 18 color "#ff8c99" substitute False

            viewport:
                scrollbars "vertical"
                mousewheel True
                draggable True
                vscrollbar_unscrollable "hide"
                vscrollbar_xsize 12
                yfill True
                xfill True

                vbox:
                    spacing 12
                    $ has_items = False
                    for iid, qty in inventory.items():
                        $ idef = ITEM_DEFS.get(iid)
                        if idef and (idef.get("consumable") or idef.get("show_in_inventory")) and qty > 0:
                            $ has_items = True
                            $ _item_img = "images/items/{}.png".format(iid)
                            frame:
                                style "hud_card"
                                padding (18, 14)
                                xfill True
                                hbox:
                                    spacing 18
                                    xfill True
                                    frame:
                                        style "hud_card_locked"
                                        xysize (76, 76)
                                        padding (6, 6)
                                        yalign 0.5
                                        if renpy.loadable(_item_img):
                                            add _item_img xalign 0.5 yalign 0.5
                                        else:
                                            text "?" size 28 color "#8ecae6" bold True xalign 0.5 yalign 0.5 substitute False
                                    vbox:
                                        spacing 4
                                        xsize 780
                                        yalign 0.5
                                        hbox:
                                            spacing 10
                                            text __(idef["name"]) font FONT_HAND_FALLBACK size 30 color "#f7f4ee" bold True yalign 0.5 substitute False
                                            frame:
                                                background "#131820"
                                                padding (12, 4)
                                                yalign 0.5
                                                text "x{}".format(qty) font FONT_MONO_BOLD size 18 color "#f2c96b" substitute False
                                        text __(idef["desc"]) font FONT_HAND_FALLBACK size 24 color "#a8b2bd" substitute False
                                    textbutton _("Sử dụng"):
                                        style "hud_btn_success"
                                        action Function(use_item, iid)
                                        xalign 1.0
                                        yalign 0.5
                                        padding (28, 13)
                                        yminimum 52
                                        text_size 26
                    if not has_items:
                        frame:
                            style "hud_card_locked"
                            padding (28, 24)
                            xfill True
                            text _("Hiện bạn không còn vật phẩm nào trong túi!") font FONT_HAND_FALLBACK size 28 color "#a8b2bd" xalign 0.5


screen achievements_screen():
    tag menu

    use game_menu(_("Thành tựu"), scroll="viewport"):
        vbox:
            spacing 16
            xsize 1280

            $ _ach_done = len(persistent.achievements)
            $ _ach_total = len(ACHIEVEMENTS)
            frame:
                background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                padding (24, 18)
                xfill True
                vbox:
                    spacing 10
                    hbox:
                        xfill True
                        text _("Tiến độ mở khóa") font FONT_DISPLAY_FALLBACK size 28 color "#f7f4ee" yalign 0.5
                        text "{}/{}".format(_ach_done, _ach_total) font FONT_MONO_BOLD size 25 color "#f2c96b" xalign 1.0 yalign 0.5 substitute False
                    bar:
                        value StaticValue(_ach_done, max(1, _ach_total))
                        xsize 1232
                        ysize 24
                        left_bar Frame("gui/custom/hud_bar_hunger_ok.png", Borders(4, 2, 4, 2))
                        right_bar Frame("gui/custom/hud_bar_bg.png", Borders(4, 2, 4, 2))

            for aid, (atitle, hint_desc, unlocked_desc) in ACHIEVEMENTS.items():
                $ unlocked = aid in persistent.achievements
                frame:
                    background Frame("gui/custom/card_active.png" if unlocked else "gui/custom/card_locked.png", Borders(16, 16, 16, 16))
                    padding (22, 18)
                    xfill True
                    vbox:
                        spacing 6
                        hbox:
                            spacing 12
                            frame:
                                background ("#103c2a" if unlocked else "#1a2230")
                                padding (12, 4)
                                yalign 0.5
                                text (__("MỞ KHÓA") if unlocked else __("CHƯA MỞ")) font FONT_MONO_BOLD size 16 color ("#86efac" if unlocked else "#64748b") substitute False
                            text __(atitle) font FONT_DISPLAY_FALLBACK size 27 color ("#f7f4ee" if unlocked else "#a8b2bd") yalign 0.5 substitute False
                        $ shown_desc = __(unlocked_desc) if unlocked else __(hint_desc)
                        text shown_desc font FONT_HAND_FALLBACK size 26 color ("#d1fae5" if unlocked else "#64748b") substitute False
