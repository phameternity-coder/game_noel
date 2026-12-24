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
    default nav_hover_tip = None

    on "show" action [If(phase == "horror", SetVariable("phone_open_app", "map"), If(initial_app is not None, SetVariable("phone_open_app", initial_app))), SetScreenVariable("selected_photo_idx", None), SetScreenVariable("inspected_id", None), SetScreenVariable("map_top_tip", None), SetScreenVariable("nav_hover_tip", None)]
    on "hide" action [SetScreenVariable("selected_photo_idx", None), SetScreenVariable("inspected_id", None), SetScreenVariable("map_top_tip", None), SetScreenVariable("nav_hover_tip", None)]
    $ _is_horror = (phase == "horror")
    $ _active_app = "map" if _is_horror else phone_open_app
    $ _is_phone_touch = ux_is_phone_ui()

    $ _ph_rm = ui_effective_reduce_motion(persistent.reduce_motion)
    key "K_ESCAPE" action If(_is_horror or _active_app == "home", Hide("phone_screen"), SetVariable("phone_open_app", "home"))
    key "game_menu" action If(_is_horror or _active_app == "home", Hide("phone_screen"), SetVariable("phone_open_app", "home"))

    add Solid("#05080fd6")

    if _active_app == "map":
        ## Điện thoại xoay ngang cho ứng dụng Bản đồ (tỷ lệ khớp khung dọc)
        $ _map_zoom = 1.09 if _is_phone_touch else 1.0
        frame at (ui_modal_zoom_pop(_map_zoom) if not _ph_rm else ui_static_zoom(_map_zoom)):
            background Frame("gui/custom/phone_chassis.png", Borders(24, 24, 24, 24))
            xalign 0.5
            yalign 0.5
            xsize 1680
            ysize 820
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
                    xsize 1606
                    ysize 792
                    padding (18, 14)

                    use phone_app_map(inspected_id, map_top_tip)

                ## Viền phải: Thanh gạt cạnh bên
                add Solid("#475569", xysize=(4, 120)) yalign 0.5

    else:
        ## Điện thoại đứng (Dọc) cho Home, Ảnh, Trình duyệt, Flappy Point và Thông tin
        $ _phone_zoom = 1.15 if _is_phone_touch else 1.0
        frame at (ui_modal_zoom_pop(_phone_zoom) if not _ph_rm else ui_static_zoom(_phone_zoom)):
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
                            text "{}".format(format_game_time()) font FONT_MONO_BOLD size (16 if _is_phone_touch else 14) color ("#ff8c99" if _is_horror else "#f3c969") yalign 0.5 substitute False
                            hbox:
                                xalign 1.0
                                yalign 0.5
                                spacing 6
                                text _carrier_txt font (FONT_MONO_BOLD if _carrier_uncanny else gui.interface_text_font) size (14 if _is_phone_touch else 12) color ("#ff5c6a" if _carrier_uncanny else ("#ff8c99" if _is_horror else "#9aa6b5")) yalign 0.5 substitute False
                                add _sig_img yalign 0.5
                                text "{}%".format(_bat_pct) font FONT_MONO_BOLD size (13 if _is_phone_touch else 11) color ("#ef4444" if _bat_pct <= 10 else ("#f2c96b" if _bat_pct <= 45 else "#86efac")) yalign 0.5 substitute False
                                add _bat_img yalign 0.5

                        add Solid("#94a3b828", xysize=(432, 1))

                        ## Vùng nội dung App (432 x 734 khả dụng bên trong padding, clipping bảo vệ thanh trên/dưới)
                        frame:
                            background None
                            padding (0, 0)
                            xsize 432
                            ysize 734
                            clipping True

                            if _active_app == "gallery":
                                use phone_app_gallery(selected_photo_idx)
                            elif _active_app == "browser":
                                use phone_app_browser
                            elif _active_app == "flappy":
                                use phone_app_flappy
                            elif _active_app == "info":
                                use phone_app_info
                            else:
                                use phone_home_grid

                        add Solid("#94a3b828", xysize=(432, 1))

                        ## Thanh thao tác dưới cùng chỉ hiện icon (rê chuột để hiện popup tên nút)
                        hbox:
                            xfill True
                            ysize 48

                            button:
                                style "phone_nav_btn"
                                alt _("Quay lại")
                                action [SetScreenVariable("selected_photo_idx", None), If(_active_app == "home", Hide("phone_screen"), SetVariable("phone_open_app", "home"))]
                                hovered SetScreenVariable("nav_hover_tip", "back")
                                unhovered SetScreenVariable("nav_hover_tip", None)
                                xsize 144
                                ysize 48
                                yalign 0.5
                                add Transform("gui/custom/nav_icon_back.png", xysize=(22, 22)) xalign 0.5 yalign 0.5

                            button:
                                style "phone_nav_btn"
                                alt _("Trang chủ")
                                action [SetScreenVariable("selected_photo_idx", None), SetVariable("phone_open_app", "home")]
                                hovered SetScreenVariable("nav_hover_tip", "home")
                                unhovered SetScreenVariable("nav_hover_tip", None)
                                xsize 144
                                ysize 48
                                yalign 0.5
                                add Transform("gui/custom/nav_icon_home.png", xysize=(22, 22), alpha=(1.0 if _active_app == "home" else 0.72)) xalign 0.5 yalign 0.5

                            button:
                                style "phone_nav_btn"
                                alt _("Đóng điện thoại")
                                action Hide("phone_screen")
                                hovered SetScreenVariable("nav_hover_tip", "close")
                                unhovered SetScreenVariable("nav_hover_tip", None)
                                xsize 144
                                ysize 48
                                yalign 0.5
                                hover_background Solid("#7f1d1d")
                                add Transform("gui/custom/nav_icon_close.png", xysize=(22, 22)) xalign 0.5 yalign 0.5

        if nav_hover_tip and not _is_phone_touch:
            $ _nav_tips = {"back": __("Quay lại"), "home": __("Trang chủ"), "close": __("Đóng")}
            $ _nav_xoff = -144 if nav_hover_tip == "back" else (144 if nav_hover_tip == "close" else 0)
            frame:
                background Frame("gui/custom/card_surface.png", Borders(14, 10, 14, 10))
                xalign 0.5
                xoffset _nav_xoff
                yalign 0.5
                yoffset 472
                padding (14, 6)
                text _nav_tips.get(nav_hover_tip, "") font FONT_MONO_FALLBACK size 15 color ("#fca5a5" if nav_hover_tip == "close" else "#ffe49e") substitute False


