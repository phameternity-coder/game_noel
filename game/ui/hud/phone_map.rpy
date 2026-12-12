## Phone map modal with live player pin & room inspector

screen phone_map_screen(allow_travel=False):
    modal True
    zorder 100
    default inspected_id = current_room if current_room in ROOMS else "R57"
    $ _is_horror = (phase == "horror")
    $ _map_bg = ui_panel_bg(phase, persistent.reduce_motion)

    key "K_ESCAPE" action Hide("phone_map_screen")

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style ("hud_panel_horror" if _is_horror else "hud_panel")
        background Frame(_map_bg, Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 1544
        ysize 924
        padding (30, 24)

        vbox:
            spacing 16
            xfill True

            hbox:
                xfill True
                hbox:
                    spacing 12
                    yalign 0.5
                    add "gui/custom/icon_phone.png" yalign 0.5
                    text "ĐIỆN THOẠI  ·  BẢN ĐỒ TRƯỜNG QUỐC HỌC" font FONT_DISPLAY_FALLBACK size 30 color ("#ff6b78" if _is_horror else "#f2c96b") yalign 0.5 substitute False
                textbutton "Đóng (Esc)":
                    style "hud_btn_pill"
                    action Hide("phone_map_screen")
                    xalign 1.0
                    padding (24, 11)
                    text_size 25

            hbox:
                spacing 24

                ## Bản đồ ảnh gốc 1024x780 + chấm trạng thái phòng + ghim vị trí Google Maps
                frame:
                    background "#090e16"
                    padding (2, 2)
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
                    style ("hud_card_horror" if _is_horror else "hud_card")
                    xsize 428
                    ysize 784
                    padding (22, 18)

                    vbox:
                        spacing 9
                        xfill True

                        text "VỊ TRÍ HIỆN TẠI" font FONT_MONO_BOLD size 16 kerning 1 color "#f2c96b" substitute False
                        frame:
                            style "hud_card_active"
                            padding (14, 10)
                            xfill True
                            text "{} ({})".format(get_loc_name(current_room), current_room) font FONT_DISPLAY_FALLBACK size 22 color "#ffe49e" substitute False

                        if _is_horror:
                            frame:
                                style "hud_card_horror"
                                padding (14, 10)
                                xfill True
                                vbox:
                                    spacing 4
                                    text "Mã cổng: [{}][{}][{}][{}]".format(gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3]) font FONT_MONO_BOLD size 21 color "#ffe49e" substitute False
                                    text "Đã giải: {}/4 chính, {}/8 phụ".format(count_mandatory_solved(), count_electives_solved()) font FONT_HAND_FALLBACK size 23 color "#e6e1d6" substitute False

                        text "CHÚ THÍCH BẢN ĐỒ" font FONT_MONO_BOLD size 16 kerning 1 color "#f2c96b" substitute False
                        vbox:
                            spacing 5
                            text "● Ghim đỏ (BẠN): Vị trí đang đứng" font FONT_HAND_FALLBACK size 23 color "#ff8c99" substitute False
                            text "■ Chấm vàng (!): Có lời nguyền" font FONT_HAND_FALLBACK size 23 color "#ffe49e" substitute False
                            text "■ Chấm xanh lá: Đã mở / Vào được" font FONT_HAND_FALLBACK size 23 color "#86efac" substitute False
                            text "■ Chấm xám: Phòng đang khóa" font FONT_HAND_FALLBACK size 23 color "#a8b2bd" substitute False

                        add Solid("#f4efe624") xsize 384 ysize 1

                        text "CHI TIẾT PHÒNG (Di chuột vào chấm)" font FONT_MONO_BOLD size 15 kerning 1 color "#f2c96b" substitute False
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
                            style "hud_card"
                            padding (16, 14)
                            xfill True
                            vbox:
                                spacing 6
                                text "{}: {}".format(inspected_id, _ir.get("name", inspected_id)) font FONT_DISPLAY_FALLBACK size 24 color "#f2c96b" substitute False
                                text "Khu vực: {}".format(_ir.get("zone", "")) font FONT_HAND_FALLBACK size 22 color "#e6e1d6" substitute False
                                text "Trạng thái: {}".format(_ist_txt) font FONT_HAND_FALLBACK size 22 color ("#ffe49e" if _ist == "curse" else ("#86efac" if _ist in ("unlocked", "door_only") else "#a8b2bd")) substitute False
                                if _isubj:
                                    $ _solved_tag = " (Đã giải)" if _isubj in solved_subjects else (" (Đang có manh mối)" if _isubj in known_subjects else " (Chưa rõ manh mối)")
                                    text "Môn học: {}{}".format(SUBJECT_META[_isubj]["name"], _solved_tag) font FONT_HAND_FALLBACK size 22 color "#93c5fd" substitute False
                                text "Lối vào từ điểm: {}".format(_exits_txt) font FONT_MONO_FALLBACK size 17 color "#a8b2bd" substitute False
                                if inspected_id == "R57" or (_is_horror and gate_unlocked):
                                    text "— 2512 · quay về gốc cây thông? —" font FONT_MONO_FALLBACK size 16 color ("#ff8c99" if _is_horror else "#f2c96b") substitute False
