## Hệ thống giải lời nguyền môn học (Đếm ngược theo Stress + Hỗ trợ Phao thi)

init python:
    import random
    import re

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

    def _clean_question_prefix(q_text):
        """Bỏ tiền tố 'Môn X/Y:' hoặc 'Ngữ Văn:' gắn cứng để hiển thị 'Câu i/total:' động."""
        return re.sub(
            r'^(?:Ngữ Văn|Tiếng Anh|Lịch Sử|Toán Học|Vật Lý|Hóa Học|Sinh Học|Địa Lý|Tin Học|KT-PL|Công nghệ(?:\s*-\s*[^:]+)?|Bài nháp STEM)\s*(?:\d+/\d+\s*)?:\s*',
            '',
            q_text,
        )

    def select_quiz_questions(subject_id, sample_size=5):
        """Chọn ngẫu nhiên 5 câu theo tỉ lệ (2 dễ, 2 vừa, 1 khó) và trộn ngẫu nhiên thứ tự."""
        pool = QUIZ_BANK.get(subject_id, [])
        if subject_id == "stem_tutorial" or len(pool) <= sample_size:
            selected = []
            for q in pool:
                q_copy = dict(q)
                q_copy["q"] = _clean_question_prefix(q_copy["q"])
                selected.append(q_copy)
            return selected

        buckets = {"easy": [], "medium": [], "hard": []}
        for idx, q in enumerate(pool):
            lvl = q.get("level", "medium")
            if lvl not in buckets:
                lvl = "medium"
            buckets[lvl].append(idx)

        target_counts = (("easy", 2), ("medium", 2), ("hard", 1))
        chosen_indices = []
        for lvl, need in target_counts:
            avail = buckets[lvl]
            take = min(need, len(avail))
            if take > 0:
                chosen_indices.extend(random.sample(avail, take))

        # Fallback nếu môn nào chưa phân đủ câu theo từng mức độ
        if len(chosen_indices) < sample_size:
            chosen_set = set(chosen_indices)
            remaining = [i for i in range(len(pool)) if i not in chosen_set]
            need_more = min(sample_size - len(chosen_indices), len(remaining))
            if need_more > 0:
                chosen_indices.extend(random.sample(remaining, need_more))

        random.shuffle(chosen_indices)

        selected = []
        for idx in chosen_indices:
            q_copy = dict(pool[idx])
            q_copy["q"] = _clean_question_prefix(q_copy["q"])
            selected.append(q_copy)
        return selected

    def collect_newly_unlocked_subjects(subject_id):
        """Mở khóa các môn tiếp theo từ subject_id và chỉ trả về danh sách môn mới mở thực sự."""
        meta = SUBJECT_META.get(subject_id, {})
        newly_unlocked = []
        for nxt_s in meta.get("unlocks_subjects", []):
            if nxt_s not in store.known_subjects and nxt_s not in store.solved_subjects:
                store.known_subjects.add(nxt_s)
                newly_unlocked.append(nxt_s)
        return newly_unlocked