screen phone_home_grid():
    $ _is_horror = (phase == "horror")
    $ _is_phone_home = ux_is_phone_ui()
    $ _dot_col = "#ef4444" if _is_horror else ("#60a5fa" if phase == "night" else "#f59e0b")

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
                        text "●" font "DejaVuSans.ttf" size (12 if _is_phone_home else 10) color _dot_col yalign 0.5 substitute False
                        text "{} ({})".format(get_loc_name(current_room), current_room) font gui.interface_text_font size (20 if _is_phone_home else 17) color "#e2e8f0" yalign 0.5 substitute False
                    if _is_horror:
                        text "[{}][{}][{}][{}]  ·  {}/4  ·  {}/8".format(gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3], count_mandatory_solved(), count_electives_solved()) font FONT_MONO_BOLD size (16 if _is_phone_home else 14) color "#ffe49e" xalign 0.5 substitute False
                    elif nav_target:
                        text "★ {} ({})".format(get_loc_name(nav_target), nav_target) font gui.interface_text_font size (18 if _is_phone_home else 15) color "#7dd3fc" bold True xalign 0.5 substitute False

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
                        text _("Ảnh") font FONT_HAND_FALLBACK size (22 if _is_phone_home else 19) color "#f5f1e8" xalign 0.5 text_align 0.5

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
                        text _("Bản đồ") font FONT_HAND_FALLBACK size (22 if _is_phone_home else 19) color "#f5f1e8" xalign 0.5 text_align 0.5

                ## 3. Trình duyệt
                button:
                    style "phone_icon_tile"
                    xsize 124
                    padding (6, 10)
                    action SetVariable("phone_open_app", "browser")
                    vbox:
                        spacing 8
                        xalign 0.5
                        add Transform("gui/custom/app_icon_browser.png", xysize=(64, 64)) xalign 0.5
                        text _("Trình duyệt") font FONT_HAND_FALLBACK size (22 if _is_phone_home else 19) color "#f5f1e8" xalign 0.5 text_align 0.5

                ## 4. Flappy Point
                button:
                    style "phone_icon_tile"
                    xsize 124
                    padding (6, 10)
                    action SetVariable("phone_open_app", "flappy")
                    vbox:
                        spacing 8
                        xalign 0.5
                        add Transform("gui/custom/app_icon_flappy.png", xysize=(64, 64)) xalign 0.5
                        text "Flappy Point" font FONT_HAND_FALLBACK size (21 if _is_phone_home else 18) color "#f5f1e8" xalign 0.5 text_align 0.5 substitute False

                ## 5. Hướng dẫn
                button:
                    style "phone_icon_tile"
                    xsize 124
                    padding (6, 10)
                    action SetVariable("phone_open_app", "info")
                    vbox:
                        spacing 8
                        xalign 0.5
                        add Transform("gui/custom/app_icon_info.png", xysize=(64, 64)) xalign 0.5
                        text _("Hướng dẫn") font FONT_HAND_FALLBACK size (22 if _is_phone_home else 19) color "#cbd5e1" xalign 0.5 text_align 0.5

                ## 6. Ô trống (giữ nguyên lưới 3x2)
                fixed:
                    xsize 124
                    ysize 110


