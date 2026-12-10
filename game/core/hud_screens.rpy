## Giao diện HUD sinh tồn, Bản đồ điện thoại, Túi đồ, Thành tựu, Khám phá phòng & Bàn phím Cổng

screen survival_hud():
    zorder 50
    default hud_hover_tip = None

    ## Cảnh báo 06:30 trong pha kinh dị
    if phase == "horror" and game_minutes >= 810:
        frame:
            background "#591824e6"
            xalign 0.5
            ypos 104
            padding (24, 7)
            text "CẢNH BÁO 06:30 — SẮP HẾT GIỜ! Hãy nhập mã thoát ra Cổng Chính trước 06:45!" size 20 color "#ffe094" bold True xalign 0.5 substitute False

    ## Trái: Thanh Stress & Hunger (nền sau trong suốt, chữ nằm bên trong thanh)
    vbox:
        xpos 24
        ypos 14
        spacing 8

        fixed:
            xysize (290, 32)
            bar:
                value StaticValue(stress, 100)
                xsize 290
                ysize 32
                left_bar Solid("#b91c1c" if stress >= 80 else ("#b45309" if stress >= 65 else "#1d4ed8"))
                right_bar Solid("#09111abf")
            hbox:
                xpos 14
                xsize 262
                yalign 0.5
                text "STRESS" size 15 color "#ffffff" bold True outlines [(2, "#04080ee6", 0, 0)] yalign 0.5 substitute False
                text "{}%".format(stress) size 16 color ("#fde047" if stress >= 65 else "#ffffff") bold True outlines [(2, "#04080ee6", 0, 0)] xalign 1.0 yalign 0.5 substitute False

        fixed:
            xysize (290, 32)
            bar:
                value StaticValue(hunger, 100)
                xsize 290
                ysize 32
                left_bar Solid("#b91c1c" if hunger <= 25 else ("#b45309" if hunger <= 45 else "#15803d"))
                right_bar Solid("#09111abf")
            hbox:
                xpos 14
                xsize 262
                yalign 0.5
                text "HUNGER" size 15 color "#ffffff" bold True outlines [(2, "#04080ee6", 0, 0)] yalign 0.5 substitute False
                text "{}%".format(hunger) size 16 color ("#fde047" if hunger <= 25 else "#ffffff") bold True outlines [(2, "#04080ee6", 0, 0)] xalign 1.0 yalign 0.5 substitute False

    ## Giữa: Khung duy nhất che nhẹ nền (Dòng 1: Giờ căn giữa, Dòng 2: Buổi + Địa điểm căn giữa)
    frame:
        background Frame("gui/custom/panel_glass.png", Borders(20, 14, 20, 14))
        xalign 0.5
        ypos 12
        padding (28, 10)
        vbox:
            spacing 3
            xalign 0.5
            text "{}".format(format_game_time()) size 28 color "#f5c469" bold True xalign 0.5 substitute False
            $ cur_rname = get_loc_name(current_room)
            text "{}  •  {} ({})".format(get_phase_label(), cur_rname, current_room) size 18 color "#e2e8f0" xalign 0.5 substitute False

    ## Phải: 3 nút tròn Icon (Điện thoại / Balo / Gió thổi) — không khung che, di chuột hiện tên
    hbox:
        xpos 1896
        xanchor 1.0
        ypos 14
        spacing 12

        button:
            xysize (64, 64)
            idle_background "gui/custom/btn_circle_idle.png"
            hover_background "gui/custom/btn_circle_hover.png"
            action Show("phone_map_screen", allow_travel=False)
            hovered SetScreenVariable("hud_hover_tip", "phone")
            unhovered SetScreenVariable("hud_hover_tip", None)
            add "gui/custom/icon_phone.png" xalign 0.5 yalign 0.5

        button:
            xysize (64, 64)
            idle_background "gui/custom/btn_circle_idle.png"
            hover_background "gui/custom/btn_circle_hover.png"
            action Show("inventory_screen")
            hovered SetScreenVariable("hud_hover_tip", "bag")
            unhovered SetScreenVariable("hud_hover_tip", None)
            add "gui/custom/icon_backpack.png" xalign 0.5 yalign 0.5

        button:
            xysize (64, 64)
            idle_background "gui/custom/btn_circle_idle.png"
            hover_background "gui/custom/btn_circle_hover.png"
            insensitive_background Transform("gui/custom/btn_circle_idle.png", alpha=0.35)
            action (Function(breathe_deep) if stress > 0 else None)
            hovered SetScreenVariable("hud_hover_tip", "breathe")
            unhovered SetScreenVariable("hud_hover_tip", None)
            add ("gui/custom/icon_wind.png" if stress > 0 else Transform("gui/custom/icon_wind.png", alpha=0.35)) xalign 0.5 yalign 0.5

    if hud_hover_tip:
        $ _tip_map = {"phone": "Điện thoại (Bản đồ)", "bag": "Balo (Túi đồ)", "breathe": "Hít thở (-5% Stress, +10 phút)"}
        frame:
            background "#0b1218eb"
            xpos 1896
            xanchor 1.0
            ypos 84
            padding (14, 7)
            text _tip_map.get(hud_hover_tip, "") size 17 color "#ffe094" bold True substitute False


