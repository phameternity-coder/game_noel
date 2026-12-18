## ============================================================================
## MÀN HÌNH GHI CHÚ & HỒ SƠ TRONG MENU CHÍNH / MENU GAME (LORE NOTES)
## ============================================================================

screen notes_screen():
    tag menu

    default notes_tab = "notes"
    default selected_note_id = None
    default selected_thread_id = None

    $ _unotes = lore_unlocked_notes_set()
    $ _snotes = lore_seen_notes_set()
    $ _uthreads = lore_unlocked_threads_set()
    $ _sthreads = lore_seen_threads_set()
    $ _n_have, _n_tot, _t_have, _t_tot = lore_progress_stats()
    $ _notes_unread = len(_unotes - _snotes) > 0
    $ _threads_unread = len(_uthreads - _sthreads) > 0
    $ _owned_notes = [n for n in LORE_NOTES if n["id"] in _unotes]
    $ _is_phone_notes = ux_is_phone_ui()

    use game_menu(_("Ghi chú")):
        vbox:
            spacing 16
            xsize (1380 if _is_phone_notes else 1280)
            ysize (940 if _is_phone_notes else 920)

            ## Thanh 2 tab: Ghi chú / Hồ sơ (xếp sát nhau bên trái)
            hbox:
                spacing 14
                xalign 0.0
                ysize (58 if _is_phone_notes else 54)

                button:
                    style ("hud_btn_nav_target" if notes_tab == "notes" else "hud_btn_pill")
                    xsize (340 if _is_phone_notes else 320)
                    ysize (56 if _is_phone_notes else 52)
                    padding (18, 10)
                    action [SetScreenVariable("notes_tab", "notes")]
                    hbox:
                        spacing 10
                        xalign 0.5
                        yalign 0.5
                        text "{} ({}/{})".format(__("Ghi chú"), _n_have, _n_tot) font FONT_MONO_BOLD size (22 if _is_phone_notes else 19) color ("#ffe49e" if notes_tab == "notes" else "#cbd5e1") yalign 0.5 substitute False
                        if _notes_unread:
                            add Solid("#ef4444", xysize=(10, 10)) yalign 0.5

                button:
                    style ("hud_btn_nav_target" if notes_tab == "threads" else "hud_btn_pill")
                    xsize (340 if _is_phone_notes else 320)
                    ysize (56 if _is_phone_notes else 52)
                    padding (18, 10)
                    action [SetScreenVariable("notes_tab", "threads")]
                    hbox:
                        spacing 10
                        xalign 0.5
                        yalign 0.5
                        text "{} ({}/{})".format(__("Hồ sơ"), _t_have, _t_tot) font FONT_MONO_BOLD size (22 if _is_phone_notes else 19) color ("#ffe49e" if notes_tab == "threads" else "#cbd5e1") yalign 0.5 substitute False
                        if _threads_unread:
                            add Solid("#ef4444", xysize=(10, 10)) yalign 0.5

            ## Khung 2 cột: Danh sách bên trái + Nội dung chi tiết bên phải
            hbox:
                spacing 22
                xfill True
                ysize (860 if _is_phone_notes else 840)

                ## CỘT TRÁI: Danh sách mảnh ghi chú hoặc 4 hồ sơ
                frame:
                    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                    xsize (540 if _is_phone_notes else 520)
                    yfill True
                    padding (16, 16)

                    if notes_tab == "notes":
                        if not _owned_notes:
                            vbox:
                                spacing 10
                                xalign 0.5
                                yalign 0.5
                                text _("Chưa có mẩu giấy nào được kẹp lại.") font FONT_HAND_FALLBACK size (27 if _is_phone_notes else 24) color "#cbd5e1" xalign 0.5 text_align 0.5
                                text _("Những mảnh ghi chú nhặt được trong trường sẽ tự lưu tại đây.") font FONT_HAND_FALLBACK size (23 if _is_phone_notes else 20) color "#64748b" xalign 0.5 text_align 0.5
                        else:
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

                                    for nd in _owned_notes:
                                        $ _nid = nd["id"]
                                        $ _is_new = (_nid not in _snotes)
                                        $ _is_sel = (selected_note_id == _nid)
                                        $ _clab, _ccol = LORE_CATEGORY_MAP.get(nd["category"], ("Khác", "#cbd5e1"))

                                        button:
                                            style ("hud_btn_nav_target" if _is_sel else "hud_btn_pill")
                                            xfill True
                                            padding (14, 12)
                                            action [Function(lore_mark_note_seen, _nid), SetScreenVariable("selected_note_id", _nid)]
                                            vbox:
                                                spacing 4
                                                xfill True
                                                hbox:
                                                    xfill True
                                                    hbox:
                                                        spacing 8
                                                        yalign 0.5
                                                        add Solid(_ccol, xysize=(9, 9)) yalign 0.5
                                                        text __(nd["title"]) font FONT_HAND_FALLBACK size (25 if _is_phone_notes else 22) color "#f7f4ee" bold True yalign 0.5 substitute False
                                                    if _is_new:
                                                        add Solid("#ef4444", xysize=(9, 9)) xalign 1.0 yalign 0.5
                                                text __(nd["source"]) font FONT_MONO_FALLBACK size (17 if _is_phone_notes else 14) color "#94a3b8" xpos 17 substitute False

                                    if _n_have < _n_tot:
                                        null height 6
                                        text __("Còn {} mẩu giấy thất lạc đâu đó trong trường...").format(_n_tot - _n_have) font FONT_HAND_FALLBACK size (21 if _is_phone_notes else 18) color "#64748b" xalign 0.5 text_align 0.5 substitute False

                    else:
                        viewport:
                            scrollbars "vertical"
                            mousewheel True
                            draggable True
                            vscrollbar_unscrollable "hide"
                            vscrollbar_xsize 10
                            xfill True
                            yfill True

                            vbox:
                                spacing 12
                                xfill True

                                for td in LORE_THREADS:
                                    $ _tid = td["id"]
                                    $ _t_open = (_tid in _uthreads)
                                    $ _t_new = _t_open and (_tid not in _sthreads)
                                    $ _is_tsel = (selected_thread_id == _tid)
                                    $ _have_c, _need_c, _t_ready = get_thread_progress(td, _unotes, _uthreads)

                                    if _t_open:
                                        button:
                                            style ("hud_btn_nav_target" if _is_tsel else ("hud_btn_danger" if _tid == "th_empty_chair" else "hud_btn_success"))
                                            xfill True
                                            padding (16, 14)
                                            action [Function(lore_mark_thread_seen, _tid), SetScreenVariable("selected_thread_id", _tid)]
                                            vbox:
                                                spacing 5
                                                xfill True
                                                hbox:
                                                    xfill True
                                                    text __(td["code"]) font FONT_MONO_BOLD size (17 if _is_phone_notes else 14) color "#86efac" yalign 0.5 substitute False
                                                    if _t_new:
                                                        add Solid("#ffe49e", xysize=(9, 9)) xalign 1.0 yalign 0.5
                                                text __(td["title"]) font FONT_DISPLAY_FALLBACK size (26 if _is_phone_notes else 23) color "#ffffff" substitute False
                                                text __(td["subtitle"]) font FONT_HAND_FALLBACK size (22 if _is_phone_notes else 19) color "#d1fae5" substitute False
                                    else:
                                        frame:
                                            style "hud_card_locked"
                                            xfill True
                                            padding (16, 14)
                                            vbox:
                                                spacing 5
                                                xfill True
                                                hbox:
                                                    xfill True
                                                    text __(td["code"]) font FONT_MONO_BOLD size (17 if _is_phone_notes else 14) color "#64748b" yalign 0.5 substitute False
                                                    text "{}/{}".format(_have_c, _need_c) font FONT_MONO_BOLD size (17 if _is_phone_notes else 14) color "#94a3b8" xalign 1.0 yalign 0.5 substitute False
                                                text _("Chưa đủ mảnh ghép...") font FONT_HAND_FALLBACK size (23 if _is_phone_notes else 20) color "#64748b"

                ## CỘT PHẢI: Chi tiết mẩu giấy hoặc hồ sơ
                fixed:
                    xsize (818 if _is_phone_notes else 738)
                    yfill True

                    if notes_tab == "notes":
                        if selected_note_id is not None and selected_note_id in _unotes and selected_note_id in LORE_NOTE_BY_ID:
                            $ _nd = LORE_NOTE_BY_ID[selected_note_id]
                            $ _clab, _ccol = LORE_CATEGORY_MAP.get(_nd["category"], ("Khác", "#cbd5e1"))

                            frame:
                                style ("hud_card_horror" if _nd["category"] == "anomaly" else "hud_card")
                                xfill True
                                yfill True
                                padding (28, 30)

                                vbox:
                                    spacing 14
                                    xfill True
                                    yfill True

                                    hbox:
                                        spacing 10
                                        yalign 0.5
                                        add Solid(_ccol, xysize=(10, 10)) yalign 0.5
                                        text __(_nd["source"]) font FONT_MONO_FALLBACK size (19 if _is_phone_notes else 16) color "#94a3b8" yalign 0.5 substitute False

                                    text __(_nd["title"]) font FONT_DISPLAY_FALLBACK size (34 if _is_phone_notes else 30) color "#ffe49e" substitute False
                                    add Solid("#f4efe624", xsize=(760 if _is_phone_notes else 680), ysize=1)

                                    viewport:
                                        scrollbars "vertical"
                                        mousewheel True
                                        draggable True
                                        vscrollbar_unscrollable "hide"
                                        vscrollbar_xsize 10
                                        xfill True
                                        yfill True
                                        text __(_nd["text"]) font FONT_HAND_FALLBACK size (31 if _is_phone_notes else 27) color "#f5f1e8" line_spacing 9 xmaximum (736 if _is_phone_notes else 652) substitute False

                            add Transform("gui/custom/tape_strip.png", xysize=(108, 22)) xalign 0.5 ypos -6
                        else:
                            frame:
                                style "hud_card"
                                xfill True
                                yfill True
                                padding (28, 28)
                                vbox:
                                    spacing 12
                                    xalign 0.5
                                    yalign 0.5
                                    text _("Chọn một mẩu ghi chú ở danh sách bên trái để đọc nội dung.") font FONT_HAND_FALLBACK size (28 if _is_phone_notes else 25) color "#94a3b8" xalign 0.5 text_align 0.5

                    else:
                        if selected_thread_id is not None and selected_thread_id in _uthreads and selected_thread_id in LORE_THREAD_BY_ID:
                            $ _td = LORE_THREAD_BY_ID[selected_thread_id]

                            frame:
                                style ("hud_card_horror" if selected_thread_id == "th_empty_chair" else "hud_card_active")
                                xfill True
                                yfill True
                                padding (28, 30)

                                vbox:
                                    spacing 14
                                    xfill True
                                    yfill True

                                    hbox:
                                        xfill True
                                        text __(_td["code"]) font FONT_MONO_BOLD size (19 if _is_phone_notes else 16) color "#86efac" yalign 0.5 substitute False
                                        text _("ĐÃ KHỚP") font FONT_MONO_BOLD size (18 if _is_phone_notes else 15) color "#86efac" xalign 1.0 yalign 0.5

                                    text __(_td["title"]) font FONT_DISPLAY_FALLBACK size (34 if _is_phone_notes else 30) color "#ffe49e" substitute False
                                    add Solid("#f4efe624", xsize=(760 if _is_phone_notes else 680), ysize=1)

                                    viewport:
                                        scrollbars "vertical"
                                        mousewheel True
                                        draggable True
                                        vscrollbar_unscrollable "hide"
                                        vscrollbar_xsize 10
                                        xfill True
                                        yfill True
                                        vbox:
                                            spacing 16
                                            xfill True
                                            text __(_td["summary"]) font FONT_HAND_FALLBACK size (30 if _is_phone_notes else 26) color "#f5f1e8" line_spacing 9 xmaximum (736 if _is_phone_notes else 652) substitute False

                                            if "required_notes" in _td:
                                                add Solid("#f4efe61c", xsize=(740 if _is_phone_notes else 660), ysize=1)
                                                vbox:
                                                    spacing 6
                                                    for rnid in _td["required_notes"]:
                                                        if rnid in _unotes:
                                                            text "· {}".format(__(LORE_NOTE_BY_ID[rnid]["title"])) font FONT_MONO_FALLBACK size (18 if _is_phone_notes else 15) color "#86efac" substitute False

                            add Transform("gui/custom/tape_strip.png", xysize=(108, 22)) xalign 0.5 ypos -6
                        else:
                            frame:
                                style "hud_card"
                                xfill True
                                yfill True
                                padding (28, 28)
                                vbox:
                                    spacing 12
                                    xalign 0.5
                                    yalign 0.5
                                    text _("Chọn một hồ sơ đã khớp ở danh sách bên trái để xem chi tiết.") font FONT_HAND_FALLBACK size (28 if _is_phone_notes else 25) color "#94a3b8" xalign 0.5 text_align 0.5