screen phone_app_info():
    $ _is_horror = (phase == "horror")
    $ _is_phone_info = ux_is_phone_ui()

    vbox:
        spacing 14
        xfill True
        ypos 4

        text _("HƯỚNG DẪN") font "fonts/Lora-Bold.ttf" size (24 if _is_phone_info else 22) color ("#ff8c99" if _is_horror else "#f3c969") bold True

        frame:
            style ("hud_card_horror" if _is_horror else "hud_card")
            padding (18, 18)
            xfill True
            vbox:
                spacing 14
                xfill True
                text _("• Bản đồ: Xem vị trí của bản thân và xem trạng thái của các phòng. Ấn chọn một phòng bất kì để được chỉ dẫn đến đó.") font FONT_HAND_FALLBACK size (22 if _is_phone_info else 20) color "#e2e8f0" line_spacing 4
                text _("• Ghi chú: Trong menu, dùng để xem thông tin của những mẫu giấy thu thập được.") font FONT_HAND_FALLBACK size (22 if _is_phone_info else 20) color "#e2e8f0" line_spacing 4
                text _("• Lưu & Tải: Dùng nút Lưu dưới hộp thoại hoặc Menu -> Lưu / Tiếp tục chơi (có 4 ô thủ công, Lưu nhanh và Lưu tự động; xem chi tiết ở mục Hướng dẫn).") font FONT_HAND_FALLBACK size (22 if _is_phone_info else 20) color "#e2e8f0" line_spacing 4
                text _("• Ảnh & Giải trí: Xem lại kỷ niệm hoặc chơi Flappy Point.") font FONT_HAND_FALLBACK size (22 if _is_phone_info else 20) color "#e2e8f0" line_spacing 4
                text _("• Thanh điều hướng: Quay lại, về Trang chủ hoặc bấm Esc để cất điện thoại.") font FONT_HAND_FALLBACK size (22 if _is_phone_info else 20) color "#cbd5e1" line_spacing 4
