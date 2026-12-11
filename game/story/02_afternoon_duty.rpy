## Phần 2: Trực nhật & Trang trí cây thông (17h00 - 00h00)

label auto_navigate_to_target(target_place, target_desc):
    python:
        _nav_path = bfs_path("PT14", target_place)
        _nav_str = " → ".join(_nav_path)

    $ current_room = "PT14"
    scene expression get_room_bg("PT14") with dissolve
    "Bạn bước ra khỏi Phòng STEM, men theo lối đi ([_nav_str]) để tới [target_desc]."
    $ current_room = target_place
    return


label afternoon_roam_loop(target_minutes):
    while True:
        call check_vital_jump
        if game_minutes >= 420:
            $ current_room = "R57"
            $ last_place = "PT14"
            jump midnight_late_penalty
        if game_minutes >= target_minutes:
            $ current_room = "R57"
            $ last_place = "PT14"
            return

        scene expression get_room_bg(current_room)
        $ _r_action = renpy.call_screen("room_explore_hub", loc_id=current_room, roam_target=target_minutes)
        $ _r_type, _r_arg = _r_action

        if _r_type == "end_roam":
            $ current_room = "R57"
            $ last_place = "PT14"
            return
        elif _r_type == "move_place":
            $ add_time(1, passive_hunger=False)
            $ change_hunger(-1, silent=True)
            $ current_room = _r_arg
        elif _r_type == "enter_room":
            $ last_place = current_room
            $ current_room = _r_arg
        elif _r_type == "exit_room":
            $ current_room = _r_arg
        elif _r_type == "toggle_stem":
            $ stem_view = "R57_2" if stem_view == "R57_1" else "R57_1"
        elif _r_type == "locked_msg":
            $ _lname = get_loc_name(_r_arg)
            mc "Cửa [_lname] đang bị khóa chặt."
        elif _r_type == "loot":
            call handle_room_loot(_r_arg)
        elif _r_type == "gate":
            mc "Chưa thể ra về lúc này — bạn vẫn còn việc trực nhật và trang trí ở trường chưa xong!"


label handle_stage_overtime(stage_name, left_tasks, next_phase=None):
    $ _n_left = len(left_tasks)
    if _n_left > 0:
        $ _add_m = 10 * _n_left
        $ _add_s = 15 * _n_left
        $ _sub_h = 10 * _n_left
        $ _cur_t = format_game_time()
        mc "Chết rồi! Đã [_cur_t] rồi mà vẫn còn [_n_left] công việc [stage_name] chưa xong! Phải làm liền cho kịp giờ thôi!"
        scene black with dissolve
        $ renpy.pause(3.0, hard=False)
        python:
            for _t in left_tasks:
                duty_done.add(_t)
            add_time(_add_m, passive_hunger=False)
            change_stress(_add_s, silent=True)
            change_hunger(-_sub_h, silent=True)
        scene expression get_room_bg("R57") with dissolve
        mc "Phù... Cuối cùng cũng làm gấp cho xong hết phần việc còn lại (+[_add_m] phút, +[_add_s]%% Stress, -[_sub_h]%% Hunger)."
        if pending_ending == "stress":
            mc "Ui, sao đầu óc mình cứ quay vòng vòng v.ậ..y n..h..."
            jump ending_stress
        elif pending_ending == "hunger":
            mc "Ui, sao bụng mình khó ch.ị..u q..u..."
            jump ending_hunger
    if next_phase:
        $ phase = next_phase
    if game_minutes >= 420:
        jump midnight_late_penalty
    return


label afternoon_duty_start:
    $ current_room = "R57"
    $ last_place = "PT14"
    $ stem_view = "R57_2"
    scene expression get_room_bg("R57") with dissolve
    mc "Rồi, bắt đầu dọn dẹp thôi. Xong sớm nghỉ sớm!"


