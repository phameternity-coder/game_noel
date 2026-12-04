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