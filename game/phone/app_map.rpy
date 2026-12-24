## Ứng dụng Map (xoay ngang trong điện thoại) & Widget Ghim Map (Editorial Winter Noir)

init python:
    def get_map_dot_style(room_id):
        """Trả về (color, hover_color, size, label_char) theo pha game và manh mối."""
        rst = get_room_map_status(room_id)
        if rst == "main_curse":
            return ("#9333ea", "#c084fc", 26, "★")
        if rst == "known_curse":
            return ("#f59e0b", "#fde047", 24, "!")
        if rst == "unlocked":
            return ("#22c55e", "#86efac", 20, "")
        return ("#64748b", "#94a3b8", 17, "")


screen phone_app_map(inspected_id=None, map_top_tip=None):
    $ _insp = inspected_id if inspected_id else (nav_target if (nav_target and (nav_target in ROOMS or nav_target == "PGATE")) else (current_room if current_room in ROOMS else "R57"))

    $ _is_horror = (phase == "horror")
    $ _is_phone_map = ux_is_phone_ui()
    $ _nav_info = get_nav_guidance(current_room, nav_target) if nav_target else None
    $ _path_dots = compute_path_dots(_nav_info["path"], 1200, 704, target_id=nav_target, step_px=18) if (_nav_info and _nav_info["path"]) else []
    $ _c_idle = "gui/custom/btn_tool_horror_idle.png" if _is_horror else "gui/custom/btn_tool_idle.png"
    $ _c_hover = "gui/custom/btn_tool_horror_hover.png" if _is_horror else "gui/custom/btn_tool_hover.png"

    vbox:
        spacing 10
        xfill True

        $ _is_map_touch = renpy.variant("touch") or ux_is_mobile_or_tablet()
        ## Thanh trên cùng của app Map xoay ngang
        hbox:
            xfill True
            ysize (48 if _is_map_touch else 44)

            hbox:
                spacing 10
                yalign 0.5
                add "gui/custom/map_compass.png" yalign 0.5
                text "{}".format(format_game_time()) font FONT_MONO_BOLD size 16 color "#a8b2bd" yalign 0.5 substitute False
                text _("BẢN ĐỒ TRƯỜNG QUỐC HỌC") font FONT_DISPLAY_FALLBACK size 24 color ("#ff6b78" if _is_horror else "#f2c96b") yalign 0.5

            hbox:
                xalign 1.0
                yalign 0.5
                spacing 10

                if map_top_tip and not _is_map_touch:
                    $ _tip_labels = {
                        "pin": (__("Bỏ ghim bản đồ") if map_pinned else __("Ghim bản đồ lên màn hình")),
                        "home": __("Màn hình chính điện thoại"),
                        "close": __("Đóng điện thoại (Esc)"),
                    }
                    frame:
                        background Frame("gui/custom/card_surface.png", Borders(14, 10, 14, 10))
                        yalign 0.5
                        padding (12, 6)
                        text _tip_labels.get(map_top_tip, "") font FONT_MONO_FALLBACK size 14 color "#ffe49e" substitute False

                ## Nút Ghim bản đồ có chữ rõ ràng
                button:
                    style ("hud_btn_success" if map_pinned else "hud_btn_pill")
                    alt _("Ghim bản đồ")
                    ysize (48 if _is_map_touch else 42)
                    padding (14, 6)
                    yalign 0.5
                    action ToggleVariable("map_pinned")
                    hovered SetScreenVariable("map_top_tip", "pin")
                    unhovered SetScreenVariable("map_top_tip", None)
                    hbox:
                        spacing 6
                        yalign 0.5
                        add Transform("gui/custom/icon_pin.png", xysize=(20, 20)) yalign 0.5
                        text (__("Đã ghim") if map_pinned else __("Ghim")) font FONT_HAND_FALLBACK size 18 color "#f7f4ee" yalign 0.5 substitute False

                ## Nút về Trang chủ điện thoại (chỉ hiện trước 0h; sau 0h điện thoại khóa vào Bản đồ)
                if not _is_horror:
                    button:
                        style "hud_btn_pill"
                        alt _("Về trang chủ điện thoại")
                        ysize (48 if _is_map_touch else 42)
                        padding (14, 6)
                        yalign 0.5
                        action SetVariable("phone_open_app", "home")
                        hovered SetScreenVariable("map_top_tip", "home")
                        unhovered SetScreenVariable("map_top_tip", None)
                        hbox:
                            spacing 6
                            yalign 0.5
                            add Transform("gui/custom/nav_icon_home.png", xysize=(18, 18)) yalign 0.5
                            text _("Trang chủ") font FONT_HAND_FALLBACK size 18 color "#f7f4ee" yalign 0.5

                ## Nút Đóng điện thoại
                button:
                    style "hud_btn_danger"
                    alt _("Đóng điện thoại")
                    ysize (48 if _is_map_touch else 42)
                    padding (14, 6)
                    yalign 0.5
                    action Hide("phone_screen")
                    hovered SetScreenVariable("map_top_tip", "close")
                    unhovered SetScreenVariable("map_top_tip", None)
                    hbox:
                        spacing 6
                        yalign 0.5
                        add Transform("gui/custom/nav_icon_close.png", xysize=(18, 18)) yalign 0.5
                        text _("Đóng") font FONT_HAND_FALLBACK size 18 color "#ffcbd1" yalign 0.5

        ## Phần thân: Khung bản đồ 1200x704 bên trái + Chú thích & Dẫn đường bên phải
        hbox:
            spacing 16

            frame:
                background "#090e16"
                padding (2, 2)
                yalign 0.5

                fixed:
                    xsize 1200
                    ysize 704

                    add Transform("images/ui/school_map.webp", size=(1200, 704))

                    ## Lộ trình dẫn đường ngắn nhất bằng các chấm xanh dương
                    for dx, dy in _path_dots:
                        add Solid("#38bdf8", xysize=(8, 8)) xpos dx ypos dy xanchor 0.5 yanchor 0.5

                    ## Nút Cổng Chính (PGATE): rê chuột để xem chi tiết, bấm để bật/tắt dẫn đường
                    $ _touch_pad = 6 if _is_map_touch else 0
                    $ _gx, _gy = PLACES["PGATE"]["pos"]
                    $ _gate_sz = 32 + _touch_pad
                    if nav_target == "PGATE":
                        add Solid("#38bdf8", xysize=(_gate_sz + 10, _gate_sz + 10)) xpos int(_gx * 1200) ypos int(_gy * 704) xanchor 0.5 yanchor 0.5 at (ui_no_motion if persistent.reduce_motion else ui_map_pulse)
                    button:
                        xpos int(_gx * 1200)
                        ypos int(_gy * 704)
                        xanchor 0.5
                        yanchor 0.5
                        xysize (_gate_sz, _gate_sz)
                        padding (0, 0)
                        background ("#10b981" if (_is_horror and gate_unlocked) else "#38bdf8")
                        hover_background "#93c5fd"
                        hovered SetScreenVariable("inspected_id", "PGATE")
                        action (If(inspected_id != "PGATE", SetScreenVariable("inspected_id", "PGATE"), SetVariable("nav_target", None if (nav_target == "PGATE" or current_room == "PGATE") else "PGATE")) if _is_map_touch else [SetScreenVariable("inspected_id", "PGATE"), SetVariable("nav_target", None if (nav_target == "PGATE" or current_room == "PGATE") else "PGATE")])
                        text "C" size 18 color "#0f172a" bold True xalign 0.5 yalign 0.5 substitute False

                    ## Các phòng R01..R60: rê chuột vào là hiện thông tin, bấm chuột là dẫn đường ngay
                    for rid, rdata in ROOMS.items():
                        $ rx, ry = rdata["pos"]
                        $ rcol, rhov, rsize, rchar = get_map_dot_style(rid)
                        $ _btn_sz = rsize + 6 + _touch_pad
                        if rid == nav_target:
                            add Solid("#38bdf8", xysize=(_btn_sz + 8, _btn_sz + 8)) xpos int(rx * 1200) ypos int(ry * 704) xanchor 0.5 yanchor 0.5 at (ui_no_motion if persistent.reduce_motion else ui_map_pulse)
                        button:
                            xpos int(rx * 1200)
                            ypos int(ry * 704)
                            xanchor 0.5
                            yanchor 0.5
                            xysize (_btn_sz, _btn_sz)
                            padding (0, 0)
                            background rcol
                            hover_background rhov
                            hovered SetScreenVariable("inspected_id", rid)
                            action (If(inspected_id != rid, SetScreenVariable("inspected_id", rid), SetVariable("nav_target", None if (nav_target == rid or current_room == rid) else rid)) if _is_map_touch else [SetScreenVariable("inspected_id", rid), SetVariable("nav_target", None if (nav_target == rid or current_room == rid) else rid)])
                            if rchar:
                                text rchar size (19 if rchar == "★" else 20) color ("#ffffff" if rchar == "★" else "#111827") bold True xalign 0.5 yalign 0.5 substitute False

                    ## Ghim đỏ tại vị trí hiện tại của người chơi
                    $ _px, _py = get_loc_pos(current_room)
                    $ _pin_x = int(_px * 1200)
                    $ _pin_y = int(_py * 704)
                    add Solid("#38bdf866", xysize=(26, 26)) xpos _pin_x ypos _pin_y xanchor 0.5 yanchor 0.5
                    add Solid("#ffffff", xysize=(10, 10)) xpos _pin_x ypos _pin_y xanchor 0.5 yanchor 0.5
                    vbox:
                        spacing -4
                        xpos _pin_x
                        ypos _pin_y
                        xanchor 0.5
                        yanchor 1.0
                        frame:
                            background "#ef4444"
                            padding (8, 2)
                            xalign 0.5
                            text _("BẠN") size 14 color "#ffffff" bold True
                        text "▼" font "DejaVuSans.ttf" size 17 color "#ef4444" xalign 0.5 substitute False

            ## Bảng thông tin & chú thích bên phải (350 x 708, bố cục cố định không tràn khung)
            frame:
                style ("hud_card_horror" if _is_horror else "hud_card")
                xsize 350
                ysize 708
                padding (16, 14)

                vbox:
                    spacing 12
                    xfill True

                    ## Vị trí hiện tại & mã cổng (gọn 1 khối)
                    frame:
                        style ("hud_card_horror" if _is_horror else "hud_card_active")
                        padding (14, 10)
                        xfill True
                        vbox:
                            spacing 4
                            text _("VỊ TRÍ HIỆN TẠI") font FONT_MONO_BOLD size (17 if _is_phone_map else 14) color "#94a3b8"
                            text "{}".format(get_loc_name(current_room)) font FONT_DISPLAY_FALLBACK size (25 if _is_phone_map else 23) color "#ffe49e" substitute False
                            if _is_horror:
                                text "{}: [{}][{}][{}][{}]  ·  {}/4  ·  {}/8".format(__("Mã"), gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3], count_mandatory_solved(), count_electives_solved()) font FONT_MONO_BOLD size (17 if _is_phone_map else 15) color "#e6e1d6" substitute False

                    $ _is_gate_sel = (_insp == "PGATE")
                    $ _ir = PLACES["PGATE"] if _is_gate_sel else ROOMS.get(_insp, {})
                    $ _ist = "unlocked" if _is_gate_sel else get_room_access_state(_insp)
                    $ _isubj = None if _is_gate_sel else ROOM_TO_SUBJECT.get(_insp)
                    $ _ist_txt = __("Cổng ra trường") if _is_gate_sel else {
                        "curse": __("Có lời nguyền"),
                        "unlocked": __("Đã mở"),
                        "door_only": __("Ngoài cửa"),
                        "locked_forever": __("Luôn đóng"),
                        "locked_no_interior": __("Đã giải"),
                        "locked": __("Đang khóa"),
                    }.get(_ist, __("Đang khóa"))
                    $ _sel_nav = get_nav_guidance(current_room, _insp)

                    $ _accent_strip = "#c084fc" if (_isubj in MANDATORY_SUBJECTS and _ist == "curse") else ("#fde047" if _ist == "curse" else ("#86efac" if _ist in ("unlocked", "door_only") else "#64748b"))
                    frame:
                        style "hud_card"
                        padding (14, 14)
                        xfill True
                        ysize 340
                        hbox:
                            spacing 12
                            xfill True
                            yfill True
                            frame:
                                background _accent_strip
                                xsize 4
                                ysize 312
                                yalign 0.5
                                padding (0, 0)
                                null
                            fixed:
                                xfill True
                                yfill True
                                vbox:
                                    spacing 7
                                    xfill True
                                    text "{}".format(_ir.get("name", _insp)) font "fonts/Lora-Bold.ttf" size 22 color "#f3c969" substitute False
                                    text "{}  ·  {}".format(_ir.get("zone", ""), _ist_txt) font FONT_HAND_FALLBACK size 22 color _accent_strip substitute False
                                    if _isubj and _is_horror:
                                        $ _solved_tag = __(" · Đã giải") if _isubj in solved_subjects else (__(" · Đã biết") if _isubj in known_subjects else "")
                                        $ _main_tag = __(" [Chính]") if _isubj in MANDATORY_SUBJECTS else ""
                                        text "{}{}{}".format(__(SUBJECT_META[_isubj]["name"]), _solved_tag, _main_tag) font FONT_HAND_FALLBACK size 21 color "#8ecae6" substitute False

                                    if _sel_nav:
                                        if _sel_nav["reached"]:
                                            text _("Đang đứng tại đây") font FONT_HAND_FALLBACK size 22 color "#7ad3a4"
                                        elif _sel_nav["highlight_room"]:
                                            text _("Ngay trước cửa") font FONT_HAND_FALLBACK size 22 color "#7ad3a4"
                                        else:
                                            text "{} {}".format(__("Cách"), _sel_nav["steps"]) + " " + __("bước") font FONT_HAND_FALLBACK size 22 color "#38bdf8" bold True substitute False

                                if nav_target == _insp:
                                    textbutton _("✕ Hủy dẫn đường"):
                                        style "hud_btn_danger"
                                        action SetVariable("nav_target", None)
                                        xfill True
                                        yminimum 54
                                        yalign 1.0
                                        padding (12, 10)
                                        text_size 22
                                        text_xalign 0.5
                                elif _sel_nav and not _sel_nav["reached"]:
                                    textbutton _("★ Dẫn đường"):
                                        style "hud_btn_success"
                                        action SetVariable("nav_target", _insp)
                                        xfill True
                                        yminimum 54
                                        yalign 1.0
                                        padding (12, 10)
                                        text_size 22
                                        text_xalign 0.5

                    ## Chú thích chữ to rõ ràng, vừa khít phía dưới khung
                    frame:
                        style "hud_card"
                        padding (14, 14)
                        xfill True
                        ysize 176
                        vbox:
                            spacing 10
                            xfill True
                            text _("CHÚ THÍCH BẢN ĐỒ") font FONT_MONO_BOLD size (18 if _is_phone_map else 16) color "#cbd5e1"
                            grid 2 3:
                                xfill True
                                xspacing 12
                                yspacing 10
                                text _("● Bạn") font FONT_HAND_FALLBACK size 22 color "#ff8c99"
                                text (_("★ Chính") if _is_horror else _("■ Đã mở")) font FONT_HAND_FALLBACK size 22 color ("#d8b4fe" if _is_horror else "#86efac")
                                text (_("! Phụ") if _is_horror else _("■ Đang khóa")) font FONT_HAND_FALLBACK size 22 color ("#ffe49e" if _is_horror else "#a8b2bd")
                                text (_("■ Đã mở") if _is_horror else _("• Lộ trình")) font FONT_HAND_FALLBACK size 22 color ("#86efac" if _is_horror else "#38bdf8")
                                text (_("■ Đang khóa") if _is_horror else "") font FONT_HAND_FALLBACK size 22 color "#a8b2bd"
                                text (_("• Lộ trình") if _is_horror else "") font FONT_HAND_FALLBACK size 22 color "#38bdf8"


