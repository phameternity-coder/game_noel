## Ứng dụng Map (xoay ngang trong điện thoại) & Widget Ghim Map (Editorial Winter Noir)

init python:
    def get_map_dot_style(room_id):
        """Trả về (color, hover_color, size, label_char) theo pha game và manh mối."""
        rst = get_room_map_status(room_id)
        if rst == "main_curse":
            return ("#9333ea", "#c084fc", 22, "★")
        if rst == "known_curse":
            return ("#f59e0b", "#fde047", 20, "!")
        if rst == "unlocked":
            return ("#22c55e", "#86efac", 14, "")
        return ("#64748b", "#94a3b8", 14, "")


screen phone_app_map():
    default inspected_id = nav_target if (nav_target and (nav_target in ROOMS or nav_target == "PGATE")) else (current_room if current_room in ROOMS else "R57")
    default map_top_tip = None

    $ _is_horror = (phase == "horror")
    $ _nav_info = get_nav_guidance(current_room, nav_target) if nav_target else None
    $ _path_dots = compute_path_dots(_nav_info["path"], 1024, 601, target_id=nav_target, step_px=16) if (_nav_info and _nav_info["path"]) else []
    $ _c_idle = "gui/custom/btn_tool_horror_idle.png" if _is_horror else "gui/custom/btn_tool_idle.png"
    $ _c_hover = "gui/custom/btn_tool_horror_hover.png" if _is_horror else "gui/custom/btn_tool_hover.png"

    vbox:
        spacing 10
        xfill True

        ## Thanh trên cùng của app Map xoay ngang
        hbox:
            xfill True
            ysize 44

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

                if map_top_tip:
                    $ _tip_labels = {
                        "pin": (__("Bỏ ghim bản đồ") if map_pinned else __("Ghim bản đồ lên màn hình")),
                        "home": __("Màn hình chính điện thoại"),
                        "close": __("Đóng điện thoại (Esc)"),
                    }
                    frame:
                        background Frame(ui_panel_bg(phase, persistent.reduce_motion), Borders(16, 12, 16, 12))
                        yalign 0.5
                        padding (12, 6)
                        text _tip_labels.get(map_top_tip, "") font FONT_MONO_FALLBACK size 14 color "#ffe49e" substitute False

                ## Nút Ghim bản đồ có chữ rõ ràng
                button:
                    style ("hud_btn_success" if map_pinned else "hud_btn_pill")
                    alt _("Ghim bản đồ")
                    ysize 42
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

                ## Nút về Trang chủ điện thoại
                button:
                    style "hud_btn_pill"
                    alt _("Về trang chủ điện thoại")
                    ysize 42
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
                    ysize 42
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

        ## Phần thân: Khung bản đồ 1024x601 bên trái + Chú thích & Dẫn đường bên phải
        hbox:
            spacing 16

            frame:
                background "#090e16"
                padding (2, 2)
                yalign 0.5

                fixed:
                    xsize 1024
                    ysize 601

                    add "images/ui/school_map.webp"

                    ## Lộ trình dẫn đường ngắn nhất bằng các chấm xanh dương
                    for dx, dy in _path_dots:
                        add Solid("#38bdf8", xysize=(7, 7)) xpos dx ypos dy xanchor 0.5 yanchor 0.5

                    ## Nút Cổng Chính (PGATE): rê chuột để xem chi tiết, bấm để bật/tắt dẫn đường
                    $ _gx, _gy = PLACES["PGATE"]["pos"]
                    if nav_target == "PGATE":
                        add Solid("#38bdf8", xysize=(26, 26)) xpos int(_gx * 1024) ypos int(_gy * 601) xanchor 0.5 yanchor 0.5 at (ui_no_motion if persistent.reduce_motion else ui_map_pulse)
                    button:
                        xpos int(_gx * 1024)
                        ypos int(_gy * 601)
                        xanchor 0.5
                        yanchor 0.5
                        xysize (18, 18)
                        padding (0, 0)
                        background ("#10b981" if (_is_horror and gate_unlocked) else "#38bdf8")
                        hover_background "#93c5fd"
                        hovered SetScreenVariable("inspected_id", "PGATE")
                        action [SetScreenVariable("inspected_id", "PGATE"), SetVariable("nav_target", None if (nav_target == "PGATE" or current_room == "PGATE") else "PGATE")]
                        text "C" size 12 color "#0f172a" bold True xalign 0.5 yalign 0.5 substitute False

                    ## Các phòng R01..R60: rê chuột vào là hiện thông tin, bấm chuột là dẫn đường ngay
                    for rid, rdata in ROOMS.items():
                        $ rx, ry = rdata["pos"]
                        $ rcol, rhov, rsize, rchar = get_map_dot_style(rid)
                        if rid == nav_target:
                            add Solid("#38bdf8", xysize=(rsize + 8, rsize + 8)) xpos int(rx * 1024) ypos int(ry * 601) xanchor 0.5 yanchor 0.5 at (ui_no_motion if persistent.reduce_motion else ui_map_pulse)
                        button:
                            xpos int(rx * 1024)
                            ypos int(ry * 601)
                            xanchor 0.5
                            yanchor 0.5
                            xysize (rsize, rsize)
                            padding (0, 0)
                            background rcol
                            hover_background rhov
                            hovered SetScreenVariable("inspected_id", rid)
                            action [SetScreenVariable("inspected_id", rid), SetVariable("nav_target", None if (nav_target == rid or current_room == rid) else rid)]
                            if rchar:
                                text rchar size (14 if rchar == "★" else 15) color ("#ffffff" if rchar == "★" else "#111827") bold True xalign 0.5 yalign 0.5 substitute False

                    ## Ghim đỏ tại vị trí hiện tại của người chơi
                    $ _px, _py = get_loc_pos(current_room)
                    $ _pin_x = int(_px * 1024)
                    $ _pin_y = int(_py * 601)
                    add Solid("#38bdf866", xysize=(24, 24)) xpos _pin_x ypos _pin_y xanchor 0.5 yanchor 0.5
                    add Solid("#ffffff", xysize=(9, 9)) xpos _pin_x ypos _pin_y xanchor 0.5 yanchor 0.5
                    vbox:
                        spacing -4
                        xpos _pin_x
                        ypos _pin_y
                        xanchor 0.5
                        yanchor 1.0
                        frame:
                            background "#ef4444"
                            padding (7, 2)
                            xalign 0.5
                            text _("BẠN") size 13 color "#ffffff" bold True
                        text "▼" font "DejaVuSans.ttf" size 16 color "#ef4444" xalign 0.5 substitute False

            ## Bảng thông tin & chú thích bên phải (342 x 644, đồng bộ hud_card)
            frame:
                style ("hud_card_horror" if _is_horror else "hud_card")
                xsize 342
                ysize 644
                padding (16, 14)

                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 10
                    xfill True
                    yfill True

                    vbox:
                        spacing 6
                        xfill True

                        text _("VỊ TRÍ HIỆN TẠI") font FONT_MONO_BOLD size 14 kerning 1 color "#f2c96b"
                        frame:
                            style "hud_card_active"
                            padding (10, 6)
                            xfill True
                            text "{} ({})".format(get_loc_name(current_room), current_room) font FONT_DISPLAY_FALLBACK size 19 color "#ffe49e" substitute False

                        if _is_horror:
                            frame:
                                style "hud_card_horror"
                                padding (10, 6)
                                xfill True
                                vbox:
                                    spacing 2
                                    text "{}: [{}][{}][{}][{}]".format(__("Mã cổng"), gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3]) font FONT_MONO_BOLD size 16 color "#ffe49e" substitute False
                                    text "{}: {}/4 {}, {}/8 {}".format(__("Đã giải"), count_mandatory_solved(), __("chính"), count_electives_solved(), __("phụ")) font FONT_HAND_FALLBACK size 18 color "#e6e1d6" substitute False

                        text _("CÁCH DÙNG & CHÚ THÍCH") font FONT_MONO_BOLD size 14 kerning 1 color "#f2c96b"
                        vbox:
                            spacing 2
                            text _("Bấm chấm phòng bên trái để xem & dẫn đường ★") font FONT_HAND_FALLBACK size 17 color "#ffe49e"
                            text _("● Ghim đỏ (BẠN): Vị trí đang đứng") font FONT_HAND_FALLBACK size 16 color "#ff8c99"
                            if _is_horror:
                                text _("★ Tím (★): Môn chính (Lấy mã cổng)") font FONT_HAND_FALLBACK size 16 color "#d8b4fe"
                                text _("■ Vàng (!): Lời nguyền môn phụ") font FONT_HAND_FALLBACK size 16 color "#ffe49e"
                            text _("■ Xanh lá: Đã mở / Vào được") font FONT_HAND_FALLBACK size 16 color "#86efac"
                            text _("■ Xám: Phòng đang khóa") font FONT_HAND_FALLBACK size 16 color "#a8b2bd"
                            if nav_target:
                                text _("• Chấm xanh dương: Đường ngắn nhất") font FONT_HAND_FALLBACK size 16 color "#38bdf8"

                        add Solid("#f4efe624") xsize 308 ysize 1

                        text _("CHI TIẾT ĐIỂM ĐANG CHỌN") font FONT_MONO_BOLD size 14 kerning 1 color "#f2c96b"
                        $ _is_gate_sel = (inspected_id == "PGATE")
                        $ _ir = PLACES["PGATE"] if _is_gate_sel else ROOMS.get(inspected_id, {})
                        $ _ist = "unlocked" if _is_gate_sel else get_room_access_state(inspected_id)
                        $ _isubj = None if _is_gate_sel else ROOM_TO_SUBJECT.get(inspected_id)
                        $ _ist_txt = __("Cổng ra trường (Cần mã 4 số)") if _is_gate_sel else {
                            "curse": __("Có lời nguyền (!)"),
                            "unlocked": __("Đã mở — Có thể bước vào"),
                            "door_only": __("Xem bên ngoài cửa phòng"),
                            "locked_forever": __("Luôn đóng (không thể vào)"),
                            "locked_no_interior": __("Đã giải lời nguyền (cửa đóng)"),
                            "locked": __("Đang khóa"),
                        }.get(_ist, __("Đang khóa"))
                        $ _sel_nav = get_nav_guidance(current_room, inspected_id)

                        $ _accent_strip = "#c084fc" if (_isubj in MANDATORY_SUBJECTS and _ist == "curse") else ("#fde047" if _ist == "curse" else ("#86efac" if _ist in ("unlocked", "door_only") else "#64748b"))
                        frame:
                            style "hud_card"
                            padding (10, 8)
                            xfill True
                            hbox:
                                spacing 10
                                xfill True
                                frame:
                                    background _accent_strip
                                    xsize 4
                                    yfill True
                                    padding (0, 0)
                                    null
                                vbox:
                                    spacing 4
                                    xfill True
                                    text "{}: {}".format(inspected_id, _ir.get("name", inspected_id)) font "fonts/Lora-Bold.ttf" size 18 color "#f3c969" substitute False
                                    text "{}: {}  ·  {}".format(__("Khu vực"), _ir.get("zone", ""), _ist_txt) font FONT_HAND_FALLBACK size 17 color _accent_strip substitute False
                                    if _isubj and _is_horror:
                                        $ _solved_tag = __(" (Đã giải)") if _isubj in solved_subjects else (__(" (Đã có manh mối)") if _isubj in known_subjects else __(" (Chưa rõ manh mối)"))
                                        $ _main_tag = __(" [Môn chính]") if _isubj in MANDATORY_SUBJECTS else ""
                                        text "{}: {}{}{}".format(__("Môn"), __(SUBJECT_META[_isubj]["name"]), _solved_tag, _main_tag) font FONT_HAND_FALLBACK size 17 color "#8ecae6" substitute False

                                    if _sel_nav:
                                        if _sel_nav["reached"]:
                                            text _("Khoảng cách: Bạn đang ở tại đây.") font FONT_HAND_FALLBACK size 17 color "#7ad3a4"
                                        elif _sel_nav["highlight_room"]:
                                            text _("Khoảng cách: Ngay trước cửa (0 bước)") font FONT_HAND_FALLBACK size 17 color "#7ad3a4"
                                        else:
                                            text "{}: {} {}".format(__("Đường ngắn nhất"), _sel_nav["steps"], __("bước")) font FONT_HAND_FALLBACK size 17 color "#38bdf8" bold True substitute False

                                    $ _room_whisper = ee_map_room_whisper(inspected_id, phase, gate_unlocked, cleaned_star, found_hidden_items, stress)
                                    if _room_whisper:
                                        text _room_whisper font FONT_MONO_FALLBACK size 13 color ("#ff8c99" if _is_horror else "#f2c96b") substitute False

                                    if nav_target == inspected_id:
                                        textbutton _("✕ Hủy dẫn đường"):
                                            style "hud_btn_danger"
                                            action SetVariable("nav_target", None)
                                            xfill True
                                            padding (12, 8)
                                            text_size 18
                                            text_xalign 0.5
                                    elif _sel_nav and not _sel_nav["reached"]:
                                        textbutton _("★ Dẫn đường tới đây"):
                                            style "hud_btn_success"
                                            action SetVariable("nav_target", inspected_id)
                                            xfill True
                                            padding (12, 8)
                                            text_size 18
                                            text_xalign 0.5