screen phone_map_screen(allow_travel=False):
    modal True
    zorder 100
    default inspected_id = current_room if current_room in ROOMS else "R57"

    key "K_ESCAPE" action Hide("phone_map_screen")

    add Solid("#000000cc")

    frame:
        background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))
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
                    action Hide("phone_map_screen")
                    xalign 1.0
                    padding (20, 8)
                    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(12, 10, 12, 10))
                    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(12, 10, 12, 10))
                    text_size 21
                    text_color "#f3efe6"
                    text_hover_color "#ffe094"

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


screen inventory_screen():
    modal True
    zorder 100

    add Solid("#000000aa")

    frame:
        background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))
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
                    action Hide("inventory_screen")
                    xalign 1.0
                    padding (20, 9)
                    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(12, 10, 12, 10))
                    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(12, 10, 12, 10))
                    text_size 22
                    text_color "#f3efe6"
                    text_hover_color "#ffe094"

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
                                        action Function(use_item, iid)
                                        xalign 1.0
                                        yalign 0.5
                                        padding (22, 10)
                                        idle_background Frame("gui/custom/btn_success_idle.png", Borders(12, 10, 12, 10))
                                        hover_background Frame("gui/custom/btn_success_hover.png", Borders(12, 10, 12, 10))
                                        text_size 22
                                        text_color "#f3efe6"
                                        text_hover_color "#ffffff"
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