screen curse_quiz_screen(subject_id, q_index, total_q, q_data, time_left, score, eliminated, hint_shown, wrong_eliminated=()):
    modal True
    zorder 90
    default remaining = time_left
    $ _qp = ux_is_phone_ui()
    $ _q_paper_w = 1520 if _qp else 960
    $ _q_line_w = 1420 if _qp else 868

    if subject_id != "stem_tutorial":
        timer 1.0 repeat True action If(remaining > 1, SetScreenVariable("remaining", remaining - 1), Return(("timeout", None, 0)))

    add Solid("#04070ee6")

    ## Tờ đề thi giấy kiểm tra trắng ngà có đổ bóng (THPT Quốc Học)
    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        background Solid("#02061799")
        xalign 0.5
        yalign 0.5
        padding (6, 6)

        frame:
            background Frame("gui/custom/exam_paper_bg.png", Borders(24, 24, 24, 24))
            xsize _q_paper_w
            yminimum (940 if _qp else 880)
            padding ((48, 24) if _qp else (46, 28))

            vbox:
                spacing (12 if _qp else 12)
                xfill True

                ## Phần đầu đề thi chuẩn trường THPT Quốc Học
                hbox:
                    xfill True
                    vbox:
                        spacing 3
                        text _("TRƯỜNG THPT QUỐC HỌC") font "fonts/Lora-Bold.ttf" size (22 if _qp else 16) color "#475569" bold True
                        text _("ĐỀ KIỂM TRA HỌC KỲ I") font "fonts/Lora-Bold.ttf" size (27 if _qp else 20) color "#1e3a8a" bold True
                        add Solid("#64748b") xsize (310 if _qp else 230) ysize 1
                    vbox:
                        spacing 3
                        xalign 1.0
                        $ sname = SUBJECT_META[subject_id]["name"]
                        text "{}: {}".format(__("MÔN"), __(sname).upper()) font "fonts/Lora-Bold.ttf" size (33 if _qp else 26) color "#991b1b" bold True xalign 1.0 substitute False
                        text "{}: {}   |   {}: 2412".format(__("Thí sinh"), player_name, __("Mã đề")) font FONT_LORA_FALLBACK size (23 if _qp else 17) color "#475569" xalign 1.0 substitute False

                ## Đường kẻ mực đôi dưới tiêu đề
                vbox:
                    spacing 2
                    xfill True
                    add Solid("#1e3a8a") xsize _q_line_w ysize 2
                    add Solid("#94a3b8") xsize _q_line_w ysize 1

                ## Thanh trạng thái đồng hồ, mục tiêu & ô điểm chấm bài
                $ _urgent_time = (subject_id != "stem_tutorial" and remaining <= 30)
                frame:
                    background ("#dc2626" if _urgent_time else "#cbd5e1")
                    padding ((2, 2) if _urgent_time else (0, 0))
                    xfill True
                    frame:
                        background ("#fee2e2" if _urgent_time else "#e6eef7")
                        padding ((20, 12) if _qp else (16, 10))
                        xfill True
                        hbox:
                            xfill True
                            $ _need_score = 2 if subject_id == "stem_tutorial" else 3
                            text "{} {}/{}  ({} {}/{})".format(__("Câu"), q_index + 1, total_q, __("Cần tối thiểu"), _need_score, total_q) font FONT_MONO_BOLD size (23 if _qp else 17) color "#1e3a8a" yalign 0.5 substitute False

                            hbox:
                                spacing 16
                                xalign 1.0
                                yalign 0.5
                                if subject_id == "stem_tutorial":
                                    text _("Bài nháp (Không giới hạn)") font FONT_MONO_BOLD size (23 if _qp else 17) color "#15803d" yalign 0.5
                                else:
                                    $ mm = remaining // 60
                                    $ ss = remaining % 60
                                    $ tcol = "#b91c1c" if _urgent_time else "#0f172a"
                                    text "{}: {:02d}:{:02d}  |  {} {}%".format(__("Còn"), mm, ss, __("Căng thẳng"), stress) font FONT_MONO_BOLD size (23 if _qp else 17) color tcol yalign 0.5 substitute False

                                frame:
                                    background "#991b1b"
                                    padding (2, 2)
                                    yalign 0.5
                                    frame:
                                        background "#fffaf8"
                                        padding (14, 5)
                                        text "{}: {}/{}".format(__("Đúng"), score, total_q) font FONT_MONO_BOLD size (22 if _qp else 16) color "#991b1b" substitute False

                viewport:
                    draggable True
                    mousewheel True
                    scrollbars "vertical"
                    vscrollbar_unscrollable "hide"
                    xfill True
                    ymaximum (610 if _qp else 580)

                    vbox:
                        spacing (14 if _qp else 12)
                        xfill True

                        ## Khung câu hỏi có vạch mực xanh bên trái
                        frame:
                            background "#1e3a8a"
                            padding (6, 0, 0, 0)
                            xfill True
                            frame:
                                background "#fbfdff"
                                padding ((26, 18) if _qp else (22, 16))
                                xfill True
                                yminimum (142 if _qp else 128)
                                text "{} {}: {}".format(__("Câu"), q_index + 1, q_data["q"]) font FONT_LORA_FALLBACK size (36 if _qp else 26) color "#0f172a" line_spacing 5 substitute False

                        if hint_shown:
                            frame:
                                background "#059669"
                                padding (5, 0, 0, 0)
                                xfill True
                                frame:
                                    background "#e4f5ec"
                                    padding ((20, 14) if _qp else (16, 11))
                                    xfill True
                                    text "{}: {}".format(__("Gợi ý từ Phao"), q_data["hint"]) font FONT_LORA_FALLBACK size (27 if _qp else 20) color "#065f46" substitute False

                        ## Các lựa chọn A / B / C / D trên giấy thi
                        vbox:
                            spacing (12 if _qp else 10)
                            xfill True
                            for idx, choice_txt in enumerate(q_data["choices"]):
                                if subject_id == "stem_tutorial" and idx in wrong_eliminated:
                                    continue
                                elif idx in eliminated:
                                    frame:
                                        background "#cbd5e1"
                                        padding (1, 1)
                                        xfill True
                                        frame:
                                            background "#e2e8f0"
                                            padding ((24, 18) if _qp else (20, 15))
                                            xfill True
                                            text "{}  ({})".format(choice_txt, __("Đã bỏ bởi Phao")) font FONT_LORA_FALLBACK size (29 if _qp else 22) color "#64748b" substitute False
                                else:
                                    frame:
                                        background "#cbd5e1"
                                        padding (1, 1)
                                        xfill True
                                        textbutton choice_txt:
                                            substitute False
                                            action Return(("answer", idx, remaining))
                                            padding ((26, 20) if _qp else (20, 15))
                                            yminimum (82 if _qp else 0)
                                            xfill True
                                            idle_background "#f8fbff"
                                            hover_background "#d8e9fc"
                                            hover_sound "audio/sfx/hover.ogg"
                                            activate_sound "audio/sfx/click.ogg"
                                            text_font FONT_LORA_FALLBACK
                                            text_size (32 if _qp else 24)
                                            text_color "#1e293b"
                                            text_hover_color "#1e3a8a"

                add Solid("#cbd5e1") xsize _q_line_w ysize 1

                ## Chân trang: Nút Phao cứu sinh, Rút lui & ghi chú cuối đề
                hbox:
                    spacing 14
                    xfill True
                    if subject_id != "stem_tutorial" and not hint_shown and inventory.get("cheat_sheet", 0) > 0:
                        textbutton "{}: {}".format(__("Dùng Phao - Còn"), inventory.get("cheat_sheet", 0)):
                            substitute False
                            action Return(("cheat", None, remaining))
                            padding ((32, 18) if _qp else (24, 13))
                            yminimum (72 if _qp else 0)
                            idle_background "#15803d"
                            hover_background "#16a34a"
                            hover_sound "audio/sfx/hover.ogg"
                            activate_sound "audio/sfx/click.ogg"
                            text_font FONT_MONO_BOLD
                            text_size (26 if _qp else 19)
                            text_color "#ffffff"
                            text_hover_color "#ffffff"
                    elif not hint_shown:
                        text _("Không có Phao cứu sinh.") font FONT_MONO_FALLBACK size (24 if _qp else 18) color "#64748b" yalign 0.5

                    if subject_id != "stem_tutorial":
                        textbutton _("Rút lui (+10% Căng thẳng)"):
                            action Return(("retreat", None, remaining))
                            xalign 1.0
                            padding ((32, 18) if _qp else (24, 13))
                            yminimum (72 if _qp else 0)
                            idle_background "#e2e8f0"
                            hover_background "#fecaca"
                            hover_sound "audio/sfx/hover.ogg"
                            activate_sound "audio/sfx/click.ogg"
                            text_font FONT_MONO_BOLD
                            text_size (26 if _qp else 19)
                            text_color "#334155"
                            text_hover_color "#991b1b"

                text _("- Hết -  Thí sinh không được dùng tài liệu.") font "fonts/Lora-Italic.ttf" size (22 if _qp else 16) color "#64748b" xalign 0.5


