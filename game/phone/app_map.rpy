## Ứng dụng Map (xoay ngang trong điện thoại) & Widget Ghim Map dưới thanh Stress/Hunger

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

    $ _nav_info = get_nav_guidance(current_room, nav_target) if nav_target else None
    $ _path_dots = compute_path_dots(_nav_info["path"], 1024, 601, target_id=nav_target, step_px=16) if (_nav_info and _nav_info["path"]) else []

    vbox:
        spacing 10
        xfill True

        ## Thanh trên cùng của app Map xoay ngang
        hbox:
            xfill True
            ysize 44

            hbox:
                spacing 12
                yalign 0.5
                text "{}".format(format_game_time()) size 18 color "#94a3b8" bold True yalign 0.5 substitute False
                text "BẢN ĐỒ TRƯỜNG QUỐC HỌC" size 24 color "#f5c469" bold True yalign 0.5 substitute False

            hbox:
                xalign 1.0
                yalign 0.5
                spacing 10

                if map_top_tip:
                    $ _tip_labels = {
                        "pin": ("Bỏ ghim bản đồ" if map_pinned else "Ghim bản đồ lên màn hình"),
                        "home": "Màn hình chính điện thoại",
                        "close": "Đóng điện thoại (Esc)",
                    }
                    frame:
                        background "#0b1218eb"
                        yalign 0.5
                        padding (10, 5)
                        text _tip_labels.get(map_top_tip, "") size 14 color "#ffe094" substitute False

                ## Nút tròn có hình cái ghim
                button:
                    xysize (42, 42)
                    yalign 0.5
                    idle_background Transform("gui/custom/btn_circle_hover.png" if map_pinned else "gui/custom/btn_circle_idle.png", xysize=(42, 42))
                    hover_background Transform("gui/custom/btn_circle_hover.png", xysize=(42, 42))
                    action ToggleVariable("map_pinned")
                    hovered SetScreenVariable("map_top_tip", "pin")
                    unhovered SetScreenVariable("map_top_tip", None)
                    add "gui/custom/icon_pin.png" xalign 0.5 yalign 0.5

                ## Nút tròn Home điện thoại
                button:
                    xysize (42, 42)
                    yalign 0.5
                    idle_background Transform("gui/custom/btn_circle_idle.png", xysize=(42, 42))
                    hover_background Transform("gui/custom/btn_circle_hover.png", xysize=(42, 42))
                    action SetVariable("phone_open_app", "home")
                    hovered SetScreenVariable("map_top_tip", "home")
                    unhovered SetScreenVariable("map_top_tip", None)
                    add "gui/custom/nav_icon_home.png" xalign 0.5 yalign 0.5

                ## Nút tròn Đóng điện thoại
                button:
                    xysize (42, 42)
                    yalign 0.5
                    idle_background Transform("gui/custom/btn_circle_idle.png", xysize=(42, 42))
                    hover_background Transform("gui/custom/btn_circle_hover.png", xysize=(42, 42))
                    action Hide("phone_screen")
                    hovered SetScreenVariable("map_top_tip", "close")
                    unhovered SetScreenVariable("map_top_tip", None)
                    add "gui/custom/nav_icon_close.png" xalign 0.5 yalign 0.5

        ## Phần thân: Bản đồ 1024x601 bên trái + Chú thích & Dẫn đường bên phải
        hbox:
            spacing 16

            fixed:
                xsize 1024
                ysize 601
                yalign 0.5

                add "images/ui/school_map.webp"

                ## Lộ trình dẫn đường ngắn nhất bằng các chấm xanh dương
                for dx, dy in _path_dots:
                    add Solid("#38bdf8", xysize=(7, 7)) xpos dx ypos dy xanchor 0.5 yanchor 0.5

                ## Nút Cổng Chính (PGATE): rê chuột để xem chi tiết, bấm để bật/tắt dẫn đường
                $ _gx, _gy = PLACES["PGATE"]["pos"]
                if nav_target == "PGATE":
                    add Solid("#38bdf8", xysize=(26, 26)) xpos int(_gx * 1024) ypos int(_gy * 601) xanchor 0.5 yanchor 0.5
                button:
                    xpos int(_gx * 1024)
                    ypos int(_gy * 601)
                    xanchor 0.5
                    yanchor 0.5
                    xysize (18, 18)
                    padding (0, 0)
                    background ("#10b981" if (phase == "horror" and gate_unlocked) else "#38bdf8")
                    hover_background "#93c5fd"
                    hovered SetScreenVariable("inspected_id", "PGATE")
                    action [SetScreenVariable("inspected_id", "PGATE"), SetVariable("nav_target", None if (nav_target == "PGATE" or current_room == "PGATE") else "PGATE")]
                    text "C" size 12 color "#0f172a" bold True xalign 0.5 yalign 0.5 substitute False

                ## Các phòng R01..R60: rê chuột vào là hiện thông tin, bấm chuột là dẫn đường ngay
                for rid, rdata in ROOMS.items():
                    $ rx, ry = rdata["pos"]
                    $ rcol, rhov, rsize, rchar = get_map_dot_style(rid)
                    if rid == nav_target:
                        add Solid("#38bdf8", xysize=(rsize + 8, rsize + 8)) xpos int(rx * 1024) ypos int(ry * 601) xanchor 0.5 yanchor 0.5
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
                        text "BẠN" size 13 color "#ffffff" bold True substitute False
                    text "▼" font "DejaVuSans.ttf" size 16 color "#ef4444" xalign 0.5 substitute False

            ## Bảng thông tin & chú thích bên phải (350 x 644)
            frame:
                background "#0f172ae6"
                xsize 350
                ysize 644
                padding (16, 14)

                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 6
                    xfill True
                    yfill True

                    vbox:
                        spacing 9
                        xfill True

                        text "VỊ TRÍ HIỆN TẠI" size 15 color "#93c5fd" bold True substitute False
                        frame:
                            background "#172554"
                            padding (12, 8)
                            xfill True
                            text "{} ({})".format(get_loc_name(current_room), current_room) size 17 color "#fef08a" bold True substitute False

                        if phase == "horror":
                            frame:
                                background "#111c33"
                                padding (12, 8)
                                xfill True
                                vbox:
                                    spacing 3
                                    text "Mã cổng: [{}][{}][{}][{}]".format(gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3]) size 17 color "#8ecae6" bold True substitute False
                                    text "Đã giải: {}/4 chính, {}/8 phụ".format(count_mandatory_solved(), count_electives_solved()) size 15 color "#cbd5e1" substitute False

                        text "CHÚ THÍCH BẢN ĐỒ" size 15 color "#93c5fd" bold True substitute False
                        vbox:
                            spacing 4
                            text "● Ghim đỏ (BẠN): Vị trí đang đứng" size 15 color "#fca5a5" substitute False
                            if phase == "horror":
                                text "★ Tím (★): Môn chính (Lấy mã cổng)" size 15 color "#d8b4fe" substitute False
                                text "■ Vàng (!): Lời nguyền môn phụ" size 15 color "#fde047" substitute False
                            text "■ Xanh lá: Đã mở / Vào được" size 15 color "#86efac" substitute False
                            text "■ Xám: Phòng đang khóa" size 15 color "#94a3b8" substitute False
                            if nav_target:
                                text "• Chấm xanh dương: Đường ngắn nhất" size 15 color "#38bdf8" substitute False

                        add Solid("#334155", xysize=(312, 2))

                        text "CHI TIẾT ĐIỂM ĐANG CHỌN" size 15 color "#93c5fd" bold True substitute False
                        $ _is_gate_sel = (inspected_id == "PGATE")
                        $ _ir = PLACES["PGATE"] if _is_gate_sel else ROOMS.get(inspected_id, {})
                        $ _ist = "unlocked" if _is_gate_sel else get_room_access_state(inspected_id)
                        $ _isubj = None if _is_gate_sel else ROOM_TO_SUBJECT.get(inspected_id)
                        $ _ist_txt = "Cổng ra trường (Cần mã 4 số)" if _is_gate_sel else {
                            "curse": "Có lời nguyền (!)",
                            "unlocked": "Đã mở — Có thể bước vào",
                            "door_only": "Xem bên ngoài cửa phòng",
                            "locked_forever": "Luôn đóng (không thể vào)",
                            "locked_no_interior": "Đã giải lời nguyền (cửa đóng)",
                            "locked": "Đang khóa",
                        }.get(_ist, "Đang khóa")
                        $ _sel_nav = get_nav_guidance(current_room, inspected_id)

                        frame:
                            background "#111c33"
                            padding (12, 10)
                            xfill True
                            vbox:
                                spacing 6
                                text "{}: {}".format(inspected_id, _ir.get("name", inspected_id)) size 18 color "#f5c469" bold True substitute False
                                text "Khu vực: {}".format(_ir.get("zone", "")) size 15 color "#cbd5e1" substitute False
                                text "Trạng thái: {}".format(_ist_txt) size 15 color ("#d8b4fe" if (_isubj in MANDATORY_SUBJECTS and _ist == "curse") else ("#fde047" if _ist == "curse" else ("#86efac" if _ist in ("unlocked", "door_only") else "#94a3b8"))) substitute False
                                if _isubj and phase == "horror":
                                    $ _solved_tag = " (Đã giải)" if _isubj in solved_subjects else (" (Đã có manh mối)" if _isubj in known_subjects else " (Chưa rõ manh mối)")
                                    $ _main_tag = " [Môn chính]" if _isubj in MANDATORY_SUBJECTS else ""
                                    text "Môn: {}{}{}".format(SUBJECT_META[_isubj]["name"], _solved_tag, _main_tag) size 15 color "#8ecae6" substitute False

                                if _sel_nav:
                                    if _sel_nav["reached"]:
                                        text "Khoảng cách: Bạn đang ở tại đây." size 14 color "#7ad3a4" substitute False
                                    elif _sel_nav["highlight_room"]:
                                        text "Khoảng cách: Ngay trước cửa (0 bước)" size 14 color "#7ad3a4" substitute False
                                    else:
                                        text "Đường ngắn nhất: {} bước P".format(_sel_nav["steps"]) size 14 color "#38bdf8" bold True substitute False

                                if nav_target == inspected_id:
                                    textbutton "✕ Hủy dẫn đường":
                                        action SetVariable("nav_target", None)
                                        xfill True
                                        padding (10, 7)
                                        idle_background Frame("gui/custom/btn_danger_idle.png", Borders(12, 10, 12, 10))
                                        hover_background Frame("gui/custom/btn_danger_hover.png", Borders(12, 10, 12, 10))
                                        text_size 15
                                        text_color "#ffe094"
                                        text_xalign 0.5
                                elif _sel_nav and not _sel_nav["reached"]:
                                    textbutton "★ Dẫn đường tới đây":
                                        action SetVariable("nav_target", inspected_id)
                                        xfill True
                                        padding (10, 7)
                                        idle_background Frame("gui/custom/btn_success_idle.png", Borders(12, 10, 12, 10))
                                        hover_background Frame("gui/custom/btn_success_hover.png", Borders(12, 10, 12, 10))
                                        text_size 15
                                        text_color "#ffffff"
                                        text_xalign 0.5


