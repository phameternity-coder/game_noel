## Hệ thống giải lời nguyền môn học (Đếm ngược theo Stress + Hỗ trợ Phao thi)

init python:
    def calc_quiz_ingame_cost(total_seconds, remaining_seconds):
        """Quy đổi % thời gian thực đã trôi qua sang (phút trong game, hunger giảm)."""
        if total_seconds <= 0:
            return 45, -20
        elapsed_pct = max(0.0, min(1.0, (total_seconds - remaining_seconds) / float(total_seconds))) * 100.0
        if elapsed_pct <= 5.0:
            return 10, 0
        if elapsed_pct <= 10.0:
            return 20, -5
        if elapsed_pct <= 50.0:
            return 30, -10
        return 45, -20

screen curse_quiz_screen(subject_id, q_index, total_q, q_data, time_left, score, eliminated, hint_shown):
    modal True
    zorder 90
    default remaining = time_left

    if subject_id != "stem_tutorial":
        timer 1.0 repeat True action If(remaining > 1, SetScreenVariable("remaining", remaining - 1), Return(("timeout", None, 0)))

    add Solid("#050811e6")

    ## Tờ đề thi giấy trắng (thu gọn chiều ngang, kéo dài chiều cao như khổ A4)
    frame:
        background "#cbd5e1"
        xalign 0.5
        yalign 0.5
        xsize 880
        ysize 920
        padding (4, 4)

        frame:
            background "#faf8f3"
            xfill True
            yfill True
            padding (46, 38)

            vbox:
                spacing 16
                xfill True

                hbox:
                    xfill True
                    $ sname = SUBJECT_META[subject_id]["name"]
                    text "MÔN THI: {}".format(sname.upper()) font "fonts/Lora-Bold.ttf" size 30 color "#991b1b" bold True substitute False
                    if subject_id == "stem_tutorial":
                        text "Bài nháp" size 22 color "#15803d" bold True xalign 1.0 yalign 0.5 substitute False
                    else:
                        $ mm = remaining // 60
                        $ ss = remaining % 60
                        $ tcol = "#dc2626" if remaining <= 30 else "#1e293b"
                        text "{:02d}:{:02d}  (Stress {}%)".format(mm, ss, stress) size 24 color tcol bold True xalign 1.0 yalign 0.5 substitute False

                add Solid("#cbd5e1") xsize 780 ysize 2

                hbox:
                    xfill True
                    text "Câu {}/{}".format(q_index + 1, total_q) size 22 color "#1e3a8a" bold True substitute False
                    text "Đúng: {}/{}".format(score, total_q) size 20 color "#475569" xalign 1.0 yalign 0.5 substitute False

                frame:
                    background "#f1f5f9"
                    padding (22, 20)
                    xfill True
                    yminimum 140
                    text q_data["q"] font "fonts/Lora-Regular.ttf" size 28 color "#0f172a" substitute False

                if hint_shown:
                    frame:
                        background "#ecfdf5"
                        padding (16, 12)
                        xfill True
                        text "Gợi ý từ Phao: {}".format(q_data["hint"]) size 20 color "#065f46" substitute False

                vbox:
                    spacing 12
                    xfill True
                    for idx, choice_txt in enumerate(q_data["choices"]):
                        if idx in eliminated:
                            frame:
                                background "#e2e8f0"
                                padding (20, 14)
                                xfill True
                                text "{} (Đã loại bởi Phao)".format(choice_txt) size 20 color "#94a3b8" substitute False
                        else:
                            textbutton choice_txt:
                                action Return(("answer", idx, remaining))
                                padding (20, 14)
                                xfill True
                                idle_background "#f1f5f9"
                                hover_background "#dbeafe"
                                text_size 24
                                text_color "#1e293b"
                                text_hover_color "#1d4ed8"

                null height 6

                hbox:
                    spacing 14
                    xfill True
                    yalign 1.0
                    if not hint_shown and inventory.get("cheat_sheet", 0) > 0:
                        textbutton "Dùng Phao (Còn: {})".format(inventory.get("cheat_sheet", 0)):
                            action Return(("cheat", None, remaining))
                            padding (18, 12)
                            idle_background "#15803d"
                            hover_background "#16a34a"
                            text_size 20
                            text_color "#ffffff"
                            text_hover_color "#ffffff"
                    elif not hint_shown:
                        text "Không có Phao cứu sinh." size 19 color "#94a3b8" yalign 0.5 substitute False

                    textbutton "Rút lui (+10% Stress)":
                        action Return(("retreat", None, remaining))
                        xalign 1.0
                        padding (18, 12)
                        idle_background "#e2e8f0"
                        hover_background "#fecaca"
                        text_size 20
                        text_color "#334155"
                        text_hover_color "#991b1b"


