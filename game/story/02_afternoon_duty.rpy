## Phần 2: Trực nhật & Trang trí cây thông (17h00 - 00h00)

label afternoon_duty_start:
    scene expression get_room_bg("R01") with dissolve
    mc "Rồi, bắt đầu dọn dẹp giai đoạn đầu (17h-19h) thôi. Xong sớm nghỉ sớm!"

label duty_stage1_loop:
    if game_minutes >= 420:
        jump midnight_late_penalty
    if {"push_tables", "clean_board", "throw_trash"}.issubset(duty_done):
        call stage_transition_choice("việc trực nhật (17h-19h)", "19:00", 120, "night")
        jump duty_stage2_intro

    scene expression get_room_bg("R01")
    menu:
        "Việc trực nhật (17h-19h) — Chọn công việc tiếp theo:"

        "Đẩy bàn ghế mở rộng không gian" if "push_tables" not in duty_done:
            menu:
                "Bưng bàn cẩn thận (30 phút)":
                    $ add_time(30, passive_hunger=False)
                    $ change_hunger(-10)
                    $ renpy.notify("Hoàn thành việc đẩy bàn (30 phút, -10% Hunger)")
                    mc "Phù... hơi nặng nhưng không làm trầy sàn phòng STEM."
                "Đẩy bàn mạnh bạo cho nhanh (15 phút)":
                    $ add_time(15, passive_hunger=False)
                    $ change_hunger(-5)
                    $ change_stress(10)
                    $ renpy.notify("Hoàn thành việc đẩy bàn (15 phút, -5% Hunger, +10% Stress)")
                    mc "Két—! Tiếng chân bàn rít lên chói tai khiến mình hơi giật mình."
            $ duty_done.add("push_tables")
            call check_vital_jump

        "Giặt giẻ xuống nhà vệ sinh và lau bảng" if "clean_board" not in duty_done:
            $ current_room = "R09"
            scene expression get_room_bg("R09") with dissolve
            mc "Xuống Nhà vệ sinh Dãy A giặt khăn lau bảng thôi."
            menu:
                "Giặt kỹ sạch sẽ (15 phút)":
                    $ add_time(15, passive_hunger=False)
                    $ change_stress(5)
                    $ current_room = "R01"
                    scene expression get_room_bg("R01") with dissolve
                    $ add_time(10, passive_hunger=False)
                    mc "Khăn sạch nên lau bảng rất nhanh (tốn thêm 10 phút)."
                    $ renpy.notify("Hoàn thành việc lau bảng (25 phút, +5% Stress)")

                "Nhúng nước qua loa rồi vắt lên luôn (5 phút)":
                    $ add_time(5, passive_hunger=False)
                    $ current_room = "R01"
                    scene expression get_room_bg("R01") with dissolve
                    $ add_time(15, passive_hunger=False)
                    $ change_stress(10)
                    mc "Khăn còn dính phấn nên lau lem nhem mãi mới xong (+15 phút, +10%% Stress)."
                    $ renpy.notify("Hoàn thành việc lau bảng (20 phút, +10% Stress)")
            $ duty_done.add("clean_board")
            call check_vital_jump

        "Đem rác đi vứt" if "throw_trash" not in duty_done:
            menu:
                "Vứt tạm ngoài hành lang cho lẹ (10 phút, +15%% Stress)":
                    $ add_time(10, passive_hunger=False)
                    $ change_stress(15)
                    mc "Mùi rác thoang thoảng ngoài hành lang làm mình thấy bứt rứt khó chịu..."
                "Chịu khó đi tới Khu thùng rác xa R22 (20 phút, -5%% Hunger)":
                    $ current_room = "R22"
                    scene expression get_room_bg("R22") with dissolve
                    $ add_time(20, passive_hunger=False)
                    $ change_hunger(-5)
                    mc "Tới khu thùng rác cuối sân rồi. Khoan... có vật gì lấp ló trong góc thùng rác?"
                    menu:
                        "Cúi xuống kiểm tra (5 phút)":
                            $ add_time(5, passive_hunger=False)
                            $ collect_hidden_item("key_id_card")
                            mc "Một chiếc thẻ học sinh từ niên khóa rất lâu rồi... phần tên đã bị gạch nát bằng bút đỏ."
                        "Thôi kệ, quay về phòng STEM":
                            mc "Chắc là rác của ai đó bỏ đi thôi."
                    $ current_room = "R01"
                    $ renpy.notify("Hoàn thành việc vứt rác")
            $ duty_done.add("throw_trash")
            call check_vital_jump

        "🎵 Góc giải trí: Đánh đàn ống nhựa (0 phút)" if True:
            call screen pipe_piano_screen

        "💻 Góc giải trí: Chơi game máy tính (+15 phút, -10%% Stress)":
            $ add_time(15, passive_hunger=False)
            $ change_stress(-10)
            mc "Chơi vài ván Chrome Dino giải tỏa căng thẳng chút cũng ổn áp!"

    jump duty_stage1_loop


