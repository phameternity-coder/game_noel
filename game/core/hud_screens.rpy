## Giao diện HUD sinh tồn, Bản đồ điện thoại, Túi đồ, Thành tựu, Khám phá phòng & Bàn phím Cổng

screen survival_hud():
    zorder 50

    ## Hiệu ứng tuyết rơi nhẹ (tắt nếu bật Giảm hiệu ứng nhấp nháy)
    if not persistent.reduce_motion:
        text "❄      ❄            ❄       ❄" size 26 color "#ffffff55" xpos 180 at snow_drift substitute False
        text "  ❄         ❄               ❄" size 22 color "#bae6fd55" xpos 1320 at snow_drift substitute False

    ## Cảnh báo 06:30 hoặc Stress cao trong pha kinh dị
    if phase == "horror" and game_minutes >= 810:
        frame:
            background "#7f1d1dcc"
            xpos 0
            ypos 106
            xsize 1920
            padding (20, 8)
            text "⚠ 06:30 SẮP HẾT GIỜ! Hãy nhập mã thoát ra Cổng Chính trước 06:45!" size 24 color "#fef08a" bold True xalign 0.5 substitute False

    ## Thanh HUD chính phía trên
    frame:
        background "#090f1ed9"
        xpos 0
        ypos 0
        xsize 1920
        ysize 104
        padding (28, 12)

        hbox:
            spacing 28
            yalign 0.5
            xfill True

            ## Trái: Thanh Stress & Hunger
            vbox:
                spacing 8
                xsize 520
                hbox:
                    spacing 12
                    text "Stress:" size 22 color "#e2e8f0" bold True xsize 95 substitute False
                    bar:
                        value StaticValue(stress, 100)
                        xsize 280
                        ysize 20
                        left_bar Solid("#ef4444" if stress >= 80 else ("#f59e0b" if stress >= 65 else "#38bdf8"))
                        right_bar Solid("#1e293b")
                    text "{}%".format(stress) size 22 color ("#fca5a5" if stress >= 65 else "#f8fafc") bold True substitute False
                hbox:
                    spacing 12
                    text "Hunger:" size 22 color "#e2e8f0" bold True xsize 95 substitute False
                    bar:
                        value StaticValue(hunger, 100)
                        xsize 280
                        ysize 20
                        left_bar Solid("#ef4444" if hunger <= 25 else ("#f59e0b" if hunger <= 45 else "#22c55e"))
                        right_bar Solid("#1e293b")
                    text "{}%".format(hunger) size 22 color ("#fca5a5" if hunger <= 25 else "#f8fafc") bold True substitute False

            ## Giữa: Đồng hồ, Pha, Vị trí & Mã cổng
            vbox:
                spacing 4
                xsize 680
                hbox:
                    spacing 18
                    text "🕒 {}".format(format_game_time()) size 28 color "#fde047" bold True substitute False
                    text "| {}".format(get_phase_label()) size 22 color "#cbd5e1" yalign 0.5 substitute False
                    text "| Mã: [{}][{}][{}][{}]".format(gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3]) size 24 color "#93c5fd" bold True yalign 0.5 substitute False
                $ cur_rname = ROOMS.get(current_room, {}).get("name", current_room)
                text "📍 {} ({})  |  Đã giải: {}/4 chính, {}/8 phụ".format(cur_rname, current_room, count_mandatory_solved(), count_electives_solved()) size 20 color "#94a3b8" substitute False

            ## Phải: Các nút mở nhanh
            hbox:
                spacing 12
                yalign 0.5
                textbutton "📱 Bản đồ":
                    action Show("phone_map_screen", allow_travel=False)
                    padding (18, 10)
                    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
                    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
                    text_size 21
                    text_color "#f8fafc"
                    text_hover_color "#fde047"
                textbutton "🎒 Túi đồ":
                    action Show("inventory_screen")
                    padding (18, 10)
                    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
                    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
                    text_size 21
                    text_color "#f8fafc"
                    text_hover_color "#fde047"
                textbutton "💨 Hít thở":
                    action Function(breathe_deep)
                    padding (16, 10)
                    idle_background Frame("gui/custom/btn_success_idle.png", Borders(14, 12, 14, 12))
                    hover_background Frame("gui/custom/btn_success_hover.png", Borders(14, 12, 14, 12))
                    text_size 20
                    text_color "#d1fae5"