label duty_stage1_loop:
    call check_vital_jump
    if game_minutes >= 420:
        jump midnight_late_penalty
    if {"push_tables", "clean_board", "throw_trash"}.issubset(duty_done):
        call stage_transition_choice("việc trực nhật (17h-18h30)", "18:30", 90, "night")
        jump duty_stage2_intro
    if game_minutes >= 90:
        $ _s1_left = [t for t in ("push_tables", "clean_board", "throw_trash") if t not in duty_done]
        call handle_stage_overtime("trực nhật buổi chiều", _s1_left, "night")
        jump duty_stage2_intro

    $ current_room = "R57"
    scene expression get_room_bg("R57")
    python:
        _s1_choices = []
        if stem_view == "R57_1":
            if "throw_trash" not in duty_done:
                _s1_choices.append(("Đem rác đi vứt", "throw_trash"))
            _s1_choices.append(("Góc giải trí: Đánh đàn ống nhựa", "piano"))
            _other_todo = any(t not in duty_done for t in ("push_tables", "clean_board"))
            _sw_lbl = "Qua bên phải phòng {}".format("(Còn việc)" if _other_todo else "")
            _s1_choices.append((_sw_lbl, "switch_view"))
        else:
            if "push_tables" not in duty_done:
                _s1_choices.append(("Đẩy bàn ghế mở rộng không gian", "push_tables"))
            if "clean_board" not in duty_done:
                _s1_choices.append(("Giặt khăn và lau bảng", "clean_board"))
            _s1_choices.append(("Góc giải trí: Chơi game máy tính", "dino"))
            _other_todo = "throw_trash" not in duty_done
            _sw_lbl = "Qua bên trái phòng {}".format("(Còn việc)" if _other_todo else "")
            _s1_choices.append((_sw_lbl, "switch_view"))

    $ _s1_prompt = "Trực nhật (17h-18h30 | Hiện tại: {cur}) — Chọn việc:"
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
                call run_push_table_minigame("careful")
                $ add_time(30, passive_hunger=False)
                $ change_hunger(-10)
                mc "Phù... hơi nặng nhưng không làm trầy sàn nhà."
            "Đẩy bàn mạnh bạo cho nhanh (15 phút)":
                call run_push_table_minigame("rough")
                $ add_time(15, passive_hunger=False)
                $ change_hunger(-5)
                $ change_stress(10)
                mc "Két—! Tiếng chân bàn rít lên khiến mình hơi giật mình."
        $ renpy.notify("Hoàn thành việc đẩy bàn")
        $ duty_done.add("push_tables")
        call check_vital_jump

    elif _s1_act == "clean_board":
        call auto_navigate_to_target("PT6", get_loc_name("R60"))
        $ current_room = "R60"
        scene expression get_room_bg("R60") with dissolve
        mc "Xuống Khu vệ sinh Dãy A giặt khăn lau bảng thôi."
        menu:
            "Giặt kỹ sạch sẽ (15 phút)":
                $ add_time(15, passive_hunger=False)
                $ change_stress(5)
                $ duty_done.add("clean_board")
                $ current_room = "R57"
                $ stem_view = "R57_2"
                scene expression get_room_bg("R57") with dissolve
                $ add_time(10, passive_hunger=False)
                mc "Khăn sạch nên lau bảng rất nhanh (tốn thêm 10 phút)."

            "Nhúng nước qua loa rồi vắt lên luôn (5 phút)":
                $ add_time(5, passive_hunger=False)
                $ duty_done.add("clean_board")
                $ current_room = "R57"
                $ stem_view = "R57_2"
                scene expression get_room_bg("R57") with dissolve
                $ add_time(15, passive_hunger=False)
                $ change_stress(10)
                mc "Khăn còn dính phấn nên lau mãi mới xong (+15 phút, +10%% Stress)."
        $ renpy.notify("Hoàn thành việc lau bảng")
        call check_vital_jump

    elif _s1_act == "throw_trash":
        menu:
            "Đem rác đi vứt:"
            "Vứt tạm ngoài hành lang cho lẹ (10 phút)":
                $ add_time(10, passive_hunger=False)
                $ change_stress(15)
                mc "Mùi rác ngoài hành lang làm mình thấy khó chịu..."
            "Chịu khó mang ra khu tập kết rác ở Dãy C (PC4, 20 phút)":
                call auto_navigate_to_target("PC4", "Khu vực Dãy C (PC4)")
                scene expression get_room_bg("PC4") with dissolve
                $ add_time(20, passive_hunger=False)
                $ change_hunger(-5)
                mc "Tới khu Dãy C rồi. Khoan... có vật gì lấp ló trong góc thùng rác?"
                menu:
                    "Cúi xuống kiểm tra (5 phút)":
                        $ add_time(5, passive_hunger=False)
                        mc "Một chiếc thẻ học sinh từ niên khóa rất lâu rồi... phần tên đã bị gạch nát bằng bút đỏ."
                        mc "Hmm cứ giữ xem sao"
                        $ collect_hidden_item("key_id_card")
                    "Thôi kệ, quay về phòng STEM":
                        mc "Chắc là rác của ai đó bỏ đi thôi."
                $ current_room = "R57"
                $ stem_view = "R57_1"
        $ renpy.notify("Hoàn thành việc vứt rác")
        $ duty_done.add("throw_trash")
        call check_vital_jump

    elif _s1_act == "piano":
        call play_pipe_piano_minigame

    elif _s1_act == "dino":
        call play_chrome_dino_minigame

    jump duty_stage1_loop


