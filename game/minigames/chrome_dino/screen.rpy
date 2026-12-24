## Chrome offline browser UI & Chrome Dino minigame entrypoint

screen chrome_dino_browser_screen():
    modal True
    zorder 98

    default dino_game = ChromeDinoGame()
    $ _is_dino_touch = renpy.variant("touch") or ("ux_is_mobile_or_tablet" in globals() and ux_is_mobile_or_tablet())
    $ is_night = dino_game.is_night_mode()
    $ page_bg = "#202124" if is_night else "#ffffff"
    $ page_fg = "#e8eaed" if is_night else "#202124"
    $ page_sub = "#9aa0a6" if is_night else "#5f6368"

    ## Phím điều khiển game & thoát trình duyệt
    key "K_SPACE" action Function(dino_game.press_jump, _update_screens=False)
    key "K_UP" action Function(dino_game.press_jump, _update_screens=False)
    key "K_w" action Function(dino_game.press_jump, _update_screens=False)
    key "K_DOWN" action Function(dino_game.set_duck, True, _update_screens=False)
    key "K_s" action Function(dino_game.set_duck, True, _update_screens=False)
    key "keyup_K_DOWN" action Function(dino_game.set_duck, False, _update_screens=False)
    key "keyup_K_s" action Function(dino_game.set_duck, False, _update_screens=False)
    key "K_ESCAPE" action Function(dino_game.commit_exit)
    key "game_menu" action Function(dino_game.commit_exit)

    add Solid("#020617cc")

    ## Khung cửa sổ trình duyệt Google Chrome
    frame:
        background Solid("#dadce0")
        xalign 0.5
        yalign 0.5
        xsize 1480
        ysize 880
        padding (2, 2)

        vbox:
            spacing 0
            xfill True

            ## 1. Thanh tiêu đề & Tab của Chrome
            frame:
                background Solid("#dee1e6")
                xfill True
                ysize 52
                padding (12, 8, 0, 0)

                hbox:
                    xfill True
                    yalign 1.0

                    ## Tab đang mở
                    hbox:
                        spacing 8
                        frame:
                            background Solid("#ffffff")
                            xsize 360
                            ysize 44
                            padding (16, 0)
                            hbox:
                                spacing 10
                                yalign 0.5
                                xfill True
                                add DINO_SPRITE_CACHE[("day", "favicon")][0] yalign 0.5
                                text _("Không có kết nối Internet") size 18 color "#202124" yalign 0.5
                                textbutton "×":
                                    action Function(dino_game.commit_exit)
                                    xalign 1.0
                                    yalign 0.5
                                    padding ((14, 8) if _is_dino_touch else (8, 2))
                                    background None
                                    hover_background Solid("#e8eaed")
                                    text_size 20
                                    text_color "#5f6368"
                                    text_hover_color "#202124"

                        textbutton "+":
                            action Notify(__("Không thể mở tab mới khi mất kết nối Internet!"))
                            yalign 0.5
                            padding (12, 4)
                            background None
                            hover_background Solid("#cbd5e1")
                            text_size 22
                            text_color "#5f6368"

                    ## Nút điều khiển cửa sổ (- □ ✕) ở góc phải trên
                    hbox:
                        spacing 0
                        xalign 1.0
                        yalign 0.0
                        textbutton "-":
                            action Notify(__("Đang thu nhỏ? Bấm ✕ để thoát trình duyệt nhé!"))
                            xysize (56, 44)
                            background None
                            hover_background Solid("#cbd5e1")
                            text_size 18
                            text_color "#202124"
                            text_xalign 0.5
                            text_yalign 0.5
                        textbutton "□":
                            action NullAction()
                            xysize (56, 44)
                            background None
                            hover_background Solid("#cbd5e1")
                            text_size 18
                            text_color "#202124"
                            text_xalign 0.5
                            text_yalign 0.5
                        textbutton "✕":
                            action Function(dino_game.commit_exit)
                            xysize (62, 44)
                            background None
                            hover_background Solid("#e81123")
                            text_size 20
                            text_color "#202124"
                            text_hover_color "#ffffff"
                            text_xalign 0.5
                            text_yalign 0.5

            ## 2. Thanh công cụ & thanh địa chỉ (Omnibox)
            frame:
                background Solid("#ffffff")
                xfill True
                ysize 58
                padding (14, 8)

                hbox:
                    spacing 10
                    yalign 0.5
                    xfill True

                    textbutton "←":
                        action Function(dino_game.commit_exit)
                        xysize (40, 38)
                        background None
                        hover_background Solid("#f1f3f4")
                        text_size 22
                        text_color "#5f6368"
                        text_xalign 0.5
                        text_yalign 0.5
                    textbutton "→":
                        action NullAction()
                        xysize (40, 38)
                        background None
                        text_size 22
                        text_color "#bdc1c6"
                        text_xalign 0.5
                        text_yalign 0.5
                    textbutton "↻":
                        action Function(dino_game.reset, False)
                        xysize (40, 38)
                        background None
                        hover_background Solid("#f1f3f4")
                        text_size 22
                        text_color "#5f6368"
                        text_xalign 0.5
                        text_yalign 0.5

                    frame:
                        background Solid("#f1f3f4")
                        xsize (1096 if _is_dino_touch else 1112)
                        ysize 40
                        padding (16, 0)
                        hbox:
                            spacing 10
                            yalign 0.5
                            text "⚠" size 18 color "#5f6368" substitute False
                            text "chrome://dino" size 18 color "#202124" substitute False
                            text _(" (Không có kết nối Internet)") size 16 color "#80868b" yalign 0.5

                    textbutton _("Thoát trình duyệt"):
                        action Function(dino_game.commit_exit)
                        xsize (192 if _is_dino_touch else 176)
                        ysize (48 if _is_dino_touch else 40)
                        padding (10, 0)
                        background Solid("#f1f3f4")
                        hover_background Solid("#fee2e2")
                        text_size 17
                        text_color "#3c4043"
                        text_hover_color "#b91c1c"
                        text_xalign 0.5
                        text_yalign 0.5

            add Solid("#dadce0", xysize=(1476, 1))

            ## 3. Nội dung trang web Chrome Offline + Trò chơi Dino
            frame:
                background Solid(page_bg)
                xfill True
                ysize 765
                padding ((80, 24) if _is_dino_touch else (80, 42))

                vbox:
                    spacing 18
                    xalign 0.5
                    xsize 1080

                    ## Vùng trò chơi Dino
                    frame:
                        background Solid(page_bg)
                        xalign 0.5
                        padding (4, 4)
                        add dino_game

                    ## Phần chữ lỗi mất mạng (chỉ hiện đầy đủ trên Desktop để Mobile thoáng chỗ cho nút chạm)
                    if not _is_dino_touch:
                        vbox:
                            spacing 12
                            xsize 760
                            xpos 10

                            text _("Không có kết nối Internet") size 32 color page_fg bold True
                            text _("Hãy thử:") size 20 color page_sub
                            vbox:
                                spacing 6
                                xpos 24
                                text _("• Kiểm tra lại cáp mạng, modem và bộ định tuyến") size 19 color page_sub
                                text _("• Kết nối lại với Wi-Fi") size 19 color page_sub
                                text _("• Nhấn SPACE / ↑ / Click chuột để nhảy, giữ ↓ để cúi né chim") size 19 color page_sub

                            text "ERR_INTERNET_DISCONNECTED" size 15 color page_sub substitute False

                        null height 14

                        frame:
                            background Solid("#2b2d31" if is_night else "#f8f9fa")
                            xfill True
                            padding (18, 12)
                            hbox:
                                xfill True
                                text "{}  |  {}  |  {}: [persistent.dino_high_score] {}".format(__("SPACE / ↑ / Click = Nhảy"), __("↓ = Cúi (hoặc hạ nhanh)"), __("Kỷ lục"), __("điểm")) size 18 color page_sub yalign 0.5
                                text _("Bấm ✕ hoặc ESC để thoát") size 18 color page_sub xalign 1.0 yalign 0.5
                    else:
                        frame:
                            background Solid("#2b2d31" if is_night else "#f8f9fa")
                            xfill True
                            padding (18, 10)
                            hbox:
                                xfill True
                                text "{}: [persistent.dino_high_score] {}".format(__("Kỷ lục"), __("điểm")) size 22 color page_fg bold True yalign 0.5
                                text _("Chạm vùng chơi hoặc bấm nút bên dưới") size 20 color page_sub xalign 1.0 yalign 0.5

                        null height 8

                        hbox:
                            spacing 36
                            xalign 0.5
                            textbutton _("NHẢY"):
                                action Function(dino_game.press_jump)
                                xysize (360, 86)
                                background Solid("#2563eb")
                                hover_background Solid("#1d4ed8")
                                text_size 28
                                text_color "#ffffff"
                                text_bold True
                                text_xalign 0.5
                                text_yalign 0.5
                            textbutton (__("ĐANG CÚI (CHẠM ĐỂ ĐỨNG)") if dino_game.ducking else __("CÚI NÉ CHIM")):
                                action Function(dino_game.set_duck, not dino_game.ducking)
                                xysize (420, 86)
                                background Solid("#d97706" if dino_game.ducking else "#334155")
                                hover_background Solid("#b45309" if dino_game.ducking else "#1e293b")
                                text_size 26
                                text_color "#ffffff"
                                text_bold True
                                text_xalign 0.5
                                text_yalign 0.5


