## Room/corridor exploration hub screen

screen room_explore_hub(loc_id, roam_target=None):
    zorder 20
    on "show" action If(nav_target == loc_id, SetVariable("nav_target", None))
    if (game_minutes >= 825 or pending_ending is not None or (roam_target is not None and game_minutes >= roam_target)) and not renpy.get_screen("breathe_dialog_screen") and not renpy.get_screen("inventory_screen") and not renpy.get_screen("phone_screen"):
        timer 0.01 action Return(("check_state", None))

    $ is_place = loc_id in PLACES
    $ ldata = PLACES[loc_id] if is_place else ROOMS[loc_id]
    $ _here_rooms = ldata.get("rooms", []) if is_place else []
    $ _show_bottom = (not is_place) or bool(_here_rooms) or (loc_id == "PGATE") or (roam_target is not None)
    $ _is_horror = (phase == "horror")
    $ _nav = get_nav_guidance(loc_id, nav_target) if nav_target else None

    ## Khung trên bên phải: Di chuyển giữa các điểm P hoặc bước ra khỏi phòng R
    frame:
        style ("hud_panel_horror" if _is_horror else "hud_panel")
        xpos 1554
        ypos 136
        xsize 344
        ysize 360
        padding (18, 14)

        vbox:
            spacing 7
            xfill True

            text "{} ({})".format(ldata["name"], loc_id) font "fonts/Lora-Bold.ttf" size 18 color ("#ff8c99" if _is_horror else "#f3c969") bold True substitute False

            if is_place:
                text "DI CHUYỂN (+1p, -1% Hunger)" font "fonts/Merriweather-Bold.ttf" size 12 kerning 1 color "#93c5fd" substitute False
            else:
                text "LỐI RA NGOÀI (0 phút)" font "fonts/Merriweather-Bold.ttf" size 12 kerning 1 color "#93c5fd" substitute False

            add Solid("#94a3b828") xsize 308 ysize 1

            if is_place:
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
                            $ _is_nav_next = bool(_nav and _nav["next_place"] == nid)
                            $ _tag = " [!]" if _has_curse_here else ""
                            $ _nav_prefix = "★ " if _is_nav_next else "→ "
                            textbutton "{}{}: {}{}".format(_nav_prefix, nid, ndata["name"], _tag):
                                style ("hud_btn_danger" if (_has_curse_here and not _is_nav_next) else "hud_btn_pill")
                                substitute False
                                action Return(("move_place", nid))
                                padding (12, 8)
                                xfill True
                                idle_background (Frame("gui/custom/btn_nav_selected.png", Borders(12, 10, 12, 10)) if _is_nav_next else None)
                                hover_background (Frame("gui/custom/btn_nav_hover.png", Borders(12, 10, 12, 10)) if _is_nav_next else None)
                                text_size 15
                                text_bold _is_nav_next
                                text_color ("#7dd3fc" if _is_nav_next else None)
            else:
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
                            $ _is_nav_exit = bool(_nav and _nav["next_exit"] == eid)
                            $ _exit_prefix = "★ ← Ra: " if _is_nav_exit else "← Ra: "
                            textbutton "{}{} ({})".format(_exit_prefix, edata["name"], eid):
                                style "hud_btn_pill"
                                substitute False
                                action Return(("exit_room", eid))
                                padding (12, 8)
                                xfill True
                                idle_background (Frame("gui/custom/btn_nav_selected.png", Borders(12, 10, 12, 10)) if _is_nav_exit else None)
                                hover_background (Frame("gui/custom/btn_nav_hover.png", Borders(12, 10, 12, 10)) if _is_nav_exit else None)
                                text_size 15
                                text_bold _is_nav_exit
                                text_color ("#7dd3fc" if _is_nav_exit else None)

    ## Khung dưới bên phải: Vào phòng R / Hành động tại chỗ
    if _show_bottom:
        frame:
            style ("hud_panel_horror" if _is_horror else "hud_panel")
            xpos 1554
            ypos 510
            xsize 344
            ysize 360
            padding (18, 14)

            vbox:
                spacing 7
                xfill True

                if is_place:
                    text ("CÁC PHÒNG TẠI ĐÂY" if _here_rooms else "HÀNH ĐỘNG TẠI ĐÂY") font "fonts/Merriweather-Bold.ttf" size 13 kerning 1 color "#93c5fd" substitute False
                else:
                    text "TRONG PHÒNG" font "fonts/Merriweather-Bold.ttf" size 13 kerning 1 color "#93c5fd" substitute False

                add Solid("#94a3b828") xsize 308 ysize 1

                $ _bot_vp_h = 236 if roam_target is not None else 284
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
                                $ _is_nav_gate = bool(_nav and _nav["highlight_room"] == "PGATE")
                                textbutton ("★ Kiểm tra Cổng Chính" if _is_nav_gate else "Kiểm tra Cổng Chính"):
                                    style ("hud_btn_success" if (phase == "horror" and gate_unlocked and not _is_nav_gate) else "hud_btn_pill")
                                    substitute False
                                    action Return(("gate", None))
                                    padding (12, 8)
                                    xfill True
                                    idle_background (Frame("gui/custom/btn_nav_selected.png", Borders(12, 10, 12, 10)) if _is_nav_gate else None)
                                    hover_background (Frame("gui/custom/btn_nav_hover.png", Borders(12, 10, 12, 10)) if _is_nav_gate else None)
                                    text_size 15
                                    text_bold _is_nav_gate
                                    text_color ("#7dd3fc" if _is_nav_gate else None)

                            for rid in _here_rooms:
                                $ rmeta = ROOMS[rid]
                                $ rst = get_room_access_state(rid)
                                $ rsubj = ROOM_TO_SUBJECT.get(rid)
                                $ _is_nav_room = bool(_nav and _nav["highlight_room"] == rid)
                                $ _r_prefix = "★ " if _is_nav_room else ""
                                if rst == "curse":
                                    textbutton "{}Giải Lời Nguyền ({}): {}".format(_r_prefix, rid, SUBJECT_META[rsubj]["name"]):
                                        style "hud_btn_danger"
                                        substitute False
                                        action Return(("curse", (rsubj, rid)))
                                        padding (12, 8)
                                        xfill True
                                        idle_background (Frame("gui/custom/btn_nav_selected.png", Borders(12, 10, 12, 10)) if _is_nav_room else None)
                                        hover_background (Frame("gui/custom/btn_nav_hover.png", Borders(12, 10, 12, 10)) if _is_nav_room else None)
                                        text_size 15
                                        text_bold _is_nav_room
                                        text_color ("#7dd3fc" if _is_nav_room else None)
                                elif rst in ("unlocked", "door_only"):
                                    $ _door_tag = " [Xem cửa]" if rst == "door_only" else ""
                                    textbutton "{}Vào {}: {}{}".format(_r_prefix, rid, rmeta["name"], _door_tag):
                                        style "hud_btn_pill"
                                        substitute False
                                        action Return(("enter_room", rid))
                                        padding (12, 8)
                                        xfill True
                                        idle_background (Frame("gui/custom/btn_nav_selected.png", Borders(12, 10, 12, 10)) if _is_nav_room else None)
                                        hover_background (Frame("gui/custom/btn_nav_hover.png", Borders(12, 10, 12, 10)) if _is_nav_room else None)
                                        text_size 15
                                        text_bold _is_nav_room
                                        text_color ("#7dd3fc" if _is_nav_room else "#dcfce7")
                                elif rst == "locked_no_interior":
                                    textbutton "{}{}: {} [Cửa đóng]".format(_r_prefix, rid, rmeta["name"]):
                                        style "hud_btn_pill"
                                        substitute False
                                        action Return(("no_interior_msg", rid))
                                        padding (12, 8)
                                        xfill True
                                        idle_background (Frame("gui/custom/btn_nav_selected.png", Borders(12, 10, 12, 10)) if _is_nav_room else None)
                                        hover_background (Frame("gui/custom/btn_nav_hover.png", Borders(12, 10, 12, 10)) if _is_nav_room else None)
                                        text_size 15
                                        text_bold _is_nav_room
                                        text_color ("#7dd3fc" if _is_nav_room else "#94a3b8")
                                        text_hover_color "#cbd5e1"
                                else:
                                    textbutton "{}{}: {} [Khóa]".format(_r_prefix, rid, rmeta["name"]):
                                        style "hud_btn_pill"
                                        substitute False
                                        action Return(("locked_msg", rid))
                                        padding (12, 8)
                                        xfill True
                                        idle_background (Frame("gui/custom/btn_nav_selected.png", Borders(12, 10, 12, 10)) if _is_nav_room else None)
                                        hover_background (Frame("gui/custom/btn_nav_hover.png", Borders(12, 10, 12, 10)) if _is_nav_room else None)
                                        text_size 15
                                        text_bold _is_nav_room
                                        text_color ("#7dd3fc" if _is_nav_room else "#64748b")
                                        text_hover_color "#94a3b8"
                        else:
                            if loc_id == "R57":
                                textbutton "Đổi góc nhìn ({})".format("Góc 1" if stem_view == "R57_1" else "Góc 2 — Cây thông"):
                                    style "hud_btn_pill"
                                    substitute False
                                    action Return(("toggle_stem", None))
                                    padding (12, 8)
                                    xfill True
                                    text_size 15

                            if loc_id == "R54":
                                textbutton "Kiểm tra Cổng Phụ":
                                    style "hud_btn_pill"
                                    action Return(("loot", loc_id))
                                    padding (12, 8)
                                    xfill True
                                    text_size 15
                            elif loc_id in LOOTABLE_ROOMS and loc_id not in looted_spots:
                                textbutton "Lục tìm vật phẩm (+5 phút)":
                                    style "hud_btn_pill"
                                    action Return(("loot", loc_id))
                                    padding (12, 8)
                                    xfill True
                                    text_size 15
                            elif loc_id in looted_spots:
                                frame:
                                    style "hud_card_active"
                                    padding (12, 10)
                                    xfill True
                                    text "Bạn đã kiểm tra kỹ phòng này rồi." size 14 color "#7ad3a4" xalign 0.5 text_align 0.5 substitute False
                            else:
                                frame:
                                    style "hud_card_locked"
                                    padding (12, 10)
                                    xfill True
                                    text "Trong phòng chỉ có bàn ghế trống, không có gì đặc biệt." size 14 color "#9aa6b5" xalign 0.5 text_align 0.5 substitute False

                if roam_target is not None:
                    textbutton "Về Phòng STEM":
                        style "hud_btn_success"
                        action Return(("end_roam", None))
                        xfill True
                        padding (12, 8)
                        text_size 16
