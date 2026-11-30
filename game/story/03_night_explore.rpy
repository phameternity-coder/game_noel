## Phần 3: Khám phá ngôi trường kinh dị, giải 12 lời nguyền & đối đầu "Ai đó" (00h00 - 06h45)

label night_explore_start:
    $ current_room = "R01"
    $ known_subjects.add("stem_tutorial")
    scene expression get_room_bg("R01") with dissolve

    mc "Điện thoại của mình... nó tự chuyển thành bản đồ trường Quốc Học! Các phòng học đều bị bôi đen hết rồi."
    mc "Trên bàn STEM có một tờ đề cương nháp phát sáng mờ ảo kìa."
    mc "Không biết sao nhưng trực giác mách bảo mình phải giải nó!"

    call run_curse_quiz("stem_tutorial")
    mc "Hiểu rồi, mình cần phải giải những môn học kiêm lời nguyền để có thể thoát khỏi nơi này!!!"

label night_explore_loop:
    call check_vital_jump

    if game_minutes >= 825:
        if current_room == "R23" and gate_unlocked:
            jump ending_late
        else:
            jump ending_bad

    scene expression get_room_bg(current_room)
    $ _action = renpy.call_screen("room_explore_hub", room_id=current_room)
    $ _act_type, _act_arg = _action

    if _act_type == "move":
        $ add_time(2, passive_hunger=False)
        $ change_hunger(-1, silent=True)
        $ current_room = _act_arg
        call check_vital_jump
        call maybe_ghost_encounter

    elif _act_type == "open_map":
        $ _map_res = renpy.call_screen("phone_map_screen", allow_travel=True)
        if isinstance(_map_res, tuple) and _map_res[0] == "travel":
            python:
                _dest = _map_res[1]
                _hops = bfs_distance(current_room, _dest)
                _t_cost = min(10, max(2, _hops * 2))
                _h_cost = min(5, max(1, _hops))
                add_time(_t_cost, passive_hunger=False)
                change_hunger(-_h_cost, silent=True)
                current_room = _dest
            call check_vital_jump
            call maybe_ghost_encounter

    elif _act_type == "curse":
        call run_curse_quiz(_act_arg)

    elif _act_type == "loot":
        call handle_room_loot(_act_arg)

    elif _act_type == "gate":
        $ _gate_ok = renpy.call_screen("gate_keypad_screen")
        if _gate_ok:
            if game_minutes >= 825:
                jump ending_late
            if can_trigger_hidden_ending():
                scene expression get_room_bg("R23") with dissolve
                mc "Cánh cổng trường từ từ hé mở... Ánh đèn đường ngoài kia đã gần lắm rồi."
                mc "Nhưng khoan đã... Trong túi mình có cả 3 món kỷ vật của người học sinh năm xưa, và hình bóng phản chiếu trên ngôi sao lúc nãy vẫn ám ảnh tâm trí mình..."
                menu:
                    "Bạn sẽ bước ra ngoài, hay quay ngược vào bóng tối?"
                    "Bước qua Cổng Chính trốn thoát ngay!":
                        if count_electives_solved() >= 4:
                            jump ending_true
                        else:
                            jump ending_survival
                    "[[Quay lại] — Bước ngược lên Tầng 2 Dãy Phòng Bộ Môn...":
                        jump ending_hidden
            else:
                if count_electives_solved() >= 4:
                    jump ending_true
                else:
                    jump ending_survival

    jump night_explore_loop


label maybe_ghost_encounter:
    python:
        import random
        _should_appear = (
            current_room in ("R02", "R06", "R08", "R12", "R16", "R17")
            and ghost_encounters < 4
            and random.random() < 0.28
        )

    if _should_appear:
        $ ghost_encounters += 1
        $ play_sfx_safe("footsteps")
        scene expression get_room_bg(current_room)
        show ghost crying at center, ghost_fade
        ai_do "...Cạch... cạch... Đã đến giờ kiểm tra rồi... Sao cậu vẫn còn lang thang..."
        menu:
            "Một bóng người mờ ảo ôm xấp đề cương đang tiến lại gần hành lang!"
            "Nín thở nép vào góc tối chờ đi qua (+5 phút, +10%% Stress)":
                $ add_time(5, passive_hunger=False)
                $ change_stress(10)
            "Chạy thục mạng qua hành lang (+2 phút, -5%% Hunger, +15%% Stress)":
                $ add_time(2, passive_hunger=False)
                $ change_hunger(-5)
                $ change_stress(15)
        hide ghost crying with dissolve
        call check_vital_jump
    return


