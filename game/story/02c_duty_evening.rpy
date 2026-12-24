## Stage 2: Evening decoration & phone call (18:30 - 22:00)

label maybe_trigger_phone_call:
    if {"hangup_rope_1", "hangup_rope_2"}.issubset(duty_done) and "phone_call" not in duty_done:
        $ play_sfx_loop_safe("ringtone")
        menu:
            "Điện thoại bất ngờ đổ chuông vang dội trong phòng STEM tối om!"
            "Bắt máy nghe bạn nói chuyện":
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
                ban "... cũng là vào ngày Giáng sinh này luôn..."
                mc "Mày đùa tao à???"
                ban "Tao nói thật mà. Lần cuối mọi người thấy anh ấy là khi anh ấy trong phòng bộ môn làm gì đó, và sau đó đi đến Thư viện để..."
                mc "Thôi, bớt đi cu. Đừng có dọa ma giờ này nữa! Tắt máy đây!"
                
                $ add_time(20, passive_hunger=True)
                $ change_stress(10)
                $ unlock_lore_note("n04_rumor")
            "Không bắt máy, tập trung làm tiếp":
                $ stop_sfx_safe()
                mc "Giờ này nghe điện thoại thì chỉ mất thời gian."
        $ duty_done.add("phone_call")
        call check_vital_jump from _call_check_vital_jump_18
    return


label duty_stage2_intro:
    $ phase = "night"
    $ current_room = "R57"
    $ stem_view = "R57_1"
    scene expression get_room_bg("R57") with dissolve
    $ sync_location_bgm()
    mc "Trời đã tối hẳn rồi. Bụng bắt đầu cồn cào."

