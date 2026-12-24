## Duty navigation, free-roam loop, overtime & stage transitions

label auto_navigate_to_target(target_place, target_desc):
    $ current_room = "PT14"
    $ sync_location_bgm()
    scene black with dissolve
    "Bạn bước ra khỏi Phòng STEM, men theo hành lang đi tới [target_desc]."
    $ current_room = target_place
    $ sync_location_bgm()
    return


label afternoon_roam_loop(target_minutes):
    while True:
        call check_vital_jump from _call_check_vital_jump_10
        if game_minutes >= 420:
            $ current_room = "R57"
            $ last_place = "PT14"
            $ sync_location_bgm()
            scene expression get_room_bg("R57") with dissolve
            jump midnight_late_penalty
        if game_minutes >= target_minutes:
            $ current_room = "R57"
            $ last_place = "PT14"
            $ sync_location_bgm()
            scene expression get_room_bg("R57") with dissolve
            return

        $ sync_location_bgm()
        scene expression get_room_bg(current_room)
        $ _r_action = renpy.call_screen("room_explore_hub", loc_id=current_room, roam_target=target_minutes)
        $ _r_type, _r_arg = _r_action

        if _r_type == "end_roam":
            $ current_room = "R57"
            $ last_place = "PT14"
            $ sync_location_bgm()
            return
        elif _r_type == "move_place":
            $ add_time(1, passive_hunger=False)
            $ change_hunger(-1, silent=True)
            $ check_hungry_step_sfx()
            $ current_room = _r_arg
        elif _r_type == "enter_room":
            $ play_door_open(_r_arg)
            $ last_place = current_room
            $ current_room = _r_arg
        elif _r_type == "exit_room":
            $ play_door_close(current_room)
            $ current_room = _r_arg
        elif _r_type == "toggle_stem":
            $ stem_view = "R57_2" if stem_view == "R57_1" else "R57_1"
        elif _r_type == "locked_msg":
            $ play_door_locked()
            $ _lname = get_loc_name(_r_arg)
            mc "Cửa [_lname] đang bị khóa chặt."
        elif _r_type == "loot":
            call handle_room_loot(_r_arg) from _call_handle_room_loot
        elif _r_type == "gate":
            mc "Chưa thể ra về lúc này - bạn vẫn còn việc trực nhật và trang trí ở trường chưa xong!"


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
            for _left_task in left_tasks:
                duty_done.add(_left_task)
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


label stage_transition_choice(stage_desc, next_time_str, target_minutes, next_phase=None):
    call check_vital_jump from _call_check_vital_jump_11
    if game_minutes >= 420:
        jump midnight_late_penalty
    if game_minutes >= target_minutes:
        $ advance_to_stage_time(target_minutes, next_phase)
        return

    $ current_room = "R57"
    $ sync_location_bgm()
    scene expression get_room_bg("R57") with dissolve

    $ _intro_prompt = __("Bạn đã hoàn thành {} lúc {{cur}}. Bạn muốn làm gì tiếp theo?").format(__(stage_desc))
    $ _intro_choice = renpy.call_screen(
        "stage_prompt_screen",
        prompt_fmt=_intro_prompt,
        choices=[
            (__("{i}Tự do đến khung giờ tiếp theo{/i}"), "explore"),
            (__("{i}Chuyển sang khung giờ tiếp theo ngay luôn{/i}"), "skip"),
        ],
        target_minutes=target_minutes,
    )
    call check_vital_jump from _call_check_vital_jump_12
    if game_minutes >= 420:
        jump midnight_late_penalty
    if _intro_choice == "skip" or _intro_choice == "time_up" or game_minutes >= target_minutes:
        $ advance_to_stage_time(target_minutes, next_phase)
        return

    while True:
        call check_vital_jump from _call_check_vital_jump_13
        if game_minutes >= 420:
            jump midnight_late_penalty
        if game_minutes >= target_minutes:
            $ _cur_time = format_game_time()
            mc "Đã đến [_cur_time] rồi - làm việc tiếp thôi!"
            $ advance_to_stage_time(target_minutes, next_phase)
            return

        $ current_room = "R57"
        scene expression get_room_bg("R57")
        $ _ft_prompt = __("Thời gian tự do ({{cur}} → {}) - Chọn hoạt động:").format(next_time_str)
        $ _ft_choice = renpy.call_screen(
            "stage_prompt_screen",
            prompt_fmt=_ft_prompt,
            choices=[
                (__("Đi dạo quanh trường"), "roam"),
                (__("Góc giải trí: Đánh đàn ống nhựa (+5 phút)"), "piano"),
                (__("Góc giải trí: Chơi game máy tính (+10~20 phút, giảm Stress nếu điểm cao)"), "dino"),
                (__("Chuyển sang khung giờ tiếp theo ngay luôn ({})").format(next_time_str), "skip"),
            ],
            target_minutes=target_minutes,
        )

        if _ft_choice == "roam":
            call afternoon_roam_loop(target_minutes) from _call_afternoon_roam_loop
        elif _ft_choice == "piano":
            call play_pipe_piano_minigame from _call_play_pipe_piano_minigame
        elif _ft_choice == "dino":
            call play_chrome_dino_minigame from _call_play_chrome_dino_minigame
        elif _ft_choice == "skip":
            $ advance_to_stage_time(target_minutes, next_phase)
            return