screen curse_quiz_done_screen(subject_id, total_q, time_left):
    modal True
    zorder 90
    $ _qp = ux_is_phone_ui()
    $ _q_paper_w = 1360 if _qp else 960
    $ _q_line_w = 1260 if _qp else 868
    $ _mm, _ss = max(0, time_left) // 60, max(0, time_left) % 60
    $ _done_idle = Frame(Composite((48, 48), (0, 0), Solid("#22c55e", xysize=(48, 48)), (3, 3), Solid("#0d1f18", xysize=(42, 42))), Borders(6, 6, 6, 6))
    $ _done_hover = Frame(Composite((48, 48), (0, 0), Solid("#86efac", xysize=(48, 48)), (3, 3), Solid("#14532d", xysize=(42, 42))), Borders(6, 6, 6, 6))
    key "K_RETURN" action Return(True)
    key "K_SPACE" action Return(True)
    key "K_ESCAPE" action Return(True)
    add Solid("#04070ee6")
    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        background Solid("#02061799")
        xalign (0.34 if _qp else 0.5)
        yalign 0.5
        padding (6, 6)
        frame:
            background Frame("gui/custom/exam_paper_bg.png", Borders(24, 24, 24, 24))
            xsize _q_paper_w
            yminimum (720 if _qp else 640)
            padding ((48, 32) if _qp else (46, 32))
            vbox:
                spacing 16
                xfill True
                hbox:
                    xfill True
                    vbox:
                        spacing 3
                        text _("TRƯỜNG THPT QUỐC HỌC") font "fonts/Lora-Bold.ttf" size (22 if _qp else 16) color "#475569" bold True
                        text _("ĐỀ KIỂM TRA HỌC KỲ I") font "fonts/Lora-Bold.ttf" size (27 if _qp else 20) color "#1e3a8a" bold True
                    vbox:
                        spacing 3
                        xalign 1.0
                        text "{}: {}".format(__("MÔN"), __(SUBJECT_META[subject_id]["name"]).upper()) font "fonts/Lora-Bold.ttf" size (33 if _qp else 26) color "#991b1b" bold True xalign 1.0 substitute False
                        text "{}: {}   |   {}: 2412".format(__("Thí sinh"), player_name, __("Mã đề")) font FONT_LORA_FALLBACK size (23 if _qp else 17) color "#475569" xalign 1.0 substitute False
                add Solid("#1e3a8a") xsize _q_line_w ysize 2
                null height (30 if _qp else 24)
                frame:
                    background "#15803d"
                    padding (6, 0, 0, 0)
                    xfill True
                    frame:
                        background "#e8f7ee"
                        padding (32, 34)
                        xfill True
                        vbox:
                            spacing 12
                            xalign 0.5
                            text _("ĐÃ LÀM XONG BÀI KIỂM TRA") font FONT_DISPLAY_FALLBACK size (38 if _qp else 30) color "#14532d" xalign 0.5
                            text "{} {}/{} {}.".format(__("Bạn đã trả lời xong"), total_q, total_q, __("câu hỏi")) font FONT_LORA_FALLBACK size (29 if _qp else 23) color "#1e293b" xalign 0.5 substitute False
                            if subject_id != "stem_tutorial":
                                text "{}: {:02d}:{:02d}".format(__("Thời gian còn lại"), _mm, _ss) font FONT_MONO_BOLD size (24 if _qp else 19) color "#15803d" xalign 0.5 substitute False
                            text _("Bấm nút \"Xong rồi\" viền xanh bên ngoài tờ đề để nộp bài.") font FONT_LORA_FALLBACK size (26 if _qp else 20) color "#475569" xalign 0.5 text_align 0.5
                null height (36 if _qp else 28)
                add Solid("#cbd5e1") xsize _q_line_w ysize 1
                text _("- Hết -  Thí sinh đã hoàn tất bài làm.") font "fonts/Lora-Italic.ttf" size (22 if _qp else 16) color "#64748b" xalign 0.5
    button:
        xalign (1.0 if _qp else 0.0)
        xoffset (-(ux_safe_inset_x() + 12) if _qp else 1476)
        yalign 0.5
        xsize (230 if _qp else 224)
        ysize (92 if _qp else 78)
        padding (14, 12)
        idle_background _done_idle
        hover_background _done_hover
        hover_sound "audio/sfx/hover.ogg"
        activate_sound "audio/sfx/click.ogg"
        action Return(True)
        hbox:
            spacing 8
            align (0.5, 0.5)
            text "✓" font "DejaVuSans.ttf" size (26 if _qp else 24) color "#86efac" yalign 0.5 substitute False
            text _("Xong rồi") font FONT_MONO_BOLD size (24 if _qp else 22) color "#e2fced" yalign 0.5


