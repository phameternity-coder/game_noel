## Khung điện thoại viền đen (Dọc & Ngang) + Màn hình chính
## Lưu ý cho dev mở rộng:
## - Đừng sửa file này nếu bạn chỉ làm app Ảnh (app_gallery.rpy) hoặc Flappy Point (app_flappy.rpy).
## - Kích thước vùng nội dung dọc bên trong màn hình điện thoại: 432 x 742 px.

screen phone_screen(initial_app=None):
    modal True
    zorder 100

    on "show" action If(initial_app is not None, SetVariable("phone_open_app", initial_app))

    key "K_ESCAPE" action If(phone_open_app == "home", Hide("phone_screen"), SetVariable("phone_open_app", "home"))

    add Solid("#000000cc")

    if phone_open_app == "map":
        ## Điện thoại xoay ngang cho ứng dụng Bản đồ (tỷ lệ khớp khung dọc)
        frame:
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
                    background Frame("gui/custom/phone_screen_bg.png", Borders(16, 16, 16, 16))
                    xsize 1418
                    ysize 728
                    padding (14, 10)

                    use phone_app_map

                ## Viền phải: Thanh gạt cạnh bên
                add Solid("#475569", xysize=(4, 120)) yalign 0.5

    else:
        ## Điện thoại đứng (Dọc) cho Home, Ảnh, Trình duyệt, Flappy Point và Thông tin
        frame:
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
                    background Frame("gui/custom/phone_screen_bg.png", Borders(16, 16, 16, 16))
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
                            text "{}".format(format_game_time()) size 15 color "#f8fafc" bold True yalign 0.5 substitute False
                            text "Không có dịch vụ  •  Quốc Học" size 12 color "#94a3b8" xalign 1.0 yalign 0.5 substitute False

                        add Solid("#1e293b", xysize=(432, 1))

                        ## Vùng nội dung App (432 x 742 khả dụng bên trong padding)
                        frame:
                            background None
                            padding (0, 0)
                            xsize 432
                            ysize 742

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

                        add Solid("#1e293b", xysize=(432, 1))

                        ## Thanh thao tác dưới cùng bằng icon tự vẽ (Quay lại / Home / Đóng)
                        hbox:
                            xfill True
                            ysize 40

                            button:
                                action If(phone_open_app == "home", Hide("phone_screen"), SetVariable("phone_open_app", "home"))
                                xsize 144
                                ysize 40
                                yalign 0.5
                                background None
                                hover_background Solid("#1e293b")
                                add "gui/custom/nav_icon_back.png" xalign 0.5 yalign 0.5

                            button:
                                action SetVariable("phone_open_app", "home")
                                xsize 144
                                ysize 40
                                yalign 0.5
                                background None
                                hover_background Solid("#1e293b")
                                add Transform("gui/custom/nav_icon_home.png", alpha=(1.0 if phone_open_app == "home" else 0.72)) xalign 0.5 yalign 0.5

                            button:
                                action Hide("phone_screen")
                                xsize 144
                                ysize 40
                                yalign 0.5
                                background None
                                hover_background Solid("#7f1d1d")
                                add "gui/custom/nav_icon_close.png" xalign 0.5 yalign 0.5


