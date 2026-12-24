## Stage 1: Afternoon room duty (17:00 - 18:30)

label afternoon_duty_start:
    $ current_room = "R57"
    $ last_place = "PT14"
    $ stem_view = "R57_2"
    $ sync_location_bgm()
    scene expression get_room_bg("R57") with dissolve
    mc "Rồi, bắt đầu dọn dẹp thôi. Xong sớm nghỉ sớm!"


label duty_stage1_loop:
    call check_vital_jump from _call_check_vital_jump_14
    if game_minutes >= 420:
        jump midnight_late_penalty
    if {"push_tables", "clean_board", "throw_trash"}.issubset(duty_done):
        call stage_transition_choice("việc trực nhật (17h-18h30)", "18:30", 90, "night") from _call_stage_transition_choice
        jump duty_stage2_intro
    if game_minutes >= 90:
        $ _s1_left = [t for t in ("push_tables", "clean_board", "throw_trash") if t not in duty_done]
        call handle_stage_overtime("trực nhật buổi chiều", _s1_left, "night") from _call_handle_stage_overtime
        jump duty_stage2_intro

    $ current_room = "R57"
    scene expression get_room_bg("R57")
    python:
        _s1_choices = []
        if stem_view == "R57_1":
            if "throw_trash" not in duty_done:
                _s1_choices.append((__("Đem rác đi vứt"), "throw_trash"))
            _s1_choices.append((__("Góc giải trí: Đánh đàn ống nhựa"), "piano"))
            _other_todo = any(t not in duty_done for t in ("push_tables", "clean_board"))
            _sw_lbl = __("Qua bên phải phòng {}").format(__("(Còn việc)") if _other_todo else "")
            _s1_choices.append((_sw_lbl, "switch_view"))
        else:
            if "push_tables" not in duty_done:
                _s1_choices.append((__("Đẩy bàn ghế mở rộng không gian"), "push_tables"))
            if "clean_board" not in duty_done:
                _s1_choices.append((__("Giặt khăn và lau bảng"), "clean_board"))
            _s1_choices.append((__("Góc giải trí: Chơi game máy tính"), "dino"))
            _other_todo = "throw_trash" not in duty_done
            _sw_lbl = __("Qua bên trái phòng {}").format(__("(Còn việc)") if _other_todo else "")
            _s1_choices.append((_sw_lbl, "switch_view"))

    $ _s1_prompt = __("Trực nhật (17h-18h30 | Hiện tại: {cur}) - Chọn việc:")
    $ _s1_act = renpy.call_screen(
        "stage_prompt_screen",
        prompt_fmt=_s1_prompt,
        choices=_s1_choices,
        target_minutes=90,
    )

    if _s1_act == "switch_view":
        $ stem_view = "R57_2" if stem_view == "R57_1" else "R57_1"

    elif _s1_act == "push_tables":
        menu:
            "Đẩy bàn ghế mở rộng không gian:"
            "Bưng bàn cẩn thận (30 phút)":
                mc "Bưng từng bộ bàn ghế gọn vào sát tường thôi, nhẹ tay kẻo xước sàn."
                call run_push_table_minigame("careful") from _call_run_push_table_minigame
                $ _pt_res = _return if hasattr(_return, "get") else {}
                $ add_time(30, passive_hunger=False)
                $ change_hunger(-10)
                if _pt_res.get("perfect"):
                    mc "Phù... kê gọn êm ru! Ủa, dưới chân bàn có viên kẹo ai rớt này."
                    $ give_item("candy", 1)
                else:
                    mc "Phù... hơi nặng nhưng cuối cùng cũng không làm trầy sàn nhà."
            "Đẩy bàn mạnh bạo cho nhanh (15 phút)":
                mc "Thôi kệ, đẩy thẳng một mạch cho lẹ còn làm việc khác!"
                call run_push_table_minigame("rough") from _call_run_push_table_minigame_1
                $ _pt_res = _return if hasattr(_return, "get") else {}
                $ add_time(15, passive_hunger=False)
                $ change_hunger(-5)
                $ change_stress(10)
                if _pt_res.get("screeches", 0) > 0:
                    $ change_stress(5)
                    mc "KÉT-! Tiếng chân bàn rít vang cả hành lang... Khoan, hình như phòng kế bên vừa có tiếng gõ đáp lại?"
                else:
                    mc "Đẩy nhanh mà cũng gọn gàng phết, không làm ồn lắm."
        $ renpy.notify(__("Hoàn thành việc đẩy bàn"))
        $ duty_done.add("push_tables")
        call check_vital_jump from _call_check_vital_jump_15

    elif _s1_act == "clean_board":
        call auto_navigate_to_target("PT6", get_loc_name("R60")) from _call_auto_navigate_to_target
        $ current_room = "R60"
        $ sync_location_bgm()
        scene expression get_room_bg("R60") with dissolve
        mc "Xuống Khu vệ sinh Dãy A giặt khăn lau bảng thôi."
        menu:
            "Giặt kỹ sạch sẽ (15 phút)":
                $ add_time(15, passive_hunger=False)
                $ change_stress(5)
                call check_vital_jump from _call_check_vital_jump_clean_pre
                $ current_room = "R57"
                $ stem_view = "R57_2"
                $ sync_location_bgm()
                scene expression get_room_bg("R57") with dissolve
                mc "Giặt sạch khăn rồi, giờ lên bảng lau kỹ từng góc thôi."
                call run_wipe_board_minigame("careful") from _call_run_wipe_board_minigame
                $ add_time(10, passive_hunger=False)
                $ change_stress(-5)
                mc "Cuối cùng cũng xong rồi! Nhìn bảng sạch hẳn, nhẹ cả đầu."

            "Nhúng nước qua loa rồi vắt lên luôn (5 phút)":
                $ add_time(5, passive_hunger=False)
                $ current_room = "R57"
                $ stem_view = "R57_2"
                $ sync_location_bgm()
                scene expression get_room_bg("R57") with dissolve
                mc "Vắt tạm cái khăn ẩm rồi cầm lên lau nhanh cho xong bảng nào."
                call run_wipe_board_minigame("rough") from _call_run_wipe_board_minigame_1
                $ add_time(15, passive_hunger=False)
                $ change_stress(10)
                mc "Khăn còn dơ nên chùi mãi mới xong... Mệt cả người."
        $ duty_done.add("clean_board")
        scene expression get_room_bg("R57") with dissolve
        $ renpy.notify(__("Hoàn thành việc lau bảng"))
        if "n02_lights" not in lore_unlocked_notes_set():
            "Kẹt dưới máng phấn có một trang vở xé góc, nét mực xanh đã nhạt."
            $ unlock_lore_note("n02_lights")
        call check_vital_jump from _call_check_vital_jump_16

    elif _s1_act == "throw_trash":
        menu:
            "Đem rác đi vứt:"
            "Vứt tạm ngoài hành lang cho lẹ (10 phút)":
                $ add_time(10, passive_hunger=False)
                $ change_stress(15)
                mc "Mùi rác ngoài hành lang làm mình thấy khó chịu..."
            "Chịu khó mang ra Dãy C (20 phút)":
                call auto_navigate_to_target("PC4", "Dãy C") from _call_auto_navigate_to_target_1
                scene expression get_room_bg("PC4") with dissolve
                mc "Ra tới Dãy C rồi... Nhiều túi rác lẫn lộn quá, phải phân loại đúng từng thùng thôi."
                call run_trash_sort_minigame from _call_run_trash_sort_minigame
                $ _trash_ok = bool(_return)
                $ add_time(20, passive_hunger=False)
                $ change_hunger(-5)
                call check_vital_jump from _call_check_vital_jump_trash_pre
                if _trash_ok:
                    mc "Phù, cuối cùng cũng xong. Khoan... có vật gì lấp ló trong góc thùng rác này?"
                    menu:
                        "Cúi xuống kiểm tra (5 phút)":
                            $ add_time(5, passive_hunger=False)
                            mc "Một chiếc thẻ học sinh từ niên khóa rất lâu rồi... phần tên đã bị {s}gạch nát{/s} bằng bút đỏ."
                            mc "Mặt sau có dãy số bị cào xước... Thôi cứ giữ lại xem sao."
                            $ collect_hidden_item("key_id_card")
                            $ unlock_lore_note("n03_idcard")
                        "Thôi kệ, quay về phòng STEM":
                            mc "Chắc là rác của ai đó bỏ đi thôi."
                else:
                    mc "Phù... cuối cùng cũng xong, giờ quay về phòng STEM thôi."
                $ current_room = "R57"
                $ stem_view = "R57_1"
                $ sync_location_bgm()
                scene expression get_room_bg("R57") with dissolve
        $ renpy.notify(__("Hoàn thành việc vứt rác"))
        $ duty_done.add("throw_trash")
        call check_vital_jump from _call_check_vital_jump_17

    elif _s1_act == "piano":
        call play_pipe_piano_minigame from _call_play_pipe_piano_minigame_1

    elif _s1_act == "dino":
        call play_chrome_dino_minigame from _call_play_chrome_dino_minigame_1

    jump duty_stage1_loop
