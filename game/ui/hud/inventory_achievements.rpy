## Inventory & Achievements modal screens (0px Survival Sandbox Grid + OMORI Sketchbook)

init python:
    INV_RELIC_INFO = {
        "key_id_card": (
            "[ID]",
            "Một tấm thẻ học sinh cũ bị gạch chéo tên bằng bút mực đỏ, mặt sau còn hằn mã số HS-2412-00 bị cào xước.",
        ),
        "key_exam_5": (
            "[5đ]",
            "Bài kiểm tra điểm 5 nhàu nát với nét chữ run rẩy - phía sau chi chít vết tẩy xóa của một người sợ bị bỏ lại.",
        ),
        "key_sedative": (
            "[Rx]",
            "Vỏ lọ thuốc an thần đã cạn sạch tìm thấy trong ngăn tủ Phòng Bộ môn, nhãn sau gạch kín ngày đếm ngược tới 25/12.",
        ),
    }

    def inv_item_meta(iid, qty=None):
        idef = ITEM_DEFS.get(iid)
        if not idef:
            return {
                "cat": "Kỷ vật",
                "cat_col": "#86efac",
                "chips": [("Kỷ vật quan trọng", "#86efac"), ("Mảnh ghép sự thật", "#f2c96b")],
            }
        if iid == "cheat_sheet":
            q_lbl = "{}/5 {}".format(qty, __("phao")) if qty is not None else __("Tối đa 5 phao/ô")
            if globals().get("phase", "morning") == "horror":
                return {
                    "cat": "Hỗ trợ thi",
                    "cat_col": "#93c5fd",
                    "chips": [("Bỏ 2 đáp án sai", "#f2c96b"), ("Dùng trong đề thi", "#93c5fd"), (q_lbl, "#cbd5e1")],
                }
            return {
                "cat": "Tài liệu thi",
                "cat_col": "#93c5fd",
                "chips": [("Gian lận khi thi", "#f2c96b"), ("Giấu kỹ trong cặp", "#93c5fd"), (q_lbl, "#cbd5e1")],
            }
        if iid == "mystery_bear":
            return {
                "cat": "Vật phẩm bí ẩn",
                "cat_col": "#c084fc",
                "chips": [("Tức thì (0 phút)", "#93c5fd"), ("Phát âm thanh lạ", "#c084fc"), ("1 món / 1 ô", "#cbd5e1")],
            }
        if iid in ("water", "half_water", "tea", "milk"):
            cat, ccol = "Nước uống", "#7dd3fc"
        elif iid in ("snack", "bread", "candy"):
            cat, ccol = "Đồ ăn", "#f2c96b"
        else:
            cat, ccol = "Vật phẩm lạ", "#ff8c99"

        chips = []
        if idef.get("random_effect"):
            chips.append(("Hiệu ứng ngẫu nhiên", "#f2c96b"))
            chips.append(("Tức thì (0 phút)", "#93c5fd"))
            chips.append(("1 món / 1 ô", "#cbd5e1"))
            return {"cat": cat, "cat_col": ccol, "chips": chips}
        if idef.get("ending"):
            chips.append(("Không rõ thành phần", "#a8b2bd"))
            chips.append(("Tức thì (0 phút)", "#93c5fd"))
            chips.append(("1 món / 1 ô", "#cbd5e1"))
            return {"cat": cat, "cat_col": ccol, "chips": chips}

        st = idef.get("stress", 0)
        hu = idef.get("hunger", 0)
        tm = idef.get("time", 0)
        if st < 0:
            chips.append(("{}% {}".format(st, __("Căng thẳng")), "#86efac"))
        elif st > 0:
            chips.append(("+{}% {}".format(st, __("Căng thẳng")), "#ff8c99"))
        if hu > 0:
            chips.append(("+{}% {}".format(hu, __("Độ no")), "#86efac"))
        elif hu < 0:
            chips.append(("{}% {}".format(hu, __("Độ no")), "#ff8c99"))
        if tm > 0:
            chips.append(("{} {}".format(tm, __("phút")), "#f2c96b"))
        else:
            chips.append(("Tức thì (0 phút)", "#93c5fd"))

        if iid == "water":
            if qty == 1:
                chips.append((__("Còn 1/2 ngụm"), "#7dd3fc"))
            else:
                chips.append((__("Chai đầy (2/2 ngụm)"), "#7dd3fc"))
        elif iid == "bread" and qty is not None:
            chips.append((__("Còn {}/4 phần").format(qty), "#fde68a"))
        elif iid == "snack" and qty is not None:
            chips.append((__("Còn {}/2 phần").format(qty), "#fde68a"))
        elif iid == "candy" and qty is not None:
            chips.append((__("Xếp {}/5 viên").format(qty), "#fde68a"))
        else:
            chips.append((__("1 món / 1 ô"), "#cbd5e1"))

        return {"cat": cat, "cat_col": ccol, "chips": chips}

    def inv_slot_badge(iid, qty):
        if iid in ("water", "snack"):
            return "{}/2".format(qty)
        if iid == "bread":
            return "{}/4".format(qty)
        return "x{}".format(qty)

    def inv_slot_detail_line(iid, qty):
        if iid == "water":
            if qty == 1:
                return __("Còn nửa chai (1/2 ngụm) · Có thể gộp thêm nửa chai thành 1 chai đầy")
            return __("Chai đầy (2/2 ngụm) · Mỗi chai chiếm 1 ô")
        if iid == "bread":
            return __("Còn {}/4 phần · Mỗi ổ bánh mì chiếm 1 ô").format(qty)
        if iid == "snack":
            return __("Còn {}/2 phần · Mỗi bì snack chiếm 1 ô").format(qty)
        if iid == "candy":
            return __("Đang có: {}/5 viên · Bấm Vứt đi sẽ bỏ từng viên").format(qty)
        if iid == "cheat_sheet":
            return __("Đang có: {}/5 phao · Bấm Vứt đi sẽ bỏ từng tờ").format(qty)
        return __("Đang có: x1 · Vật phẩm đơn (1 món / 1 ô)")