screen room_explore_hub(loc_id, roam_target=None):
    zorder 20
    if (game_minutes >= 825 or pending_ending is not None or (roam_target is not None and game_minutes >= roam_target)) and not renpy.get_screen("breathe_dialog_screen") and not renpy.get_screen("inventory_screen"):
        timer 0.01 action Return(("check_state", None))

    $ is_place = loc_id in PLACES
    $ ldata = PLACES[loc_id] if is_place else ROOMS[loc_id]

    ## Khung trái: Hành động tại vị trí hiện tại / Các cửa phòng (siêu gọn, căn giữa theo chiều cao)
    frame:
        background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))
        xpos 20
        yalign 0.5
        xsize 340
        ysize 520
        padding (14, 14)

        vbox:
            spacing 8
            xfill True

            text "{} ({})".format(ldata["name"], loc_id) size 19 color "#f5c469" bold True substitute False
            if is_place:
                text ldata.get("note", "") size 14 color "#c7d3dc" substitute False
            else:
                text "Bạn đang ở trong {}.".format(ldata["name"]) size 14 color "#c7d3dc" substitute False

            $ _left_vp_h = 335 if roam_target is not None else 385
            viewport:
                scrollbars "vertical"
                mousewheel True
                vscrollbar_unscrollable "hide"
                vscrollbar_xsize 8
                ysize _left_vp_h
                xfill True

                frame:
                    background None
                    padding (0, 0)
                    xfill True
                    yminimum _left_vp_h

                    vbox:
                        spacing 7
                        xfill True
                        yalign 0.5

                        if is_place:
                            if loc_id == "PGATE":
                                textbutton "Kiểm tra Cổng Chính":
                                    action Return(("gate", None))
                                    padding (12, 9)
                                    xfill True
                                    idle_background Frame("gui/custom/btn_success_idle.png" if (phase == "horror" and gate_unlocked) else "gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
                                    hover_background Frame("gui/custom/btn_success_hover.png" if (phase == "horror" and gate_unlocked) else "gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
                                    text_size 16
                                    text_color "#f3efe6"
                                    text_hover_color "#ffffff"

                            $ _here_rooms = ldata.get("rooms", [])
                            if _here_rooms:
                                text "CÁC PHÒNG TẠI ĐÂY:" size 15 color "#8ecae6" bold True substitute False
                                for rid in _here_rooms:
                                    $ rmeta = ROOMS[rid]
                                    $ rst = get_room_access_state(rid)
                                    $ rsubj = ROOM_TO_SUBJECT.get(rid)
                                    if rst == "curse":
                                        textbutton "Giải Lời Nguyền ({}): {}".format(rid, SUBJECT_META[rsubj]["name"]):
                                            substitute False
                                            action Return(("curse", (rsubj, rid)))
                                            padding (10, 8)
                                            xfill True
                                            idle_background Frame("gui/custom/btn_danger_idle.png", Borders(14, 12, 14, 12))
                                            hover_background Frame("gui/custom/btn_danger_hover.png", Borders(14, 12, 14, 12))
                                            text_size 15
                                            text_color "#ffe094"
                                            text_hover_color "#ffffff"
                                    elif rst in ("unlocked", "door_only"):
                                        $ _door_tag = " [Xem cửa]" if rst == "door_only" else ""
                                        textbutton "Vào {}: {}{}".format(rid, rmeta["name"], _door_tag):
                                            substitute False
                                            action Return(("enter_room", rid))
                                            padding (10, 8)
                                            xfill True
                                            idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
                                            hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
                                            text_size 15
                                            text_color "#dcfce7"
                                            text_hover_color "#ffe094"
                                    elif rst == "locked_no_interior":
                                        textbutton "{}: {} [Cửa đóng]".format(rid, rmeta["name"]):
                                            substitute False
                                            action Return(("no_interior_msg", rid))
                                            padding (10, 8)
                                            xfill True
                                            idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
                                            hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
                                            text_size 15
                                            text_color "#94a3b8"
                                            text_hover_color "#cbd5e1"
                                    else:
                                        textbutton "{}: {} [Khóa]".format(rid, rmeta["name"]):
                                            substitute False
                                            action Return(("locked_msg", rid))
                                            padding (10, 8)
                                            xfill True
                                            idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
                                            hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
                                            text_size 15
                                            text_color "#64748b"
                                            text_hover_color "#94a3b8"
                            elif loc_id != "PGATE":
                                text "Lối đi ngoài trời. Chọn hướng di chuyển ở bảng bên phải." size 15 color "#9fb0bd" xalign 0.5 text_align 0.5 substitute False
                        else:
                            if loc_id == "R57":
                                textbutton "Đổi góc nhìn ({})".format("Góc 1" if stem_view == "R57_1" else "Góc 2 — Cây thông"):
                                    substitute False
                                    action Return(("toggle_stem", None))
                                    padding (10, 8)
                                    xfill True
                                    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
                                    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
                                    text_size 15
                                    text_color "#f3efe6"
                                    text_hover_color "#ffe094"

                            if loc_id == "R54":
                                textbutton "Kiểm tra Cổng Phụ":
                                    action Return(("loot", loc_id))
                                    padding (10, 9)
                                    xfill True
                                    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
                                    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
                                    text_size 15
                                    text_color "#f3efe6"
                                    text_hover_color "#ffe094"
                            elif loc_id in LOOTABLE_ROOMS and loc_id not in looted_spots:
                                textbutton "Lục tìm vật phẩm (+5 phút)":
                                    action Return(("loot", loc_id))
                                    padding (10, 9)
                                    xfill True
                                    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
                                    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
                                    text_size 15
                                    text_color "#f3efe6"
                                    text_hover_color "#ffe094"
                            elif loc_id in looted_spots:
                                text "Bạn đã kiểm tra kỹ phòng này rồi." size 15 color "#7ad3a4" xalign 0.5 text_align 0.5 substitute False
                            else:
                                text "Trong phòng chỉ có bàn ghế trống, không có gì đặc biệt." size 15 color "#9fb0bd" xalign 0.5 text_align 0.5 substitute False

            if roam_target is not None:
                textbutton "Về Phòng STEM":
                    action Return(("end_roam", None))
                    xfill True
                    padding (12, 8)
                    idle_background Frame("gui/custom/btn_success_idle.png", Borders(12, 10, 12, 10))
                    hover_background Frame("gui/custom/btn_success_hover.png", Borders(12, 10, 12, 10))
                    text_size 16
                    text_color "#f3efe6"
                    text_hover_color "#ffffff"

    ## Khung phải: Di chuyển giữa các điểm P hoặc bước ra khỏi phòng R (siêu gọn, căn giữa theo chiều cao)
    frame:
        background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))
        xpos 1560
        yalign 0.5
        xsize 340
        ysize 520
        padding (14, 14)

        vbox:
            spacing 8
            xfill True
            if is_place:
                text "DI CHUYỂN (+1p, -1% Hunger)" size 16 color "#8ecae6" bold True substitute False
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 8
                    ysize 445
                    xfill True
                    frame:
                        background None
                        padding (0, 0)
                        xfill True
                        yminimum 445
                        vbox:
                            spacing 7
                            xfill True
                            yalign 0.5
                            for nid in ldata["connections"]:
                                $ ndata = PLACES[nid]
                                $ _has_curse_here = any(get_room_access_state(rr) == "curse" for rr in ndata.get("rooms", []))
                                $ _tag = " [!]" if _has_curse_here else ""
                                $ btn_idle = "gui/custom/btn_danger_idle.png" if _has_curse_here else "gui/custom/btn_pill_idle.png"
                                $ btn_hov = "gui/custom/btn_danger_hover.png" if _has_curse_here else "gui/custom/btn_pill_hover.png"
                                textbutton "→ {}: {}{}".format(nid, ndata["name"], _tag):
                                    substitute False
                                    action Return(("move_place", nid))
                                    padding (10, 8)
                                    xfill True
                                    idle_background Frame(btn_idle, Borders(12, 10, 12, 10))
                                    hover_background Frame(btn_hov, Borders(12, 10, 12, 10))
                                    text_size 15
                                    text_color ("#ffe094" if _has_curse_here else "#f3efe6")
                                    text_hover_color "#ffe094"
            else:
                text "LỐI RA NGOÀI (0 phút)" size 16 color "#8ecae6" bold True substitute False
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 8
                    ysize 445
                    xfill True
                    frame:
                        background None
                        padding (0, 0)
                        xfill True
                        yminimum 445
                        vbox:
                            spacing 7
                            xfill True
                            yalign 0.5
                            $ _exits = ldata.get("exits", [])
                            for eid in _exits:
                                $ edata = PLACES[eid]
                                textbutton "← Ra: {} ({})".format(edata["name"], eid):
                                    substitute False
                                    action Return(("exit_room", eid))
                                    padding (10, 8)
                                    xfill True
                                    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(12, 10, 12, 10))
                                    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(12, 10, 12, 10))
                                    text_size 15
                                    text_color "#f3efe6"
                                    text_hover_color "#ffe094"


