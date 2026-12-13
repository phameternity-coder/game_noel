## Khung điện thoại viền đen (Dọc & Ngang) + Màn hình chính (đồng bộ giao diện Editorial Winter Noir)
## Lưu ý cho dev mở rộng:
## - Đừng sửa file này nếu bạn chỉ làm app Ảnh (app_gallery.rpy) hoặc Flappy Point (app_flappy.rpy).
## - Kích thước vùng nội dung dọc bên trong màn hình điện thoại: 432 x 742 px.

style phone_icon_tile is button:
    background None
    hover_background Solid("#ffffff18")
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style phone_nav_btn is button:
    background None
    hover_background Solid("#1e293b")
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"


screen phone_screen(initial_app=None):
    modal True
    zorder 100
    default selected_photo_idx = None
    default inspected_id = None
    default map_top_tip = None
    default notes_tab = "notes"
    default selected_note_id = None
    default selected_thread_id = None

    on "show" action [If(initial_app is not None, SetVariable("phone_open_app", initial_app)), SetScreenVariable("selected_photo_idx", None), SetScreenVariable("inspected_id", None), SetScreenVariable("map_top_tip", None), SetScreenVariable("selected_note_id", None), SetScreenVariable("selected_thread_id", None)]
    on "hide" action [SetScreenVariable("selected_photo_idx", None), SetScreenVariable("inspected_id", None), SetScreenVariable("map_top_tip", None), SetScreenVariable("selected_note_id", None), SetScreenVariable("selected_thread_id", None)]
    $ _is_horror = (phase == "horror")

    key "K_ESCAPE" action If(phone_open_app == "home", Hide("phone_screen"), SetVariable("phone_open_app", "home"))

    add Solid("#05080fd6")

    if phone_open_app == "map":
        ## Điện thoại xoay ngang cho ứng dụng Bản đồ (tỷ lệ khớp khung dọc)
        frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
            background Frame("gui/custom/phone_chassis.png", Borders(24, 24, 24, 24))
            xalign 0.5
            yalign 0.5
            xsize 1492
            ysize 756
            padding (16, 14)

            hbox:
                spacing 12
                yfill True

                ## Viền trái: Loa thoại & camera trước (khi xoay ngang)
                vbox:
                    yalign 0.5
                    xsize 12
                    spacing 10
                    add Solid("#1e293b", xysize=(8, 8)) xalign 0.5
                    add Solid("#1f2937", xysize=(5, 68)) xalign 0.5

                ## Màn hình OLED bên trong điện thoại ngang
                frame:
                    style ("hud_panel_horror" if _is_horror else "hud_panel")
                    xsize 1418
                    ysize 728
                    padding (16, 12)

                    use phone_app_map(inspected_id, map_top_tip)

                ## Viền phải: Thanh gạt cạnh bên
                add Solid("#475569", xysize=(4, 120)) yalign 0.5

    else:
        ## Điện thoại đứng (Dọc) cho Home, Ảnh, Trình duyệt, Flappy Point và Thông tin
        frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
            background Frame("gui/custom/phone_chassis.png", Borders(24, 24, 24, 24))
            xalign 0.5
            yalign 0.5
            xsize 488
            ysize 894
            padding (16, 12)

            vbox:
                spacing 6
                xfill True

                ## Viền trên: Loa thoại & camera trước (gọn)
                hbox:
                    xalign 0.5
                    ysize 12
                    spacing 8
                    add Solid("#1f2937", xysize=(64, 5)) yalign 0.5
                    add Solid("#1e293b", xysize=(9, 9)) yalign 0.5

                ## Màn hình OLED bên trong điện thoại dọc (456 x 852 -> nội dung 432 x 742)
                frame:
                    style ("hud_panel_horror" if _is_horror else "hud_panel")
                    xsize 456
                    ysize 852
                    padding (12, 10)

                    vbox:
                        spacing 6
                        xfill True

                        ## Thanh trạng thái hệ thống của điện thoại (pin & sóng diegetic theo thời gian thực)
                        $ _bat_pct = 1 if (_is_horror and game_minutes >= 750) else (18 if _is_horror else (42 if phase == "night" else 85))
                        $ _bat_img = "gui/custom/phone_bat_zero.png" if _bat_pct <= 5 else ("gui/custom/phone_bat_low.png" if _bat_pct <= 25 else ("gui/custom/phone_bat_mid.png" if _bat_pct <= 55 else "gui/custom/phone_bat_full.png"))
                        $ _sig_img = "gui/custom/phone_sig_none.png" if _is_horror else "gui/custom/phone_sig_ok.png"
                        $ _carrier_txt, _carrier_uncanny = ee_phone_carrier(phase, stress, game_minutes, cleaned_star, persistent.achievements)
                        hbox:
                            xfill True
                            ysize 24
                            text "{}".format(format_game_time()) font FONT_MONO_BOLD size 14 color ("#ff8c99" if _is_horror else "#f3c969") yalign 0.5 substitute False
                            hbox:
                                xalign 1.0
                                yalign 0.5
                                spacing 6
                                text _carrier_txt font (FONT_MONO_BOLD if _carrier_uncanny else gui.interface_text_font) size 12 color ("#ff5c6a" if _carrier_uncanny else ("#ff8c99" if _is_horror else "#9aa6b5")) yalign 0.5 substitute False
                                add _sig_img yalign 0.5
                                text "{}%".format(_bat_pct) font FONT_MONO_BOLD size 11 color ("#ef4444" if _bat_pct <= 10 else ("#f2c96b" if _bat_pct <= 45 else "#86efac")) yalign 0.5 substitute False
                                add _bat_img yalign 0.5

                        add Solid("#94a3b828", xysize=(432, 1))

                        ## Vùng nội dung App (432 x 734 khả dụng bên trong padding, clipping bảo vệ thanh trên/dưới)
                        frame:
                            background None
                            padding (0, 0)
                            xsize 432
                            ysize 734
                            clipping True

                            if phone_open_app == "gallery":
                                use phone_app_gallery(selected_photo_idx)
                            elif phone_open_app == "notes":
                                use phone_app_notes(notes_tab, selected_note_id, selected_thread_id)
                            elif phone_open_app == "browser":
                                use phone_app_browser
                            elif phone_open_app == "flappy":
                                use phone_app_flappy
                            elif phone_open_app == "info":
                                use phone_app_info
                            else:
                                use phone_home_grid

                        add Solid("#94a3b828", xysize=(432, 1))

                        ## Thanh thao tác dưới cùng có nhãn chữ rõ ràng (Quay lại / Trang chủ / Đóng)
                        hbox:
                            xfill True
                            ysize 48

                            button:
                                style "phone_nav_btn"
                                alt _("Quay lại")
                                action [SetScreenVariable("selected_photo_idx", None), SetScreenVariable("selected_note_id", None), SetScreenVariable("selected_thread_id", None), If(phone_open_app == "home", Hide("phone_screen"), SetVariable("phone_open_app", "home"))]
                                xsize 144
                                ysize 48
                                yalign 0.5
                                hbox:
                                    spacing 6
                                    xalign 0.5
                                    yalign 0.5
                                    add Transform("gui/custom/nav_icon_back.png", xysize=(18, 18)) yalign 0.5
                                    text _("Quay lại") font FONT_HAND_FALLBACK size 18 color "#e6e1d6" yalign 0.5

                            button:
                                style "phone_nav_btn"
                                alt _("Trang chủ")
                                action [SetScreenVariable("selected_photo_idx", None), SetScreenVariable("selected_note_id", None), SetScreenVariable("selected_thread_id", None), SetVariable("phone_open_app", "home")]
                                xsize 144
                                ysize 48
                                yalign 0.5
                                hbox:
                                    spacing 6
                                    xalign 0.5
                                    yalign 0.5
                                    add Transform("gui/custom/nav_icon_home.png", xysize=(18, 18), alpha=(1.0 if phone_open_app == "home" else 0.72)) yalign 0.5
                                    text _("Trang chủ") font FONT_HAND_FALLBACK size 18 color "#e6e1d6" yalign 0.5

                            button:
                                style "phone_nav_btn"
                                alt _("Đóng điện thoại")
                                action Hide("phone_screen")
                                xsize 144
                                ysize 48
                                yalign 0.5
                                hover_background Solid("#7f1d1d")
                                hbox:
                                    spacing 6
                                    xalign 0.5
                                    yalign 0.5
                                    add Transform("gui/custom/nav_icon_close.png", xysize=(18, 18)) yalign 0.5
                                    text _("Đóng") font FONT_HAND_FALLBACK size 18 color "#fca5a5" yalign 0.5


