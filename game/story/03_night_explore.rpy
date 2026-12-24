## Phần 3: Khám phá ngôi trường kinh dị, giải 12 lời nguyền & đối đầu "Ai đó" (00h00 - 06h45)

image mystery_bear_item = Fixed(
    Transform("images/items/mistery.webp", xysize=(460, 345)),
    xysize=(460, 345),
)

label night_explore_start:
    $ current_room = "R57"
    $ last_place = "PT14"
    $ stem_view = "R57_1"
    $ known_subjects.add("stem_tutorial")
    $ sync_location_bgm()
    scene expression get_room_bg("R57") with dissolve

    mc "Điện thoại của mình... nó tự chuyển thành bản đồ trường Quốc Học! Các phòng học đều bị bôi đen hết rồi."
    mc "Trên bàn STEM có một tờ đề cương nháp phát sáng mờ ảo kìa."
    mc "Không hiểu sao... nhưng cảm giác mình bắt buộc phải làm thử cái đề này."

    call run_curse_quiz("stem_tutorial") from _call_run_curse_quiz
    mc "Hiểu rồi... Muốn thoát khỏi đây thì phải giải hết mấy cái đề bị nguyền này nhỉ...?"

label night_explore_loop:
    call check_vital_jump from _call_check_vital_jump_29

    if game_minutes >= 825:
        jump ending_bad

    if current_room == "R57" and gate_code_entered and can_trigger_hidden_ending():
        jump ending_hidden

    $ sync_location_bgm()
    scene expression get_room_bg(current_room)
    $ _action = renpy.call_screen("room_explore_hub", loc_id=current_room)
    $ _act_type, _act_arg = _action

    if _act_type == "move_place":
        $ add_time(1, passive_hunger=False)
        $ change_hunger(-1, silent=True)
        $ check_hungry_step_sfx()
        $ current_room = _act_arg
        $ sync_location_bgm()
        $ ghost_cooldown = max(0, ghost_cooldown - 1)
        call check_vital_jump from _call_check_vital_jump_30
        call maybe_ghost_encounter from _call_maybe_ghost_encounter
        if current_room == "PT19" and phase == "horror" and "pt19_mystery_bear" not in looted_spots:
            call maybe_pt19_mystery_bear from _call_maybe_pt19_mystery_bear

    elif _act_type == "enter_room":
        $ play_door_open(_act_arg)
        $ last_place = current_room
        $ current_room = _act_arg

    elif _act_type == "exit_room":
        $ play_door_close(current_room)
        $ current_room = _act_arg

    elif _act_type == "toggle_stem":
        $ stem_view = "R57_2" if stem_view == "R57_1" else "R57_1"

    elif _act_type == "locked_msg":
        $ play_door_locked()
        $ _locked_name = get_loc_name(_act_arg)
        $ _locked_st = get_room_access_state(_act_arg)
        if _locked_st == "locked_forever":
            if _act_arg in ("R41", "R42", "R43", "R44", "R45", "R46", "R47", "R48", "R49") and "n08_blockb" not in lore_unlocked_notes_set():
                mc "Cửa [_locked_name] khóa chặt từ bên trong... Dưới khe cửa kẹt một góc sổ điểm danh đã ngả vàng."
                $ unlock_lore_note("n08_blockb")
            else:
                mc "Cửa [_locked_name] đã khóa chặt từ bên trong, không thể mở được."
        else:
            mc "Cửa [_locked_name] đang bị phong ấn. Mình cần tìm manh mối môn học liên quan trước!"

    elif _act_type == "no_interior_msg":
        $ play_door_locked()
        mc "Phong ấn bên ngoài Hội trường đã tan biến, nhưng cánh cửa lớn vẫn đóng kín."

    elif _act_type == "curse":
        $ _c_subj, _c_room = _act_arg
        call run_curse_quiz(_c_subj) from _call_run_curse_quiz_1
        if _c_subj in solved_subjects and ROOMS[_c_room]["access"] != "no_interior_curse":
            $ play_door_open(_c_room)
            $ last_place = current_room
            $ current_room = _c_room

    elif _act_type == "loot":
        call handle_room_loot(_act_arg) from _call_handle_room_loot_1

    elif _act_type == "lockpick_r38":
        if "R38" not in unlocked_rooms:
            call run_lockpick_minigame from _call_run_lockpick_minigame

    elif _act_type == "gate":
        if phase != "horror":
            mc "Chưa thể ra về lúc này - bạn vẫn còn việc trực nhật và trang trí ở trường chưa xong!"
        elif not gate_unlocked:
            $ play_door_locked()
            mc "Cổng chính đã bị khóa chặt bằng ổ khóa mật mã 4 số! Cần giải đủ 4 môn bắt buộc (Văn, Anh, Sử, Toán) để lấy đủ 4 chữ số."
            if "n14_gate" not in lore_unlocked_notes_set():
                "Trong khe ổ khóa lạnh ngắt kẹp một mẩu giấy gấp tư viết bằng bút chì."
                $ unlock_lore_note("n14_gate")
        else:
            $ unlock_lore_note("n14_gate", silent=True)
            $ _gate_ok = renpy.call_screen("gate_keypad_screen")
            if _gate_ok:
                if game_minutes >= 825:
                    jump ending_bad
                $ gate_code_entered = True
                scene expression get_room_bg("PGATE") with dissolve
                mc "Vậy là xong, chuẩn bị thoát khỏi trường thôi!!!"
                if can_trigger_hidden_ending():
                    $ play_sfx_safe("ghost_idle")
                    "...Hức... hức... Tiếng khóc thút thít khe khẽ bỗng vang lên giữa sân trường vắng lặng..."
                    mc "Hả?! Tiếng gì vậy...?! Nghe kỹ thì có vẻ như tiếng khóc đó phát ra từ phía dãy phòng STEM trên kia!"
                menu:
                    "Bạn đã mở được Cổng Chính. Quyết định thế nào đây?"
                    "Trốn thoát khỏi trường":
                        call check_vital_jump from _call_check_vital_jump_gate_exit
                        if game_minutes >= 825:
                            jump ending_bad
                        if count_electives_solved() >= 4:
                            jump ending_true
                        else:
                            jump ending_survival
                    "Từ từ đã":
                        mc "Mình vẫn còn việc muốn quay lại kiểm tra trong trường trước khi rời đi..."

    jump night_explore_loop


