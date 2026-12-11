## Phone map modal with live player pin & room inspector

screen phone_map_screen(allow_travel=False):
    modal True
    zorder 100
    default inspected_id = current_room if current_room in ROOMS else "R57"

    key "K_ESCAPE" action Hide("phone_map_screen")

    add Solid("#000000cc")

    frame:
        style "hud_panel"
        xalign 0.5
        yalign 0.5
        xsize 1480
        ysize 900
        padding (28, 22)

        vbox:
            spacing 14
            xfill True

            hbox:
                xfill True
                text "ĐIỆN THOẠI — BẢN ĐỒ TRƯỜNG QUỐC HỌC" size 32 color "#f5c469" bold True substitute False
                textbutton "Đóng (Esc)":
                    style "hud_btn_pill"
                    action Hide("phone_map_screen")
                    xalign 1.0
                    padding (20, 8)
                    text_size 21

            hbox:
                spacing 24

                ## Bản đồ ảnh gốc 1024x780 + chấm trạng thái phòng + ghim vị trí Google Maps
                fixed:
                    xsize 1024
                    ysize 780

                    add "images/ui/school_map.jpg"

                    for rid, rdata in ROOMS.items():
                        $ rx, ry = rdata["pos"]
                        $ rst = get_room_map_status(rid)
                        $ rcol = "#f59e0b" if rst == "known_curse" else ("#22c55e" if rst == "unlocked" else "#64748b")
                        $ rhov = "#fde047" if rst == "known_curse" else ("#86efac" if rst == "unlocked" else "#94a3b8")
                        $ rsize = 20 if rst == "known_curse" else 14
                        button:
                            xpos int(rx * 1024)
                            ypos int(ry * 780)
                            xanchor 0.5
                            yanchor 0.5
                            xysize (rsize, rsize)
                            padding (0, 0)
                            background rcol
                            hover_background rhov
                            hovered SetScreenVariable("inspected_id", rid)
                            action SetScreenVariable("inspected_id", rid)
                            if rst == "known_curse":
                                text "!" size 15 color "#111827" bold True xalign 0.5 yalign 0.5 substitute False

                    ## Ghim Google Maps tại vị trí hiện tại (P hoặc R)
                    $ _px, _py = get_loc_pos(current_room)
                    $ _pin_x = int(_px * 1024)
                    $ _pin_y = int(_py * 780)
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
                            padding (8, 3)
                            xalign 0.5
                            text "BẠN" size 14 color "#ffffff" bold True substitute False
                        text "▼" font "DejaVuSans.ttf" size 18 color "#ef4444" xalign 0.5 substitute False

                ## Bảng chú thích & thông tin phòng bên phải
                frame:
                    background "#0f172ae6"
                    xsize 376
                    ysize 780
                    padding (22, 20)

                    vbox:
                        spacing 12
                        xfill True

                        text "VỊ TRÍ HIỆN TẠI" size 18 color "#93c5fd" bold True substitute False
                        frame:
                            background "#172554"
                            padding (14, 10)
                            xfill True
                            text "{} ({})".format(get_loc_name(current_room), current_room) size 20 color "#fef08a" bold True substitute False

                        if phase == "horror":
                            frame:
                                background "#111c33"
                                padding (14, 10)
                                xfill True
                                vbox:
                                    spacing 4
                                    text "Mã cổng: [{}][{}][{}][{}]".format(gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3]) size 20 color "#8ecae6" bold True substitute False
                                    text "Đã giải: {}/4 chính, {}/8 phụ".format(count_mandatory_solved(), count_electives_solved()) size 18 color "#cbd5e1" substitute False

                        text "CHÚ THÍCH BẢN ĐỒ" size 18 color "#93c5fd" bold True substitute False
                        vbox:
                            spacing 8
                            text "● Ghim đỏ (BẠN): Vị trí đang đứng" size 18 color "#fca5a5" substitute False
                            text "■ Chấm vàng (!): Có lời nguyền" size 18 color "#fde047" substitute False
                            text "■ Chấm xanh lá: Đã mở / Vào được" size 18 color "#86efac" substitute False
                            text "■ Chấm xám: Phòng đang khóa" size 18 color "#94a3b8" substitute False

                        add Solid("#334155", xysize=(332, 2))

                        text "CHI TIẾT PHÒNG (Di chuột vào chấm)" size 18 color "#93c5fd" bold True substitute False
                        $ _ir = ROOMS.get(inspected_id, {})
                        $ _ist = get_room_access_state(inspected_id)
                        $ _isubj = ROOM_TO_SUBJECT.get(inspected_id)
                        $ _ist_txt = {
                            "curse": "Đang bị phong ấn — Có lời nguyền (!)",
                            "unlocked": "Đã mở — Có thể bước vào",
                            "door_only": "Xem bên ngoài cửa phòng",
                            "locked_forever": "Luôn đóng (không thể vào)",
                            "locked_no_interior": "Đã giải lời nguyền (cửa đóng)",
                            "locked": "Đang khóa",
                        }.get(_ist, "Đang khóa")
                        $ _exits_txt = ", ".join(_ir.get("exits", [])) or "Không có lối vào"
                        frame:
                            background "#111c33"
                            padding (16, 14)
                            xfill True
                            vbox:
                                spacing 8
                                text "{}: {}".format(inspected_id, _ir.get("name", inspected_id)) size 22 color "#f5c469" bold True substitute False
                                text "Khu vực: {}".format(_ir.get("zone", "")) size 18 color "#cbd5e1" substitute False
                                text "Trạng thái: {}".format(_ist_txt) size 18 color ("#fde047" if _ist == "curse" else ("#86efac" if _ist in ("unlocked", "door_only") else "#94a3b8")) substitute False
                                if _isubj:
                                    $ _solved_tag = " (Đã giải)" if _isubj in solved_subjects else (" (Đang có manh mối)" if _isubj in known_subjects else " (Chưa rõ manh mối)")
                                    text "Môn học: {}{}".format(SUBJECT_META[_isubj]["name"], _solved_tag) size 18 color "#8ecae6" substitute False
                                text "Lối vào từ điểm: {}".format(_exits_txt) size 18 color "#9fb0bd" substitute False