screen pinned_map_phone_widget(pin_hover_rid=None):
    $ _is_horror = (phase == "horror")
    $ _is_mini_touch = ux_is_phone_ui()
    $ _mini_x = ux_safe_inset_x()

    $ _pnav = get_nav_guidance(current_room, nav_target) if nav_target else None
    $ _pdots = compute_path_dots(_pnav["path"], 440, 258, target_id=nav_target, step_px=10) if (_pnav and _pnav["path"]) else []

    ## Điện thoại mini xoay ngang ghim dưới thanh Stress / Hunger (xóa thanh chữ trên để map to rõ hơn)
    frame:
        background Frame("gui/custom/phone_chassis.png", Borders(24, 24, 24, 24))
        xpos _mini_x
        ypos (126 if _is_mini_touch else 98)
        xsize 488
        ysize 292
        padding (12, 10)

        hbox:
            spacing 6
            yfill True

            ## Loa nhỏ bên trái khung điện thoại mini
            add Solid("#1e293b", xysize=(4, 40)) yalign 0.5

            frame:
                style ("hud_panel_horror" if _is_horror else "hud_panel")
                xsize 454
                ysize 272
                padding (6, 6)

                ## Bản đồ mini tương tác phủ tối đa màn hình điện thoại
                frame:
                    background "#090e16"
                    padding (1, 1)
                    xalign 0.5
                    yalign 0.5
                    fixed:
                        xsize 440
                        ysize 258

                        add Transform("images/ui/school_map.webp", size=(440, 258))

                        for dx, dy in _pdots:
                            add Solid("#38bdf8", xysize=(4, 4)) xpos dx ypos dy xanchor 0.5 yanchor 0.5

                        ## Nút Cổng Chính
                        $ _mini_touch_pad = 4 if _is_mini_touch else 0
                        $ _gx, _gy = PLACES["PGATE"]["pos"]
                        $ _mgate_sz = 14 + _mini_touch_pad
                        if nav_target == "PGATE":
                            add Solid("#38bdf8", xysize=(_mgate_sz + 5, _mgate_sz + 5)) xpos int(_gx * 440) ypos int(_gy * 258) xanchor 0.5 yanchor 0.5
                        button:
                            xpos int(_gx * 440)
                            ypos int(_gy * 258)
                            xanchor 0.5
                            yanchor 0.5
                            xysize (_mgate_sz, _mgate_sz)
                            padding (0, 0)
                            background "#38bdf8"
                            hover_background "#bae6fd"
                            hovered (None if _is_mini_touch else SetScreenVariable("pin_hover_rid", "PGATE"))
                            unhovered (None if _is_mini_touch else SetScreenVariable("pin_hover_rid", None))
                            action SetVariable("nav_target", None if (nav_target == "PGATE" or current_room == "PGATE") else "PGATE")

                        ## Các nút R trên mini map (bấm để chọn/hủy mục tiêu dẫn đường)
                        for rid, rdata in ROOMS.items():
                            $ rx, ry = rdata["pos"]
                            $ rcol, rhov, rsize, rchar = get_map_dot_style(rid)
                            $ _mini_sz = (15 if rchar else 12) + _mini_touch_pad
                            if rid == nav_target:
                                add Solid("#38bdf8", xysize=(_mini_sz + 5, _mini_sz + 5)) xpos int(rx * 440) ypos int(ry * 258) xanchor 0.5 yanchor 0.5
                            button:
                                xpos int(rx * 440)
                                ypos int(ry * 258)
                                xanchor 0.5
                                yanchor 0.5
                                xysize (_mini_sz, _mini_sz)
                                padding (0, 0)
                                background rcol
                                hover_background rhov
                                hovered (None if _is_mini_touch else SetScreenVariable("pin_hover_rid", rid))
                                unhovered (None if _is_mini_touch else SetScreenVariable("pin_hover_rid", None))
                                action SetVariable("nav_target", None if (nav_target == rid or current_room == rid) else rid)

                        ## Ghim đỏ vị trí người chơi
                        $ _px, _py = get_loc_pos(current_room)
                        add Solid("#ef4444", xysize=(12, 12)) xpos int(_px * 440) ypos int(_py * 258) xanchor 0.5 yanchor 0.5
                        add Solid("#ffffff", xysize=(5, 5)) xpos int(_px * 440) ypos int(_py * 258) xanchor 0.5 yanchor 0.5

    ## Cụm nút ngoài điện thoại (bên phải): Ẩn ở trên, Mở to ở dưới (+ Hủy khi đang dẫn đường)
    vbox:
        xpos (_mini_x + 496)
        ypos (132 if _is_mini_touch else 106)
        spacing 8

        textbutton _("Ẩn"):
            style "hud_btn_pill"
            action SetVariable("map_pinned", False)
            xsize (112 if _is_mini_touch else 96)
            yminimum (50 if _is_mini_touch else 0)
            padding ((14, 11) if _is_mini_touch else (12, 7))
            text_size (20 if _is_mini_touch else 16)
            text_xalign 0.5
            text_color "#fca5a5"

        textbutton _("Mở to"):
            style "hud_btn_pill"
            action [SetVariable("phone_open_app", "map"), Show("phone_screen")]
            xsize (112 if _is_mini_touch else 96)
            yminimum (50 if _is_mini_touch else 0)
            padding ((14, 11) if _is_mini_touch else (12, 7))
            text_size (20 if _is_mini_touch else 16)
            text_xalign 0.5

        if nav_target:
            textbutton _("Hủy"):
                style "hud_btn_danger"
                action SetVariable("nav_target", None)
                xsize (112 if _is_mini_touch else 96)
                yminimum (50 if _is_mini_touch else 0)
                padding ((14, 11) if _is_mini_touch else (12, 7))
                text_size (20 if _is_mini_touch else 16)
                text_xalign 0.5

    ## Tên phòng 1 dòng bên dưới khung khi rê chuột (không làm xê dịch bản đồ bên trong)
    if pin_hover_rid and not _is_mini_touch:
        frame:
            style ("hud_panel_horror" if _is_horror else "hud_panel")
            xpos _mini_x
            ypos 396
            padding (12, 5)
            text "{}".format(get_loc_name(pin_hover_rid)) font gui.interface_text_font size (18 if _is_mini_touch else 15) color "#7dd3fc" bold True substitute False