label maybe_trigger_phone_call:
    if {"hangup_rope_1", "hangup_rope_2"}.issubset(duty_done) and "phone_call" not in duty_done:
        $ play_sfx_loop_safe("ringtone")
        menu:
            "Điện thoại bất ngờ đổ chuông vang dội trong phòng STEM tối om!"
            "Bắt máy nghe bạn nói chuyện (20 phút, +10%% Stress)":
                $ stop_sfx_safe()
                ban "He-lô cu, đang làm gì đó"
                mc "Đang trực nhật trong phòng chớ làm gì?! Thế gọi tao làm gì đấy?"
                ban "Tao muốn gọi mày để kể mày nghe chuyện này thôi"
                menu:
                    ban "Thì là á, nhớ chuyện sáng nay tao kể không?"

                    "Hả chuyện gì cơ?":
                        ban "Chuyện đó mà cũng không nhớ, cái vụ có học sinh mất tích bí ẩn ở trường mình đó."
                        mc "À à nhớ rồi, mà vậy thì sao?"
                        ban "Thì là á, sau khi tao tìm hiểu kĩ thì cái người mà tao nói ấy, ảnh mất tích cũng vì bị phạt trực nhật, và..."

                    "Nhớ mày, mà có chuyện gì á":
                        ban "Thì là á, sau khi tao tìm hiểu kĩ thì cái người mà tao nói ấy, ảnh mất tích cũng vì bị phạt trực nhật, và..."
            
                mc "Và..."
                ban "... cũng là vào ngày giáng sinh này luôn..."
                mc "Mày đùa tao à???"
                ban "Tao nói thật mà. Lần cuối mọi người thấy anh ấy là khi anh ấy trong phòng bộ môn làm gì đó, và sau đó đi đến Thư viện để..."
                mc "Thôi, bớt đi cu. Đừng có dọa ma giờ này nữa! Tắt máy đây!"
                
                $ add_time(20, passive_hunger=True)
                $ change_stress(10)
            "Không bắt máy, tập trung làm tiếp":
                $ stop_sfx_safe()
                mc "Giờ này nghe điện thoại thì chỉ mất thời gian."
        $ duty_done.add("phone_call")
        call check_vital_jump
    return


label duty_stage2_intro:
    $ phase = "night"
    $ current_room = "R57"
    $ stem_view = "R57_1"
    scene expression get_room_bg("R57") with dissolve
    $ play_bgm_safe("lamp_noise")
    mc "Trời đã tối hẳn rồi. Bụng bắt đầu cồn cào."