label maybe_ghost_encounter:
    python:
        import random
        _rate = PLACES.get(current_room, {}).get("ghost_rate", 0.0)
        _should_appear = (
            phase == "horror"
            and current_room in PLACES
            and ghost_cooldown <= 0
            and _rate > 0.0
            and random.random() < _rate
        )

    if _should_appear:
        $ ghost_encounters += 1
        $ ghost_cooldown = 4
        $ play_sfx_safe("foot_step")
        $ play_sfx_loop_safe("ghost_idle", channel="sfx_loop")
        scene expression get_room_bg(current_room)
        show ghost crying at center with dissolve
        ai_do "...Cạch... cạch... Đã đến giờ kiểm tra rồi... Sao cậu vẫn còn lang thang..."
        $ _has_earplugs = inventory.get("earplugs", 0) > 0
        if _has_earplugs:
            $ renpy.notify(__("Tai nghe chống ồn giúp giảm bớt tiếng rít (-50% Stress)!"))
        $ stop_sfx_safe(0.15, channel="sfx_loop")
        call run_ghost_heartbeat_minigame(ghost_encounters, stress) from _call_run_ghost_heartbeat_minigame
        $ _hb_res = _return
        if _hb_res and _hb_res.get("won"):
            if _hb_res.get("misses", 0) == 0:
                $ add_time(3, passive_hunger=False)
                $ unlock_achievement("steady_heart")
                show ghost crying at center
                mc "May quá... Nó đi qua mà không để ý tới mình rồi..."
                hide ghost crying with dissolve
            else:
                $ add_time(3, passive_hunger=False)
                $ _hb_stress = calc_ghost_stress_penalty(_hb_res.get("misses", 1) * 6, _has_earplugs)
                $ change_stress(_hb_stress)
                show ghost crying at center
                mc "Tim đập loạn lên vài nhịp... May quá, bóng người ấy cuối cùng cũng bỏ đi (+3 phút, +[_hb_stress]%% Stress)."
                hide ghost crying with dissolve

            $ unlock_lore_note("n15_ghost")
            $ resolve_ghost_vital_ending()
            call check_vital_jump from _call_check_vital_jump_hb_pre

            if should_trigger_mystery_bear_mishap():
                show mystery_bear_item at Position(xpos=0.5, xanchor=0.5, ypos=0.42, yanchor=0.5) with dissolve
                $ play_sfx_safe("mystery")
                mc "Khoan... vừa thở phào nhẹ nhõm xong thì thứ gì trong cặp lại... TỰ BẤM VÀO CON GẤU BÔNG VẬY?!"
                $ stop_sfx_safe(0.05)
                hide mystery_bear_item with dissolve
                $ play_sfx_safe("scream_noise_high")
                show ghost jumpscare at center with vpunch
                if not persistent.reduce_motion:
                    show layer master at stress_shake_heavy
                ai_do "{shk}TIẾNG GÌ VỪA PHÁT RA ĐÓ?! BẮT ĐƯỢC CẬU RỒI!!{/shk}"
                $ change_stress(99)
                hide ghost jumpscare with dissolve
                if stress >= 100 or pending_ending == "stress":
                    $ unlock_lore_note("n15_ghost")
                    $ bad_end_cause = "ghost_bear"
                    $ pending_ending = "bad"
                    jump ending_bad
                mc "Tim muốn văng ra khỏi lồng ngực... Chỉ thiếu một chút nữa thôi là mình gục tại chỗ rồi!"
        else:
            $ play_sfx_safe("scream_noise_high")
            show ghost jumpscare at center with vpunch
            if not persistent.reduce_motion:
                show layer master at stress_shake_heavy
            ai_do "{shk}THẤY RỒI!! SAO TIM CẬU ĐẬP TO THẾ?!{/shk}"
            $ add_time(5, passive_hunger=False)
            $ change_hunger(-5)
            $ _hb_stress = calc_ghost_stress_penalty(35, _has_earplugs)
            $ change_stress(_hb_stress)
            "Bạn hoảng loạn vùng chạy khỏi hành lang tối đen (+5 phút, -5%% Độ no, +[_hb_stress]%% Stress)!"
            hide ghost jumpscare with dissolve
        $ unlock_lore_note("n15_ghost")
        $ resolve_ghost_vital_ending()
        call check_vital_jump from _call_check_vital_jump_31
    return