screen phone_map_screen(allow_travel=False):
    modal True
    zorder 100

    add Solid("#000000aa")

    frame:
        background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))
        xalign 0.5
        yalign 0.5
        xsize 1440
        ysize 900
        padding (36, 28)

        vbox:
            spacing 16
            xfill True

            hbox:
                xfill True
                text "📱 ĐIỆN THOẠI — SƠ ĐỒ TRƯỜNG QUỐC HỌC" size 34 color "#fde047" bold True substitute False
                textbutton "Đóng (Esc)":
                    action Hide("phone_map_screen")
                    xalign 1.0
                    padding (18, 8)
                    background "#334155"
                    hover_background "#475569"
                    text_size 22
                    text_color "#ffffff"

            hbox:
                spacing 28
                text "■ Đen: Chưa mở khóa" size 20 color "#94a3b8" substitute False
                text "⚠ Vàng/Đỏ: Đã biết vị trí lời nguyền (!)" size 20 color "#fbbf24" substitute False
                text "■ Sáng: Đã mở khóa" size 20 color "#4ade80" substitute False
                if allow_travel:
                    text "👉 Bấm vào phòng mở/có dấu ! để di chuyển nhanh" size 20 color "#38bdf8" bold True substitute False

            viewport:
                scrollbars "vertical"
                mousewheel True
                ysize 680
                xfill True

                vbox:
                    spacing 22
                    for zone_name in ZONE_ORDER:
                        frame:
                            background "#111c33"
                            padding (20, 16)
                            xfill True
                            vbox:
                                spacing 12
                                text zone_name size 24 color "#93c5fd" bold True substitute False
                                hbox:
                                    box_wrap True
                                    spacing 12
                                    for rid, rdata in ROOMS.items():
                                        if rdata["zone"] == zone_name:
                                            $ st = get_room_map_status(rid)
                                            $ subj = ROOM_TO_SUBJECT.get(rid)
                                            $ subj_txt = " ({})".format(SUBJECT_META[subj]["name"]) if subj else ""
                                            $ badge = " (!)" if st == "known_curse" else (" (ĐANG Ở ĐÂY)" if rid == current_room else "")
                                            $ bg_col = "#7c2d12" if st == "known_curse" else ("#14532d" if st == "unlocked" else "#0f172a")
                                            $ hov_col = "#9a3412" if st == "known_curse" else ("#166534" if st == "unlocked" else "#1e293b")
                                            $ txt_col = "#fef08a" if st == "known_curse" else ("#dcfce7" if st == "unlocked" else "#475569")
                                            if allow_travel and st != "locked" and rid != current_room:
                                                button:
                                                    action Return(("travel", rid))
                                                    background bg_col
                                                    hover_background hov_col
                                                    padding (14, 10)
                                                    xsize 415
                                                    text "{}: {}{}{}".format(rid, rdata["name"], subj_txt, badge) size 19 color txt_col substitute False
                                            else:
                                                button:
                                                    action Notify("{} ({}) — Trạng thái: {}".format(rdata["name"], rid, "Chưa mở khóa" if st == "locked" else ("Có lời nguyền" if st == "known_curse" else "Đã mở")))
                                                    background bg_col
                                                    hover_background hov_col
                                                    padding (14, 10)
                                                    xsize 415
                                                    text "{}: {}{}{}".format(rid, rdata["name"], subj_txt, badge) size 19 color txt_col substitute False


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
                text "🎒 TÚI ĐỒ & NHU YẾU PHẨM" size 34 color "#90e0ef" bold True substitute False
                textbutton "Đóng":
                    action Hide("inventory_screen")
                    xalign 1.0
                    padding (18, 8)
                    background "#334155"
                    hover_background "#475569"
                    text_size 22
                    text_color "#ffffff"

            text "Vật phẩm bí ẩn: {}/3   |   Phao cứu sinh: {}".format(len(found_hidden_items), inventory.get("cheat_sheet", 0)) size 22 color "#fde047" substitute False

            hbox:
                spacing 14
                for kid, klabel in HIDDEN_ITEM_LABELS.items():
                    $ got_it = kid in found_hidden_items
                    frame:
                        background ("#1e3a2f" if got_it else "#1e293b")
                        padding (14, 10)
                        text ("✔ " + klabel if got_it else "✖ ??? (Chưa tìm thấy)") size 19 color ("#86efac" if got_it else "#64748b") substitute False

            viewport:
                scrollbars "vertical"
                mousewheel True
                ysize 500
                xfill True

                vbox:
                    spacing 12
                    $ has_consumable = False
                    for iid, qty in inventory.items():
                        $ idef = ITEM_DEFS.get(iid)
                        if idef and idef.get("consumable") and qty > 0:
                            $ has_consumable = True
                            frame:
                                background "#162033"
                                padding (18, 12)
                                xfill True
                                hbox:
                                    xfill True
                                    vbox:
                                        spacing 4
                                        text "{} (Còn: {})".format(idef["name"], qty) size 24 color "#ffffff" bold True substitute False
                                        text idef["desc"] size 19 color "#94a3b8" substitute False
                                    textbutton "Sử dụng":
                                        action Function(use_item, iid)
                                        xalign 1.0
                                        yalign 0.5
                                        padding (22, 10)
                                        background "#0284c7"
                                        hover_background "#0369a1"
                                        text_size 22
                                        text_color "#ffffff"
                    if not has_consumable:
                        text "Hiện bạn không còn thực phẩm/nước uống nào trong túi!" size 24 color "#94a3b8" substitute False


