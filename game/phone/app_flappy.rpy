## ============================================================================
## ỨNG DỤNG FLAPPY POINT - Dành cho team code gameplay chính thức
## ============================================================================
## Ý tưởng thiết kế:
## - Chơi giống Flappy Bird, nhưng nhân vật là một dấu chấm (Point) bay qua các ống xanh.
## - Screen này chạy bên trong điện thoại dọc, vùng hiển thị an toàn: 432 x 742 px.
## - Điểm cao nhất lưu vào `persistent.flappy_high_score` (đã khai báo sẵn ở variables.rpy).
## - Khuyến khích viết một class kế thừa `renpy.Displayable` (giống `ChromeDinoGame` trong
##   `game/minigames/mg_chrome_dino.rpy`) để game chạy mượt theo delta-time `st` và hỗ trợ
##   nhấn `K_SPACE` hoặc click chuột trên toàn khung `432 x 600`.

screen phone_app_flappy():
    vbox:
        spacing 14
        xfill True
        yfill True

        hbox:
            xfill True
            ysize 38
            text "FLAPPY POINT" font FONT_DISPLAY_FALLBACK size 23 color ("#ff8c99" if phase == "horror" else "#f3c969") yalign 0.5 substitute False
            text "{}: [persistent.flappy_high_score]".format(__("Kỷ lục")) font FONT_MONO_BOLD size 16 color "#ffe5a3" xalign 1.0 yalign 0.5

        ## Vùng sân chơi mẫu (cố định chiều cao trong khung 734px, không đè thanh đáy)
        frame:
            background "#075985"
            xfill True
            ysize 586
            padding (20, 20)

            vbox:
                spacing 16
                xalign 0.5
                yalign 0.5

                add "gui/custom/app_icon_flappy.png" xalign 0.5
                text "FLAPPY POINT" size 26 color "#fef08a" bold True xalign 0.5 substitute False
                text _("(Góc giải trí nhỏ trên điện thoại)") font FONT_HAND_FALLBACK size 19 color "#bae6fd" xalign 0.5

                frame:
                    background "#0c4a6ee6"
                    xfill True
                    padding (16, 14)
                    vbox:
                        spacing 6
                        text _("Trò chơi đang hoàn thiện") font FONT_MONO_BOLD size 15 color "#f5c469"
                        text _("• Điều khiển chấm sáng bay qua các khe ống nhỏ trên màn hình.") font FONT_HAND_FALLBACK size 18 color "#e0f2fe"
                        text _("• Chúc bạn giữ vững tinh thần trong đêm trực nhật!") font FONT_HAND_FALLBACK size 18 color "#e0f2fe"

        textbutton _("← Quay về màn hình chính"):
            style "hud_btn_pill"
            action SetVariable("phone_open_app", "home")
            xfill True
            padding (12, 10)
            text_size 19
            text_xalign 0.5