screen pinned_map_phone_widget():
    default pin_hover_rid = None
    $ _is_horror = (phase == "horror")

    $ _pnav = get_nav_guidance(current_room, nav_target) if nav_target else None
    $ _pdots = compute_path_dots(_pnav["path"], 380, 223, target_id=nav_target, step_px=10) if (_pnav and _pnav["path"]) else []

    ## Điện thoại mini xoay ngang ghim dưới thanh Stress / Hunger (cách đều 14px)
    frame:
        background Frame("gui/custom/phone_chassis.png", Borders(24, 24, 24, 24))
        xpos 22
        ypos 98
        xsize 432
        ysize 292
        padding (12, 10)

        hbox:
            spacing 8
            yfill True

            ## Loa nhỏ bên trái khung điện thoại mini
            add Solid("#1e293b", xysize=(4, 40)) yalign 0.5

            frame:
                style ("hud_panel_horror" if _is_horror else "hud_panel")
                xsize 396
                ysize 272
                padding (8, 6)

                vbox:
                    spacing 4
                    xfill True

                    ## Thanh đầu gọn rõ ràng: Vị trí + nút Mở to / Bỏ ghim
                    hbox:
                        xfill True
                        ysize 30

                        if pin_hover_rid:
                            text "{}: {}: {}".format(__("Chọn"), pin_hover_rid, get_loc_name(pin_hover_rid)) font gui.interface_text_font size 14 color "#7dd3fc" bold True yalign 0.5 substitute False
                        elif nav_target and _pnav:
                            text "{}: {} ({}{})".format(__("Đi"), nav_target, _pnav["steps"], __("b")) font gui.interface_text_font size 14 color "#7dd3fc" bold True yalign 0.5 substitute False
                        else:
                            text "{} ({})".format(get_loc_name(current_room), current_room) font "fonts/Lora-Bold.ttf" size 15 color ("#ff8c99" if _is_horror else "#f3c969") xmaximum 220 yalign 0.5 substitute False

                        hbox:
                            xalign 1.0
                            yalign 0.5
                            spacing 5

                            if nav_target:
                                textbutton _("Hủy"):
                                    style "hud_btn_danger"
                                    action SetVariable("nav_target", None)
                                    padding (8, 3)
                                    text_size 14

                            textbutton _("Mở to"):
                                style "hud_btn_pill"
                                action [SetVariable("phone_open_app", "map"), Show("phone_screen")]
                                padding (9, 3)
                                text_size 14

                            textbutton _("Ẩn"):
                                style "hud_btn_pill"
                                action SetVariable("map_pinned", False)
                                padding (8, 3)
                                text_size 14
                                text_color "#fca5a5"

                    ## Bản đồ mini tương tác chọn trực tiếp phòng R để dẫn đường
                    frame:
                        background "#090e16"
                        padding (1, 1)
                        xalign 0.5
                        fixed:
                            xsize 380
                            ysize 223

                            add Transform("images/ui/school_map.webp", size=(380, 223))

                            for dx, dy in _pdots:
                                add Solid("#38bdf8", xysize=(4, 4)) xpos dx ypos dy xanchor 0.5 yanchor 0.5

                            ## Nút Cổng Chính
                            $ _gx, _gy = PLACES["PGATE"]["pos"]
                            if nav_target == "PGATE":
                                add Solid("#38bdf8", xysize=(14, 14)) xpos int(_gx * 380) ypos int(_gy * 223) xanchor 0.5 yanchor 0.5
                            button:
                                xpos int(_gx * 380)
                                ypos int(_gy * 223)
                                xanchor 0.5
                                yanchor 0.5
                                xysize (10, 10)
                                padding (0, 0)
                                background "#38bdf8"
                                hover_background "#bae6fd"
                                hovered SetScreenVariable("pin_hover_rid", "PGATE")
                                unhovered SetScreenVariable("pin_hover_rid", None)
                                action SetVariable("nav_target", None if nav_target == "PGATE" else "PGATE")

                            ## Các nút R trên mini map (bấm để chọn/hủy mục tiêu dẫn đường)
                            for rid, rdata in ROOMS.items():
                                $ rx, ry = rdata["pos"]
                                $ rcol, rhov, rsize, rchar = get_map_dot_style(rid)
                                $ _mini_sz = 11 if rchar else 8
                                if rid == nav_target:
                                    add Solid("#38bdf8", xysize=(_mini_sz + 5, _mini_sz + 5)) xpos int(rx * 380) ypos int(ry * 223) xanchor 0.5 yanchor 0.5
                                button:
                                    xpos int(rx * 380)
                                    ypos int(ry * 223)
                                    xanchor 0.5
                                    yanchor 0.5
                                    xysize (_mini_sz, _mini_sz)
                                    padding (0, 0)
                                    background rcol
                                    hover_background rhov
                                    hovered SetScreenVariable("pin_hover_rid", rid)
                                    unhovered SetScreenVariable("pin_hover_rid", None)
                                    action SetVariable("nav_target", None if nav_target == rid else rid)

                            ## Ghim đỏ vị trí người chơi
                            $ _px, _py = get_loc_pos(current_room)
                            add Solid("#ef4444", xysize=(11, 11)) xpos int(_px * 380) ypos int(_py * 223) xanchor 0.5 yanchor 0.5
                            add Solid("#ffffff", xysize=(5, 5)) xpos int(_px * 380) ypos int(_py * 223) xanchor 0.5 yanchor 0.5