screen achievements_screen():
    tag menu

    use game_menu(_("Thành tựu"), scroll="viewport"):
        vbox:
            spacing 16
            text "Đã mở khóa: {}/{}".format(len(persistent.achievements), len(ACHIEVEMENTS)) size 28 color "#fde047" bold True substitute False

            for aid, (atitle, adesc) in ACHIEVEMENTS.items():
                $ unlocked = aid in persistent.achievements
                frame:
                    background ("#14332b" if unlocked else "#161f30")
                    padding (20, 14)
                    xfill True
                    vbox:
                        spacing 6
                        text ("🏆 " + atitle if unlocked else "🔒 " + atitle) size 26 color ("#4ade80" if unlocked else "#94a3b8") bold True substitute False
                        $ shown_desc = adesc if (unlocked or aid != "hidden_end") else "Khám phá bí mật ẩn giấu trong ngôi trường đêm Giáng sinh."
                        text shown_desc size 21 color ("#e2e8f0" if unlocked else "#64748b") substitute False


screen room_explore_hub(room_id):
    zorder 20
    $ rdata = ROOMS[room_id]
    $ subj = ROOM_TO_SUBJECT.get(room_id)
    $ has_curse = subj and (subj in known_subjects) and (subj not in solved_subjects)
    $ st = get_room_map_status(room_id)
    $ can_loot = (st == "unlocked") and (room_id not in looted_spots) and (room_id not in ("R01", "R02", "R06", "R08", "R12", "R16", "R17", "R23"))

    ## Khung điều khiển nằm ở khoảng giữa màn hình (tránh HUD trên y<110 và vùng chết dưới y>740)
    frame:
        background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))
        xpos 80
        ypos 165
        xsize 820
        padding (28, 22)

        vbox:
            spacing 14
            text "📍 {} ({})".format(rdata["name"], room_id) size 30 color "#fde047" bold True substitute False
            text rdata["photo_note"] size 20 color "#cbd5e1" substitute False

            if has_curse:
                text "⚠ Cửa phòng bị phong ấn bởi Lời Nguyền Môn Học!" size 22 color "#f87171" bold True substitute False
                textbutton "⚔ Giải Lời Nguyền: {}".format(SUBJECT_META[subj]["name"]):
                    action Return(("curse", subj))
                    padding (22, 14)
                    idle_background Frame("gui/custom/btn_danger_idle.png", Borders(14, 12, 14, 12))
                    hover_background Frame("gui/custom/btn_danger_hover.png", Borders(14, 12, 14, 12))
                    text_size 24
                    text_color "#ffffff"
            elif can_loot:
                textbutton "🔍 Lục tìm vật phẩm / manh mối tại đây (+5 phút)":
                    action Return(("loot", room_id))
                    padding (20, 13)
                    idle_background Frame("gui/custom/btn_pill_idle.png", Borders(14, 12, 14, 12))
                    hover_background Frame("gui/custom/btn_pill_hover.png", Borders(14, 12, 14, 12))
                    text_size 22
                    text_color "#ffffff"
                    text_hover_color "#fde047"
            elif room_id in looted_spots:
                text "✔ Bạn đã lục tìm kỹ khu vực này rồi." size 20 color "#86efac" substitute False

            if room_id == "R23":
                if gate_unlocked:
                    textbutton "🔐 Nhập mã Cổng Chính để thoát":
                        action Return(("gate", None))
                        padding (22, 14)
                        idle_background Frame("gui/custom/btn_success_idle.png", Borders(14, 12, 14, 12))
                        hover_background Frame("gui/custom/btn_success_hover.png", Borders(14, 12, 14, 12))
                        text_size 24
                        text_color "#ffffff"
                else:
                    text "🔒 Cổng Chính đang khóa. Cần giải đủ 4 môn bắt buộc (Văn, Anh, Sử, Toán) để lấy đủ 4 chữ số!" size 21 color "#fca5a5" substitute False

            hbox:
                spacing 12
                textbutton "📱 Dùng Bản đồ đi nhanh":
                    action Return(("open_map", None))
                    padding (16, 10)
                    background "#334155"
                    hover_background "#475569"
                    text_size 20
                    text_color "#f8fafc"
                textbutton "🎒 Mở Túi đồ":
                    action Show("inventory_screen")
                    padding (16, 10)
                    background "#334155"
                    hover_background "#475569"
                    text_size 20
                    text_color "#f8fafc"

    ## Bảng di chuyển các điểm liền kề bên phải
    frame:
        background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))
        xpos 960
        ypos 165
        xsize 880
        padding (28, 22)

        vbox:
            spacing 12
            text "🧭 DI CHUYỂN LIỀN KỀ (+2 phút)" size 26 color "#90e0ef" bold True substitute False
            for nid in rdata["connections"]:
                $ ndata = ROOMS[nid]
                $ nst = get_room_map_status(nid)
                $ nsubj = ROOM_TO_SUBJECT.get(nid)
                $ ntag = " (⚠ Lời nguyền)" if nst == "known_curse" else (" (🔒 Khóa)" if nst == "locked" else "")
                $ btn_bg = "#7c2d12" if nst == "known_curse" else ("#1e293b" if nst == "unlocked" else "#0f172a")
                $ btn_hov = "#9a3412" if nst == "known_curse" else ("#334155" if nst == "unlocked" else "#1e293b")
                textbutton "→ {}: {}{}".format(nid, ndata["name"], ntag):
                    action Return(("move", nid))
                    padding (16, 11)
                    xfill True
                    background btn_bg
                    hover_background btn_hov
                    text_size 21
                    text_color ("#fef08a" if nst == "known_curse" else ("#f8fafc" if nst == "unlocked" else "#64748b"))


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

            text "🔐 KHÓA CỔNG CHÍNH" size 30 color "#fde047" bold True xalign 0.5 substitute False
            text "Nhập mã số 4 chữ số thu thập từ 4 môn bắt buộc" size 20 color "#94a3b8" xalign 0.5 substitute False

            frame:
                background "#020617"
                padding (20, 14)
                xfill True
                $ padded = (code + "____")[:4]
                text "[{}]  [{}]  [{}]  [{}]".format(padded[0], padded[1], padded[2], padded[3]) size 36 color "#38bdf8" bold True xalign 0.5 substitute False

            grid 3 4:
                spacing 12
                xalign 0.5
                for d in ["1", "2", "3", "4", "5", "6", "7", "8", "9"]:
                    textbutton d:
                        action If(len(code) < 4, SetScreenVariable("code", code + d))
                        xysize (120, 68)
                        background "#1e293b"
                        hover_background "#334155"
                        text_size 28
                        text_color "#ffffff"
                        text_xalign 0.5
                        text_yalign 0.5
                textbutton "Xóa":
                    action SetScreenVariable("code", code[:-1])
                    xysize (120, 68)
                    background "#7f1d1d"
                    hover_background "#991b1b"
                    text_size 22
                    text_color "#ffffff"
                    text_xalign 0.5
                    text_yalign 0.5
                textbutton "0":
                    action If(len(code) < 4, SetScreenVariable("code", code + "0"))
                    xysize (120, 68)
                    background "#1e293b"
                    hover_background "#334155"
                    text_size 28
                    text_color "#ffffff"
                    text_xalign 0.5
                    text_yalign 0.5
                textbutton "OK":
                    action If(code == "2512", Return(True), [Notify("Sai mã số! Kiểm tra lại mã ở thanh HUD."), SetScreenVariable("code", "")])
                    xysize (120, 68)
                    background "#15803d"
                    hover_background "#16a34a"
                    text_size 24
                    text_color "#ffffff"
                    text_xalign 0.5
                    text_yalign 0.5

            textbutton "Quay lại":
                action Return(False)
                xalign 0.5
                padding (24, 10)
                background "#334155"
                hover_background "#475569"
                text_size 22
                text_color "#ffffff"