label maybe_pt19_mystery_bear:
    scene expression get_room_bg("PT19")
    mc "Ủa... sao tự nhiên mình lại mò ra tới phía sau dãy Phòng Thí nghiệm tối om này thế nhỉ?"
    menu:
        "Bạn thấy góc tối phía sau dãy phòng hơi lạ..."
        "Lục xem có gì quanh đây không (10 phút)":
            if is_inventory_full():
                $ renpy.notify(__("Túi đồ đang đầy (12/12 ô)! Hãy dùng bớt hoặc vứt bớt đồ trước."))
                mc "Túi đồ của mình đang đầy 12/12 ô rồi, không thể nhét thêm gì nữa! Phải bỏ bớt đồ trước đã."
                return
            $ looted_spots.add("pt19_mystery_bear")
            $ add_time(10, passive_hunger=False)
            show mystery_bear_item at Position(xpos=0.5, xanchor=0.5, ypos=0.42, yanchor=0.5) with dissolve
            mc "Ủa... cái gì nằm lăn lóc trong góc tối thế này? Một con gấu bông cũ kỹ à?"
            mc "Khoan đã, trên đỉnh đầu nó có gắn một chiếc nút bấm nhỏ xíu nữa kìa!"
            menu:
                "Bạn có muốn bấm thử chiếc nút trên đầu con gấu bông không?"
                "Bấm thử nút xem sao":
                    $ play_sfx_safe("mystery")
                    mc "Ớ?! Tự nhiên nó phát ra âm thanh gì lạ thế này?! Giật hết cả mình!"
                    $ stop_sfx_safe(0.1)
                    mc "Thôi... dù hơi kỳ lạ nhưng cứ cất tạm vào túi đồ xem sao."
                    $ give_item("mystery_bear", 1)
                "Thôi khỏi bấm":
                    mc "Chắc để từ từ tính, giữa đêm khuya bấm bừa nhỡ thu hút thứ gì thì chết..."
                    mc "Thôi cứ cất tạm vào túi đồ vậy."
                    $ give_item("mystery_bear", 1)
            hide mystery_bear_item with dissolve
            call check_vital_jump from _call_check_vital_jump_32
        "Thôi khỏi":
            mc "Chỗ này tối om lạnh lẽo quá, chẳng có việc gì ở đây cả."
    return


