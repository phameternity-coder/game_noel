## Stage 3: Christmas tree assembly & midnight transition (22:00 - 00:00)

label duty_stage3_intro:
    $ current_room = "R57"
    $ stem_view = "R57_2"
    scene expression get_room_bg("R57") with dissolve
    $ sync_location_bgm()
    $ change_stress(10)
    mc "Khuya rồi, buồn ngủ ríu cả mắt... Cố dựng nốt cây thông với gắn ngôi sao nữa là xong!"

label duty_stage3_loop:
    call check_vital_jump from _call_check_vital_jump_24
    if game_minutes >= 420 and not tree_decorated:
        jump midnight_late_penalty
    if tree_decorated:
        $ game_minutes = max(game_minutes, 405)
        mc "Đã xong hết việc ở phòng STEM rồi! Cũng đã gần nửa đêm, mệt rã rời... Trong góc phòng có chiếc ghế dài nghỉ tạm."
        menu:
            "Trước 00:00 bạn muốn làm gì?"
            "Nằm lướt điện thoại cho đỡ căng (-10%% Stress)":
                $ change_stress(-10)
                $ slept_before_midnight = False
            "Nhắm mắt ngủ luôn cho lại sức (-30%% Stress)":
                $ change_stress(-30)
                $ slept_before_midnight = True
        call check_vital_jump from _call_check_vital_jump_25
        jump midnight_transformation

    $ current_room = "R57"
    scene expression get_room_bg("R57")
    python:
        _s3_choices = []
        if stem_view == "R57_2":
            _s3_choices.append((__("Lắp và trang trí cây thông Noel"), "build_tree"))
            _s3_choices.append((__("Qua bên trái phòng"), "switch_view"))
            _s3_prompt = __("Dựng cây thông (22h00-00h00 | Hiện tại: {cur}) - Chọn hành động:")
        else:
            _s3_choices.append((__("Qua bên phải phòng (Còn việc)"), "switch_view"))
            _s3_prompt = __("Dựng cây thông (22h00-00h00 | Hiện tại: {cur}) - Góc này đã xong hết việc.")

    $ _s3_act = renpy.call_screen(
        "stage_prompt_screen",
        prompt_fmt=_s3_prompt,
        choices=_s3_choices,
        target_minutes=420,
    )

    if _s3_act == "switch_view":
        $ stem_view = "R57_2" if stem_view == "R57_1" else "R57_1"
    elif _s3_act == "build_tree":
        call build_christmas_tree_sequence from _call_build_christmas_tree_sequence

    jump duty_stage3_loop


