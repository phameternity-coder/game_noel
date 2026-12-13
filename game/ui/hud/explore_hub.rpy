## Room/corridor exploration hub screen

screen room_explore_hub(loc_id, roam_target=None):
    zorder 20
    on "show" action If(nav_target == loc_id, SetVariable("nav_target", None))
    if (game_minutes >= 825 or pending_ending is not None or (roam_target is not None and game_minutes >= roam_target)) and not renpy.get_screen("breathe_dialog_screen") and not renpy.get_screen("inventory_screen") and not renpy.get_screen("phone_screen"):
        timer 0.01 action Return(("check_state", None))

    $ is_place = loc_id in PLACES
    $ ldata = PLACES[loc_id] if is_place else ROOMS[loc_id]
    $ _here_rooms = ldata.get("rooms", []) if is_place else []
    $ _show_bottom = (not is_place) or bool(_here_rooms) or (loc_id in ("PGATE", "PT4", "PC3", "PB3")) or (roam_target is not None)
    $ _is_horror = (phase == "horror")
    $ _hub_bg = ui_panel_bg(phase, persistent.reduce_motion)
    $ _nav = get_nav_guidance(loc_id, nav_target) if nav_target else None

    ## Khung trên bên phải: Di chuyển giữa các điểm P hoặc bước ra khỏi phòng R
    frame:
        style ("hud_panel_horror" if _is_horror else "hud_panel")
        background Frame(_hub_bg, Borders(28, 28, 28, 28))
        xpos 1488
        ypos 142
        xsize 410
        ysize 390
        padding (18, 14)

        vbox:
            spacing 7
            xfill True
            yfill True

            text "{} ({})".format(ldata["name"], loc_id) font FONT_DISPLAY_FALLBACK size 23 color ("#ff6b78" if _is_horror else "#f2c96b") substitute False

            if _is_horror:
                frame:
                    style "hud_card_horror"
                    padding (10, 5)
                    xfill True
                    text "{}: [{}][{}][{}][{}]  ·  {}: {}/8".format(__("Mã cổng"), gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3], __("Phụ"), count_electives_solved()) font FONT_MONO_BOLD size 13 color "#ffe49e" xalign 0.5 substitute False

            if is_place:
                hbox:
                    xfill True
                    text _("DI CHUYỂN (+1p, -1% Độ no)") font FONT_MONO_BOLD size 15 color "#a8b2bd" yalign 0.5
                    if len(ldata["connections"]) > 4:
                        text _("↓ Cuộn thêm") font FONT_MONO_BOLD size 14 color "#f2c96b" xalign 1.0 yalign 0.5
            else:
                hbox:
                    xfill True
                    text _("LỐI RA NGOÀI (0 phút)") font FONT_MONO_BOLD size 15 color "#a8b2bd" yalign 0.5
                    if len(ldata.get("exits", [])) > 4:
                        text _("↓ Cuộn thêm") font FONT_MONO_BOLD size 14 color "#f2c96b" xalign 1.0 yalign 0.5

            add Solid("#f4efe624") xsize 374 ysize 1

            if is_place:
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 12
                    yfill True
                    xfill True
                    vbox:
                        spacing 8
                        xfill True
                        for nid in ldata["connections"]:
                            $ ndata = PLACES[nid]
                            $ _has_curse_here = any(get_room_access_state(rr) == "curse" for rr in ndata.get("rooms", []))
                            $ _is_nav_next = bool(_nav and _nav["next_place"] == nid)
                            $ _tag = " [!]" if _has_curse_here else ""
                            $ _nav_prefix = "★ " if _is_nav_next else "→ "
                            textbutton "{}{}: {}{}".format(_nav_prefix, nid, ndata["name"], _tag):
                                style ("hud_btn_nav_target" if _is_nav_next else ("hud_btn_danger" if _has_curse_here else "hud_btn_pill"))
                                substitute False
                                action Return(("move_place", nid))
                                padding (14, 11)
                                yminimum 48
                                xfill True
                                text_size 23
            else:
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 12
                    yfill True
                    xfill True
                    vbox:
                        spacing 8
                        xfill True
                        $ _exits = ldata.get("exits", [])
                        for eid in _exits:
                            $ edata = PLACES[eid]
                            $ _is_nav_exit = bool(_nav and _nav["next_exit"] == eid)
                            $ _exit_prefix = __("★ ← Ra: ") if _is_nav_exit else __("← Ra: ")
                            textbutton "{}{} ({})".format(_exit_prefix, edata["name"], eid):
                                style ("hud_btn_nav_target" if _is_nav_exit else "hud_btn_pill")
                                substitute False
                                action Return(("exit_room", eid))
                                padding (14, 11)
                                yminimum 48
                                xfill True
                                text_size 23

    ## Khung dưới bên phải: Vào phòng R / Hành động tại chỗ
    if _show_bottom:
        frame:
            style ("hud_panel_horror" if _is_horror else "hud_panel")
            background Frame(_hub_bg, Borders(28, 28, 28, 28))
            xpos 1488
            ypos 544
            xsize 410
            ysize 396
            padding (18, 14)

            fixed:
                xfill True
                yfill True

                vbox:
                    spacing 7
                    xfill True

                    if is_place:
                        text (__("CÁC PHÒNG TẠI ĐÂY") if _here_rooms else __("HÀNH ĐỘNG TẠI ĐÂY")) font FONT_MONO_BOLD size 15 kerning 1 color "#a8b2bd" substitute False
                    else:
                        text _("TRONG PHÒNG") font FONT_MONO_BOLD size 15 kerning 1 color "#a8b2bd"

                    add Solid("#f4efe624") xsize 374 ysize 1

                    viewport:
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        vscrollbar_unscrollable "hide"
                        vscrollbar_xsize 12
                        ysize (256 if roam_target is not None else 320)
                        xfill True

                        vbox:
                            spacing 8
                            xfill True

                            if is_place:
                                if loc_id == "PGATE":
                                    $ _is_nav_gate = bool(_nav and _nav["highlight_room"] == "PGATE")
                                    textbutton (__("★ Kiểm tra Cổng Chính") if _is_nav_gate else __("Kiểm tra Cổng Chính")):
                                        style ("hud_btn_nav_target" if _is_nav_gate else ("hud_btn_success" if (phase == "horror" and gate_unlocked) else "hud_btn_pill"))
                                        substitute False
                                        action Return(("gate", None))
                                        padding (14, 11)
                                        yminimum 48
                                        xfill True
                                        text_size 23

                                $ _place_mg_map = {"PT4": ("simon_pt4", _("Tủ điện Ma trận (TB-Khó)")), "PC3": ("lockpick_pc3", _("Phá khóa Tủ đồ (Khó)")), "PB3": ("stealth_pb3", _("Vượt bóng tối Dãy B (Rất Khó)"))}
                                if loc_id in _place_mg_map:
                                    $ _mg_id, _mg_lbl = _place_mg_map[loc_id]
                                    $ _mg_done = _mg_id in getattr(store, "minigames_cleared", set())
                                    textbutton (("✓ " + _mg_lbl) if _mg_done else _mg_lbl):
                                        style ("hud_btn_success" if _mg_done else "hud_btn_pill")
                                        substitute False
                                        action Return(("region_mg", _mg_id))
                                        padding (14, 11)
                                        yminimum 48
                                        xfill True
                                        text_size 22

                                for rid in _here_rooms:
                                    $ rmeta = ROOMS[rid]
                                    $ rst = get_room_access_state(rid)
                                    $ rsubj = ROOM_TO_SUBJECT.get(rid)
                                    $ _is_nav_room = bool(_nav and _nav["highlight_room"] == rid)
                                    $ _r_prefix = "★ " if _is_nav_room else ""
                                    if rst == "curse":
                                        $ _is_mand_c = rsubj in MANDATORY_SUBJECTS
                                        $ _c_lbl = "★ {} ({}): {}".format(__("Môn chính"), rid, __(SUBJECT_META[rsubj]["name"])) if _is_mand_c else "{} ({}): {}".format(__("Giải Lời Nguyền"), rid, __(SUBJECT_META[rsubj]["name"]))
                                        textbutton _c_lbl:
                                            style ("hud_btn_nav_target" if _is_nav_room else "hud_btn_danger")
                                            substitute False
                                            action Return(("curse", (rsubj, rid)))
                                            padding (14, 11)
                                            yminimum 48
                                            xfill True
                                            text_size 23
                                            if _is_mand_c and not _is_nav_room:
                                                text_color "#ffe49e"
                                    elif rst in ("unlocked", "door_only"):
                                        $ _door_tag = __(" [Xem cửa]") if rst == "door_only" else ""
                                        textbutton "{}{} {}: {}{}".format(_r_prefix, __("Vào"), rid, rmeta["name"], _door_tag):
                                            style ("hud_btn_nav_target" if _is_nav_room else "hud_btn_pill")
                                            substitute False
                                            action Return(("enter_room", rid))
                                            padding (14, 11)
                                            yminimum 48
                                            xfill True
                                            text_size 23
                                            text_color ("#7dd3fc" if _is_nav_room else "#dcfce7")
                                    elif rst == "locked_no_interior":
                                        textbutton "{}{}: {} [{}]".format(_r_prefix, rid, rmeta["name"], __("Cửa đóng")):
                                            style ("hud_btn_nav_target" if _is_nav_room else "hud_btn_pill")
                                            substitute False
                                            action Return(("no_interior_msg", rid))
                                            padding (14, 11)
                                            yminimum 48
                                            xfill True
                                            text_size 23
                                            text_color ("#7dd3fc" if _is_nav_room else "#94a3b8")
                                            text_hover_color "#cbd5e1"
                                    else:
                                        textbutton "{}{}: {} [{}]".format(_r_prefix, rid, rmeta["name"], __("Khóa")):
                                            style ("hud_btn_nav_target" if _is_nav_room else "hud_btn_pill")
                                            substitute False
                                            action Return(("locked_msg", rid))
                                            padding (14, 11)
                                            yminimum 48
                                            xfill True
                                            text_size 23
                                            text_color ("#7dd3fc" if _is_nav_room else "#64748b")
                                            text_hover_color "#94a3b8"
                            else:
                                if loc_id == "R57":
                                    textbutton "{} ({})".format(__("Đổi góc nhìn"), __("Góc 1") if stem_view == "R57_1" else __("Góc 2 - Cây thông")):
                                        style "hud_btn_pill"
                                        substitute False
                                        action Return(("toggle_stem", None))
                                        padding (14, 11)
                                        yminimum 48
                                        xfill True
                                        text_size 23

                                if loc_id == "R37":
                                    $ _mg_done_r37 = "circuit_r37" in getattr(store, "minigames_cleared", set())
                                    $ _r37_lbl = _("Ghép mạch đèn (Trung bình)")
                                    textbutton (("✓ " + _r37_lbl) if _mg_done_r37 else _r37_lbl):
                                        style ("hud_btn_success" if _mg_done_r37 else "hud_btn_pill")
                                        substitute False
                                        action Return(("region_mg", "circuit_r37"))
                                        padding (14, 11)
                                        yminimum 48
                                        xfill True
                                        text_size 22

                                if loc_id == "R54":
                                    textbutton _("Kiểm tra Cổng Phụ"):
                                        style "hud_btn_pill"
                                        action Return(("loot", loc_id))
                                        padding (14, 11)
                                        yminimum 48
                                        xfill True
                                        text_size 23
                                elif loc_id in LOOTABLE_ROOMS and loc_id not in looted_spots:
                                    textbutton _("Lục tìm vật phẩm (+5 phút)"):
                                        style "hud_btn_pill"
                                        action Return(("loot", loc_id))
                                        padding (14, 11)
                                        yminimum 48
                                        xfill True
                                        text_size 23
                                elif loc_id in looted_spots:
                                    frame:
                                        style "hud_card_active"
                                        padding (14, 12)
                                        xfill True
                                        text _("Bạn đã kiểm tra kỹ phòng này rồi.") font FONT_HAND_FALLBACK size 21 color "#86efac" xalign 0.5 text_align 0.5
                                else:
                                    frame:
                                        style "hud_card_locked"
                                        padding (14, 12)
                                        xfill True
                                        text _("Trong phòng chỉ có bàn ghế trống, không có gì đặc biệt.") font FONT_HAND_FALLBACK size 21 color "#a8b2bd" xalign 0.5 text_align 0.5

                if roam_target is not None:
                    textbutton _("Về Phòng STEM"):
                        style "hud_btn_success"
                        action Return(("end_roam", None))
                        xfill True
                        yalign 1.0
                        padding (14, 11)
                        yminimum 48
                        text_size 24
