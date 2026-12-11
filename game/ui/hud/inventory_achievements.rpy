## Inventory & Achievements modal screens

screen inventory_screen():
    modal True
    zorder 100
    $ _is_horror = (phase == "horror")

    key "K_ESCAPE" action Hide("inventory_screen")

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style ("hud_panel_horror" if _is_horror else "hud_panel")
        xalign 0.5
        yalign 0.5
        xsize 1180
        ysize 820
        padding (36, 28)

        vbox:
            spacing 16
            xfill True

            hbox:
                xfill True
                hbox:
                    spacing 12
                    yalign 0.5
                    add "gui/custom/icon_backpack.png" yalign 0.5
                    text "TÚI ĐỒ & NHU YẾU PHẨM" font "fonts/Lora-Bold.ttf" size 30 color ("#ff8c99" if _is_horror else "#f3c969") bold True yalign 0.5 substitute False
                textbutton "Đóng (Esc)":
                    style "hud_btn_pill"
                    action Hide("inventory_screen")
                    xalign 1.0
                    padding (20, 8)
                    text_size 19

            add Solid("#94a3b828") xsize 1108 ysize 1

            if len(found_hidden_items) > 0:
                vbox:
                    spacing 8
                    text "VẬT PHẨM BÍ ẨN ({}/3)".format(len(found_hidden_items)) font "fonts/Merriweather-Bold.ttf" size 14 kerning 1 color "#93c5fd" substitute False

                    hbox:
                        spacing 12
                        for kid, klabel in HIDDEN_ITEM_LABELS.items():
                            $ got_it = kid in found_hidden_items
                            frame:
                                style ("hud_card_active" if got_it else "hud_card_locked")
                                padding (16, 10)
                                text ("[Đã có] " + klabel if got_it else "[Chưa tìm thấy] ???") size 17 color ("#7ad3a4" if got_it else "#64748b") substitute False

            viewport:
                scrollbars "vertical"
                mousewheel True
                ysize (490 if len(found_hidden_items) > 0 else 590)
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
                                        spacing 5
                                        xsize 750
                                        yalign 0.5
                                        hbox:
                                            spacing 10
                                            text idef["name"] font "fonts/Lora-Bold.ttf" size 23 color "#f8fafc" bold True yalign 0.5 substitute False
                                            frame:
                                                background "#1e293b"
                                                padding (10, 2)
                                                yalign 0.5
                                                text "x{}".format(qty) font "fonts/Merriweather-Bold.ttf" size 15 color "#f3c969" substitute False
                                        text idef["desc"] size 17 color "#9aa6b5" substitute False
                                    textbutton "Sử dụng":
                                        style "hud_btn_success"
                                        action Function(use_item, iid)
                                        xalign 1.0
                                        yalign 0.5
                                        padding (22, 10)
                                        text_size 20
                    if not has_items:
                        frame:
                            style "hud_card_locked"
                            padding (28, 24)
                            xfill True
                            text "Hiện bạn không còn vật phẩm nào trong túi!" size 22 color "#9aa6b5" xalign 0.5 substitute False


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
                        text "Tiến độ mở khóa" font "fonts/Lora-Bold.ttf" size 24 color "#f8fafc" yalign 0.5 substitute False
                        text "{}/{}".format(_ach_done, _ach_total) font "fonts/Merriweather-Bold.ttf" size 22 color "#f3c969" xalign 1.0 yalign 0.5 substitute False
                    bar:
                        value StaticValue(_ach_done, max(1, _ach_total))
                        xsize 1232
                        ysize 14
                        left_bar Frame("gui/custom/hud_bar_hunger_ok.png", Borders(7, 5, 7, 5))
                        right_bar Frame("gui/custom/hud_bar_bg.png", Borders(7, 5, 7, 5))

            for aid, (atitle, hint_desc, unlocked_desc) in ACHIEVEMENTS.items():
                $ unlocked = aid in persistent.achievements
                frame:
                    background Frame("gui/custom/card_active.png" if unlocked else "gui/custom/card_locked.png", Borders(16, 16, 16, 16))
                    padding (22, 16)
                    xfill True
                    vbox:
                        spacing 8
                        hbox:
                            spacing 12
                            frame:
                                background ("#103c2a" if unlocked else "#1a2230")
                                padding (10, 3)
                                yalign 0.5
                                text ("MỞ KHÓA" if unlocked else "CHƯA MỞ") font "fonts/Merriweather-Bold.ttf" size 13 color ("#6ee7b7" if unlocked else "#64748b") substitute False
                            text atitle font "fonts/Lora-Bold.ttf" size 25 color ("#f8fafc" if unlocked else "#9aa6b5") bold True yalign 0.5 substitute False
                        $ shown_desc = unlocked_desc if unlocked else hint_desc
                        text shown_desc size 19 color ("#d1fae5" if unlocked else "#64748b") substitute False