screen gate_keypad_screen():
    modal True
    zorder 110
    default code = ""

    add Solid("#000000cc")

    frame:
        background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))
        xalign 0.5
        yalign 0.5
        xsize 540
        padding (32, 28)

        vbox:
            spacing 18
            xalign 0.5

            text "KHÓA CỔNG CHÍNH" size 30 color "#f5c469" bold True xalign 0.5 substitute False
            text "Nhập mã số 4 chữ số thu thập từ 4 môn bắt buộc" size 20 color "#9fb0bd" xalign 0.5 substitute False

            frame:
                background "#070c11"
                padding (20, 14)
                xfill True
                $ padded = (code + "____")[:4]
                text "[{}]  [{}]  [{}]  [{}]".format(padded[0], padded[1], padded[2], padded[3]) size 36 color "#8ecae6" bold True xalign 0.5 substitute False

            grid 3 4:
                spacing 12
                xalign 0.5
                for d in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
                    textbutton d:
                        action If(len(code) < 4, SetScreenVariable("code", code + d))
                        xysize (120, 68)
                        idle_background Frame("gui/custom/btn_pill_idle.png", Borders(12, 10, 12, 10))
                        hover_background Frame("gui/custom/btn_pill_hover.png", Borders(12, 10, 12, 10))
                        text_size 28
                        text_color "#f3efe6"
                        text_hover_color "#ffe094"
                        text_xalign 0.5
                        text_yalign 0.5
                textbutton "Xóa":
                    action SetScreenVariable("code", code[:-1])
                    xysize (120, 68)
                    idle_background Frame("gui/custom/btn_danger_idle.png", Borders(12, 10, 12, 10))
                    hover_background Frame("gui/custom/btn_danger_hover.png", Borders(12, 10, 12, 10))
                    text_size 22
                    text_color "#f3efe6"
                    text_hover_color "#ffffff"
                    text_xalign 0.5
                    text_yalign 0.5
                textbutton "0":
                    action If(len(code) < 4, SetScreenVariable("code", code + "0"))
                    xysize (120, 68)
                    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(12, 10, 12, 10))
                    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(12, 10, 12, 10))
                    text_size 28
                    text_color "#f3efe6"
                    text_hover_color "#ffe094"
                    text_xalign 0.5
                    text_yalign 0.5
                textbutton "OK":
                    action If(code == "2512", Return(True), [Notify("Sai mã số! Kiểm tra lại mã ở thanh HUD."), SetScreenVariable("code", "")])
                    xysize (120, 68)
                    idle_background Frame("gui/custom/btn_success_idle.png", Borders(12, 10, 12, 10))
                    hover_background Frame("gui/custom/btn_success_hover.png", Borders(12, 10, 12, 10))
                    text_size 24
                    text_color "#f3efe6"
                    text_hover_color "#ffffff"
                    text_xalign 0.5
                    text_yalign 0.5

            textbutton "Quay lại":
                action Return(False)
                xalign 0.5
                padding (24, 10)
                idle_background Frame("gui/custom/btn_pill_idle.png", Borders(12, 10, 12, 10))
                hover_background Frame("gui/custom/btn_pill_hover.png", Borders(12, 10, 12, 10))
                text_size 22
                text_color "#f3efe6"
                text_hover_color "#ffe094"