screen inventory_screen():
    modal True
    zorder 100
    default selected_slot = None
    $ _is_horror = (phase == "horror")
    $ _is_phone_inv = ux_is_phone_ui()
    $ _inv_rm = ui_effective_reduce_motion(persistent.reduce_motion)
    $ _inv_bg = ui_panel_bg(phase, _inv_rm)
    $ _inv_w = 1380 if _is_phone_inv else 1240
    $ _inv_h = 910 if _is_phone_inv else 850
    $ _slot_sz = 118 if _is_phone_inv else 112

    $ _slots = _ensure_inv_slots()
    $ _valid_relics = [k for k in HIDDEN_ITEM_LABELS if k in found_hidden_items]
    $ _sel_slot = None
    if isinstance(selected_slot, int) and 0 <= selected_slot < len(_slots):
        $ _sel_slot = selected_slot
    elif isinstance(selected_slot, str) and selected_slot in _valid_relics:
        $ _sel_slot = selected_slot
    elif _slots:
        $ _sel_slot = 0
    elif _valid_relics:
        $ _sel_slot = _valid_relics[0]

    key "K_ESCAPE" action Hide("inventory_screen")
    key "game_menu" action Hide("inventory_screen")

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not _inv_rm else ui_no_motion):
        style ("hud_panel_horror" if _is_horror else "hud_panel")
        background _inv_bg
        xalign 0.5
        yalign 0.5
        xsize _inv_w
        ysize _inv_h
        padding (36, 26)

        vbox:
            spacing 14
            xfill True
            yfill True

            hbox:
                xfill True
                hbox:
                    spacing 12
                    yalign 0.5
                    add "gui/custom/icon_backpack.png" yalign 0.5
                    text _("TÚI ĐỒ & NHU YẾU PHẨM") font FONT_DISPLAY_FALLBACK size (35 if _is_phone_inv else 32) color ("#ff6b78" if _is_horror else "#f2c96b") yalign 0.5
                textbutton _("Đóng (Esc)"):
                    style "hud_btn_pill"
                    action Hide("inventory_screen")
                    xalign 1.0
                    padding (24, 11)
                    text_size (27 if _is_phone_inv else 25)

            add Solid("#f4efe624") xsize (_inv_w - 72) ysize 1

            if _is_horror:
                $ _inv_note = (__("Ghi chú góc giấy: Ngôi sao trên cây thông vẫn còn bám bụi.") if not cleaned_star else (__("Ghi chú góc giấy: Còn mảnh ký ức bị rơi ở hành lang cũ ({}/3).").format(len(found_hidden_items)) if len(found_hidden_items) < 3 else (__("Ghi chú góc giấy: Nhịp tim quá bình thản... màn sương chưa mở.") if stress <= 65 else __("Ghi chú góc giấy: Mọi mảnh ghép đã đủ - hãy quay về gốc cây thông."))))
                text _inv_note font FONT_MONO_FALLBACK size (21 if _is_phone_inv else 18) color "#ff8c99" substitute False

            hbox:
                spacing 20
                xfill True
                yfill True

                ## CỘT TRÁI: Lưới 12 ô hành trang kiểu Sandbox + 3 ô Kỷ vật bí ẩn
                frame:
                    style "hud_card"
                    xsize (580 if _is_phone_inv else 548)
                    yfill True
                    padding (20, 16)

                    vbox:
                        spacing 12
                        xfill True

                        hbox:
                            xfill True
                            text _("LƯỚI HÀNH TRANG") font FONT_MONO_BOLD size (18 if _is_phone_inv else 15) kerning 1 color "#f2c96b" yalign 0.5
                            text "{}/{} {}".format(len(_slots), INV_MAX_SLOTS, __("ô đang dùng")) font FONT_MONO_FALLBACK size (18 if _is_phone_inv else 15) color ("#ff8c99" if len(_slots) >= INV_MAX_SLOTS else "#94a3b8") xalign 1.0 yalign 0.5 substitute False

                        grid 4 3:
                            spacing 14
                            xalign 0.5
                            for slot_i in range(12):
                                if slot_i < len(_slots):
                                    $ _slot = _slots[slot_i]
                                    $ _iid = _slot["id"]
                                    $ _qty = _slot["qty"]
                                    $ _disp_iid = "half_water" if (_iid == "water" and _qty == 1) else _iid
                                    $ _item_img = get_item_image_path(_disp_iid)
                                    $ _is_sel = (_sel_slot == slot_i)
                                    $ _idle_slot = "gui/custom/slot_selected.png" if _is_sel else ("gui/custom/slot_horror_idle.png" if _is_horror else "gui/custom/slot_idle.png")
                                    button:
                                        xysize (_slot_sz, _slot_sz)
                                        padding (0, 0)
                                        alt __(ITEM_DEFS[_disp_iid]["name"])
                                        idle_background Frame(_idle_slot, Borders(8, 8, 8, 8))
                                        hover_background Frame("gui/custom/slot_selected.png" if _is_sel else "gui/custom/slot_hover.png", Borders(8, 8, 8, 8))
                                        hover_sound "audio/sfx/hover.ogg"
                                        activate_sound "audio/sfx/click.ogg"
                                        action SetScreenVariable("selected_slot", slot_i)

                                        fixed:
                                            xysize (_slot_sz, _slot_sz)
                                            if renpy.loadable(_item_img):
                                                add Transform(_item_img, xysize=(64, 64)) xalign 0.5 yalign 0.46
                                            else:
                                                text "?" size 30 color "#8ecae6" bold True xalign 0.5 yalign 0.46 substitute False
                                            text inv_slot_badge(_iid, _qty) font FONT_MONO_BOLD size (21 if _is_phone_inv else 18) color ("#ffe49e" if _qty > 1 else "#cbd5e1") outlines [(2, "#05070af5", 0, 0)] xpos (_slot_sz - 12) xanchor 1.0 ypos (_slot_sz - 10) yanchor 1.0 substitute False
                                else:
                                    frame:
                                        xysize (_slot_sz, _slot_sz)
                                        padding (0, 0)
                                        background Frame("gui/custom/slot_empty.png", Borders(8, 8, 8, 8))
                                        null

                        add Solid("#f4efe624") xsize (540 if _is_phone_inv else 508) ysize 1

                        hbox:
                            xfill True
                            text _("KỶ VẬT BÍ ẨN") font FONT_MONO_BOLD size (18 if _is_phone_inv else 15) kerning 1 color "#f2c96b" yalign 0.5
                            text "{}/3".format(len(found_hidden_items)) font FONT_MONO_BOLD size (18 if _is_phone_inv else 15) color ("#86efac" if len(found_hidden_items) == 3 else "#94a3b8") xalign 1.0 yalign 0.5 substitute False

                        hbox:
                            spacing 16
                            xalign 0.5
                            for kid, klabel in HIDDEN_ITEM_LABELS.items():
                                $ _got = (kid in found_hidden_items)
                                $ _is_rsel = (_sel_slot == kid)
                                if _got:
                                    $ _rbadge, _rdesc = INV_RELIC_INFO.get(kid, ("[?]", ""))
                                    button:
                                        xysize (_slot_sz, _slot_sz)
                                        padding (4, 4)
                                        alt __(klabel)
                                        idle_background Frame("gui/custom/slot_selected.png" if _is_rsel else "gui/custom/slot_relic_found.png", Borders(8, 8, 8, 8))
                                        hover_background Frame("gui/custom/slot_selected.png" if _is_rsel else "gui/custom/slot_hover.png", Borders(8, 8, 8, 8))
                                        hover_sound "audio/sfx/hover.ogg"
                                        activate_sound "audio/sfx/click.ogg"
                                        action SetScreenVariable("selected_slot", kid)

                                        vbox:
                                            spacing 4
                                            xalign 0.5
                                            yalign 0.5
                                            text _rbadge font FONT_MONO_BOLD size (26 if _is_phone_inv else 24) color "#86efac" xalign 0.5 substitute False
                                            text _("Đã có") font FONT_HAND_FALLBACK size (18 if _is_phone_inv else 15) color "#d1fae5" xalign 0.5
                                else:
                                    frame:
                                        xysize (_slot_sz, _slot_sz)
                                        padding (4, 4)
                                        background Frame("gui/custom/slot_relic_locked.png", Borders(8, 8, 8, 8))
                                        text "?" font FONT_MONO_BOLD size 28 color "#64748b" xalign 0.5 yalign 0.5 substitute False

                ## CỘT PHẢI: Khung soi chi tiết vật phẩm (Inspector Panel)
                frame:
                    style ("hud_card_horror" if _is_horror else "hud_card")
                    xfill True
                    yfill True
                    padding (26, 22)

                    if _sel_slot is None:
                        vbox:
                            spacing 14
                            xalign 0.5
                            yalign 0.5
                            add "gui/custom/slot_empty.png" xalign 0.5
                            text _("TÚI ĐỒ ĐANG TRỐNG") font FONT_DISPLAY_FALLBACK size (31 if _is_phone_inv else 28) color "#e2e8f0" xalign 0.5
                            text _("Hãy lục tìm ở các phòng mở cửa để kiếm nước uống, đồ ăn hoặc kỷ vật.") font FONT_HAND_FALLBACK size (26 if _is_phone_inv else 23) color "#94a3b8" xalign 0.5 text_align 0.5
                    else:
                        $ _is_item = isinstance(_sel_slot, int)
                        if _is_item:
                            $ _sel_obj = _slots[_sel_slot]
                            $ _sel_iid = _sel_obj["id"]
                            $ _sel_qty = _sel_obj["qty"]
                            $ _sel_disp_id = "half_water" if (_sel_iid == "water" and _sel_qty == 1) else _sel_iid
                            $ _meta = inv_item_meta(_sel_iid, _sel_qty)
                            $ _sel_name = __(ITEM_DEFS[_sel_disp_id]["name"])
                            $ _sel_desc = __(get_cheat_sheet_desc(phase)) if _sel_disp_id == "cheat_sheet" else __(ITEM_DEFS[_sel_disp_id]["desc"])
                            $ _sel_img = get_item_image_path(_sel_disp_id)
                            $ _sel_detail = inv_slot_detail_line(_sel_iid, _sel_qty)
                        else:
                            $ _sel_iid = _sel_slot
                            $ _sel_qty = 1
                            $ _meta = inv_item_meta(_sel_slot)
                            $ _sel_name = __(HIDDEN_ITEM_LABELS[_sel_slot])
                            $ _sel_desc = __(INV_RELIC_INFO[_sel_slot][1])
                            $ _sel_img = ""
                            $ _sel_detail = _("Kỷ vật đã thu thập")

                        vbox:
                            spacing 14
                            xfill True
                            yfill True

                            hbox:
                                spacing 18
                                xfill True
                                frame:
                                    background Frame("gui/custom/slot_selected.png" if _is_item else "gui/custom/slot_relic_found.png", Borders(8, 8, 8, 8))
                                    xysize (96, 96)
                                    padding (6, 6)
                                    yalign 0.5
                                    if _is_item and renpy.loadable(_sel_img):
                                        add Transform(_sel_img, xysize=(72, 72)) xalign 0.5 yalign 0.5
                                    elif not _is_item:
                                        text INV_RELIC_INFO[_sel_slot][0] font FONT_MONO_BOLD size 28 color "#86efac" xalign 0.5 yalign 0.5 substitute False
                                    else:
                                        text "?" font FONT_MONO_BOLD size 30 color "#8ecae6" xalign 0.5 yalign 0.5 substitute False

                                vbox:
                                    spacing 5
                                    yalign 0.5
                                    frame:
                                        background "#121a24"
                                        padding (10, 3)
                                        text __(_meta["cat"]) font FONT_MONO_BOLD size (17 if _is_phone_inv else 14) color _meta["cat_col"] substitute False
                                    text _sel_name font FONT_DISPLAY_FALLBACK size (33 if _is_phone_inv else 29) color "#f7f4ee" substitute False
                                    text _sel_detail font FONT_MONO_FALLBACK size (18 if _is_phone_inv else 15) color ("#f2c96b" if _is_item else "#86efac") substitute False

                            add Solid("#f4efe624", xsize=(656 if _is_phone_inv else 548), ysize=1)

                            hbox:
                                spacing 8
                                for c_txt, c_col in _meta["chips"]:
                                    frame:
                                        background "#0d131c"
                                        padding (10, 6)
                                        text __(c_txt) font FONT_MONO_BOLD size (17 if _is_phone_inv else 14) color c_col substitute False

                            frame:
                                background "#080b10cc"
                                padding (18, 16)
                                xfill True
                                ysize (220 if _is_phone_inv else 190)
                                text _sel_desc font FONT_HAND_FALLBACK size (29 if _is_phone_inv else 25) color "#e2e8f0" line_spacing 5 substitute False

                            if _is_item:
                                $ _discard_lbl = _("Vứt 1 viên") if _sel_iid == "candy" else (_("Vứt 1 tờ") if _sel_iid == "cheat_sheet" else _("Vứt đi"))
                                hbox:
                                    spacing 12
                                    xsize (652 if _is_phone_inv else 544)
                                    yalign 1.0
                                    textbutton _("Sử dụng"):
                                        style "hud_btn_success"
                                        action Function(use_item, _sel_slot)
                                        xsize (452 if _is_phone_inv else 372)
                                        ysize (64 if _is_phone_inv else 56)
                                        padding (16, 10)
                                        text_size (28 if _is_phone_inv else 26)
                                        text_xalign 0.5
                                    textbutton _discard_lbl:
                                        style "hud_btn_danger"
                                        action Function(discard_inv_slot, _sel_slot)
                                        xsize (188 if _is_phone_inv else 160)
                                        ysize (64 if _is_phone_inv else 56)
                                        padding (12, 10)
                                        text_size (25 if _is_phone_inv else 23)
                                        text_xalign 0.5
                            else:
                                frame:
                                    background "#0c1b15"
                                    padding (14, 12)
                                    xfill True
                                    yalign 1.0
                                    text _("Kỷ vật cốt truyện - Tự động lưu giữ trong hành trang") font FONT_MONO_FALLBACK size (19 if _is_phone_inv else 16) color "#86efac" xalign 0.5