label duty_stage2_loop:
    call check_vital_jump
    if game_minutes >= 420:
        jump midnight_late_penalty
    $ _s2_req = {"sort_boxes", "get_decor_box", "decor_window_1", "decor_window_2", "hangup_rope_1", "hangup_rope_2", "pin_poster"}
    if _s2_req.issubset(duty_done):
        call stage_transition_choice("việc trang trí buổi tối (18h30-22h00)", "22:00", 300, "night")
        jump duty_stage3_intro
    if game_minutes >= 300:
        $ _s2_left = [t for t in ("sort_boxes", "get_decor_box", "decor_window_1", "decor_window_2", "hangup_rope_1", "hangup_rope_2", "pin_poster") if t not in duty_done]
        call handle_stage_overtime("trang trí buổi tối", _s2_left, "night")
        jump duty_stage3_intro

    $ current_room = "R57"
    scene expression get_room_bg("R57")
    python:
        _s2_choices = []
        _got_box = "get_decor_box" in duty_done
        if stem_view == "R57_1":
            if "sort_boxes" not in duty_done:
                _s2_choices.append(("Sắp xếp 3 hộp dụng cụ STEM vào tủ (45 phút, +15% Stress)", "sort_boxes"))
            if not _got_box:
                _s2_choices.append(("Lấy thùng đồ trang trí Giáng sinh trên kệ cao", "get_decor_box"))
            else:
                if "decor_window_1" not in duty_done:
                    _s2_choices.append(("Trang trí cửa sổ", "decor_window_1"))
                if "hangup_rope_1" not in duty_done:
                    _s2_choices.append(("Treo dây kim tuyến", "hangup_rope_1"))
            _other_todo = _got_box and any(t not in duty_done for t in ("decor_window_2", "hangup_rope_2", "pin_poster"))
            _sw_lbl = "Qua bên phải phòng {}".format("(Còn việc)" if _other_todo else "")
            _s2_choices.append((_sw_lbl, "switch_view"))
        else:
            if _got_box:
                if "decor_window_2" not in duty_done:
                    _s2_choices.append(("Trang trí cửa sổ", "decor_window_2"))
                if "hangup_rope_2" not in duty_done:
                    _s2_choices.append(("Treo dây kim tuyến", "hangup_rope_2"))
                if "pin_poster" not in duty_done:
                    _s2_choices.append(("Dán poster Giáng sinh lên bảng ghim", "pin_poster"))
            _other_todo = any(t not in duty_done for t in ("sort_boxes", "get_decor_box")) or (_got_box and any(t not in duty_done for t in ("decor_window_1", "hangup_rope_1")))
            _sw_lbl = "Qua bên trái phòng {}".format("(Còn việc)" if _other_todo else "")
            _s2_choices.append((_sw_lbl, "switch_view"))

        if stem_view == "R57_2" and not _got_box:
            _s2_prompt = "Trang trí (18h30-22h00 | Hiện tại: {cur}) — Cần sang bên kia lấy thùng đồ trang trí trước!"
        else:
            _s2_prompt = "Trang trí (18h30-22h00 | Hiện tại: {cur}) — Chọn việc:"

    $ _s2_act = renpy.call_screen(
        "stage_prompt_screen",
        prompt_fmt=_s2_prompt,
        choices=_s2_choices,
        target_minutes=300,
    )

    if _s2_act == "switch_view":
        $ stem_view = "R57_2" if stem_view == "R57_1" else "R57_1"

    elif _s2_act == "sort_boxes":
        $ add_time(45, passive_hunger=True)
        $ change_stress(15)
        $ duty_done.add("sort_boxes")
        $ stem_view = "R57_1"
        scene expression get_room_bg("R57") with dissolve
        mc "Mấy con ốc vít, dây điện rối tung cả lên. Xếp xong cả 3 hộp lên kệ mà mỏi nhừ."
        call check_vital_jump

    elif _s2_act == "get_decor_box":
        menu:
            "Lấy thùng đồ trang trí Giáng sinh trên kệ cao:"
            "Cố nhón chân với tới (5 phút, -10%% Hunger)":
                $ add_time(5, passive_hunger=True)
                $ change_hunger(-10)
                mc "Không với tới nổi! Phải bắc ghế lên lấy thôi (+10 phút, -5%% Hunger)."
                $ add_time(10, passive_hunger=True)
                $ change_hunger(-5)
            "Bắc ghế chắc chắn rồi lấy xuống (10 phút, -5%% Hunger)":
                $ add_time(10, passive_hunger=True)
                $ change_hunger(-5)
                mc "Lấy được thùng đồ trang trí xuống an toàn rồi."
        $ duty_done.add("get_decor_box")
        call check_vital_jump

    elif _s2_act in ("decor_window_1", "decor_window_2"):
        $ add_time(15, passive_hunger=True)
        $ change_hunger(-5)
        $ duty_done.add(_s2_act)
        mc "Dán bông tuyết và hình trang trí lên cửa sổ phía góc này xong xuôi rồi (+15 phút, -5%% Hunger)."
        call check_vital_jump

    elif _s2_act in ("hangup_rope_1", "hangup_rope_2"):
        $ add_time(20, passive_hunger=True)
        $ change_stress(10)
        $ change_hunger(-5)
        $ duty_done.add(_s2_act)
        mc "Leo ghế căng từng dây kim tuyến lên tường góc này mỏi tay thật sự (+20 phút, +10%% Stress, -5%% Hunger)."
        call check_vital_jump
        call maybe_trigger_phone_call

    elif _s2_act == "pin_poster":
        $ stem_view = "R57_2"
        menu:
            "Dán poster Giáng sinh cẩn thận bằng keo 2 mặt (5 phút, -5%% Stress)":
                $ add_time(5, passive_hunger=True)
                $ change_stress(-5)
            "Dán nhanh bằng băng dính thường (3 phút)":
                $ add_time(3, passive_hunger=True)
        $ duty_done.add("pin_poster")
        scene expression get_room_bg("R57") with dissolve
        mc "Ghim xong poster lên bảng và tô điểm lại góc này rồi, nhìn phòng có không khí Giáng sinh hẳn!"
        call check_vital_jump

    jump duty_stage2_loop