screen phone_home_grid():
    $ _is_horror = (phase == "horror")
    $ _dot_col = "#ef4444" if _is_horror else ("#60a5fa" if phase == "night" else "#f59e0b")
    $ _hn, _tn, _ht, _tt = lore_progress_stats()
    $ _h_unread = lore_has_unread()

    fixed:
        xsize 432
        ysize 734

        vbox:
            xfill True
            ypos 24
            spacing 16

            ## Đồng hồ & địa điểm gọn thoáng
            frame:
                style ("hud_card_horror" if _is_horror else "hud_card")
                xfill True
                padding (16, 18)
                vbox:
                    spacing 6
                    xalign 0.5
                    text "{}".format(format_game_time()) font "fonts/Lora-Bold.ttf" size 56 color ("#ff8c99" if _is_horror else "#f3c969") bold True xalign 0.5 substitute False
                    hbox:
                        spacing 7
                        xalign 0.5
                        text "●" font "DejaVuSans.ttf" size 10 color _dot_col yalign 0.5 substitute False
                        text "{} ({})".format(get_loc_name(current_room), current_room) font gui.interface_text_font size 17 color "#e2e8f0" yalign 0.5 substitute False
                    if _is_horror:
                        text "[{}][{}][{}][{}]  ·  {}/4  ·  {}/8".format(gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3], count_mandatory_solved(), count_electives_solved()) font FONT_MONO_BOLD size 14 color "#ffe49e" xalign 0.5 substitute False
                    elif nav_target:
                        text "★ {} ({})".format(get_loc_name(nav_target), nav_target) font gui.interface_text_font size 15 color "#7dd3fc" bold True xalign 0.5 substitute False

            null height 18

            ## Lưới 3x2 đồng nhất, thoáng sạch như điện thoại thật
            grid 3 2:
                xalign 0.5
                spacing 16

                ## 1. Ảnh
                button:
                    style "phone_icon_tile"
                    xsize 124
                    padding (6, 10)
                    action SetVariable("phone_open_app", "gallery")
                    vbox:
                        spacing 8
                        xalign 0.5
                        add Transform("gui/custom/app_icon_gallery.png", xysize=(64, 64)) xalign 0.5
                        text _("Ảnh") font FONT_HAND_FALLBACK size 19 color "#f5f1e8" xalign 0.5 text_align 0.5

                ## 2. Bản đồ
                button:
                    style "phone_icon_tile"
                    xsize 124
                    padding (6, 10)
                    action SetVariable("phone_open_app", "map")
                    vbox:
                        spacing 8
                        xalign 0.5
                        add Transform("gui/custom/app_icon_map.png", xysize=(64, 64)) xalign 0.5
                        text _("Bản đồ") font FONT_HAND_FALLBACK size 19 color "#f5f1e8" xalign 0.5 text_align 0.5

                ## 3. Ghi chú (kèm chấm báo đỏ tinh tế khi có mảnh mới)
                button:
                    style "phone_icon_tile"
                    alt _("Ghi chú")
                    xsize 124
                    padding (6, 10)
                    action SetVariable("phone_open_app", "notes")
                    vbox:
                        spacing 8
                        xalign 0.5
                        fixed:
                            xysize (64, 64)
                            xalign 0.5
                            add Transform("gui/custom/app_icon_notes.png", xysize=(64, 64))
                            if _h_unread:
                                add Solid("#ef4444", xysize=(12, 12)) xpos 52 ypos 0
                        text _("Ghi chú") font FONT_HAND_FALLBACK size 19 color ("#ffe49e" if _h_unread else "#f5f1e8") xalign 0.5 text_align 0.5

                ## 4. Trình duyệt
                button:
                    style "phone_icon_tile"
                    xsize 124
                    padding (6, 10)
                    action SetVariable("phone_open_app", "browser")
                    vbox:
                        spacing 8
                        xalign 0.5
                        add Transform("gui/custom/app_icon_browser.png", xysize=(64, 64)) xalign 0.5
                        text _("Trình duyệt") font FONT_HAND_FALLBACK size 19 color "#f5f1e8" xalign 0.5 text_align 0.5

                ## 5. Flappy Point
                button:
                    style "phone_icon_tile"
                    xsize 124
                    padding (6, 10)
                    action SetVariable("phone_open_app", "flappy")
                    vbox:
                        spacing 8
                        xalign 0.5
                        add Transform("gui/custom/app_icon_flappy.png", xysize=(64, 64)) xalign 0.5
                        text "Flappy Point" font FONT_HAND_FALLBACK size 18 color "#f5f1e8" xalign 0.5 text_align 0.5 substitute False

                ## 6. Hướng dẫn
                button:
                    style "phone_icon_tile"
                    xsize 124
                    padding (6, 10)
                    action SetVariable("phone_open_app", "info")
                    vbox:
                        spacing 8
                        xalign 0.5
                        add Transform("gui/custom/app_icon_info.png", xysize=(64, 64)) xalign 0.5
                        text _("Hướng dẫn") font FONT_HAND_FALLBACK size 19 color "#cbd5e1" xalign 0.5 text_align 0.5


