## ============================================================================
## ỨNG DỤNG HỒ SƠ & MẢNH GIẤY (LORE NOTES & CASE THREAD SYNTHESIS)
## ============================================================================
## Nằm gọn bên trong vùng OLED dọc của điện thoại: 432 x 734 px (clipping True).

screen phone_app_notes(notes_tab="notes", notes_filter="all", selected_note_id=None, selected_thread_id=None):
    $ _is_horror = (phase == "horror")
    $ _unotes = lore_unlocked_notes_set()
    $ _snotes = lore_seen_notes_set()
    $ _uthreads = lore_unlocked_threads_set()
    $ _sthreads = lore_seen_threads_set()
    $ _n_have, _n_tot, _t_have, _t_tot = lore_progress_stats()
    $ _notes_unread = len(_unotes - _snotes) > 0
    $ _threads_unread = len(_uthreads - _sthreads) > 0
    $ _in_detail = (notes_tab == "notes" and selected_note_id in _unotes) or (notes_tab == "threads" and selected_thread_id in _uthreads)

    vbox:
        spacing 8
        xfill True
        yfill True

        ## Thanh tiêu đề + nút quay về danh sách khi đang đọc chi tiết
        hbox:
            xfill True
            ysize 36
            text _("HỒ SƠ & MẢNH GIẤY") font "fonts/Lora-Bold.ttf" size 20 color ("#ff8c99" if _is_horror else "#f3c969") bold True yalign 0.5
            if _in_detail:
                textbutton _("← Toàn bộ"):
                    style "hud_btn_pill"
                    action [SetScreenVariable("selected_note_id", None), SetScreenVariable("selected_thread_id", None)]
                    xalign 1.0
                    yalign 0.5
                    padding (10, 5)
                    text_size 15

        ## Thanh chuyển 2 tab: Mảnh vụn / Ghép hồ sơ
        hbox:
            xfill True
            spacing 8
            ysize 38

            button:
                style ("hud_btn_nav_target" if notes_tab == "notes" else "hud_btn_pill")
                xsize 212
                ysize 38
                padding (8, 4)
                action [SetScreenVariable("notes_tab", "notes"), SetScreenVariable("selected_note_id", None), SetScreenVariable("selected_thread_id", None)]
                hbox:
                    spacing 6
                    xalign 0.5
                    yalign 0.5
                    text "{} ({}/{})".format(__("Mảnh vụn"), _n_have, _n_tot) font FONT_MONO_BOLD size 14 color ("#ffe49e" if notes_tab == "notes" else "#cbd5e1") yalign 0.5 substitute False
                    if _notes_unread:
                        add Solid("#ef4444", xysize=(8, 8)) yalign 0.5

            button:
                style ("hud_btn_nav_target" if notes_tab == "threads" else "hud_btn_pill")
                xsize 212
                ysize 38
                padding (8, 4)
                action [SetScreenVariable("notes_tab", "threads"), SetScreenVariable("selected_note_id", None), SetScreenVariable("selected_thread_id", None)]
                hbox:
                    spacing 6
                    xalign 0.5
                    yalign 0.5
                    text "{} ({}/{})".format(__("Ghép hồ sơ"), _t_have, _t_tot) font FONT_MONO_BOLD size 14 color ("#ffe49e" if notes_tab == "threads" else "#cbd5e1") yalign 0.5 substitute False
                    if _threads_unread:
                        add Solid("#ef4444", xysize=(8, 8)) yalign 0.5

        if notes_tab == "notes":
            if selected_note_id is not None and selected_note_id in _unotes and selected_note_id in LORE_NOTE_BY_ID:
                ## Chế độ đọc chi tiết 1 mảnh giấy
                $ _nd = LORE_NOTE_BY_ID[selected_note_id]
                $ _clab, _ccol = LORE_CATEGORY_MAP.get(_nd["category"], ("Khác", "#cbd5e1"))

                fixed:
                    xfill True
                    yfill True

                    frame:
                        style ("hud_card_horror" if _nd["category"] == "anomaly" else "hud_card")
                        xfill True
                        yfill True
                        padding (16, 18)

                        vbox:
                            spacing 10
                            xfill True
                            yfill True

                            hbox:
                                xfill True
                                text __(_nd["code"]) font FONT_MONO_BOLD size 14 color "#94a3b8" yalign 0.5 substitute False
                                frame:
                                    background Solid("#090d14cc")
                                    padding (8, 3)
                                    xalign 1.0
                                    text __(_clab) font FONT_MONO_BOLD size 13 color _ccol substitute False

                            text __(_nd["title"]) font FONT_DISPLAY_FALLBACK size 23 color "#ffe49e" substitute False
                            text __(_nd["source"]) font FONT_MONO_FALLBACK size 14 color "#93c5fd" substitute False
                            add Solid("#f4efe628", xsize=398, ysize=1)

                            viewport:
                                scrollbars "vertical"
                                mousewheel True
                                draggable True
                                vscrollbar_unscrollable "hide"
                                vscrollbar_xsize 8
                                xfill True
                                yfill True
                                frame:
                                    background Solid("#070a0fd9")
                                    padding (14, 14)
                                    xfill True
                                    text __(_nd["text"]) font FONT_HAND_FALLBACK size 22 color "#f5f1e8" line_spacing 6 substitute False

                    add Transform("gui/custom/tape_strip.png", xysize=(78, 18)) xalign 0.5 ypos -4

            else:
                ## Hàng lọc nét chữ (5 nút gọn vừa khít 432px)
                hbox:
                    xfill True
                    spacing 4
                    for cid, clab, ccol in LORE_CATEGORIES:
                        $ _short_lab = __("Khác") if cid == "anomaly" else __(clab)
                        $ _is_act = (notes_filter == cid)
                        textbutton _short_lab:
                            style ("hud_btn_nav_target" if _is_act else "hud_btn_pill")
                            action SetScreenVariable("notes_filter", cid)
                            padding (7, 5)
                            xsize 83
                            text_font FONT_MONO_BOLD
                            text_size 12
                            text_color (ccol if _is_act else "#cbd5e1")
                            text_xalign 0.5
                            substitute False

                ## Danh sách cuộn 18 mảnh vụn
                $ _list_notes = lore_filtered_notes(notes_filter)
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 10
                    xfill True
                    yfill True

                    vbox:
                        spacing 8
                        xfill True

                        for nd in _list_notes:
                            $ _nid = nd["id"]
                            $ _is_open = (_nid in _unotes)
                            $ _is_new = _is_open and (_nid not in _snotes)
                            $ _clab, _ccol = LORE_CATEGORY_MAP.get(nd["category"], ("Khác", "#cbd5e1"))

                            if _is_open:
                                button:
                                    style "hud_btn_pill"
                                    xfill True
                                    padding (12, 10)
                                    action [Function(lore_mark_note_seen, _nid), SetScreenVariable("selected_note_id", _nid)]
                                    vbox:
                                        spacing 3
                                        xfill True
                                        hbox:
                                            xfill True
                                            spacing 6
                                            text __(_clab) font FONT_MONO_BOLD size 12 color _ccol yalign 0.5 substitute False
                                            text "·" font FONT_MONO_FALLBACK size 12 color "#64748b" yalign 0.5 substitute False
                                            text __(nd["code"]) font FONT_MONO_FALLBACK size 12 color "#94a3b8" yalign 0.5 substitute False
                                            if _is_new:
                                                text _("MỚI") font FONT_MONO_BOLD size 12 color "#ff6b78" xalign 1.0 yalign 0.5
                                        text __(nd["title"]) font FONT_HAND_FALLBACK size 20 color "#f7f4ee" bold True substitute False
                                        text __(nd["source"]) font FONT_MONO_FALLBACK size 13 color "#9aa6b5" substitute False
                            else:
                                frame:
                                    style "hud_card_locked"
                                    xfill True
                                    padding (12, 9)
                                    vbox:
                                        spacing 3
                                        xfill True
                                        hbox:
                                            xfill True
                                            text "{}  ·  ???".format(__(nd["code"])) font FONT_MONO_BOLD size 12 color "#64748b" substitute False
                                            text __(_clab) font FONT_MONO_FALLBACK size 12 color "#475569" xalign 1.0 substitute False
                                        text __(nd["hint"]) font FONT_HAND_FALLBACK size 17 color "#64748b" substitute False

        else:
            ## Tab 2: Ghép 4 Mạch Giả Thuyết (Case Threads)
            if selected_thread_id is not None and selected_thread_id in _uthreads and selected_thread_id in LORE_THREAD_BY_ID:
                $ _td = LORE_THREAD_BY_ID[selected_thread_id]
                fixed:
                    xfill True
                    yfill True

                    frame:
                        style ("hud_card_horror" if selected_thread_id == "th_empty_chair" else "hud_card_active")
                        xfill True
                        yfill True
                        padding (16, 18)

                        vbox:
                            spacing 9
                            xfill True
                            yfill True

                            hbox:
                                xfill True
                                text __(_td["code"]) font FONT_MONO_BOLD size 14 color "#86efac" yalign 0.5 substitute False
                                frame:
                                    background Solid("#0b2418dd")
                                    padding (8, 3)
                                    xalign 1.0
                                    text _("ĐÃ KHỚP") font FONT_MONO_BOLD size 12 color "#86efac"

                            text __(_td["title"]) font FONT_DISPLAY_FALLBACK size 23 color "#ffe49e" substitute False
                            text __(_td["subtitle"]) font FONT_HAND_FALLBACK size 18 color "#cbd5e1" substitute False
                            add Solid("#f4efe628", xsize=398, ysize=1)

                            viewport:
                                scrollbars "vertical"
                                mousewheel True
                                draggable True
                                vscrollbar_unscrollable "hide"
                                vscrollbar_xsize 8
                                xfill True
                                yfill True
                                vbox:
                                    spacing 10
                                    xfill True
                                    frame:
                                        background Solid("#070a0fd9")
                                        padding (14, 14)
                                        xfill True
                                        text __(_td["summary"]) font FONT_HAND_FALLBACK size 21 color "#f5f1e8" line_spacing 6 substitute False

                                    if "required_notes" in _td:
                                        text _("MẢNH LIÊN QUAN:") font FONT_MONO_BOLD size 13 color "#f2c96b"
                                        for rnid in _td["required_notes"]:
                                            $ _rnd = LORE_NOTE_BY_ID[rnid]
                                            $ _has_r = (rnid in _unotes)
                                            text "{} {}".format("✓" if _has_r else "·", __(_rnd["title"]) if _has_r else "???") font FONT_HAND_FALLBACK size 17 color ("#86efac" if _has_r else "#64748b") substitute False

                    add Transform("gui/custom/tape_strip.png", xysize=(78, 18)) xalign 0.5 ypos -4

            else:
                text _("Nhặt đủ các mảnh giấy rời để tự động khớp giả thuyết:") font FONT_HAND_FALLBACK size 18 color "#cbd5e1"
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 10
                    xfill True
                    yfill True

                    vbox:
                        spacing 10
                        xfill True

                        for td in LORE_THREADS:
                            $ _tid = td["id"]
                            $ _t_open = (_tid in _uthreads)
                            $ _t_new = _t_open and (_tid not in _sthreads)
                            $ _have_c, _need_c, _t_ready = get_thread_progress(td, _unotes, _uthreads)

                            if _t_open:
                                button:
                                    style ("hud_btn_danger" if _tid == "th_empty_chair" else "hud_btn_success")
                                    xfill True
                                    padding (14, 12)
                                    action [Function(lore_mark_thread_seen, _tid), SetScreenVariable("selected_thread_id", _tid)]
                                    vbox:
                                        spacing 4
                                        xfill True
                                        hbox:
                                            xfill True
                                            text __(td["code"]) font FONT_MONO_BOLD size 13 color "#86efac" yalign 0.5 substitute False
                                            text (_("MỚI · ĐÃ KHỚP") if _t_new else _("ĐÃ KHỚP")) font FONT_MONO_BOLD size 12 color ("#ffe49e" if _t_new else "#86efac") xalign 1.0 yalign 0.5
                                        text __(td["title"]) font FONT_DISPLAY_FALLBACK size 20 color "#ffffff" substitute False
                                        text __(td["subtitle"]) font FONT_HAND_FALLBACK size 18 color "#e2e8f0" substitute False
                            else:
                                frame:
                                    style "hud_card_locked"
                                    xfill True
                                    padding (14, 12)
                                    vbox:
                                        spacing 4
                                        xfill True
                                        hbox:
                                            xfill True
                                            text __(td["code"]) font FONT_MONO_BOLD size 13 color "#94a3b8" yalign 0.5 substitute False
                                            text "{}/{} {}".format(_have_c, _need_c, __("mảnh")) font FONT_MONO_BOLD size 13 color "#f2c96b" xalign 1.0 yalign 0.5 substitute False
                                        text __(td["title"]) font FONT_DISPLAY_FALLBACK size 19 color "#cbd5e1" substitute False
                                        text _("Chưa đủ mảnh vụn để khớp hồ sơ này.") font FONT_HAND_FALLBACK size 17 color "#64748b"