label duty_stage3_intro:
    $ current_room = "R57"
    $ stem_view = "R57_2"
    scene expression get_room_bg("R57") with dissolve
    $ play_bgm_safe("wind_noise_gradually")
    $ change_stress(10)
    mc "Cũng khuya rồi, mí mắt bắt đầu sụp xuống (+10%% Stress buồn ngủ). Chỉ còn bước dựng cây thông Noel và gắn ngôi sao thôi!"

label duty_stage3_loop:
    call check_vital_jump
    if game_minutes >= 420:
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
        call check_vital_jump
        jump midnight_transformation

    $ current_room = "R57"
    scene expression get_room_bg("R57")
    python:
        _s3_choices = []
        if stem_view == "R57_2":
            _s3_choices.append(("Lắp và trang trí cây thông Noel", "build_tree"))
            _s3_choices.append(("Chuyển sang góc R57_1 (Phía tủ kệ)", "switch_view"))
            _s3_prompt = "Dựng cây thông (22h00-00h00 | Hiện tại: {cur}) — Chọn hành động:"
        else:
            _s3_choices.append(("Chuyển sang góc R57_2 (Khu vực cây thông — Còn việc)", "switch_view"))
            _s3_prompt = "Dựng cây thông (22h00-00h00 | Hiện tại: {cur}) — Góc này đã xong hết việc."

    $ _s3_act = renpy.call_screen(
        "stage_prompt_screen",
        prompt_fmt=_s3_prompt,
        choices=_s3_choices,
        target_minutes=420,
    )

    if _s3_act == "switch_view":
        $ stem_view = "R57_2" if stem_view == "R57_1" else "R57_1"
    elif _s3_act == "build_tree":
        call build_christmas_tree_sequence

    jump duty_stage3_loop


label build_christmas_tree_sequence:
    scene expression get_room_bg("R57_before") with dissolve

    ## 1. Lắp chân đế & 3 phần thân cây thông qua Minigame Timing
    $ add_time(10, passive_hunger=False)
    mc "Lắp xong chân đế 4 chân trên tấm thảm (10 phút). Giờ đến phần tỉa và lắp thân cây thông!"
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
        "Trang trí kỹ hơn 10 món (15 phút, -5%% Stress)":
            $ add_time(15, passive_hunger=False)
            $ change_stress(-5)

    if game_minutes >= 420:
        jump midnight_late_penalty

    ## 3. Sự kiện mất điện & Ngôi sao đỉnh cây
    mc "Giờ chỉ còn gắn ngôi sao vàng lên đỉnh cây thông là hoàn thành!"
    $ play_sfx_safe("foot_step")
    if not persistent.reduce_motion:
        scene expression get_room_bg("R57_before") at blackout_blink
    else:
        scene black with dissolve
        scene expression get_room_bg("R57_before") with dissolve

    mc "Á?! Đèn phòng cứ tắt rồi bật... Úi, lỡ làm rơi ngôi sao mất rồi!"
    $ add_time(10, passive_hunger=False)
    mc "Bạn hì hục nhặt ngôi sao lên rồi leo lên thang. Khi cầm ngôi sao lên, nó phủ đầy bụi bẩn..."

    menu:
        "Bạn có lau sạch ngôi sao trước khi gắn không?"

        "Lau sạch ngôi sao (10 phút)":
            $ add_time(10, passive_hunger=False)
            $ cleaned_star = True
            mc "Bề mặt ngôi sao sáng bóng như một tấm gương..."
            $ change_stress(20)
            if not persistent.reduce_motion:
                show layer master at stress_shake_heavy
            mc "HẢ?! Phản chiếu trong ngôi sao... có một người đang đứng ngay sau lưng mình!!"
            "Bạn hoảng hốt trượt chân ngã khỏi thang. Khi mở mắt dậy, ngôi sao đã nằm ngay ngắn trên đỉnh cây thông từ lúc nào..."
            call check_vital_jump

        "Kệ, không lau — Gắn thẳng lên cây":
            $ cleaned_star = False
            call run_tree_timing_minigame("star")
            mc "Gắn xong ngôi sao rồi!"

    scene expression get_room_bg("R57_after") with dissolve
    mc "Cây thông Noel đã dựng xong hoàn chỉnh và tỏa sáng rực rỡ giữa phòng STEM!"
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
    ai_do "MÀY LƯỜI BIẾNG GIỐNG HỆT BỌN CHÚNG!!"
    $ change_stress(50)
    $ change_hunger(-25)
    "00:00 đã điểm mà cây thông vẫn chưa hoàn thiện! Tiếng thét chói tai vang sát bên tai bạn khiến tim muốn ngừng đập!"
    hide ghost with dissolve
    call check_vital_jump
    jump midnight_transformation