label duty_stage2_intro:
    $ phase = "night"
    $ current_room = "R01"
    scene expression get_room_bg("R01") with dissolve
    mc "Trời đã chuyển tối hẳn rồi. Bụng bắt đầu cồn cào — nhớ mở Túi đồ ăn uống giữ Hunger nhé!"

label duty_stage2_loop:
    if game_minutes >= 420:
        jump midnight_late_penalty
    if {"sort_boxes", "get_decor_box", "decor_room", "phone_call"}.issubset(duty_done):
        call stage_transition_choice("việc trang trí buổi tối (19h-22h30)", "22:30", 330, "night")
        jump duty_stage3_intro

    scene expression get_room_bg("R01")
    menu:
        "Việc trang trí buổi tối (19h-22h30) — Chọn công việc:"

        "Sắp xếp 3 hộp dụng cụ STEM vào tủ (45 phút, +15%% Stress)" if "sort_boxes" not in duty_done:
            $ add_time(45, passive_hunger=True)
            $ change_stress(15)
            $ duty_done.add("sort_boxes")
            mc "Mấy con ốc vít, dây điện rối tung cả lên. Xếp xong cả 3 hộp mà mỏi nhừ."
            call check_vital_jump

        "Lấy thùng đồ trang trí Giáng sinh trên kệ cao" if "get_decor_box" not in duty_done:
            menu:
                "Cố nhón chân với tới (5 phút, -10%% Hunger)":
                    $ add_time(5, passive_hunger=True)
                    $ change_hunger(-10)
                    mc "Không với tới nổi! Đành phải bắc ghế lên lấy thôi (+10 phút, -5%% Hunger)."
                    $ add_time(10, passive_hunger=True)
                    $ change_hunger(-5)
                "Bắc ghế chắc chắn rồi lấy xuống (10 phút, -5%% Hunger)":
                    $ add_time(10, passive_hunger=True)
                    $ change_hunger(-5)
                    mc "Lấy được thùng đồ trang trí xuống an toàn rồi."
            $ duty_done.add("get_decor_box")
            call check_vital_jump

        "Trang trí cửa sổ, treo dây kim tuyến & dán poster" if "decor_room" not in duty_done:
            $ add_time(45, passive_hunger=True)
            $ change_hunger(-10)
            $ change_stress(10)
            mc "Dán bông tuyết cho 3 cửa sổ và treo dây kim tuyến quanh 6 mặt tường phòng STEM xong xuôi!"
            menu:
                "Dán poster Giáng sinh cẩn thận bằng keo 2 mặt (5 phút, -5%% Stress)":
                    $ add_time(5, passive_hunger=True)
                    $ change_stress(-5)
                "Dán nhanh bằng băng dính thường (3 phút)":
                    $ add_time(3, passive_hunger=True)
            $ duty_done.add("decor_room")
            call check_vital_jump

        "Điện thoại rung lên — Có cuộc gọi đến!" if "phone_call" not in duty_done:
            menu:
                "Bắt máy nghe bạn nói chuyện (20 phút, +10%% Stress)":
                    $ add_time(20, passive_hunger=True)
                    $ change_stress(10)
                    ban "Ê, đừng nói là giờ này cậu vẫn ngồi một mình ở phòng STEM đấy nhé? Coi chừng sau lưng..."
                    mc "Đừng có dọa ma giờ này nữa! Tắt máy đây!"
                "Không bắt máy, tập trung làm tiếp":
                    mc "Giờ này nghe điện thoại chỉ tổ mất thời gian."
            $ duty_done.add("phone_call")
            call check_vital_jump

        "🎵 Góc giải trí: Đánh đàn ống nhựa (0 phút)":
            call screen pipe_piano_screen

    jump duty_stage2_loop