screen phone_app_info():
    $ _is_horror = (phase == "horror")

    vbox:
        spacing 14
        xfill True
        ypos 4

        text _("HƯỚNG DẪN") font "fonts/Lora-Bold.ttf" size 22 color ("#ff8c99" if _is_horror else "#f3c969") bold True

        frame:
            style ("hud_card_horror" if _is_horror else "hud_card")
            padding (18, 18)
            xfill True
            vbox:
                spacing 14
                xfill True
                text _("• Bản đồ: Bấm vào chấm phòng để dẫn đường, bấm Ghim để thu nhỏ ra ngoài.") font FONT_HAND_FALLBACK size 20 color "#e2e8f0" line_spacing 4
                text _("• Ghi chú: Tự lưu các mẩu giấy nhặt được và khớp hồ sơ qua nhiều lượt chơi.") font FONT_HAND_FALLBACK size 20 color "#e2e8f0" line_spacing 4
                text _("• Ảnh & Giải trí: Xem lại kỷ niệm, chơi Dino hoặc Flappy Point không tốn giờ.") font FONT_HAND_FALLBACK size 20 color "#e2e8f0" line_spacing 4
                text _("• Phím đáy: Quay lại, về Trang chủ hoặc bấm Esc để cất điện thoại.") font FONT_HAND_FALLBACK size 20 color "#cbd5e1" line_spacing 4
