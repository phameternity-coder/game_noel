## Minigame thanh Timing (lắp thân cây thông 3 bước & gắn sao) + Đàn ống nhựa giải trí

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

    add Solid("#050811d9")

    frame:
        background Frame("gui/custom/panel_glass.png", Borders(24, 24, 24, 24))
        xalign 0.5
        yalign 0.5
        xsize 1100
        padding (42, 34)

        vbox:
            spacing 20
            xalign 0.5

            text title size 32 color "#fde047" bold True xalign 0.5 substitute False
            text "Bước {}/{}  |  Lỗi đỏ hiện tại: {}/3 (Đỏ quá 3 lần sẽ phải làm lại bước này!)".format(step_num, total_steps, fails) size 22 color "#cbd5e1" xalign 0.5 substitute False
            text "Canh vạch đen vào vùng XANH LÁ ở giữa rồi nhấn SPACE hoặc bấm nút CHỐT!" size 22 color "#86efac" xalign 0.5 substitute False

            ## Thanh Timing rộng 900px
            $ track_w = 900
            $ yellow_w = int(track_w * yellow_half * 2)
            $ green_w = int(track_w * green_half * 2)
            $ needle_x = max(0, min(track_w - 10, int(cur_pos * track_w) - 5))

            fixed:
                xsize track_w
                ysize 68
                xalign 0.5

                add Solid("#dc2626", xysize=(track_w, 54)) ypos 7
                add Solid("#eab308", xysize=(yellow_w, 54)) xalign 0.5 ypos 7
                add Solid("#22c55e", xysize=(green_w, 54)) xalign 0.5 ypos 7
                add Solid("#020617", xysize=(10, 68)) xpos needle_x ypos 0

            hbox:
                spacing 24
                xalign 0.5
                text "■ Xanh: Hoàn thành" size 20 color "#4ade80" substitute False
                text "■ Vàng: Lệch nhẹ (Thử lại)" size 20 color "#facc15" substitute False
                text "■ Đỏ: Trượt (+10% Stress)" size 20 color "#f87171" substitute False

            textbutton "CHỐT! (Phím SPACE)":
                action Return(_eval_timing_hit(cur_pos, green_half, yellow_half))
                xalign 0.5
                padding (46, 16)
                idle_background Frame("gui/custom/btn_success_idle.png", Borders(14, 14, 14, 14))
                hover_background Frame("gui/custom/btn_success_hover.png", Borders(14, 14, 14, 14))
                text_size 26
                text_color "#ffffff"


label run_tree_timing_minigame(mode="tree"):
    if mode == "tree":
        $ _step = 1
        $ _fails = 0
        while _step <= 3:
            python:
                _spd = 0.014 + (_step - 1) * 0.006
                _gh = 0.095 - (_step - 1) * 0.018
                _yh = 0.22 - (_step - 1) * 0.03
                _title = "🎄 Lắp thân cây thông giả (Phần {})".format(_step)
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
                $ add_time(10, passive_hunger=False)
                $ renpy.notify("Chuẩn xác! Lắp xong phần {} (+10 phút)".format(_step))
                $ _step += 1
                $ _fails = 0
            elif _hit == "yellow":
                $ renpy.notify("Hơi lệch! Thử canh lại nhé (không tăng Stress).")
            else:
                $ change_stress(10)
                $ _fails += 1
                if not persistent.reduce_motion:
                    show layer master at stress_shake_light
                call check_vital_jump
                if _fails >= 3:
                    mc "Trượt 3 lần liên tiếp rồi... Tán cây bị lỏng, phải tỉa và lắp lại bước này!"
                    $ _fails = 0
    else:
        $ _star_done = False
        $ _fails = 0
        while not _star_done:
            $ _hit = renpy.call_screen(
                "timing_bar_screen",
                title="✨ Gắn ngôi sao lên đỉnh cây thông",
                step_num=1,
                total_steps=1,
                speed=0.024,
                green_half=0.065,
                yellow_half=0.17,
                fails=_fails,
            )
            if _hit == "green":
                $ add_time(10, passive_hunger=False)
                $ _star_done = True
            elif _hit == "yellow":
                $ renpy.notify("Tay hơi run trên thang! Thử lại nào.")
            else:
                $ change_stress(10)
                $ _fails += 1
                call check_vital_jump

    return


## Minigame giải trí phụ: Đàn ống nhựa (không tốn thời gian in-game)
screen pipe_piano_screen():
    modal True
    zorder 95

    add Solid("#050811d9")

    frame:
        background "#0f172af5"
        xalign 0.5
        yalign 0.5
        xsize 920
        padding (36, 30)

        vbox:
            spacing 20
            xalign 0.5

            text "🎵 ĐÀN ỐNG NHỰA PHÒNG STEM" size 32 color "#90e0ef" bold True xalign 0.5 substitute False
            text "Bấm từng ống để gõ cho vui (không tốn thời gian in-game). Có thể bỏ file pipe_1..5.ogg vào audio/sfx/!" size 20 color "#94a3b8" xalign 0.5 substitute False

            hbox:
                spacing 18
                xalign 0.5
                for idx, (note_name, col_hex) in enumerate([("ĐỒ", "#ef4444"), ("RÊ", "#f59e0b"), ("MI", "#22c55e"), ("PHA", "#38bdf8"), ("SOL", "#a855f7")], start=1):
                    textbutton note_name:
                        action [Function(play_sfx_safe, "pipe_{}".format(idx)), Notify("Boong~ Nốt {}!".format(note_name))]
                        xysize (140, 220 - idx * 18)
                        yalign 1.0
                        background col_hex
                        hover_background "#ffffff44"
                        text_size 26
                        text_color "#ffffff"
                        text_xalign 0.5
                        text_yalign 0.5

            textbutton "Cất dùi đàn":
                action Return()
                xalign 0.5
                padding (28, 12)
                background "#334155"
                hover_background "#475569"
                text_size 22
                text_color "#ffffff"
