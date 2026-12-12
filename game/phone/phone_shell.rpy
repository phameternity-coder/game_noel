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

    on "show" action If(initial_app is not None, SetVariable("phone_open_app", initial_app))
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

                    use phone_app_map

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

                        ## Thanh trạng thái hệ thống của điện thoại
                        hbox:
                            xfill True
                            ysize 24
                            text "{}".format(format_game_time()) font FONT_MONO_BOLD size 14 color ("#ff8c99" if _is_horror else "#f3c969") yalign 0.5 substitute False
                            text ("Không có tín hiệu  ·  00:00+" if _is_horror else "Không có dịch vụ  ·  Quốc Học") font gui.interface_text_font size 12 color "#9aa6b5" xalign 1.0 yalign 0.5 substitute False

                        add Solid("#94a3b828", xysize=(432, 1))

                        ## Vùng nội dung App (432 x 734 khả dụng bên trong padding)
                        frame:
                            background None
                            padding (0, 0)
                            xsize 432
                            ysize 734

                            if phone_open_app == "gallery":
                                use phone_app_gallery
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
                                alt "Quay lại"
                                action If(phone_open_app == "home", Hide("phone_screen"), SetVariable("phone_open_app", "home"))
                                xsize 144
                                ysize 48
                                yalign 0.5
                                hbox:
                                    spacing 6
                                    xalign 0.5
                                    yalign 0.5
                                    add Transform("gui/custom/nav_icon_back.png", xysize=(18, 18)) yalign 0.5
                                    text "Quay lại" font FONT_HAND_FALLBACK size 18 color "#e6e1d6" yalign 0.5 substitute False

                            button:
                                style "phone_nav_btn"
                                alt "Trang chủ"
                                action SetVariable("phone_open_app", "home")
                                xsize 144
                                ysize 48
                                yalign 0.5
                                hbox:
                                    spacing 6
                                    xalign 0.5
                                    yalign 0.5
                                    add Transform("gui/custom/nav_icon_home.png", xysize=(18, 18), alpha=(1.0 if phone_open_app == "home" else 0.72)) yalign 0.5
                                    text "Trang chủ" font FONT_HAND_FALLBACK size 18 color "#e6e1d6" yalign 0.5 substitute False

                            button:
                                style "phone_nav_btn"
                                alt "Đóng điện thoại"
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
                                    text "Đóng" font FONT_HAND_FALLBACK size 18 color "#fca5a5" yalign 0.5 substitute False


screen phone_home_grid():
    $ _is_horror = (phase == "horror")
    $ _dot_col = "#ef4444" if _is_horror else ("#60a5fa" if phase == "night" else "#f59e0b")

    fixed:
        xsize 432
        ysize 734

        vbox:
            xfill True
            ypos 16

            ## Đồng hồ màn hình chính đồng bộ typography Editorial Winter Noir
            frame:
                style ("hud_card_horror" if _is_horror else "hud_card")
                xfill True
                padding (14, 16)
                vbox:
                    spacing 4
                    xalign 0.5
                    text "{}".format(format_game_time()) font "fonts/Lora-Bold.ttf" size 52 color ("#ff8c99" if _is_horror else "#f3c969") bold True xalign 0.5 substitute False
                    hbox:
                        spacing 7
                        xalign 0.5
                        text "●" font "DejaVuSans.ttf" size 10 color _dot_col yalign 0.5 substitute False
                        text "{}  ·  {} ({})".format(get_phase_label(), get_loc_name(current_room), current_room) font gui.interface_text_font size 16 color "#e2e8f0" yalign 0.5 substitute False
                    if nav_target:
                        text "Dẫn đường: {} ({})".format(get_loc_name(nav_target), nav_target) font gui.interface_text_font size 15 color "#7dd3fc" bold True xalign 0.5 substitute False

            null height 24
            text "Bấm vào biểu tượng để mở ứng dụng:" font FONT_HAND_FALLBACK size 20 color "#a8b2bd" xalign 0.5 substitute False
            null height 14

            ## 4 ứng dụng chính trên 1 hàng ngang (icon + chữ lớn dễ đọc)
            hbox:
                xalign 0.5
                spacing 8

                ## 1. Ảnh
                button:
                    style "phone_icon_tile"
                    xsize 102
                    padding (4, 8)
                    action SetVariable("phone_open_app", "gallery")
                    vbox:
                        spacing 7
                        xalign 0.5
                        add Transform("gui/custom/app_icon_gallery.png", xysize=(60, 60)) xalign 0.5
                        text "Ảnh" font FONT_HAND_FALLBACK size 18 color "#f5f1e8" xalign 0.5 text_align 0.5 substitute False

                ## 2. Bản đồ
                button:
                    style "phone_icon_tile"
                    xsize 102
                    padding (4, 8)
                    action SetVariable("phone_open_app", "map")
                    vbox:
                        spacing 7
                        xalign 0.5
                        add Transform("gui/custom/app_icon_map.png", xysize=(60, 60)) xalign 0.5
                        text "Bản đồ" font FONT_HAND_FALLBACK size 18 color "#f5f1e8" xalign 0.5 text_align 0.5 substitute False

                ## 3. Trình duyệt
                button:
                    style "phone_icon_tile"
                    xsize 102
                    padding (4, 8)
                    action SetVariable("phone_open_app", "browser")
                    vbox:
                        spacing 7
                        xalign 0.5
                        add Transform("gui/custom/app_icon_browser.png", xysize=(60, 60)) xalign 0.5
                        text "Trình duyệt" font FONT_HAND_FALLBACK size 17 color "#f5f1e8" xalign 0.5 text_align 0.5 substitute False

                ## 4. Flappy Point
                button:
                    style "phone_icon_tile"
                    xsize 102
                    padding (4, 8)
                    action SetVariable("phone_open_app", "flappy")
                    vbox:
                        spacing 7
                        xalign 0.5
                        add Transform("gui/custom/app_icon_flappy.png", xysize=(60, 60)) xalign 0.5
                        text "Flappy Point" font FONT_HAND_FALLBACK size 17 color "#f5f1e8" xalign 0.5 text_align 0.5 substitute False

        ## App Thông tin nằm cố định cuối màn hình (dock hướng dẫn sử dụng điện thoại)
        button:
            style "phone_icon_tile"
            xalign 0.5
            yalign 1.0
            yoffset -6
            xsize 120
            padding (6, 8)
            action SetVariable("phone_open_app", "info")
            vbox:
                spacing 6
                xalign 0.5
                add Transform("gui/custom/app_icon_info.png", xysize=(58, 58)) xalign 0.5
                text "Thông tin" font FONT_HAND_FALLBACK size 18 color "#cbd5e1" xalign 0.5 text_align 0.5 substitute False


