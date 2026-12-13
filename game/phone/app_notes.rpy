## ============================================================================
## ỨNG DỤNG GHI CHÚ & HỒ SƠ (MINIMAL LORE NOTES & CASE BOARD)
## ============================================================================
## Nằm gọn trong vùng OLED dọc của điện thoại: 432 x 734 px (clipping True).

screen phone_app_notes(notes_tab="notes", selected_note_id=None, selected_thread_id=None):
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
        spacing 10
        xfill True
        yfill True

        ## Thanh tiêu đề gọn
        hbox:
            xfill True
            ysize 36
            text _("GHI CHÚ") font "fonts/Lora-Bold.ttf" size 21 color ("#ff8c99" if _is_horror else "#f3c969") bold True yalign 0.5
            if _in_detail:
                textbutton _("← Toàn bộ"):
                    style "hud_btn_pill"
                    action [SetScreenVariable("selected_note_id", None), SetScreenVariable("selected_thread_id", None)]
                    xalign 1.0
                    yalign 0.5
                    padding (12, 5)
                    text_size 15

        ## 2 tab đơn giản: Ghi chú / Hồ sơ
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
                    text "{} ({}/{})".format(__("Ghi chú"), _n_have, _n_tot) font FONT_MONO_BOLD size 14 color ("#ffe49e" if notes_tab == "notes" else "#cbd5e1") yalign 0.5 substitute False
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
                    text "{} ({}/{})".format(__("Hồ sơ"), _t_have, _t_tot) font FONT_MONO_BOLD size 14 color ("#ffe49e" if notes_tab == "threads" else "#cbd5e1") yalign 0.5 substitute False
                    if _threads_unread:
                        add Solid("#ef4444", xysize=(8, 8)) yalign 0.5

        if notes_tab == "notes":
            if selected_note_id is not None and selected_note_id in _unotes and selected_note_id in LORE_NOTE_BY_ID:
                ## Trang đọc 1 mẩu giấy: 1 khung sạch, khoảng thở rộng, dễ đọc
                $ _nd = LORE_NOTE_BY_ID[selected_note_id]
                $ _clab, _ccol = LORE_CATEGORY_MAP.get(_nd["category"], ("Khác", "#cbd5e1"))

                fixed:
                    xfill True
                    yfill True

                    frame:
                        style ("hud_card_horror" if _nd["category"] == "anomaly" else "hud_card")
                        xfill True
                        yfill True
                        padding (20, 24)

                        vbox:
                            spacing 12
                            xfill True
                            yfill True

                            hbox:
                                spacing 8
                                yalign 0.5
                                add Solid(_ccol, xysize=(8, 8)) yalign 0.5
                                text __(_nd["source"]) font FONT_MONO_FALLBACK size 14 color "#94a3b8" yalign 0.5 substitute False

                            text __(_nd["title"]) font FONT_DISPLAY_FALLBACK size 24 color "#ffe49e" substitute False
                            add Solid("#f4efe624", xsize=390, ysize=1)

                            viewport:
                                scrollbars "vertical"
                                mousewheel True
                                draggable True
                                vscrollbar_unscrollable "hide"
                                vscrollbar_xsize 8
                                xfill True
                                yfill True
                                text __(_nd["text"]) font FONT_HAND_FALLBACK size 24 color "#f5f1e8" line_spacing 8 substitute False

                    add Transform("gui/custom/tape_strip.png", xysize=(78, 18)) xalign 0.5 ypos -4

            else:
                ## Chỉ hiển thị những mảnh đã nhặt (thoáng, huyền bí, không spoil)
                $ _owned_notes = [n for n in LORE_NOTES if n["id"] in _unotes]
                if not _owned_notes:
                    frame:
                        style "hud_card"
                        xfill True
                        yfill True
                        padding (24, 24)
                        vbox:
                            spacing 10
                            xalign 0.5
                            yalign 0.5
                            text _("Chưa có mẩu giấy nào được kẹp lại.") font FONT_HAND_FALLBACK size 22 color "#cbd5e1" xalign 0.5 text_align 0.5
                            text _("Những mảnh ghi chú nhặt được trong trường sẽ tự lưu tại đây.") font FONT_HAND_FALLBACK size 18 color "#64748b" xalign 0.5 text_align 0.5
                else:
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

                            for nd in _owned_notes:
                                $ _nid = nd["id"]
                                $ _is_new = (_nid not in _snotes)
                                $ _clab, _ccol = LORE_CATEGORY_MAP.get(nd["category"], ("Khác", "#cbd5e1"))

                                button:
                                    style "hud_btn_pill"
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
                                                add Solid(_ccol, xysize=(8, 8)) yalign 0.5
                                                text __(nd["title"]) font FONT_HAND_FALLBACK size 21 color "#f7f4ee" bold True yalign 0.5 substitute False
                                            if _is_new:
                                                add Solid("#ef4444", xysize=(8, 8)) xalign 1.0 yalign 0.5
                                        text __(nd["source"]) font FONT_MONO_FALLBACK size 13 color "#94a3b8" xpos 16 substitute False

                            if _n_have < _n_tot:
                                null height 6
                                text __("Còn {} mẩu giấy thất lạc đâu đó trong trường...").format(_n_tot - _n_have) font FONT_HAND_FALLBACK size 17 color "#64748b" xalign 0.5 text_align 0.5 substitute False

        else:
            ## Tab 2: Hồ sơ (4 Mạch Suy Luận - ẩn tên mạch chưa khớp)
            if selected_thread_id is not None and selected_thread_id in _uthreads and selected_thread_id in LORE_THREAD_BY_ID:
                $ _td = LORE_THREAD_BY_ID[selected_thread_id]
                fixed:
                    xfill True
                    yfill True

                    frame:
                        style ("hud_card_horror" if selected_thread_id == "th_empty_chair" else "hud_card_active")
                        xfill True
                        yfill True
                        padding (20, 24)

                        vbox:
                            spacing 12
                            xfill True
                            yfill True

                            hbox:
                                xfill True
                                text __(_td["code"]) font FONT_MONO_BOLD size 14 color "#86efac" yalign 0.5 substitute False
                                text _("ĐÃ KHỚP") font FONT_MONO_BOLD size 12 color "#86efac" xalign 1.0 yalign 0.5

                            text __(_td["title"]) font FONT_DISPLAY_FALLBACK size 24 color "#ffe49e" substitute False
                            add Solid("#f4efe624", xsize=390, ysize=1)

                            viewport:
                                scrollbars "vertical"
                                mousewheel True
                                draggable True
                                vscrollbar_unscrollable "hide"
                                vscrollbar_xsize 8
                                xfill True
                                yfill True
                                vbox:
                                    spacing 14
                                    xfill True
                                    text __(_td["summary"]) font FONT_HAND_FALLBACK size 23 color "#f5f1e8" line_spacing 8 substitute False

                                    if "required_notes" in _td:
                                        add Solid("#f4efe61c", xsize=380, ysize=1)
                                        vbox:
                                            spacing 4
                                            for rnid in _td["required_notes"]:
                                                if rnid in _unotes:
                                                    text "· {}".format(__(LORE_NOTE_BY_ID[rnid]["title"])) font FONT_MONO_FALLBACK size 13 color "#86efac" substitute False

                    add Transform("gui/custom/tape_strip.png", xysize=(78, 18)) xalign 0.5 ypos -4

            else:
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 8
                    xfill True
                    yfill True

                    vbox:
                        spacing 12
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
                                    padding (16, 14)
                                    action [Function(lore_mark_thread_seen, _tid), SetScreenVariable("selected_thread_id", _tid)]
                                    vbox:
                                        spacing 5
                                        xfill True
                                        hbox:
                                            xfill True
                                            text __(td["code"]) font FONT_MONO_BOLD size 13 color "#86efac" yalign 0.5 substitute False
                                            if _t_new:
                                                add Solid("#ffe49e", xysize=(8, 8)) xalign 1.0 yalign 0.5
                                        text __(td["title"]) font FONT_DISPLAY_FALLBACK size 21 color "#ffffff" substitute False
                                        text __(td["subtitle"]) font FONT_HAND_FALLBACK size 18 color "#d1fae5" substitute False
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
                                            text __(td["code"]) font FONT_MONO_BOLD size 13 color "#64748b" yalign 0.5 substitute False
                                            text "{}/{}".format(_have_c, _need_c) font FONT_MONO_BOLD size 13 color "#94a3b8" xalign 1.0 yalign 0.5 substitute False
                                        text _("Chưa đủ mảnh ghép...") font FONT_HAND_FALLBACK size 19 color "#64748b"