screen pinned_map_phone_widget():
    default pin_hover_rid = None

    $ _pnav = get_nav_guidance(current_room, nav_target) if nav_target else None
    $ _pdots = compute_path_dots(_pnav["path"], 380, 223, target_id=nav_target, step_px=10) if (_pnav and _pnav["path"]) else []

    ## Điện thoại mini xoay ngang ghim dưới thanh Stress / Hunger
    frame:
        background Frame("gui/custom/phone_chassis.png", Borders(24, 24, 24, 24))
        xpos 24
        ypos 102
        xsize 432
        ysize 280
        padding (12, 10)

        hbox:
            spacing 8
            yfill True

            ## Loa nhỏ bên trái khung điện thoại mini
            add Solid("#1e293b", xysize=(4, 40)) yalign 0.5

            frame:
                background Frame("gui/custom/phone_screen_bg.png", Borders(12, 12, 12, 12))
                xsize 396
                ysize 260
                padding (8, 6)

                vbox:
                    spacing 4
                    xfill True

                    ## Thanh đầu siêu gọn: Vị trí + nút Mở to / Bỏ ghim
                    hbox:
                        xfill True
                        ysize 24

                        if pin_hover_rid:
                            text "Chọn: {}: {}".format(pin_hover_rid, get_loc_name(pin_hover_rid)) size 13 color "#38bdf8" bold True yalign 0.5 substitute False
                        elif nav_target and _pnav:
                            text "Đi: {} ({}b)".format(nav_target, _pnav["steps"]) size 13 color "#38bdf8" bold True yalign 0.5 substitute False
                        else:
                            text "{} ({})".format(get_loc_name(current_room), current_room) size 13 color "#f5c469" bold True xmaximum 250 yalign 0.5 substitute False

                        hbox:
                            xalign 1.0
                            yalign 0.5
                            spacing 6

                            if nav_target:
                                textbutton "Hủy":
                                    action SetVariable("nav_target", None)
                                    padding (6, 2)
                                    background "#334155"
                                    hover_background "#b91c1c"
                                    text_size 12
                                    text_color "#e2e8f0"

                            textbutton "Mở":
                                action [SetVariable("phone_open_app", "map"), Show("phone_screen")]
                                padding (7, 2)
                                background "#1e3a5f"
                                hover_background "#2563eb"
                                text_size 12
                                text_color "#f8fafc"

                            textbutton "✕":
                                action SetVariable("map_pinned", False)
                                padding (6, 2)
                                background "#1e293b"
                                hover_background "#991b1b"
                                text_size 12
                                text_color "#fca5a5"

                    ## Bản đồ mini tương tác chọn trực tiếp phòng R để dẫn đường
                    fixed:
                        xsize 380
                        ysize 223
                        xalign 0.5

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