label midnight_transformation:
    $ game_minutes = max(game_minutes, 420)
    $ phase = "horror"
    $ current_room = "R57"
    $ stem_view = "R57_1"
    $ last_place = "PT14"
    $ play_sfx_safe("bell_midnight")
    $ play_bgm_safe("winterwind_noise_cold")

    scene expression get_room_bg("R57") with vpunch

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
    call check_vital_jump
    if game_minutes >= 420:
        jump midnight_late_penalty
    if game_minutes >= target_minutes:
        $ advance_to_stage_time(target_minutes, next_phase)
        return

    $ _intro_prompt = "Bạn đã hoàn thành {} lúc {{cur}}. Bạn muốn làm gì tiếp theo?".format(stage_desc)
    $ _intro_choice = renpy.call_screen(
        "stage_prompt_screen",
        prompt_fmt=_intro_prompt,
        choices=[
            ("Giải trí một chút (Tự do đến khung giờ tiếp theo)", "explore"),
            ("Ngủ chút nào (Chuyển sang khung giờ tiếp theo ngay luôn)", "skip"),
        ],
        target_minutes=target_minutes,
    )
    call check_vital_jump
    if game_minutes >= 420:
        jump midnight_late_penalty
    if _intro_choice == "skip" or _intro_choice == "time_up" or game_minutes >= target_minutes:
        $ advance_to_stage_time(target_minutes, next_phase)
        return

    while True:
        call check_vital_jump
        if game_minutes >= 420:
            jump midnight_late_penalty
        if game_minutes >= target_minutes:
            $ _cur_time = format_game_time()
            mc "Đã đến [_cur_time] rồi — làm việc tiếp thôi!"
            $ advance_to_stage_time(target_minutes, next_phase)
            return

        $ current_room = "R57"
        scene expression get_room_bg("R57")
        $ _ft_prompt = "Thời gian tự do ({{cur}} → {}) — Chọn hoạt động:".format(next_time_str)
        $ _ft_choice = renpy.call_screen(
            "stage_prompt_screen",
            prompt_fmt=_ft_prompt,
            choices=[
                ("Đi dạo quanh trường", "roam"),
                ("Góc giải trí: Đánh đàn ống nhựa (+5 phút)", "piano"),
                ("Góc giải trí: Chơi game máy tính (+15 phút, -10% Stress)", "dino"),
                ("Chuyển sang khung giờ tiếp theo ngay luôn ({})".format(next_time_str), "skip"),
            ],
            target_minutes=target_minutes,
        )

        if _ft_choice == "roam":
            call afternoon_roam_loop(target_minutes)
        elif _ft_choice == "piano":
            call play_pipe_piano_minigame
        elif _ft_choice == "dino":
            call play_chrome_dino_minigame
        elif _ft_choice == "skip":
            $ advance_to_stage_time(target_minutes, next_phase)
            return
