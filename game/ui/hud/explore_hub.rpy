## Room/corridor exploration hub screen

screen room_explore_hub(loc_id, roam_target=None):
    zorder 20
    on "show" action If(nav_target == loc_id, SetVariable("nav_target", None))
    if (game_minutes >= 825 or pending_ending is not None or (roam_target is not None and game_minutes >= roam_target)) and not renpy.get_screen("breathe_dialog_screen") and not renpy.get_screen("inventory_screen") and not renpy.get_screen("mystery_bear_use_screen") and not renpy.get_screen("phone_screen"):
        timer 0.01 action Return(("check_state", None))

    $ is_place = loc_id in PLACES
    $ ldata = PLACES[loc_id] if is_place else ROOMS[loc_id]
    $ _here_rooms = ldata.get("rooms", []) if is_place else []
    $ _show_bottom = (not is_place) or bool(_here_rooms) or (loc_id == "PGATE") or (roam_target is not None)
    $ _is_phone_hub = ux_is_phone_ui()
    $ _hub_w = 516 if _is_phone_hub else 410
    $ _hub_x = 1382 if _is_phone_hub else 1488
    $ _hub_top_y = 122 if _is_phone_hub else 142
    $ _top_h = (412 if _show_bottom else 840) if _is_phone_hub else (390 if _show_bottom else 798)
    $ _hub_bot_h = 418 if _is_phone_hub else 396
    $ _hub_btn_sz = 30 if _is_phone_hub else 23
    $ _hub_btn_min_h = 64 if _is_phone_hub else 48
    $ _hub_btn_pad = (16, 12) if _is_phone_hub else (14, 11)
    $ _hub_hdr_sz = 21 if _is_phone_hub else 15
    $ _is_horror = (phase == "horror")
    $ _hub_bg = ui_panel_bg(phase, persistent.reduce_motion)
    $ _nav = get_nav_guidance(loc_id, nav_target) if nav_target else None

    ## Khung trên bên phải: Di chuyển giữa các điểm P hoặc bước ra khỏi phòng R
    frame:
        style ("hud_panel_horror" if _is_horror else "hud_panel")
        background Frame(_hub_bg, Borders(28, 28, 28, 28))
        xpos _hub_x
        ypos _hub_top_y
        xsize _hub_w
        ysize _top_h
        padding (18, 14)

        vbox:
            spacing 7
            xfill True
            yfill True

            text "{}".format(ldata["name"]) font FONT_DISPLAY_FALLBACK size (30 if _is_phone_hub else 23) color ("#ff6b78" if _is_horror else "#f2c96b") substitute False

            if _is_horror:
                frame:
                    style "hud_card_horror"
                    padding ((12, 6) if _is_phone_hub else (10, 5))
                    xfill True
                    text "{}: [{}][{}][{}][{}]  ·  {}: {}/8".format(__("Mã cổng"), gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3], __("Phụ"), count_electives_solved()) font FONT_MONO_BOLD size (17 if _is_phone_hub else 13) color "#ffe49e" xalign 0.5 substitute False

            if is_place:
                hbox:
                    xfill True
                    text _("DI CHUYỂN") font FONT_MONO_BOLD size _hub_hdr_sz color "#a8b2bd" yalign 0.5
                    if len(ldata["connections"]) > (4 if _show_bottom else 10):
                        text _("↓ Cuộn thêm") font FONT_MONO_BOLD size (17 if _is_phone_hub else 14) color "#f2c96b" xalign 1.0 yalign 0.5
            else:
                hbox:
                    xfill True
                    text _("LỐI RA NGOÀI (0 phút)") font FONT_MONO_BOLD size _hub_hdr_sz color "#a8b2bd" yalign 0.5
                    if len(ldata.get("exits", [])) > 4:
                        text _("↓ Cuộn thêm") font FONT_MONO_BOLD size (17 if _is_phone_hub else 14) color "#f2c96b" xalign 1.0 yalign 0.5

            add Solid("#f4efe624") xsize (_hub_w - 36) ysize 1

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
                            textbutton "{}{}{}".format(_nav_prefix, ndata["name"], _tag):
                                style ("hud_btn_nav_target" if _is_nav_next else ("hud_btn_danger" if _has_curse_here else "hud_btn_pill"))
                                substitute False
                                action Return(("move_place", nid))
                                padding _hub_btn_pad
                                yminimum _hub_btn_min_h
                                xfill True
                                text_size _hub_btn_sz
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
                            textbutton "{}{}".format(_exit_prefix, edata["name"]):
                                style ("hud_btn_nav_target" if _is_nav_exit else "hud_btn_pill")
                                substitute False
                                action Return(("exit_room", eid))
                                padding _hub_btn_pad
                                yminimum _hub_btn_min_h
                                xfill True
                                text_size _hub_btn_sz

    ## Khung dưới bên phải: Vào phòng R / Hành động tại chỗ
    if _show_bottom:
        frame:
            style ("hud_panel_horror" if _is_horror else "hud_panel")
            background Frame(_hub_bg, Borders(28, 28, 28, 28))
            xpos _hub_x
            ypos 544
            xsize _hub_w
            ysize _hub_bot_h
            padding (18, 14)

            fixed:
                xfill True
                yfill True

                vbox:
                    spacing 7
                    xfill True

                    if is_place:
                        text (__("CÁC PHÒNG TẠI ĐÂY") if _here_rooms else __("HÀNH ĐỘNG TẠI ĐÂY")) font FONT_MONO_BOLD size _hub_hdr_sz kerning 1 color "#a8b2bd" substitute False
                    else:
                        text _("TRONG PHÒNG") font FONT_MONO_BOLD size _hub_hdr_sz kerning 1 color "#a8b2bd"

                    add Solid("#f4efe624") xsize (_hub_w - 36) ysize 1

                    viewport:
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        vscrollbar_unscrollable "hide"
                        vscrollbar_xsize 12
                        ysize ((272 if roam_target is not None else 342) if _is_phone_hub else (256 if roam_target is not None else 320))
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
                                        padding _hub_btn_pad
                                        yminimum _hub_btn_min_h
                                        xfill True
                                        text_size _hub_btn_sz

                                for rid in _here_rooms:
                                    $ rmeta = ROOMS[rid]
                                    $ rst = get_room_access_state(rid)
                                    $ rsubj = ROOM_TO_SUBJECT.get(rid)
                                    $ _is_nav_room = bool(_nav and _nav["highlight_room"] == rid)
                                    $ _r_prefix = "★ " if _is_nav_room else ""
                                    if rst == "curse":
                                        $ _is_mand_c = rsubj in MANDATORY_SUBJECTS
                                        $ _c_lbl = "★ {}: {}".format(__("Môn chính"), __(SUBJECT_META[rsubj]["name"])) if _is_mand_c else "{}: {}".format(__("Giải Lời Nguyền"), __(SUBJECT_META[rsubj]["name"]))
                                        textbutton _c_lbl:
                                            style ("hud_btn_nav_target" if _is_nav_room else "hud_btn_danger")
                                            substitute False
                                            action Return(("curse", (rsubj, rid)))
                                            padding _hub_btn_pad
                                            yminimum _hub_btn_min_h
                                            xfill True
                                            text_size _hub_btn_sz
                                            if _is_mand_c and not _is_nav_room:
                                                text_color "#ffe49e"
                                    elif rst in ("unlocked", "door_only"):
                                        $ _door_tag = __(" [Xem cửa]") if rst == "door_only" else ""
                                        textbutton "{}{} {}{}".format(_r_prefix, __("Vào"), rmeta["name"], _door_tag):
                                            style ("hud_btn_nav_target" if _is_nav_room else "hud_btn_pill")
                                            substitute False
                                            action Return(("enter_room", rid))
                                            padding _hub_btn_pad
                                            yminimum _hub_btn_min_h
                                            xfill True
                                            text_size _hub_btn_sz
                                            text_color ("#7dd3fc" if _is_nav_room else "#dcfce7")
                                    elif rst == "locked_no_interior":
                                        textbutton "{}{} [{}]".format(_r_prefix, rmeta["name"], __("Cửa đóng")):
                                            style ("hud_btn_nav_target" if _is_nav_room else "hud_btn_pill")
                                            substitute False
                                            action Return(("no_interior_msg", rid))
                                            padding _hub_btn_pad
                                            yminimum _hub_btn_min_h
                                            xfill True
                                            text_size _hub_btn_sz
                                            text_color ("#7dd3fc" if _is_nav_room else "#94a3b8")
                                            text_hover_color "#cbd5e1"
                                    else:
                                        if rid == "R38" and phase == "horror":
                                            textbutton "{}{} [{}]".format(_r_prefix, rmeta["name"], __("Phá khóa")):
                                                style ("hud_btn_nav_target" if _is_nav_room else "hud_btn_danger")
                                                substitute False
                                                action Return(("lockpick_r38", rid))
                                                padding _hub_btn_pad
                                                yminimum _hub_btn_min_h
                                                xfill True
                                                text_size _hub_btn_sz
                                        else:
                                            textbutton "{}{} [{}]".format(_r_prefix, rmeta["name"], __("Khóa")):
                                                style ("hud_btn_nav_target" if _is_nav_room else "hud_btn_pill")
                                                substitute False
                                                action Return(("locked_msg", rid))
                                                padding _hub_btn_pad
                                                yminimum _hub_btn_min_h
                                                xfill True
                                                text_size _hub_btn_sz
                                                text_color ("#7dd3fc" if _is_nav_room else "#64748b")
                                                text_hover_color "#94a3b8"
                            else:
                                if loc_id == "R57":
                                    textbutton "{} ({})".format(__("Đổi góc nhìn"), __("Góc 1") if stem_view == "R57_1" else __("Góc 2 - Cây thông")):
                                        style "hud_btn_pill"
                                        substitute False
                                        action Return(("toggle_stem", None))
                                        padding _hub_btn_pad
                                        yminimum _hub_btn_min_h
                                        xfill True
                                        text_size _hub_btn_sz

                                if loc_id == "R54":
                                    textbutton _("Kiểm tra Cổng Phụ"):
                                        style "hud_btn_pill"
                                        action Return(("loot", loc_id))
                                        padding _hub_btn_pad
                                        yminimum _hub_btn_min_h
                                        xfill True
                                        text_size _hub_btn_sz
                                elif loc_id in LOOTABLE_ROOMS and loc_id not in looted_spots:
                                    textbutton _("Lục tìm vật phẩm (+5 phút)"):
                                        style "hud_btn_pill"
                                        action Return(("loot", loc_id))
                                        padding _hub_btn_pad
                                        yminimum _hub_btn_min_h
                                        xfill True
                                        text_size _hub_btn_sz
                                elif loc_id in looted_spots:
                                    frame:
                                        style "hud_card_active"
                                        padding (14, 12)
                                        xfill True
                                        text _("Bạn đã kiểm tra kỹ phòng này rồi.") font FONT_HAND_FALLBACK size (24 if _is_phone_hub else 21) color "#86efac" xalign 0.5 text_align 0.5
                                else:
                                    frame:
                                        style "hud_card_locked"
                                        padding (14, 12)
                                        xfill True
                                        text _("Trong phòng chỉ có bàn ghế trống, không có gì đặc biệt.") font FONT_HAND_FALLBACK size (24 if _is_phone_hub else 21) color "#a8b2bd" xalign 0.5 text_align 0.5

                if roam_target is not None:
                    textbutton _("Về Phòng STEM"):
                        style "hud_btn_success"
                        action Return(("end_roam", None))
                        xfill True
                        yalign 1.0
                        padding _hub_btn_pad
                        yminimum _hub_btn_min_h
                        text_size (27 if _is_phone_hub else 24)