screen breathe_dialog_screen(line_text):
    modal True
    zorder 120

    key "dismiss" action Hide("breathe_dialog_screen")

    button:
        xysize (1920, 1080)
        padding (0, 0)
        background None
        action Hide("breathe_dialog_screen")

        window:
            style "window"

            window:
                style "namebox"
                text "Bạn" style "say_label" color "#90e0ef" substitute False

            text line_text style "say_dialogue" substitute False

            text "[[Click hoặc bấm Space/Z để tiếp tục]" size 19 color "#9fb0bd" xpos 1680 xanchor 1.0 ypos 174 substitute False


screen stage_prompt_screen(prompt_fmt, choices, target_minutes):
    zorder 20

    if (game_minutes >= target_minutes or game_minutes >= 420 or pending_ending is not None) and not renpy.get_screen("breathe_dialog_screen") and not renpy.get_screen("inventory_screen") and not renpy.get_screen("phone_map_screen"):
        timer 0.01 action Return("time_up")

    $ _prompt_txt = prompt_fmt.format(cur=format_game_time())
    window:
        style "window"
        text _prompt_txt style "say_dialogue" substitute False

    vbox:
        style_prefix "choice"
        for label_txt, ret_val in choices:
            textbutton label_txt:
                substitute False
                action Return(ret_val)