label handle_room_loot(room_id):
    $ add_time(5, passive_hunger=False)
    $ looted_spots.add(room_id)

    if room_id == "R07":
        $ collect_hidden_item("key_exam_5")
        $ give_item("cheat_sheet", 1)
        mc "Dưới gầm tủ thư viện có một bài kiểm tra cũ chỉ được 5 điểm, nét chữ run rẩy... Kèm theo một tờ đề cương sót lại!"
    elif room_id == "R10":
        $ collect_hidden_item("key_sedative")
        $ give_item("half_water", 1)
        mc "Trong góc kho tối dưới cầu thang Dãy A có một lọ thuốc an thần cũ và chai nước uống dở ai đó bỏ quên..."
    elif room_id == "R22":
        if "key_id_card" not in found_hidden_items:
            $ collect_hidden_item("key_id_card")
            mc "Trong góc thùng rác có chiếc thẻ học sinh bị gạch tên từ nhiều năm trước..."
        $ give_item("mushroom", 1)
        mc "Gần bụi cây cạnh thùng rác mọc lên một cây nấm phát sáng kỳ quái."
    elif room_id == "R09":
        $ give_item("half_water", 2)
        mc "Tìm thấy chai nước đã uống của ai đó bỏ quên trên bồn rửa."
    elif room_id == "R03":
        $ give_item("milk", 1)
        mc "Trong ngăn bàn thí nghiệm Lý có 1 hộp sữa tươi còn hạn."
    elif room_id == "R04":
        $ give_item("cheat_sheet", 1)
        mc "Trong tủ thực hành Hóa có kẹp một tờ đề cương ôn thi sót lại!"
    elif room_id == "R05":
        $ give_item("spoiled_milk", 1)
        mc "Trên bàn phòng Sinh có 1 hộp sữa nhìn hơi phồng lên... hình như đã ôi thiu mất rồi."
    elif room_id == "R11":
        $ give_item("cheat_sheet", 1)
        mc "Gần giỏ xe ở Nhà xe Dãy A có ai đánh rơi 1 tờ phao thi!"
    elif room_id == "R13":
        $ give_item("milk", 1)
        $ give_item("candy", 1)
        mc "Tìm được 1 hộp sữa tươi và viên kẹo ngọt trong hộc bàn Phòng 12."
    elif room_id == "R14":
        $ give_item("candy", 2)
        mc "Tìm được ít kẹo ngọt trong hộc bàn Phòng 13."
    elif room_id == "R15":
        $ give_item("cheat_sheet", 1)
        mc "Khe bàn máy tính ở Phòng Vi Tính có nhét 1 tờ phao cứu sinh!"
    elif room_id == "R18":
        $ give_item("cheat_sheet", 1)
        mc "Sau tủ kỷ vật Phòng Truyền Thống có giấu 1 tờ đề cương ghi chú rất kỹ!"
    elif room_id == "R19":
        $ give_item("milk", 1)
        mc "Trên bục giảng Phòng 24 có 1 hộp sữa tươi ai đó để quên."
    elif room_id == "R20":
        $ give_item("tea", 1)
        mc "Trên bàn hậu trường Hội Trường B có đặt sẵn 1 bình trà ấm kỳ lạ!"
    elif room_id == "R21":
        $ give_item("candy", 2)
        mc "Dưới hàng ghế Đại Thính Đường có vài viên kẹo ngọt giúp tỉnh táo."
    else:
        $ give_item("half_water", 1)
        mc "Nhặt được chút nước uống dự phòng."

    call check_vital_jump
    return