label handle_room_loot(room_id):
    if room_id == "R54":
        $ play_door_locked()
        mc "Cổng phụ đã bị khóa xích sắt nặng nề từ bên ngoài. Không có đường nào thoát qua đây cả!"
        return

    python:
        _slots_now = _ensure_inv_slots()
        _has_half_w = any(s["id"] == "water" and s["qty"] == 1 for s in _slots_now)
        _has_cs_space = any(s["id"] == "cheat_sheet" and s["qty"] < 5 for s in _slots_now)
        if room_id in ("R36", "R38"):
            _need_slots = 0
        elif room_id in ("R56", "R39"):
            _need_slots = 2
        elif room_id in ("R12", "R24"):
            _need_slots = 1 if _has_cs_space else 2
        elif room_id in ("R51", "R52", "R60"):
            _need_slots = 0 if _has_half_w else 1
        elif room_id in ("R59", "R58", "R37"):
            _need_slots = 0 if _has_cs_space else 1
        elif room_id in ("R16", "R25", "R02", "R10", "R19", "R23"):
            _need_slots = 0 if any(s["id"] == "candy" and s["qty"] < 5 for s in _slots_now) else 1
        else:
            _need_slots = 1

    if _need_slots > 0 and (len(_slots_now) + _need_slots > INV_MAX_SLOTS):
        $ renpy.notify(__("Túi đồ không đủ chỗ trống! Hãy dùng bớt hoặc vứt bớt đồ trước."))
        mc "Túi đồ của mình không đủ chỗ trống (cần [_need_slots] ô) rồi! Phải mở Balo dùng bớt hoặc vứt bớt đồ trước đã."
        return

    $ add_time(5, passive_hunger=False)
    $ looted_spots.add(room_id)

    if room_id == "R55":
        $ give_item("h2so4", 1)
        mc "Trên bàn thí nghiệm Hóa có một lọ hóa chất không nhãn, chất lỏng không màu sánh như dầu... Vài giọt rò rỉ làm mặt gỗ bên dưới sủi bọt cháy đen!"
        $ unlock_lore_note("n12_acid")
    elif room_id == "R36":
        mc "Trên kệ Phòng Kho có một mẩu giấy gấp gọn. Mở ra đọc: \"Nếu bạn đang đọc những dòng này thì bạn đang công nhận rằng tôi rất đẹp trai\"..."
        mc "Trời đất ơi..."
        "Bạn vo cục tờ giấy lại rồi vứt thẳng vào góc phòng."
    elif room_id == "R56":
        $ give_item("mushroom", 2)
        mc "Gần chậu mẫu vật Phòng Thí nghiệm Sinh mọc lên 2 cây nấm phát sáng kỳ quái."
    elif room_id == "R40":
        $ give_item("tea", 1)
        mc "Trên bàn trưng bày Phòng Truyền thống có đặt sẵn 1 ấm trà còn ấm một cách kỳ lạ!"
        if "n07_tea" not in lore_unlocked_notes_set():
            mc "Mùi trà nhài thoang thoảng... quen lạ lùng. Dưới khay còn kẹp một mẩu giấy bút chì."
            $ unlock_lore_note("n07_tea")
        else:
            mc "Mùi trà nhài thoang thoảng... quen lạ lùng."
    elif room_id == "R39":
        $ give_item("water", 2)
        mc "Trong giỏ xe ở Nhà xe Dãy A có 2 chai nước lọc còn nguyên."
        $ unlock_lore_note("n13_bike")
    elif room_id == "R59":
        $ collect_hidden_item("key_exam_5")
        $ give_item("cheat_sheet", 1)
        mc "Dưới gầm tủ Thư viện Dãy trên có một bài kiểm tra cũ chỉ được 5 điểm, nét chữ run rẩy... Kèm theo 1 tờ đề cương sót lại!"
        $ unlock_lore_note("n09_exam5")
        $ unlock_lore_note("n04_rumor", silent=True)
    elif room_id == "R38":
        $ collect_hidden_item("key_sedative")
        mc "Trong ngăn tủ Phòng Bộ môn có một lọ thuốc an thần cũ..."
        $ unlock_lore_note("n10_sedative")
    elif room_id == "R58":
        $ give_item("cheat_sheet", 1)
        mc "Trong ngăn bàn Phòng Thí nghiệm Lý có 1 tờ phao cứu sinh!"
        $ unlock_lore_note("n11_physics")
    elif room_id == "R12":
        $ give_item("cheat_sheet", 1)
        $ give_item("milk", 1)
        mc "Dưới hộc bàn Phòng 12 có kẹp sẵn 1 tờ đề cương tiếng Anh sót lại và 1 hộp sữa tươi còn hạn!"
    elif room_id == "R37":
        $ give_item("cheat_sheet", 1)
        $ unlock_lore_note("n13_bike")
        mc "Khe bàn máy tính Phòng Tin Dãy A có nhét 1 tờ phao cứu sinh!"
    elif room_id == "R24":
        $ give_item("cheat_sheet", 1)
        $ give_item("spoiled_milk", 1)
        mc "Trên bục giảng Phòng 24 có kẹp 1 tờ phao cứu sinh, dưới ngăn bàn còn sót 1 hộp sữa đã ôi thiu..."
    elif room_id == "R53":
        $ give_item("snack", 1)
        mc "Trên hàng ghế đầu Đại Thính Đường có ai đó bỏ quên 1 bì snack còn nguyên vẹn!"
    elif room_id in ("R03", "R13", "R15", "R22"):
        $ give_item("milk", 1)
        mc "Tìm thấy 1 hộp sữa tươi còn hạn trong hộc bàn!"
    elif room_id == "R08":
        $ give_item("spoiled_milk", 1)
        mc "Trong ngăn bàn Phòng 8 có 1 hộp sữa hơi phồng lên... hình như đã ôi thiu mất rồi."
    elif room_id in ("R51", "R52", "R60"):
        $ give_item("half_water", 1)
        mc "Tìm thấy chai nước uống dở ai đó bỏ quên trên bồn rửa."
    elif room_id in ("R16", "R25"):
        $ give_item("candy", 2)
        mc "Tìm được ít kẹo ngọt trong hộc bàn học sinh giúp tỉnh táo!"
    elif room_id in ("R02", "R10", "R19", "R23"):
        python:
            import random
            _candy_amt = random.randint(1, 3)
            give_item("candy", _candy_amt)
        mc "Tìm được [_candy_amt] viên kẹo ngọt trong ngăn bàn học sinh!"
    else:
        mc "Phòng này trống trơn, chẳng tìm thấy vật dụng gì hữu ích."

    call check_vital_jump from _call_check_vital_jump_33
    return