label duty_stage3_intro:
    $ current_room = "R01"
    scene expression get_room_bg("R01") with dissolve
    $ change_stress(10)
    mc "Cũng khuya rồi, mí mắt bắt đầu sụp xuống (+10%% Stress buồn ngủ). Chỉ còn bước dựng cây thông Noel và gắn ngôi sao thôi!"

    ## 1. Lắp chân đế & 3 phần thân cây thông qua Minigame Timing
    $ add_time(10, passive_hunger=False)
    mc "Lắp xong chân đế 4 chân (10 phút). Giờ đến phần tỉa và lắp 3 tầng thân cây thông!"
    call run_tree_timing_minigame("tree")

    if game_minutes >= 420:
        jump midnight_late_penalty

    ## 2. Treo đèn LED & Gắn quả châu
    $ add_time(10, passive_hunger=False)
    $ change_stress(10)
    mc "Gỡ rối dây đèn LED mất cả buổi mới quấn xong lên cây (+10 phút, +10%% Stress)."

    menu:
        "Gắn quả châu, chuông và thư điều ước lên cây:"
        "Gắn nhanh 5 món tối thiểu (10 phút)":
            $ add_time(10, passive_hunger=False)
        "Gắn vừa đủ đẹp 8 món (13 phút)":
            $ add_time(13, passive_hunger=False)
        "Trang trí thật kỹ hơn 10 món (15 phút, -5%% Stress)":
            $ add_time(15, passive_hunger=False)
            $ change_stress(-5)

    if game_minutes >= 420:
        jump midnight_late_penalty

    ## 3. Sự kiện mất điện & Ngôi sao đỉnh cây
    mc "Giờ chỉ còn gắn ngôi sao vàng lên đỉnh cây thông là hoàn thành!"
    $ play_sfx_safe("scream")
    if not persistent.reduce_motion:
        scene expression get_room_bg("R01") at blackout_blink
    else:
        scene black with dissolve
        scene expression get_room_bg("R01") with dissolve

    mc "Á?! Đèn phòng vụt tắt rồi bật lại... Khoan! Ngôi sao trên bàn biến mất rồi, chỉ còn 5 mảnh ghép rơi vãi khắp phòng!"
    $ add_time(10, passive_hunger=False)
    mc "Bạn hì hục nhặt đủ 5 mảnh ghép lại rồi leo lên thang. Khi cầm ngôi sao lên, mặt nó phủ đầy bụi bẩn..."

    menu:
        "Bạn có lau sạch ngôi sao trước khi gắn không?"

        "Lau sạch ngôi sao (10 phút)":
            $ add_time(10, passive_hunger=False)
            $ cleaned_star = True
            mc "Bề mặt ngôi sao sáng bóng như một tấm gương..."
            $ change_stress(20)
            if not persistent.reduce_motion:
                show layer master at stress_shake_heavy
            mc "HẢ?! Phản chiếu trong ngôi sao... có một đôi chân khác đang đứng ngay sau lưng mình!!"
            "Bạn hoảng hốt trượt chân ngã khỏi thang. Khi mở mắt dậy, ngôi sao đã nằm ngay ngắn trên đỉnh cây thông từ lúc nào..."
            call check_vital_jump

        "Kệ, không lau — Gắn thẳng lên đỉnh cây":
            $ cleaned_star = False
            call run_tree_timing_minigame("star")
            mc "Gắn xong ngôi sao rồi!"

    $ tree_decorated = True

    if game_minutes >= 420:
        jump midnight_late_penalty

    if game_minutes < 405:
        call stage_transition_choice("việc dựng cây thông Noel (22h30-23h45)", "23:45", 405, "night")

    ## Giai đoạn 23h45 - 00h00
    $ game_minutes = max(game_minutes, 405)
    mc "Đã gần nửa đêm rồi... Mệt rã rời. Trong góc phòng có chiếc ghế dài nghỉ tạm."

    menu:
        "Trước 00:00 bạn muốn làm gì?"
        "Nằm lướt điện thoại cho đỡ căng (-10%% Stress)":
            $ change_stress(-10)
            $ slept_before_midnight = False
        "Nhắm mắt ngủ luôn cho lại sức (-30%% Stress)":
            $ change_stress(-30)
            $ slept_before_midnight = True

    jump midnight_transformation


