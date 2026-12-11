## Ứng dụng Trình duyệt (dọc, trong khung điện thoại): Không có mạng + Chrome Dino giải trí (0 phút, không đổi Stress/Hunger)

screen phone_app_browser():
    default phone_dino = ChromeDinoGame(width=560, height=256, ground_y=210, dino_x=46)
    $ _is_night = phone_dino.is_night_mode()
    $ _bg = "#202124" if _is_night else "#ffffff"
    $ _fg = "#e8eaed" if _is_night else "#202124"
    $ _sub = "#9aa0a6" if _is_night else "#5f6368"

    key "K_SPACE" action Function(phone_dino.press_jump)
    key "K_UP" action Function(phone_dino.press_jump)
    key "K_w" action Function(phone_dino.press_jump)
    key "K_DOWN" action Function(phone_dino.set_duck, True)
    key "K_s" action Function(phone_dino.set_duck, True)
    key "keyup_K_DOWN" action Function(phone_dino.set_duck, False)
    key "keyup_K_s" action Function(phone_dino.set_duck, False)

    frame:
        background Solid(_bg)
        xfill True
        yfill True
        padding (0, 0)

        vbox:
            spacing 0
            xfill True
            yfill True

            ## 1. Thanh tiêu đề trình duyệt di động
            frame:
                background Solid("#f1f3f4")
                xfill True
                ysize 46
                padding (10, 6)

                hbox:
                    spacing 8
                    yalign 0.5
                    xfill True

                    frame:
                        background Solid("#ffffff")
                        xsize 326
                        ysize 34
                        padding (10, 0)
                        yalign 0.5
                        hbox:
                            spacing 6
                            yalign 0.5
                            text "⚠" size 15 color "#5f6368" yalign 0.5 substitute False
                            text "chrome://dino" size 15 color "#202124" yalign 0.5 substitute False
                            text "(Offline)" size 13 color "#80868b" yalign 0.5 substitute False

                    textbutton "↻":
                        action Function(phone_dino.reset, False)
                        xysize (36, 34)
                        yalign 0.5
                        background Solid("#e2e8f0")
                        hover_background Solid("#cbd5e1")
                        text_size 18
                        text_color "#334155"
                        text_xalign 0.5
                        text_yalign 0.5

                    textbutton "✕":
                        action SetVariable("phone_open_app", "home")
                        xysize (36, 34)
                        yalign 0.5
                        background Solid("#e2e8f0")
                        hover_background Solid("#fecaca")
                        text_size 16
                        text_color "#334155"
                        text_hover_color "#b91c1c"
                        text_xalign 0.5
                        text_yalign 0.5

            add Solid("#dadce0", xysize=(432, 1))

            ## 2. Nội dung trang lỗi mất mạng + game Dino thu vừa màn hình dọc
            frame:
                background Solid(_bg)
                xfill True
                ysize 695
                padding (8, 14)

                vbox:
                    spacing 12
                    xfill True

                    frame:
                        background Solid(_bg)
                        xalign 0.5
                        padding (0, 0)
                        add Transform(phone_dino, zoom=0.75)

                    vbox:
                        spacing 8
                        xpos 8
                        xsize 400

                        text "Không có kết nối Internet" size 23 color _fg bold True substitute False
                        text "Hãy thử:" size 15 color _sub substitute False
                        vbox:
                            spacing 4
                            xpos 10
                            text "• Kiểm tra lại Wi-Fi hoặc dữ liệu di động" size 14 color _sub substitute False
                            text "• Chạm màn hình / SPACE / ↑ để nhảy" size 14 color _sub substitute False
                            text "• Giữ ↓ hoặc nút Cúi để né chim" size 14 color _sub substitute False

                        text "ERR_INTERNET_DISCONNECTED" size 13 color _sub substitute False

                    frame:
                        background Solid("#2b2d31" if _is_night else "#f1f5f9")
                        xfill True
                        padding (12, 8)
                        hbox:
                            xfill True
                            text "Kỷ lục: [persistent.dino_high_score] điểm" size 15 color _fg bold True yalign 0.5
                            text "Giải trí (0 phút)" size 13 color _sub xalign 1.0 yalign 0.5 substitute False

                    ## Nút bấm cảm ứng cho người chơi dùng chuột trên điện thoại dọc
                    hbox:
                        spacing 12
                        xalign 0.5

                        textbutton "▲ NHẢY":
                            action Function(phone_dino.press_jump)
                            xysize (190, 52)
                            background Frame("gui/custom/btn_success_idle.png", Borders(12, 10, 12, 10))
                            hover_background Frame("gui/custom/btn_success_hover.png", Borders(12, 10, 12, 10))
                            text_size 17
                            text_bold True
                            text_color "#ffffff"
                            text_xalign 0.5
                            text_yalign 0.5

                        button:
                            xysize (190, 52)
                            background Frame("gui/custom/btn_pill_idle.png", Borders(12, 10, 12, 10))
                            hover_background Frame("gui/custom/btn_pill_hover.png", Borders(12, 10, 12, 10))
                            action NullAction()
                            hovered Function(phone_dino.set_duck, True)
                            unhovered Function(phone_dino.set_duck, False)
                            text "▼ CÚI (Rê giữ)" size 16 color "#f3efe6" bold True xalign 0.5 yalign 0.5 substitute False
