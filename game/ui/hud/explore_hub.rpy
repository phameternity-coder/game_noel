## Room/corridor exploration hub screen

screen room_explore_hub(loc_id, roam_target=None):
    zorder 20
    if (game_minutes >= 825 or pending_ending is not None or (roam_target is not None and game_minutes >= roam_target)) and not renpy.get_screen("breathe_dialog_screen") and not renpy.get_screen("inventory_screen"):
        timer 0.01 action Return(("check_state", None))

    $ is_place = loc_id in PLACES
    $ ldata = PLACES[loc_id] if is_place else ROOMS[loc_id]
    $ _here_rooms = ldata.get("rooms", []) if is_place else []
    $ _show_bottom = (not is_place) or bool(_here_rooms) or (loc_id == "PGATE") or (roam_target is not None)

    ## Khung trên bên phải: Di chuyển giữa các điểm P hoặc bước ra khỏi phòng R (cố định vị trí)
    frame:
        style "hud_panel"
        xpos 1560
        ypos 136
        xsize 340
        ysize 360
        padding (14, 12)

        vbox:
            spacing 6
            xfill True

            text "{} ({})".format(ldata["name"], loc_id) size 17 color "#f5c469" bold True substitute False

            if is_place:
                text "DI CHUYỂN (+1p, -1% Hunger)" size 14 color "#8ecae6" bold True substitute False
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 8
                    ysize 262
                    xfill True
                    vbox:
                        spacing 6
                        xfill True
                        for nid in ldata["connections"]:
                            $ ndata = PLACES[nid]
                            $ _has_curse_here = any(get_room_access_state(rr) == "curse" for rr in ndata.get("rooms", []))
                            $ _tag = " [!]" if _has_curse_here else ""
                            textbutton "→ {}: {}{}".format(nid, ndata["name"], _tag):
                                style ("hud_btn_danger" if _has_curse_here else "hud_btn_pill")
                                substitute False
                                action Return(("move_place", nid))
                                padding (10, 7)
                                xfill True
                                text_size 15
            else:
                text "LỐI RA NGOÀI (0 phút)" size 14 color "#8ecae6" bold True substitute False
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 8
                    ysize 262
                    xfill True
                    vbox:
                        spacing 6
                        xfill True
                        $ _exits = ldata.get("exits", [])
                        for eid in _exits:
                            $ edata = PLACES[eid]
                            textbutton "← Ra: {} ({})".format(edata["name"], eid):
                                style "hud_btn_pill"
                                substitute False
                                action Return(("exit_room", eid))
                                padding (10, 7)
                                xfill True
                                text_size 15

    ## Khung dưới bên phải: Vào phòng R / Hành động tại chỗ (ẩn khi ở P không có phòng, cố định vị trí)
    if _show_bottom:
        frame:
            style "hud_panel"
            xpos 1560
            ypos 510
            xsize 340
            ysize 360
            padding (14, 12)

            vbox:
                spacing 8
                xfill True

                if is_place:
                    text ("CÁC PHÒNG TẠI ĐÂY" if _here_rooms else "HÀNH ĐỘNG TẠI ĐÂY") size 15 color "#8ecae6" bold True substitute False
                else:
                    text "TRONG PHÒNG" size 15 color "#8ecae6" bold True substitute False

                $ _bot_vp_h = 250 if roam_target is not None else 296
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 8
                    ysize _bot_vp_h
                    xfill True

                    vbox:
                        spacing 6
                        xfill True

                        if is_place:
                            if loc_id == "PGATE":
                                textbutton "Kiểm tra Cổng Chính":
                                    style ("hud_btn_success" if (phase == "horror" and gate_unlocked) else "hud_btn_pill")
                                    action Return(("gate", None))
                                    padding (12, 8)
                                    xfill True
                                    text_size 15

                            for rid in _here_rooms:
                                $ rmeta = ROOMS[rid]
                                $ rst = get_room_access_state(rid)
                                $ rsubj = ROOM_TO_SUBJECT.get(rid)
                                if rst == "curse":
                                    textbutton "Giải Lời Nguyền ({}): {}".format(rid, SUBJECT_META[rsubj]["name"]):
                                        style "hud_btn_danger"
                                        substitute False
                                        action Return(("curse", (rsubj, rid)))
                                        padding (10, 7)
                                        xfill True
                                        text_size 15
                                elif rst in ("unlocked", "door_only"):
                                    $ _door_tag = " [Xem cửa]" if rst == "door_only" else ""
                                    textbutton "Vào {}: {}{}".format(rid, rmeta["name"], _door_tag):
                                        style "hud_btn_pill"
                                        substitute False
                                        action Return(("enter_room", rid))
                                        padding (10, 7)
                                        xfill True
                                        text_size 15
                                        text_color "#dcfce7"
                                elif rst == "locked_no_interior":
                                    textbutton "{}: {} [Cửa đóng]".format(rid, rmeta["name"]):
                                        style "hud_btn_pill"
                                        substitute False
                                        action Return(("no_interior_msg", rid))
                                        padding (10, 7)
                                        xfill True
                                        text_size 15
                                        text_color "#94a3b8"
                                        text_hover_color "#cbd5e1"
                                else:
                                    textbutton "{}: {} [Khóa]".format(rid, rmeta["name"]):
                                        style "hud_btn_pill"
                                        substitute False
                                        action Return(("locked_msg", rid))
                                        padding (10, 7)
                                        xfill True
                                        text_size 15
                                        text_color "#64748b"
                                        text_hover_color "#94a3b8"
                        else:
                            if loc_id == "R57":
                                textbutton "Đổi góc nhìn ({})".format("Góc 1" if stem_view == "R57_1" else "Góc 2 — Cây thông"):
                                    style "hud_btn_pill"
                                    substitute False
                                    action Return(("toggle_stem", None))
                                    padding (10, 7)
                                    xfill True
                                    text_size 15

                            if loc_id == "R54":
                                textbutton "Kiểm tra Cổng Phụ":
                                    style "hud_btn_pill"
                                    action Return(("loot", loc_id))
                                    padding (10, 8)
                                    xfill True
                                    text_size 15
                            elif loc_id in LOOTABLE_ROOMS and loc_id not in looted_spots:
                                textbutton "Lục tìm vật phẩm (+5 phút)":
                                    style "hud_btn_pill"
                                    action Return(("loot", loc_id))
                                    padding (10, 8)
                                    xfill True
                                    text_size 15
                            elif loc_id in looted_spots:
                                text "Bạn đã kiểm tra kỹ phòng này rồi." size 15 color "#7ad3a4" xalign 0.5 text_align 0.5 substitute False
                            else:
                                text "Trong phòng chỉ có bàn ghế trống, không có gì đặc biệt." size 15 color "#9fb0bd" xalign 0.5 text_align 0.5 substitute False

                if roam_target is not None:
                    textbutton "Về Phòng STEM":
                        style "hud_btn_success"
                        action Return(("end_roam", None))
                        xfill True
                        padding (12, 8)
                        text_size 16