screen achievements_screen():
    tag menu
    $ _is_phone_ach = ux_is_phone_ui()

    use game_menu(_("Thành tựu"), scroll="viewport"):
        vbox:
            spacing 16
            xsize (1340 if _is_phone_ach else 1280)

            $ _ach_done = len(persistent.achievements)
            $ _ach_total = len(ACHIEVEMENTS)
            frame:
                background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                padding (24, 18)
                xfill True
                vbox:
                    spacing 10
                    hbox:
                        xfill True
                        text _("Tiến độ mở khóa") font FONT_DISPLAY_FALLBACK size (31 if _is_phone_ach else 28) color "#f7f4ee" yalign 0.5
                        text "{}/{}".format(_ach_done, _ach_total) font FONT_MONO_BOLD size (27 if _is_phone_ach else 25) color "#f2c96b" xalign 1.0 yalign 0.5 substitute False
                    bar:
                        value StaticValue(_ach_done, max(1, _ach_total))
                        xsize (1292 if _is_phone_ach else 1232)
                        ysize 24
                        left_bar Frame("gui/custom/hud_bar_hunger_ok.png", Borders(4, 2, 4, 2))
                        right_bar Frame("gui/custom/hud_bar_bg.png", Borders(4, 2, 4, 2))

            for aid, (atitle, hint_desc, unlocked_desc) in ACHIEVEMENTS.items():
                $ unlocked = aid in persistent.achievements
                frame:
                    background Frame("gui/custom/card_active.png" if unlocked else "gui/custom/card_locked.png", Borders(16, 16, 16, 16))
                    padding (22, 18)
                    xfill True
                    vbox:
                        spacing 6
                        hbox:
                            spacing 12
                            frame:
                                background ("#103c2a" if unlocked else "#1a2230")
                                padding (12, 4)
                                yalign 0.5
                                text (__("MỞ KHÓA") if unlocked else __("CHƯA MỞ")) font FONT_MONO_BOLD size (19 if _is_phone_ach else 16) color ("#86efac" if unlocked else "#64748b") substitute False
                            text __(atitle) font FONT_DISPLAY_FALLBACK size (31 if _is_phone_ach else 27) color ("#f7f4ee" if unlocked else "#a8b2bd") yalign 0.5 substitute False
                        $ shown_desc = __(unlocked_desc) if unlocked else __(hint_desc)
                        text shown_desc font FONT_HAND_FALLBACK size (30 if _is_phone_ach else 26) color ("#d1fae5" if unlocked else "#64748b") substitute False
