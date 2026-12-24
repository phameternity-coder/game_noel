## Ứng dụng Trình duyệt (dọc, trong khung điện thoại): Trang báo mất kết nối Internet (không có game)

screen phone_app_browser():
    $ _is_horror = (phase == "horror")
    $ _bg = "#202124" if _is_horror else "#ffffff"
    $ _fg = "#e8eaed" if _is_horror else "#202124"
    $ _sub = "#9aa0a6" if _is_horror else "#5f6368"
    $ _bar_bg = "#292a2d" if _is_horror else "#f1f3f4"
    $ _pill_bg = "#202124" if _is_horror else "#ffffff"
    $ _btn_bg = "#3c4043" if _is_horror else "#e2e8f0"
    $ _btn_hover = "#5f6368" if _is_horror else "#cbd5e1"
    $ _border = "#3c4043" if _is_horror else "#dadce0"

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
                ysize (54 if ux_is_phone_ui() else 46)
                padding ((8, 6) if ux_is_phone_ui() else (10, 6))

                hbox:
                    spacing 8
                    yalign 0.5
                    xfill True

                    frame:
                        background Solid(_pill_bg)
                        xsize (296 if ux_is_phone_ui() else 326)
                        ysize (40 if ux_is_phone_ui() else 34)
                        padding (10, 0)
                        yalign 0.5
                        hbox:
                            spacing 6
                            yalign 0.5
                            text "⚠" size (17 if ux_is_phone_ui() else 15) color _sub yalign 0.5 substitute False
                            text "quochocquynhon.edu.vn" size (17 if ux_is_phone_ui() else 15) color _fg yalign 0.5 substitute False

                    textbutton "↻":
                        action NullAction()
                        xysize ((48, 42) if ux_is_phone_ui() else (36, 34))
                        yalign 0.5
                        background Solid(_btn_bg)
                        hover_background Solid(_btn_hover)
                        text_size (22 if ux_is_phone_ui() else 18)
                        text_color _fg
                        text_xalign 0.5
                        text_yalign 0.5

                    textbutton "✕":
                        action SetVariable("phone_open_app", "home")
                        xysize ((48, 42) if ux_is_phone_ui() else (36, 34))
                        yalign 0.5
                        background Solid(_btn_bg)
                        hover_background Solid("#7f1d1d" if _is_horror else "#fecaca")
                        text_size (22 if ux_is_phone_ui() else 16)
                        text_color _fg
                        text_hover_color ("#fecaca" if _is_horror else "#b91c1c")
                        text_xalign 0.5
                        text_yalign 0.5

            add Solid(_border, xysize=(432, 1))

            ## 2. Trang thông báo mất mạng tĩnh (giống Chrome trên điện thoại)
            frame:
                background Solid(_bg)
                xfill True
                yfill True
                padding (28, 72)

                vbox:
                    spacing 18
                    xfill True

                    text _("Không có kết nối Internet") size 24 color _fg bold True

                    vbox:
                        spacing 8
                        xfill True
                        text _("Hãy thử:") size 16 color _sub
                        vbox:
                            spacing 5
                            xpos 14
                            text _("• Tắt chế độ máy bay") size 15 color _sub
                            text _("• Kiểm tra lại Wi-Fi hoặc dữ liệu di động") size 15 color _sub
                            text _("• Kết nối lại với Wi-Fi") size 15 color _sub

                    null height 4
                    text "ERR_INTERNET_DISCONNECTED" font FONT_MONO_FALLBACK size 13 color _sub substitute False
