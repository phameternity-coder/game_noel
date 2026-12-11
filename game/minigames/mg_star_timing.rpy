## Minigame thanh Timing (lắp thân cây thông 3 bước & gắn sao)

init python:
    def _eval_timing_hit(pos, green_half, yellow_half):
        dist = abs(pos - 0.5)
        if dist <= green_half:
            return "green"
        if dist <= yellow_half:
            return "yellow"
        return "red"

    def _step_timing_cursor(pos, direction, speed):
        nxt = pos + direction * speed
        if nxt >= 1.0:
            return 1.0, -1
        if nxt <= 0.0:
            return 0.0, 1
        return nxt, direction

screen timing_bar_screen(title, step_num, total_steps, speed, green_half, yellow_half, fails):
    modal True
    zorder 95
    default cur_pos = 0.0
    default cur_dir = 1

    timer 0.02 repeat True action [
        SetScreenVariable("cur_pos", _step_timing_cursor(cur_pos, cur_dir, speed)[0]),
        SetScreenVariable("cur_dir", _step_timing_cursor(cur_pos, cur_dir, speed)[1]),
    ]

    key "K_SPACE" action Return(_eval_timing_hit(cur_pos, green_half, yellow_half))

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel"
        xalign 0.5
        yalign 0.5
        xsize 1060
        padding (44, 34)

        vbox:
            spacing 18
            xalign 0.5

            text title font "fonts/Lora-Bold.ttf" size 32 color "#f3c969" bold True xalign 0.5 substitute False

            ## Hàng chỉ báo bước & số lỗi đỏ
            hbox:
                spacing 20
                xalign 0.5
                frame:
                    style "hud_card"
                    padding (16, 7)
                    yalign 0.5
                    text "Bước {}/{}".format(step_num, total_steps) font "fonts/Merriweather-Bold.ttf" size 17 color "#e2e8f0" substitute False

                frame:
                    style "hud_card"
                    padding (16, 7)
                    yalign 0.5
                    hbox:
                        spacing 8
                        text "Lỗi đỏ:" font "fonts/Merriweather-Bold.ttf" size 16 color "#cbd5e1" yalign 0.5 substitute False
                        for f_i in range(3):
                            add Solid("#ef4444" if f_i < fails else "#334155", xysize=(18, 12)) yalign 0.5
                        text "{}/3".format(fails) font "fonts/Merriweather-Bold.ttf" size 16 color ("#fca5a5" if fails > 0 else "#9aa6b5") yalign 0.5 substitute False

            text "Canh vạch sáng vào vùng XANH LÁ ở giữa rồi nhấn SPACE hoặc bấm nút CHỐT!" size 19 color "#86efac" xalign 0.5 substitute False

            ## Thanh Timing rộng 900px bọc viền tối
            $ track_w = 900
            $ yellow_w = int(track_w * yellow_half * 2)
            $ green_w = int(track_w * green_half * 2)
            $ needle_x = max(0, min(track_w - 12, int(cur_pos * track_w) - 6))

            frame:
                style "hud_card_locked"
                xalign 0.5
                padding (12, 10)
                fixed:
                    xsize track_w
                    ysize 76

                    add Solid("#b91c1c", xysize=(track_w, 50)) ypos 13
                    add Solid("#d97706", xysize=(yellow_w, 50)) xalign 0.5 ypos 13
                    add Solid("#16a34a", xysize=(green_w, 50)) xalign 0.5 ypos 13
                    add Solid("#f3c96988", xysize=(2, 66)) xalign 0.5 ypos 5

                    ## Kim chạy tương phản cao (viền đen + lõi trắng vàng)
                    fixed:
                        xpos needle_x
                        ypos 0
                        xysize (12, 76)
                        add Solid("#020617", xysize=(12, 76))
                        add Solid("#fffbeb", xysize=(6, 70)) xpos 3 ypos 3

            hbox:
                spacing 18
                xalign 0.5
                frame:
                    style "hud_card"
                    padding (14, 7)
                    text "■ Xanh: Hoàn thành" size 17 color "#4ade80" substitute False
                frame:
                    style "hud_card"
                    padding (14, 7)
                    text "■ Vàng: Lệch nhẹ (Thử lại)" size 17 color "#fde047" substitute False
                frame:
                    style "hud_card"
                    padding (14, 7)
                    text "■ Đỏ: Trượt (+10% Stress)" size 17 color "#fca5a5" substitute False

            textbutton "CHỐT! (Phím SPACE)":
                style "hud_btn_success"
                action Return(_eval_timing_hit(cur_pos, green_half, yellow_half))
                xalign 0.5
                padding (48, 15)
                text_font "fonts/Merriweather-Bold.ttf"
                text_size 24

label run_tree_timing_minigame(mode="tree"):
    if mode == "tree":
        $ _step = 1
        $ _fails = 0
        while _step <= 3:
            python:
                _spd = 0.014 + (_step - 1) * 0.006
                _gh = 0.095 - (_step - 1) * 0.018
                _yh = 0.22 - (_step - 1) * 0.03
                _title = "Lắp thân cây thông giả (Phần {})".format(_step)
            $ _hit = renpy.call_screen(
                "timing_bar_screen",
                title=_title,
                step_num=_step,
                total_steps=3,
                speed=_spd,
                green_half=_gh,
                yellow_half=_yh,
                fails=_fails,
            )
            if _hit == "green":
                # Sửa: passive_hunger=True để hunger/stress tự thay đổi theo khung giờ
                $ add_time(10, passive_hunger=True)
                $ renpy.notify("Chuẩn xác! Lắp xong phần {} (+10 phút)".format(_step))
                $ _step += 1
                $ _fails = 0
            elif _hit == "yellow":
                $ renpy.notify("Hơi lệch! Thử canh lại nhé.")
            else:
                $ change_stress(10)
                $ _fails += 1
                if not persistent.reduce_motion:
                    show layer master at stress_shake_light
                call check_vital_jump
                if _fails >= 3:
                    # Sửa: trượt đỏ 3 lần thì làm lại từ phần 1 (theo thiết kế gốc)
                    mc "Trượt 3 lần liên tiếp rồi... Tán cây bị lỏng, phải tháo ra lắp lại từ phần 1!"
                    $ _fails = 0
                    $ _step = 1
    else:
        $ _star_done = False
        $ _fails = 0
        while not _star_done:
            $ _hit = renpy.call_screen(
                "timing_bar_screen",
                title="Gắn ngôi sao lên đỉnh cây thông",
                step_num=1,
                total_steps=1,
                speed=0.024,
                green_half=0.065,
                yellow_half=0.17,
                fails=_fails,
            )
            if _hit == "green":
                # Sửa: passive_hunger=True
                $ add_time(10, passive_hunger=True)
                $ _star_done = True
            elif _hit == "yellow":
                $ renpy.notify("Tay hơi run trên thang! Thử lại nào.")
            else:
                $ change_stress(10)
                $ _fails += 1
                call check_vital_jump

    return