label run_curse_quiz(subject_id):
    python:
        import random
        _questions = QUIZ_BANK.get(subject_id, [])
        _total_q = len(_questions)
        _q_time = 9999 if subject_id == "stem_tutorial" else get_quiz_realtime_seconds()
        _total_q_time = _q_time
        _score = 0
        _aborted = False
        _timed_out = False
        _q_idx = 0
        _subj_name = SUBJECT_META[subject_id]["name"]
        _time_mins = _q_time // 60

    if subject_id != "stem_tutorial":
        sys "Bạn chạm vào tờ đề cương bị nguyền rủa của môn [_subj_name]."
        sys "Thời gian thực hiện bài kiểm tra: [_time_mins] phút (tốc độ tùy theo Stress hiện tại: [stress]%%)."

    while _q_idx < _total_q and not _aborted and not _timed_out:
        python:
            _cur_q = _questions[_q_idx]
            _elim = set()
            _hint_shown = False
            _question_done = False

        while not _question_done and not _aborted and not _timed_out:
            $ _res = renpy.call_screen(
                "curse_quiz_screen",
                subject_id=subject_id,
                q_index=_q_idx,
                total_q=_total_q,
                q_data=_cur_q,
                time_left=_q_time,
                score=_score,
                eliminated=_elim,
                hint_shown=_hint_shown,
            )
            $ _act, _val, _q_time = _res

            if _act == "cheat":
                python:
                    if inventory.get("cheat_sheet", 0) > 0:
                        inventory["cheat_sheet"] -= 1
                        if inventory["cheat_sheet"] <= 0:
                            del inventory["cheat_sheet"]
                        wrong_pool = [i for i in range(len(_cur_q["choices"])) if i != _cur_q["ans"]]
                        _elim = set(random.sample(wrong_pool, min(2, len(wrong_pool))))
                        _hint_shown = True
            elif _act == "retreat":
                $ _aborted = True
            elif _act == "timeout":
                $ _timed_out = True
            elif _act == "answer":
                if _val == _cur_q["ans"]:
                    $ _score += 1
                    $ renpy.notify("Chính xác!")
                else:
                    $ change_stress(5)
                $ _question_done = True
                $ _q_idx += 1

    if _aborted:
        $ change_stress(10)
        mc "Khoan đã... đầu óc mình rối quá. Mình cần chuẩn bị thêm rồi quay lại giải môn này sau."
        return

    if _timed_out:
        $ _time_spent, _hunger_cost = (10, 0) if subject_id == "stem_tutorial" else calc_quiz_ingame_cost(_total_q_time, 0)
        $ change_stress(25)
        if _hunger_cost != 0:
            $ change_hunger(_hunger_cost)
        $ add_time(_time_spent, passive_hunger=False)
        if not persistent.reduce_motion:
            show layer master at stress_shake_heavy
        mc "Hết giờ rồi! Xấp đề cương bùng lên luồng khí lạnh khiến tim mình đập thình thịch... (+[_time_spent] phút, [_hunger_cost]%% Hunger)"
        call check_vital_jump
        return

    $ _pass_need = 2 if subject_id == "stem_tutorial" else 3
    if _score >= _pass_need:
        python:
            solved_subjects.add(subject_id)
            _meta = SUBJECT_META[subject_id]
            for rm in _meta.get("unlocks_rooms", []):
                unlocked_rooms.add(rm)
            for nxt_s in _meta.get("unlocks_subjects", []):
                known_subjects.add(nxt_s)
            if _meta.get("digit_idx") is not None:
                gate_digits[_meta["digit_idx"]] = _meta["digit_char"]
            if all(s in solved_subjects for s in MANDATORY_SUBJECTS):
                gate_unlocked = True
            if all(s in solved_subjects for s in MANDATORY_SUBJECTS) and all(s in solved_subjects for s in ELECTIVE_SUBJECTS):
                unlock_achievement("scholar")
            _time_spent, _hunger_cost = (10, 0) if subject_id == "stem_tutorial" else calc_quiz_ingame_cost(_total_q_time, _q_time)
            if _hunger_cost != 0:
                change_hunger(_hunger_cost)
            add_time(_time_spent, passive_hunger=False)
            _cost_note = "+{} phút{}".format(_time_spent, ", {}% Hunger".format(_hunger_cost) if _hunger_cost != 0 else "")
            _unlocked_names = ", ".join(SUBJECT_META[s]["name"] for s in _meta.get("unlocks_subjects", []))
            _digit_char = _meta.get("digit_char")
            _code_str = "[{}][{}][{}][{}]".format(gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3])

        mc "Thành công rồi! Đạt [_score]/[_total_q] câu — phong ấn môn [_subj_name] đã vỡ tan! ([_cost_note])"
        if _digit_char:
            sys "Nhận được chữ số mật mã cổng chính: số [_digit_char]! Mã hiện tại: [_code_str]"
        if _unlocked_names:
            sys "Trên bản đồ điện thoại xuất hiện dấu (!) mới: [_unlocked_names]."
        if gate_unlocked and subject_id == "toan":
            sys "Bạn đã thu thập đủ 4 chữ số! Cổng Chính (PGATE) đã sẵn sàng để nhập mã thoát!"
        call check_vital_jump
    else:
        python:
            _time_spent, _hunger_cost = (10, 0) if subject_id == "stem_tutorial" else calc_quiz_ingame_cost(_total_q_time, _q_time)
            change_stress(15)
            if _hunger_cost != 0:
                change_hunger(_hunger_cost)
            add_time(_time_spent, passive_hunger=False)
            _cost_note = "+{} phút{}".format(_time_spent, ", {}% Hunger".format(_hunger_cost) if _hunger_cost != 0 else "")
        mc "Chỉ đúng [_score]/[_total_q] câu... Lời nguyền vẫn chưa bị phá vỡ. Mình cần tập trung hơn hoặc tìm thêm Phao thi! ([_cost_note])"
        call check_vital_jump

    return