label build_christmas_tree_sequence:
    scene expression get_room_bg("R57_before") with dissolve

    ## 1. Lắp chân đế & 3 phần thân cây thông qua Minigame Timing
    $ add_time(10, passive_hunger=False)
    if game_minutes >= 420:
        jump midnight_late_penalty
    mc "Lắp xong cái chân đế rồi. Giờ ghép thân cây thông lên thôi!"
    call run_tree_timing_minigame("tree") from _call_run_tree_timing_minigame
    call check_vital_jump from _call_check_vital_jump_tree_tm

    if game_minutes >= 420 and not tree_decorated:
        jump midnight_late_penalty

    ## 2. Gắn quả châu & chuông lên cây thông
    mc "Dựng xong thân cây ngay ngắn rồi! Giờ khui thùng lấy quả châu với chuông treo lên tán lá cho rực rỡ nào."

    call run_tree_ornaments_minigame from _call_run_tree_ornaments_minigame

    if game_minutes >= 420 and not tree_decorated:
        jump midnight_late_penalty

    ## 3. Sự kiện mất điện & Ngôi sao đỉnh cây
    mc "Giờ chỉ còn gắn ngôi sao vàng lên đỉnh cây thông là hoàn thành!"
    $ play_sfx_safe("foot_step")
    if not persistent.reduce_motion:
        scene black
        show expression get_room_bg("R57_before") as bg_blackout at blackout_blink
    else:
        scene black with dissolve
        scene expression get_room_bg("R57_before") with dissolve

    mc "Á?! Đèn phòng cứ tắt rồi bật... Úi, lỡ làm rơi ngôi sao mất rồi!"
    $ add_time(10, passive_hunger=False)
    if game_minutes >= 420:
        jump midnight_late_penalty
    "Bạn hì hục nhặt ngôi sao lên rồi leo lên thang. Khi cầm lên, nó bám đầy bụi bẩn..."

    menu:
        "Bạn có lau sạch ngôi sao trước khi gắn không?"

        "Lau sạch ngôi sao (10 phút)":
            $ add_time(10, passive_hunger=False)
            $ cleaned_star = True
            mc "Bề mặt ngôi sao sáng bóng như một tấm gương..."
            $ change_stress(20)
            if not persistent.reduce_motion:
                show layer master at stress_shake_heavy
            mc "HẢ?! Phản chiếu trong ngôi sao... {shk}có một người đang đứng ngay sau lưng mình!!{/shk}"
            if "n05_star" not in lore_unlocked_notes_set():
                "Bạn hoảng hốt trượt chân ngã khỏi thang. Khi mở mắt ra, ngôi sao đã nằm ngay ngắn trên đỉnh cây thông - dưới chân thang rơi lại một mẩu giấy cuộn nhỏ xíu."
                $ unlock_lore_note("n05_star")
            else:
                "Bạn hoảng hốt trượt chân ngã khỏi thang. Khi mở mắt ra, ngôi sao đã nằm ngay ngắn trên đỉnh cây thông."
            call check_vital_jump from _call_check_vital_jump_26

        "Kệ, không lau - Gắn thẳng lên cây":
            $ cleaned_star = False
            mc "Kệ bụi đi, giữ thăng bằng trên thang rồi canh đúng nhịp gắn ngôi sao lên đỉnh!"
            call run_tree_timing_minigame("star") from _call_run_tree_timing_minigame_1
            call check_vital_jump from _call_check_vital_jump_star_tm
            mc "Gắn xong ngôi sao rồi!"

    scene expression get_room_bg("R57_after") with dissolve
    mc "Xong rồi! Cây thông sáng rực cả phòng STEM luôn, nhìn cũng ra gì phết."
    $ renpy.pause(1.2, hard=False)

    $ tree_decorated = True
    $ stem_view = "R57_2"
    scene expression get_room_bg("R57_2") with dissolve
    return


label midnight_late_penalty:
    $ unfinished_duty_penalty = True
    $ play_sfx_safe("scream_noise_high")
    show ghost jumpscare at center with vpunch
    if not persistent.reduce_motion:
        show layer master at stress_shake_heavy
    ai_do "{shk}MÀY LƯỜI BIẾNG GIỐNG HỆT BỌN CHÚNG!!{/shk}"
    $ change_stress(50)
    $ change_hunger(-25)
    "00:00 đã điểm mà cây thông vẫn chưa hoàn thiện! Tiếng thét chói tai vang sát bên tai bạn khiến tim muốn ngừng đập!"
    hide ghost with dissolve
    $ resolve_ghost_vital_ending()
    call check_vital_jump from _call_check_vital_jump_27
    jump midnight_transformation


label midnight_transformation:
    $ game_minutes = max(game_minutes, 420)
    $ phase = "horror"
    $ current_room = "R57"
    $ stem_view = "R57_1"
    $ last_place = "PT14"
    $ play_sfx_safe("bell_midnight")
    $ sync_location_bgm()

    scene expression get_room_bg("R57") with vpunch

    if not slept_before_midnight and not unfinished_duty_penalty:
        $ change_stress(15)
        mc "Giật cả mình! Tiếng chuông trường lúc 00:00 vang lên dồn dập như tiếng trống!"
        call check_vital_jump from _call_check_vital_jump_28
    else:
        "{b}BOONG-! BOONG-!{/b} Tiếng chuông đồng hồ nửa đêm hòa cùng tiếng trống trường rền vang khắp không gian."

    mc "Ánh sáng xanh đỏ quái dị phủ kín hành lang... Trên cánh cửa các phòng học bỗng hiện ra những ổ khóa vô hình không có lỗ chìa!"
    if "n06_midnight" not in lore_unlocked_notes_set():
        $ unlock_lore_note("n06_midnight")
    $ _mid_t1 = __("GIAI ĐOẠN SINH TỒN (00:00 - 06:45) BẮT ĐẦU!")
    $ _mid_t2 = __("Hãy giải các lời nguyền môn học để tìm 4 chữ số mở Cổng Chính trước 06:45!")
    sys "[_mid_t1]"
    sys "[_mid_t2]"

    jump night_explore_start