label run_curse_quiz(subject_id):
    python:
        import random
        _questions = select_quiz_questions(subject_id, 5)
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
        $ _sys_q1 = __("Bạn chạm vào tờ đề cương bị nguyền rủa của môn {}.").format(__(_subj_name))
        $ _sys_q2 = __("Thời gian làm bài: {} phút.").format(_time_mins)
        sys "[_sys_q1]"
        sys "[_sys_q2]"
        $ play_sfx_loop_safe("clock", channel="sfx_loop")

    while _q_idx < _total_q and not _aborted and not _timed_out:
        python:
            _cur_q = _questions[_q_idx]
            _elim = set()
            _wrong_elim = set()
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
                wrong_eliminated=_wrong_elim,
            )
            $ _act, _val, _q_time = _res if (isinstance(_res, tuple) and len(_res) == 3) else ("retreat", None, _q_time)

            if _act == "cheat":
                python:
                    if inventory.get("cheat_sheet", 0) > 0:
                        consume_item("cheat_sheet", 1)
                        wrong_pool = [i for i in range(len(_cur_q["choices"])) if i != _cur_q["ans"] and i not in _wrong_elim]
                        _elim = set(random.sample(wrong_pool, min(2, len(wrong_pool))))
                        _hint_shown = True
            elif _act == "retreat":
                $ _aborted = True
            elif _act == "timeout":
                $ play_sfx_safe("solve_wrong")
                $ _timed_out = True
            elif _act == "answer":
                if _val == _cur_q["ans"]:
                    $ play_sfx_safe("solve_correct")
                    $ _score += 1
                    $ renpy.notify(__("Chính xác!"))
                    $ _question_done = True
                    $ _q_idx += 1
                elif subject_id == "stem_tutorial":
                    $ play_sfx_safe("solve_wrong")
                    $ _wrong_elim.add(_val)
                    $ renpy.notify(__("Chưa đúng, hãy chọn lại đáp án khác!"))
                else:
                    $ play_sfx_safe("solve_wrong")
                    $ change_stress(5)
                    $ _question_done = True
                    $ _q_idx += 1

    $ stop_sfx_safe(0.15, channel="sfx_loop")

    if not _aborted and not _timed_out and _q_idx >= _total_q:
        $ renpy.call_screen("curse_quiz_done_screen", subject_id=subject_id, total_q=_total_q, time_left=_q_time)

    if _aborted:
        $ change_stress(10)
        mc "Khoan đã... đầu óc mình rối quá. Mình cần chuẩn bị thêm rồi quay lại giải môn này sau."
        call check_vital_jump from _call_check_vital_jump_abort
        return

    if _timed_out:
        $ _time_spent, _hunger_cost = (10, 0) if subject_id == "stem_tutorial" else calc_quiz_ingame_cost(_total_q_time, 0)
        $ change_stress(25)
        if _hunger_cost != 0:
            $ change_hunger(_hunger_cost)
        $ add_time(_time_spent, passive_hunger=False)
        if not ui_effective_reduce_motion(persistent.reduce_motion):
            show layer master at stress_shake_heavy
        mc "Hết giờ rồi! Xấp đề cương bùng lên luồng khí lạnh khiến tim mình đập thình thịch... (+[_time_spent] phút, [_hunger_cost]%% Hunger)"
        call check_vital_jump from _call_check_vital_jump
        return

    $ _pass_need = 2 if subject_id == "stem_tutorial" else 3
    if _score >= _pass_need:
        python:
            solved_subjects.add(subject_id)
            _meta = SUBJECT_META[subject_id]
            for rm in _meta.get("unlocks_rooms", []):
                unlocked_rooms.add(rm)
            _newly_unlocked = collect_newly_unlocked_subjects(subject_id)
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
            _cost_note = "+{} {}{}".format(_time_spent, __("phút"), ", {}% Hunger".format(_hunger_cost) if _hunger_cost != 0 else "")
            _unlocked_names = ", ".join(__(SUBJECT_META[s]["name"]) for s in _newly_unlocked)
            _digit_char = _meta.get("digit_char")
            _code_str = "[{}][{}][{}][{}]".format(gate_digits[0], gate_digits[1], gate_digits[2], gate_digits[3])

        mc "Thành công rồi! Đạt [_score]/[_total_q] câu - phong ấn môn [_subj_name] đã vỡ tan! ([_cost_note])"
        if _digit_char:
            $ _sys_d = __("Nhận được chữ số mật mã Cổng Chính: số {}! Mã hiện tại: {}").format(_digit_char, _code_str)
            sys "[_sys_d]"
        if _unlocked_names:
            $ _sys_u = __("Trên bản đồ đã xuất hiện dấu (!) mới: {}").format(_unlocked_names)
            sys "[_sys_u]"
        if gate_unlocked and subject_id == "toan":
            $ _sys_g = __("Đã có đủ 4 chữ số! Cổng Chính sẵn sàng mở khóa!")
            sys "[_sys_g]"
        call check_vital_jump from _call_check_vital_jump_1
    else:
        python:
            _time_spent, _hunger_cost = (10, 0) if subject_id == "stem_tutorial" else calc_quiz_ingame_cost(_total_q_time, _q_time)
            change_stress(15)
            if _hunger_cost != 0:
                change_hunger(_hunger_cost)
            add_time(_time_spent, passive_hunger=False)
            _cost_note = "+{} {}{}".format(_time_spent, __("phút"), ", {}% Hunger".format(_hunger_cost) if _hunger_cost != 0 else "")
        mc "Chỉ đúng [_score]/[_total_q] câu... Lời nguyền vẫn chưa bị phá vỡ. Mình cần tập trung hơn hoặc tìm thêm Phao thi! ([_cost_note])"
        call check_vital_jump from _call_check_vital_jump_2

    return