screen phone_app_info():
    $ _is_horror = (phase == "horror")

    vbox:
        spacing 12
        xfill True
        yfill True

        text "HƯỚNG DẪN ĐIỆN THOẠI" font "fonts/Lora-Bold.ttf" size 23 color ("#ff8c99" if _is_horror else "#f3c969") bold True substitute False

        viewport:
            scrollbars "vertical"
            mousewheel True
            draggable True
            vscrollbar_unscrollable "hide"
            vscrollbar_xsize 10
            yfill True
            xfill True

            vbox:
                spacing 10
                xfill True

                frame:
                    style ("hud_card_horror" if _is_horror else "hud_card")
                    padding (14, 12)
                    xfill True
                    vbox:
                        spacing 6
                        text "1. ỨNG DỤNG BẢN ĐỒ" font FONT_MONO_BOLD size 15 kerning 1 color "#86efac" substitute False
                        text "• Rê chuột vào chấm phòng bất kỳ để xem thông tin." font FONT_HAND_FALLBACK size 19 color "#e2e8f0" substitute False
                        text "• Bấm vào phòng (hoặc chữ C cổng chính) để bật dẫn đường ★ và tô sáng nút đi bên phải." font FONT_HAND_FALLBACK size 19 color "#e2e8f0" substitute False
                        text "• Bấm nút Ghim (góc trên phải) để thu nhỏ bản đồ dưới thanh Căng thẳng." font FONT_HAND_FALLBACK size 19 color "#e2e8f0" substitute False

                frame:
                    style ("hud_card_horror" if _is_horror else "hud_card")
                    padding (14, 12)
                    xfill True
                    vbox:
                        spacing 6
                        text "2. TRÌNH DUYỆT & FLAPPY POINT" font FONT_MONO_BOLD size 15 kerning 1 color "#7dd3fc" substitute False
                        text "• Điện thoại đang mất mạng — mở Trình duyệt để chơi khủng long Dino giải trí (không tốn giờ hay Stress)." font FONT_HAND_FALLBACK size 19 color "#e2e8f0" substitute False
                        text "• Flappy Point dùng để giải trí và lưu điểm kỷ lục." font FONT_HAND_FALLBACK size 19 color "#e2e8f0" substitute False

                frame:
                    style ("hud_card_horror" if _is_horror else "hud_card")
                    padding (14, 12)
                    xfill True
                    vbox:
                        spacing 6
                        text "3. ẢNH & THANH THAO TÁC ĐÁY" font FONT_MONO_BOLD size 15 kerning 1 color "#fde047" substitute False
                        text "• Ảnh lưu lại hình ảnh kỷ niệm, hint và easter egg." font FONT_HAND_FALLBACK size 19 color "#e2e8f0" substitute False
                        text "• 3 nút dưới đáy: Quay lại (về trước), Trang chủ (màn hình chính), Đóng (cất điện thoại)." font FONT_HAND_FALLBACK size 19 color "#e2e8f0" substitute False