screen phone_home_grid():
    fixed:
        xsize 432
        ysize 742

        vbox:
            xfill True
            ypos 18

            ## Đồng hồ màn hình chính điện thoại
            vbox:
                spacing 4
                xalign 0.5
                text "{}".format(format_game_time()) size 52 color "#f5c469" bold True xalign 0.5 substitute False
                text "{}  •  {} ({})".format(get_phase_label(), get_loc_name(current_room), current_room) size 14 color "#cbd5e1" xalign 0.5 text_align 0.5 substitute False
                if nav_target:
                    text "Đang dẫn đường: {} ({})".format(get_loc_name(nav_target), nav_target) size 13 color "#38bdf8" bold True xalign 0.5 substitute False

            null height 38

            ## 4 ứng dụng chính trên 1 hàng ngang (chỉ icon + tên như điện thoại thật)
            hbox:
                xalign 0.5
                spacing 8

                ## 1. Ảnh
                button:
                    xsize 100
                    padding (4, 6)
                    background None
                    hover_background Solid("#ffffff18")
                    action SetVariable("phone_open_app", "gallery")
                    vbox:
                        spacing 7
                        xalign 0.5
                        add Transform("gui/custom/app_icon_gallery.png", xysize=(60, 60)) xalign 0.5
                        text "Ảnh" size 13 color "#f8fafc" xalign 0.5 text_align 0.5 substitute False

                ## 2. Map
                button:
                    xsize 100
                    padding (4, 6)
                    background None
                    hover_background Solid("#ffffff18")
                    action SetVariable("phone_open_app", "map")
                    vbox:
                        spacing 7
                        xalign 0.5
                        add Transform("gui/custom/app_icon_map.png", xysize=(60, 60)) xalign 0.5
                        text "Map" size 13 color "#f8fafc" xalign 0.5 text_align 0.5 substitute False

                ## 3. Trình duyệt
                button:
                    xsize 100
                    padding (4, 6)
                    background None
                    hover_background Solid("#ffffff18")
                    action SetVariable("phone_open_app", "browser")
                    vbox:
                        spacing 7
                        xalign 0.5
                        add Transform("gui/custom/app_icon_browser.png", xysize=(60, 60)) xalign 0.5
                        text "Trình duyệt" size 13 color "#f8fafc" xalign 0.5 text_align 0.5 substitute False

                ## 4. Flappy Point
                button:
                    xsize 100
                    padding (4, 6)
                    background None
                    hover_background Solid("#ffffff18")
                    action SetVariable("phone_open_app", "flappy")
                    vbox:
                        spacing 7
                        xalign 0.5
                        add Transform("gui/custom/app_icon_flappy.png", xysize=(60, 60)) xalign 0.5
                        text "Flappy Point" size 13 color "#f8fafc" xalign 0.5 text_align 0.5 substitute False

        ## App Thông tin nằm cố định cuối màn hình (dock hướng dẫn sử dụng điện thoại)
        button:
            xalign 0.5
            yalign 1.0
            yoffset -6
            xsize 104
            padding (6, 6)
            background None
            hover_background Solid("#ffffff18")
            action SetVariable("phone_open_app", "info")
            vbox:
                spacing 6
                xalign 0.5
                add Transform("gui/custom/app_icon_info.png", xysize=(58, 58)) xalign 0.5
                text "Thông tin" size 13 color "#cbd5e1" xalign 0.5 text_align 0.5 substitute False


screen phone_app_info():
    vbox:
        spacing 12
        xfill True
        yfill True

        text "HƯỚNG DẪN ĐIỆN THOẠI" size 20 color "#f5c469" bold True substitute False

        viewport:
            scrollbars "vertical"
            mousewheel True
            vscrollbar_unscrollable "hide"
            vscrollbar_xsize 6
            ysize 690
            xfill True

            vbox:
                spacing 10
                xfill True

                frame:
                    background "#111c33"
                    padding (12, 10)
                    xfill True
                    vbox:
                        spacing 4
                        text "1. Ứng dụng Map" size 16 color "#86efac" bold True substitute False
                        text "• Rê chuột vào chấm phòng bất kỳ để xem thông tin chi tiết." size 14 color "#e2e8f0" substitute False
                        text "• Nhấn vào phòng (hoặc chữ C cổng chính) để bật/tắt dẫn đường ngắn nhất và highlight nút đi bên phải." size 14 color "#e2e8f0" substitute False
                        text "• Bấm nút Ghim (góc trên phải) để thu nhỏ bản đồ dưới thanh Stress/Hunger." size 14 color "#e2e8f0" substitute False

                frame:
                    background "#111c33"
                    padding (12, 10)
                    xfill True
                    vbox:
                        spacing 4
                        text "2. Trình duyệt & Flappy Point" size 16 color "#7dd3fc" bold True substitute False
                        text "• Điện thoại đang mất mạng — mở Trình duyệt để chơi khủng long Dino giải trí (không tốn giờ hay Stress)." size 14 color "#e2e8f0" substitute False
                        text "• Flappy Point dùng để giải trí và lưu điểm kỷ lục." size 14 color "#e2e8f0" substitute False

                frame:
                    background "#111c33"
                    padding (12, 10)
                    xfill True
                    vbox:
                        spacing 4
                        text "3. Ảnh & Thanh thao tác đáy" size 16 color "#fde047" bold True substitute False
                        text "• Ảnh lưu lại hình ảnh kỷ niệm, hint và easter egg." size 14 color "#e2e8f0" substitute False
                        text "• 3 nút dưới đáy: Mũi tên trái (Quay lại), Vòng tròn (Về màn hình chính), Dấu X (Cất điện thoại)." size 14 color "#e2e8f0" substitute False
