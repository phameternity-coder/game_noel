## ============================================================================
## ỨNG DỤNG FLAPPY POINT — Dành cho team code gameplay chính thức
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
            text "FLAPPY POINT" size 20 color "#38bdf8" bold True yalign 0.5 substitute False
            text "Kỷ lục: [persistent.flappy_high_score]" size 15 color "#f5c469" bold True xalign 1.0 yalign 0.5

        ## Vùng sân chơi mẫu (432 x 560) — thay khung này bằng `add flappy_game` khi code Displayable xong
        frame:
            background "#075985"
            xsize 432
            ysize 560
            padding (20, 20)

            vbox:
                spacing 16
                xalign 0.5
                yalign 0.5

                add "gui/custom/app_icon_flappy.png" xalign 0.5
                text "FLAPPY POINT" size 26 color "#fef08a" bold True xalign 0.5 substitute False
                text "(Khu vực canvas game 432 x 560)" size 15 color "#bae6fd" xalign 0.5 substitute False

                frame:
                    background "#0c4a6ee6"
                    xfill True
                    padding (14, 12)
                    vbox:
                        spacing 6
                        text "Ghi chú cho Dev / AI:" size 15 color "#f5c469" bold True substitute False
                        text "• File code: game/phone/app_flappy.rpy" size 14 color "#e0f2fe" substitute False
                        text "• Nhân vật: dấu chấm tròn bay qua khe ống" size 14 color "#e0f2fe" substitute False
                        text "• Biến lưu điểm cao: persistent.flappy_high_score" size 14 color "#e0f2fe" substitute False
                        text "• Tham khảo Displayable ở: game/minigames/mg_chrome_dino.rpy" size 14 color "#e0f2fe" substitute False

        textbutton "Quay về màn hình chính":
            action SetVariable("phone_open_app", "home")
            xfill True
            padding (12, 10)
            idle_background Frame("gui/custom/btn_pill_idle.png", Borders(12, 10, 12, 10))
            hover_background Frame("gui/custom/btn_pill_hover.png", Borders(12, 10, 12, 10))
            text_size 16
            text_color "#f3efe6"
            text_xalign 0.5