label midnight_late_penalty:
    $ unfinished_duty_penalty = True
    $ play_sfx_safe("scream")
    if not persistent.reduce_motion:
        show layer master at stress_shake_heavy
    ai_do "MÀY LƯỜI BIẾNG GIỐNG HỆT BỌN CHÚNG!!"
    $ change_stress(50)
    $ change_hunger(-25)
    "00:00 đã điểm mà cây thông vẫn chưa hoàn thiện! Tiếng thét chói tai vang sát bên tai bạn khiến tim muốn ngừng đập!"
    call check_vital_jump
    jump midnight_transformation


label midnight_transformation:
    $ game_minutes = max(game_minutes, 420)
    $ phase = "horror"
    $ play_sfx_safe("bell_midnight")
    $ play_bgm_safe("horror_drone")

    scene expression get_room_bg("R01") with vpunch

    if not slept_before_midnight and not unfinished_duty_penalty:
        $ change_stress(15)
        mc "Giật cả mình! Tiếng chuông trường lúc 00:00 vang lên dồn dập như tiếng trống!"
        call check_vital_jump
    else:
        "BOONG—! BOONG—! Tiếng chuông đồng hồ nửa đêm hòa cùng tiếng trống trường rền vang khắp không gian."

    mc "Ánh sáng xanh đỏ quái dị phủ kín hành lang... Trên cánh cửa các phòng học bỗng hiện ra những ổ khóa vô hình không có lỗ chìa!"
    sys "GIAI ĐOẠN SINH TỒN (00:00 — 06:45) BẮT ĐẦU!"
    sys "Hãy giải các lời nguyền môn học để thu thập 4 chữ số mật mã Cổng Chính và thoát khỏi trường trước 06:45!"

    jump night_explore_start


label stage_transition_choice(stage_desc, next_time_str, target_minutes, next_phase=None):
    if game_minutes >= 420:
        jump midnight_late_penalty
    if game_minutes >= target_minutes:
        $ advance_to_stage_time(target_minutes, next_phase)
        return

    $ _cur_time = format_game_time()
    menu:
        "Bạn đã hoàn thành [stage_desc] lúc [_cur_time]. Bạn muốn làm gì tiếp theo?"

        "Chơi tiếp đến khung giờ tiếp theo ([next_time_str])":
            pass

        "Chuyển sang khung giờ tiếp theo ngay luôn ([next_time_str])":
            $ advance_to_stage_time(target_minutes, next_phase)
            return

    while True:
        if game_minutes >= 420:
            jump midnight_late_penalty
        if game_minutes >= target_minutes:
            $ _cur_time = format_game_time()
            mc "Đã đến [_cur_time] rồi — chuyển sang khung giờ tiếp theo thôi!"
            $ advance_to_stage_time(target_minutes, next_phase)
            return

        scene expression get_room_bg("R01")
        $ _cur_time = format_game_time()
        menu:
            "Thời gian tự do ([_cur_time] → [next_time_str]) — Chọn hoạt động:"

            "🎵 Góc giải trí: Đánh đàn ống nhựa (0 phút)":
                call screen pipe_piano_screen

            "💻 Góc giải trí: Chơi game máy tính (+15 phút, -10%% Stress)":
                $ add_time(15, passive_hunger=False)
                $ change_stress(-10)
                mc "Chơi vài ván Chrome Dino giải tỏa căng thẳng chút cũng ổn áp!"
                call check_vital_jump

            "⏩ Chuyển sang khung giờ tiếp theo ngay luôn ([next_time_str])":
                $ advance_to_stage_time(target_minutes, next_phase)
                return