label play_chrome_dino_minigame:
    $ _dino_best_run = renpy.call_screen("chrome_dino_browser_screen")
    if _dino_best_run >= 200:
        $ change_stress(-10)
        $ add_time(20, passive_hunger=False)
        if dino_tilted:
            mc "Đạt tận [_dino_best_run] điểm! Phục thù thành công cú vấp xương rồng ban nãy rồi!"
        else:
            mc "Chơi Chrome Dino đạt tận [_dino_best_run] điểm! Kỷ lục phòng STEM là đây chứ đâu, đầu óc tỉnh hẳn ra."
        $ dino_record_hit = True
        $ dino_tilted = False
    elif _dino_best_run >= 50:
        $ change_stress(-5)
        $ add_time(15, passive_hunger=False)
        mc "Làm vài ván Chrome Dino được [_dino_best_run] điểm, giải tỏa căng thẳng cũng ổn áp phết!"
    elif _dino_best_run > 0:
        $ change_stress(5)
        $ add_time(10, passive_hunger=False)
        $ dino_tilted = True
        mc "Vừa chạy được [_dino_best_run] điểm đã vấp ngay cây xương rồng đầu tiên... hơi cay cú rồi đó."
    else:
        mc "Mở trình duyệt Chrome ngó qua con khủng long mất mạng chút rồi quay lại làm tiếp."
    call check_vital_jump from _call_check_vital_jump_3
    return
