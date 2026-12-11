## Inventory & Achievements modal screens

screen inventory_screen():
    modal True
    zorder 100

    add Solid("#000000aa")

    frame:
        style "hud_panel"
        xalign 0.5
        yalign 0.5
        xsize 1200
        ysize 820
        padding (36, 28)

        vbox:
            spacing 18
            xfill True

            hbox:
                xfill True
                text "TÚI ĐỒ & NHU YẾU PHẨM" size 34 color "#f5c469" bold True substitute False
                textbutton "Đóng":
                    style "hud_btn_pill"
                    action Hide("inventory_screen")
                    xalign 1.0
                    padding (20, 9)
                    text_size 22

            if len(found_hidden_items) > 0:
                text "Vật phẩm bí ẩn: {}/3".format(len(found_hidden_items)) size 22 color "#8ecae6" substitute False

                hbox:
                    spacing 14
                    for kid, klabel in HIDDEN_ITEM_LABELS.items():
                        $ got_it = kid in found_hidden_items
                        frame:
                            background ("#102d22" if got_it else "#131d25")
                            padding (14, 10)
                            text ("[Đã có] " + klabel if got_it else "[Chưa tìm thấy] ???") size 19 color ("#7ad3a4" if got_it else "#60717f") substitute False

            viewport:
                scrollbars "vertical"
                mousewheel True
                ysize (500 if len(found_hidden_items) > 0 else 590)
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
                                background "#162033"
                                padding (18, 14)
                                xfill True
                                hbox:
                                    spacing 18
                                    xfill True
                                    frame:
                                        background "#0b1320"
                                        xysize (72, 72)
                                        padding (4, 4)
                                        yalign 0.5
                                        if renpy.loadable(_item_img):
                                            add _item_img xalign 0.5 yalign 0.5
                                        else:
                                            text "?" size 28 color "#8ecae6" bold True xalign 0.5 yalign 0.5 substitute False
                                    vbox:
                                        spacing 4
                                        xsize 760
                                        yalign 0.5
                                        text "{} (Còn: {})".format(idef["name"], qty) size 23 color "#ffffff" bold True substitute False
                                        text idef["desc"] size 18 color "#94a3b8" substitute False
                                    textbutton "Sử dụng":
                                        style "hud_btn_success"
                                        action Function(use_item, iid)
                                        xalign 1.0
                                        yalign 0.5
                                        padding (22, 10)
                                        text_size 22
                    if not has_items:
                        text "Hiện bạn không còn vật phẩm nào trong túi!" size 24 color "#94a3b8" substitute False


screen achievements_screen():
    tag menu

    use game_menu(_("Thành tựu"), scroll="viewport"):
        vbox:
            spacing 16
            text "Đã mở khóa: {}/{}".format(len(persistent.achievements), len(ACHIEVEMENTS)) size 28 color "#f5c469" bold True substitute False

            for aid, (atitle, hint_desc, unlocked_desc) in ACHIEVEMENTS.items():
                $ unlocked = aid in persistent.achievements
                frame:
                    background ("#102d22" if unlocked else "#131d25")
                    padding (20, 14)
                    xfill True
                    vbox:
                        spacing 6
                        text (("[🔓] " if unlocked else "[🔒] ") + atitle) size 26 color ("#7ad3a4" if unlocked else "#9fb0bd") bold True substitute False
                        $ shown_desc = unlocked_desc if unlocked else hint_desc
                        text shown_desc size 21 color ("#f3efe6" if unlocked else "#60717f") substitute False
