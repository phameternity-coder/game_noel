## Ứng dụng Trình duyệt (dọc, trong khung điện thoại): Không có mạng + Chrome Dino giải trí (0 phút, không đổi Stress/Hunger)

screen phone_app_browser():
    default phone_dino = ChromeDinoGame(width=410, height=252, ground_y=204, dino_x=38)
    $ _is_night = phone_dino.is_night_mode()
    $ _bg = "#202124" if _is_night else "#ffffff"
    $ _fg = "#e8eaed" if _is_night else "#202124"
    $ _sub = "#9aa0a6" if _is_night else "#5f6368"
    $ _bar_bg = "#292a2d" if _is_night else "#f1f3f4"
    $ _pill_bg = "#202124" if _is_night else "#ffffff"
    $ _btn_bg = "#3c4043" if _is_night else "#e2e8f0"
    $ _btn_hover = "#5f6368" if _is_night else "#cbd5e1"
    $ _border = "#3c4043" if _is_night else "#dadce0"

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
                background Solid(_bar_bg)
                xfill True
                ysize 46
                padding (10, 6)

                hbox:
                    spacing 8
                    yalign 0.5
                    xfill True

                    frame:
                        background Solid(_pill_bg)
                        xsize 326
                        ysize 34
                        padding (10, 0)
                        yalign 0.5
                        hbox:
                            spacing 6
                            yalign 0.5
                            text "⚠" size 15 color _sub yalign 0.5 substitute False
                            text "chrome://dino" size 15 color _fg yalign 0.5 substitute False
                            text "(Offline)" size 13 color _sub yalign 0.5 substitute False

                    textbutton "↻":
                        action Function(phone_dino.reset, False)
                        xysize (36, 34)
                        yalign 0.5
                        background Solid(_btn_bg)
                        hover_background Solid(_btn_hover)
                        text_size 18
                        text_color _fg
                        text_xalign 0.5
                        text_yalign 0.5

                    textbutton "✕":
                        action SetVariable("phone_open_app", "home")
                        xysize (36, 34)
                        yalign 0.5
                        background Solid(_btn_bg)
                        hover_background Solid("#7f1d1d" if _is_night else "#fecaca")
                        text_size 16
                        text_color _fg
                        text_hover_color ("#fecaca" if _is_night else "#b91c1c")
                        text_xalign 0.5
                        text_yalign 0.5

            add Solid(_border, xysize=(432, 1))

            ## 2. Nội dung trang lỗi mất mạng + game Dino cân đối trên màn hình dọc
            frame:
                background Solid(_bg)
                xfill True
                ysize 695
                padding (10, 12)

                vbox:
                    spacing 14
                    xfill True
                    yfill True

                    frame:
                        background Solid(_border)
                        xalign 0.5
                        padding (1, 1)
                        add phone_dino

                    vbox:
                        spacing 8
                        xfill True
                        xpos 4

                        text "Không có kết nối Internet" size 22 color _fg bold True substitute False
                        text "Hãy thử:" size 14 color _sub substitute False
                        vbox:
                            spacing 4
                            xpos 8
                            text "• Kiểm tra lại Wi-Fi hoặc dữ liệu di động" size 13 color _sub substitute False
                            text "• Chạm màn hình / SPACE / ↑ để nhảy" size 13 color _sub substitute False
                            text "• Giữ ↓ hoặc nút Cúi để né chim" size 13 color _sub substitute False

                        text "ERR_INTERNET_DISCONNECTED" size 12 color _sub substitute False

                    frame:
                        background Solid("#2b2d31" if _is_night else "#f1f3f4")
                        xfill True
                        padding (14, 10)
                        hbox:
                            xfill True
                            text "Kỷ lục: [persistent.dino_high_score] điểm" size 15 color _fg bold True yalign 0.5
                            text "Giải trí (0 phút)" size 13 color _sub xalign 1.0 yalign 0.5 substitute False

                    ## Nút bấm cảm ứng đồng bộ giao diện Chrome
                    hbox:
                        spacing 10
                        xfill True
                        yalign 1.0

                        textbutton "▲  NHẢY":
                            action Function(phone_dino.press_jump)
                            xfill True
                            ysize 62
                            background Solid("#3b82f6" if _is_night else "#1a73e8")
                            hover_background Solid("#2563eb" if _is_night else "#1557b0")
                            text_size 17
                            text_bold True
                            text_color "#ffffff"
                            text_xalign 0.5
                            text_yalign 0.5

                        button:
                            xfill True
                            ysize 62
                            background Solid("#3c4043" if _is_night else "#e8eaed")
                            hover_background Solid("#5f6368" if _is_night else "#dadce0")
                            action NullAction()
                            hovered Function(phone_dino.set_duck, True)
                            unhovered Function(phone_dino.set_duck, False)
                            text "▼  CÚI (Rê giữ)" size 16 color _fg bold True xalign 0.5 yalign 0.5 substitute False