label duty_stage2_loop:
    call check_vital_jump from _call_check_vital_jump_19
    if game_minutes >= 420:
        jump midnight_late_penalty
    $ _s2_req = {"sort_boxes", "get_decor_box", "decor_window_1", "decor_window_2", "hangup_rope_1", "hangup_rope_2", "pin_poster"}
    if _s2_req.issubset(duty_done):
        call stage_transition_choice("việc trang trí buổi tối (18h30-22h00)", "22:00", 300, "night") from _call_stage_transition_choice_1
        jump duty_stage3_intro
    if game_minutes >= 300:
        $ _s2_left = [t for t in ("sort_boxes", "get_decor_box", "decor_window_1", "decor_window_2", "hangup_rope_1", "hangup_rope_2", "pin_poster") if t not in duty_done]
        call handle_stage_overtime("trang trí buổi tối", _s2_left, "night") from _call_handle_stage_overtime_1
        jump duty_stage3_intro

    $ current_room = "R57"
    scene expression get_room_bg("R57")
    python:
        _s2_choices = []
        _got_box = "get_decor_box" in duty_done
        if stem_view == "R57_1":
            if "sort_boxes" not in duty_done:
                _s2_choices.append((__("Sắp xếp 3 hộp dụng cụ STEM vào tủ (45 phút, +15% Stress)"), "sort_boxes"))
            if not _got_box:
                _s2_choices.append((__("Lấy thùng đồ trang trí Giáng sinh trên kệ cao"), "get_decor_box"))
            else:
                if "decor_window_1" not in duty_done:
                    _s2_choices.append((__("Trang trí cửa sổ"), "decor_window_1"))
                if "hangup_rope_1" not in duty_done:
                    _s2_choices.append((__("Treo dây kim tuyến"), "hangup_rope_1"))
            _other_todo = _got_box and any(t not in duty_done for t in ("decor_window_2", "hangup_rope_2", "pin_poster"))
            _sw_lbl = __("Qua bên phải phòng {}").format(__("(Còn việc)") if _other_todo else "")
            _s2_choices.append((_sw_lbl, "switch_view"))
        else:
            if _got_box:
                if "decor_window_2" not in duty_done:
                    _s2_choices.append((__("Trang trí cửa sổ"), "decor_window_2"))
                if "hangup_rope_2" not in duty_done:
                    _s2_choices.append((__("Treo dây kim tuyến"), "hangup_rope_2"))
                if "pin_poster" not in duty_done:
                    _s2_choices.append((__("Dán poster Giáng sinh lên bảng ghim"), "pin_poster"))
            _other_todo = any(t not in duty_done for t in ("sort_boxes", "get_decor_box")) or (_got_box and any(t not in duty_done for t in ("decor_window_1", "hangup_rope_1")))
            _sw_lbl = __("Qua bên trái phòng {}").format(__("(Còn việc)") if _other_todo else "")
            _s2_choices.append((_sw_lbl, "switch_view"))

        if stem_view == "R57_2" and not _got_box:
            _s2_prompt = __("Trang trí (18h30-22h00 | Hiện tại: {cur}) - Cần sang bên kia lấy thùng đồ trang trí trước!")
        else:
            _s2_prompt = __("Trang trí (18h30-22h00 | Hiện tại: {cur}) - Chọn việc:")

    $ _s2_act = renpy.call_screen(
        "stage_prompt_screen",
        prompt_fmt=_s2_prompt,
        choices=_s2_choices,
        target_minutes=300,
    )

    if _s2_act == "switch_view":
        $ stem_view = "R57_2" if stem_view == "R57_1" else "R57_1"

    elif _s2_act == "sort_boxes":
        $ stem_view = "R57_1"
        scene expression get_room_bg("R57") with dissolve
        mc "Linh kiện, ốc vít với dây điện vương vãi đầy bàn... Xếp gọn vào 3 hộp dụng cụ trước đã."
        $ _box_n = 1
        while _box_n <= 3:
            call run_toolbox_pack_minigame(_box_n) from _call_run_toolbox_pack_minigame
            $ add_time(10, passive_hunger=True)
            $ change_stress(5)
            call check_vital_jump from _call_check_vital_jump_box_loop
            if game_minutes >= 420:
                jump midnight_late_penalty
            $ _box_n += 1
        mc "Đóng gọn cả 3 hộp rồi! Giờ nhấc từng hộp cất đúng ngăn trên tủ đồ STEM thôi."
        call run_toolbox_shelf_minigame from _call_run_toolbox_shelf_minigame
        $ add_time(15, passive_hunger=True)
        $ duty_done.add("sort_boxes")
        scene expression get_room_bg("R57") with dissolve
        mc "Mấy con ốc vít, dây điện rối tung cả lên. Xếp xong cả 3 hộp lên kệ mà mỏi nhừ."
        $ unlock_lore_note("n02_lights")
        call check_vital_jump from _call_check_vital_jump_20

    elif _s2_act == "get_decor_box":
        menu:
            "Lấy thùng đồ trang trí Giáng sinh trên kệ cao:"
            "Cố nhón chân với tới (5 phút, -10%% Hunger)":
                $ add_time(5, passive_hunger=True)
                $ change_hunger(-10)
                mc "Không với tới nổi! Phải bắc ghế lên lấy thôi."
                $ add_time(10, passive_hunger=True)
                $ change_hunger(-5)
            "Bắc ghế chắc chắn rồi lấy xuống (10 phút, -5%% Hunger)":
                $ add_time(10, passive_hunger=True)
                $ change_hunger(-5)
                mc "Lấy được thùng đồ trang trí xuống an toàn rồi."
        $ duty_done.add("get_decor_box")
        call check_vital_jump from _call_check_vital_jump_21

    elif _s2_act in ("decor_window_1", "decor_window_2"):
        $ _dw_side = 1 if _s2_act == "decor_window_1" else 2
        $ stem_view = "R57_1" if _dw_side == 1 else "R57_2"
        scene expression get_room_bg("R57") with dissolve
        if _dw_side == 1:
            mc "Mở thùng sticker Giáng sinh ra trước khung cửa sổ bên trái xem dán sao cho đẹp nào."
        else:
            mc "Giờ sang khung cửa sổ bên phải, chọn thêm mấy tấm sticker dán cho cân hai bên."
        call run_decor_window_minigame(_dw_side) from _call_run_decor_window_minigame

    elif _s2_act in ("hangup_rope_1", "hangup_rope_2"):
        $ add_time(20, passive_hunger=True)
        $ change_stress(10)
        $ change_hunger(-5)
        $ duty_done.add(_s2_act)
        mc "Leo ghế căng từng dây kim tuyến lên tường góc này mỏi tay thật sự."
        call check_vital_jump from _call_check_vital_jump_22
        call maybe_trigger_phone_call from _call_maybe_trigger_phone_call

    elif _s2_act == "pin_poster":
        $ stem_view = "R57_2"
        menu:
            "Dán poster Giáng sinh cẩn thận bằng keo 2 mặt (5 phút, -5%% Stress)":
                mc "Canh thẳng mép từng tờ poster với keo hai mặt để ghim lên bảng gỗ cho ngay ngắn nào."
                call run_pin_poster_minigame("careful") from _call_run_pin_poster_minigame
                $ add_time(5, passive_hunger=True)
                $ change_stress(-5)
            "Dán nhanh bằng băng dính thường (3 phút)":
                mc "Cắt sẵn vài đoạn băng dính rồi dán thẳng cả 3 tấm poster lên bảng cho lẹ!"
                call run_pin_poster_minigame("tape") from _call_run_pin_poster_minigame_1
                $ add_time(3, passive_hunger=True)
        $ duty_done.add("pin_poster")
        scene expression get_room_bg("R57") with dissolve
        mc "Dán xong 3 tấm poster rồi! Nhìn góc này ra dáng Giáng sinh hẳn."
        call check_vital_jump from _call_check_vital_jump_23

    jump duty_stage2_loop
