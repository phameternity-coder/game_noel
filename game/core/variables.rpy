## Trạng thái trò chơi, vật phẩm, thành tựu và hàm tính toán sinh tồn

default player_name = "A"
default stress = 0
default hunger = 100
default game_minutes = 0
default phase = "morning"
default hud_visible = False
default current_room = "R57"
default last_place = "PT14"
default stem_view = "R57_1"
default gate_code_entered = False
default ghost_cooldown = 0
default epilogue_calm_text = False
default ai_do_name = "?̴̢̬̫̩͈͍̭͇̜͙̭̗̈͂͌̀͜͝?̷̱̯̝̪̼͎̜̫̪̏̽̾́̆͆̊͋̑̕?̷̛̱̹̹͎̠̻̦̬̊̆̿̍͆̀͘͝"
default morning_choice = 0
default cleaned_star = False
default slept_before_midnight = False
default unfinished_duty_penalty = False
default warned_630 = False
default pending_ending = None
default tree_decorated = False
default blamed_friend = False
default used_far_trash_bin = False
default exam_missed = False
default hunger_carry = 0.0
default stress_carry = 0.0

default inventory = {}
default found_hidden_items = set()
default looted_spots = set()
default solved_subjects = set()
default known_subjects = set()
default unlocked_rooms = set()
default gate_digits = [" ", " ", " ", " "]
default gate_unlocked = False
default duty_done = set()
default ghost_encounters = 0

default persistent.achievements = set()
default persistent.reduce_motion = False
default persistent.dino_high_score = 0

init -1 python:
    import random
    # Hàm tính tự tụt hunger/stress, lấy từ thư mục logic
    from logic.advance_time import passive_delta

    MANDATORY_SUBJECTS = ["van", "anh", "su", "toan"]
    ELECTIVE_SUBJECTS = ["ly", "hoa", "sinh", "dia", "tin", "ktpl", "cn_cn", "cn_nn"]

    ITEM_DEFS = {
        "water": {
            "name": "Chai nước lọc",
            "desc": "Uống 1 ngụm: -15% Stress (0 phút)",
            "time": 0,
            "stress": -15,
            "hunger": 0,
            "consumable": True,
        },
        "snack": {
            "name": "Bì snack",
            "desc": "Ăn 1 phần: +10% Hunger (5 phút)",
            "time": 5,
            "stress": 0,
            "hunger": 10,
            "consumable": True,
        },
        "bread": {
            "name": "Ổ bánh mì",
            "desc": "Ăn 1 miếng: +20% Hunger (10 phút)",
            "time": 10,
            "stress": 0,
            "hunger": 20,
            "consumable": True,
        },
        "candy": {
            "name": "Viên kẹo",
            "desc": "Ăn 1 viên: -5% Stress, +5% Hunger (0 phút)",
            "time": 0,
            "stress": -5,
            "hunger": 5,
            "consumable": True,
        },
        "half_water": {
            "name": "Nước uống dở",
            "desc": "Uống tạm: -10% Stress (0 phút)",
            "time": 0,
            "stress": -10,
            "hunger": 0,
            "consumable": True,
        },
        "tea": {
            "name": "Bình trà ấm",
            "desc": "Nhâm nhi 1 chén: -20% Stress, -5% Hunger (5 phút)",
            "time": 5,
            "stress": -20,
            "hunger": -5,
            "consumable": True,
        },
        "milk": {
            "name": "Hộp sữa tươi",
            "desc": "Uống nhanh: -10% Stress, +10% Hunger (0 phút)",
            "time": 0,
            "stress": -10,
            "hunger": 10,
            "consumable": True,
        },
        "spoiled_milk": {
            "name": "Hộp sữa ôi thiu",
            "desc": "Sữa hết hạn uống vào bị đau bụng: -30% Hunger, +15% Stress (0 phút)",
            "time": 0,
            "stress": 15,
            "hunger": -30,
            "consumable": True,
        },
        "mushroom": {
            "name": "Nấm lạ phát sáng",
            "desc": "Hên xui cực mạnh: -50%..+50% Stress, -10%..+10% Hunger (0 phút)",
            "time": 0,
            "stress": 0,
            "hunger": 0,
            "consumable": True,
            "random_effect": True,
        },
        "cheat_sheet": {
            "name": "Phao cứu sinh / Đề cương sót",
            "desc": "Tài liệu ôn tập viết tay nhỏ xíu. Dùng trong lúc giải lời nguyền môn học để loại 2 đáp án sai và xem gợi ý.",
            "time": 0,
            "stress": 0,
            "hunger": 0,
            "consumable": False,
            "show_in_inventory": True,
        },
        "h2so4": {
            "name": "Lọ hóa chất mất nhãn",
            "desc": "Dung dịch lạ không màu, sánh như dầu và nặng hơn nước. Vài giọt rò rỉ ra ngoài đã làm mặt gỗ bên dưới sủi bọt và cháy đen thành than.",
            "time": 0,
            "stress": 100,
            "hunger": -100,
            "consumable": True,
            "ending": "h2so4",
        },
    }

    HIDDEN_ITEM_LABELS = {
        "key_id_card": "Thẻ học sinh bị gạch tên",
        "key_exam_5": "Bài kiểm tra 5 điểm",
        "key_sedative": "Lọ thuốc an thần cũ",
    }

    ACHIEVEMENTS = {
        "true_end": (
            "Học sinh xuất sắc",
            "Thoát khỏi trường trước giờ thi, sau khi đã chinh phục cả những môn bắt buộc lẫn phần lớn các môn khác.",
            "Đạt True Ending (4 môn chính + ít nhất 4 môn phụ, thoát trước 06:45).",
        ),
        "survival_end": (
            "Học sinh khá",
            "Chỉ cần giải được 4 mật mã để mở cổng trước bình minh — dù vẫn còn vài môn bạn đành bỏ ngỏ.",
            "Đạt Survival Ending (4 môn chính, thoát trước 06:45).",
        ),
        "bad_end": (
            "Học sinh lưu ban",
            "Chần chừ quá mốc 06:45 sáng khi vẫn còn mắc kẹt trong trường...",
            "Đạt Bad Ending (không thoát kịp trước 06:45).",
        ),
        "stress_end": (
            "Thư giãn nào",
            "Căng thẳng dồn nén đến mức không thể chịu nổi thêm nữa.",
            "Đạt Stress Ending (Stress đạt 100%).",
        ),
        "hunger_end": (
            "Đói quá",
            "Chạy đua suốt đêm mà quên lót dạ cho cái bụng đang cồn cào.",
            "Đạt Hunger Ending (Hunger tụt về 0%).",
        ),
        "hidden_end": (
            "Vòng lặp đêm Giáng sinh",
            "Chiếc gương bụi trên đỉnh cây thông, 3 kỷ vật bị bỏ quên và tâm trí bất ổn có thể mở ra một ngã rẽ khác ngay trước cánh cổng...",
            "Mở khóa và hoàn thành Hidden Ending — quay lưng với lối thoát để trở thành người gác đêm mới.",
        ),
        "h2so4_end": (
            "Đừng nhờn với hoá chất mất nhãn",
            "Trong phòng thí nghiệm Hóa có một lọ chất lỏng không màu, sánh như dầu... Đừng dại mà thử xem nó có vị gì.",
            "Đạt H2SO4 Ending (uống nhầm lọ H2SO4 mất nhãn trong Phòng thí nghiệm Hóa).",
        ),
        "scholar": (
            "Bác học tương lai",
            "Không để sót bất kỳ lời nguyền môn học nào trong toàn bộ ngôi trường.",
            "Phá giải thành công toàn bộ 12/12 lời nguyền môn học.",
        ),
        "speedrunner": (
            "Speedrunner",
            "Thoát ra giữa đêm khuya vắng lặng trước 02:00 sáng.",
            "Thoát khỏi trường trước 02:00 sáng.",
        ),
    }

    def reset_game_state():
        store.stress = 0
        store.hunger = 100
        store.game_minutes = 0
        store.phase = "morning"
        store.hud_visible = False
        store.current_room = "R57"
        store.last_place = "PT14"
        store.stem_view = "R57_1"
        store.gate_code_entered = False
        store.ghost_cooldown = 0
        store.epilogue_calm_text = False
        store.ai_do_name = "?̴̢̬̫̩͈͍̭͇̜͙̭̗̈͂͌̀͜͝?̷̱̯̝̪̼͎̜̫̪̏̽̾́̆͆̊͋̑̕?̷̛̱̹̹͎̠̻̦̬̊̆̿̍͆̀͘͝"
        store.morning_choice = 0
        store.cleaned_star = False
        store.slept_before_midnight = False
        store.unfinished_duty_penalty = False
        store.warned_630 = False
        store.pending_ending = None
        store.tree_decorated = False
        store.blamed_friend = False
        store.used_far_trash_bin = False
        store.exam_missed = False
        store.inventory = {}
        store.found_hidden_items = set()
        store.looted_spots = set()
        store.solved_subjects = set()
        store.known_subjects = set()
        store.unlocked_rooms = {"R36", "R51", "R52", "R54", "R57", "R60"}
        store.gate_digits = [" ", " ", " ", " "]
        store.gate_unlocked = False
        store.duty_done = set()
        store.ghost_encounters = 0
        store.hunger_carry = 0.0
        store.stress_carry = 0.0

    def init_afternoon_supplies():
        store.inventory = {
            "water": 5,
            "snack": 2,
            "bread": 4,
            "cheat_sheet": 1,
        }
        if store.morning_choice != 3:
            store.inventory["candy"] = 5

    def format_game_time():
        total = (17 * 60 + int(store.game_minutes)) % (24 * 60)
        return "{:02d}:{:02d}".format(total // 60, total % 60)

    def get_phase_label():
        return {
            "morning": "Buổi sáng",
            "afternoon": "Chiều tối",
            "night": "Tối",
            "horror": "Đêm khuya",
        }.get(store.phase, "Không rõ")

    def get_quiz_realtime_seconds():
        if store.stress < 25:
            return 300
        if store.stress < 50:
            return 180
        if store.stress < 75:
            return 120
        return 60

    def unlock_achievement(ach_id):
        if ach_id not in ACHIEVEMENTS:
            return
        if ach_id not in persistent.achievements:
            persistent.achievements.add(ach_id)
            title = ACHIEVEMENTS[ach_id][0]
            renpy.notify("Thành tựu mới: {}".format(title))

    def change_stress(delta, silent=False):
        store.stress = max(0, min(100, int(store.stress) + int(delta)))
        if not silent and delta != 0:
            sign = "+" if delta > 0 else ""
            renpy.notify("Stress {}{}% (Hiện tại: {}%)".format(sign, delta, store.stress))
        if store.stress >= 100 and store.pending_ending is None:
            store.pending_ending = "stress"

    def change_hunger(delta, silent=False):
        store.hunger = max(0, min(100, int(store.hunger) + int(delta)))
        if not silent and delta != 0:
            sign = "+" if delta > 0 else ""
            renpy.notify("Hunger {}{}% (Hiện tại: {}%)".format(sign, delta, store.hunger))
        if store.hunger <= 0 and store.pending_ending is None:
            store.pending_ending = "hunger"

    def add_time(minutes, passive_hunger=False):
        mins = int(minutes)
        if mins <= 0:
            return
        old_m = store.game_minutes
        store.game_minutes += mins

        # --- Chuyển pha theo mốc thời gian ---
        # Chiều -> Tối lúc 18:30 (90 phút)
        if store.phase == "afternoon" and store.game_minutes >= 90:
            store.phase = "night"

        # --- Passive drain: hunger/stress tự thay đổi theo khung giờ ---
        # Chỉ chạy khi hành động có passive_hunger=True
        if passive_hunger:
            # dh, ds: lượng hunger giảm và stress tăng (số thực) trong đoạn old_m -> game_minutes
            dh, ds = passive_delta(old_m, store.game_minutes)
            # cộng dồn phần lẻ từ các lần trước
            store.hunger_carry += dh
            store.stress_carry += ds
            # chỉ áp dụng phần nguyên, phần lẻ giữ lại cho lần sau
            whole_h = int(store.hunger_carry)
            whole_s = int(store.stress_carry)
            if whole_h > 0:
                store.hunger_carry -= whole_h
                change_hunger(-whole_h, silent=True)
            if whole_s > 0:
                store.stress_carry -= whole_s
                change_stress(whole_s, silent=True)

        # --- Mốc exam_missed tại 06:45 (825 phút) ---
        if not store.exam_missed and store.game_minutes >= 825:
            store.exam_missed = True

        # --- Cảnh báo 06:30 (810 phút) & Hết hạn 06:45 (825 phút) ---
        if store.phase == "horror":
            if store.game_minutes >= 810 and not store.warned_630:
                store.warned_630 = True
                renpy.notify("CẢNH BÁO 06:30! Thời gian sắp hết, hãy mau thoát ra!")
            if store.game_minutes >= 825 and store.pending_ending is None:
                store.pending_ending = "bad"

    def advance_to_stage_time(target_minutes, next_phase=None):
        target = int(target_minutes)
        if store.game_minutes < target:
            add_time(target - store.game_minutes, passive_hunger=False)
        if next_phase:
            store.phase = next_phase

    def give_item(item_id, qty=1):
        store.inventory[item_id] = store.inventory.get(item_id, 0) + qty
        name = ITEM_DEFS.get(item_id, {}).get("name", item_id)
        renpy.notify("Nhận được: {} x{}".format(name, qty))

    def collect_hidden_item(key_id):
        if key_id not in store.found_hidden_items:
            store.found_hidden_items.add(key_id)
            label = HIDDEN_ITEM_LABELS.get(key_id, key_id)
            renpy.notify("Nhặt vật phẩm bí ẩn: {} ({}/3)".format(label, len(store.found_hidden_items)))

    CHEAT_SHEET_DIALOG_LINES = [
        "Đây là phao cứu sinh quý giá của mình... Phải giữ kỹ để dùng lúc giải lời nguyền môn học, không thể dùng bừa lúc này được!",
        "Mình liếc nhanh qua tờ đề cương viết tay... Chữ nhỏ li ti nhưng đủ để cứu nguy khi gặp câu hỏi khó trong phòng bị nguyền.",
        "Gấp gọn tờ phao cứu sinh lại thôi. Chỉ khi chạm vào đề cương bị nguyền rủa thì nó mới phát huy tác dụng.",
    ]

    def use_item(item_id):
        count = store.inventory.get(item_id, 0)
        item = ITEM_DEFS.get(item_id)
        if not item or count <= 0:
            return
        if item_id == "cheat_sheet":
            renpy.show_screen("breathe_dialog_screen", line_text=random.choice(CHEAT_SHEET_DIALOG_LINES))
            renpy.restart_interaction()
            return
        if not item.get("consumable"):
            return
        store.inventory[item_id] = count - 1
        if store.inventory[item_id] <= 0:
            del store.inventory[item_id]

        if item.get("ending") == "h2so4":
            store.stress = 100
            store.hunger = 0
            store.pending_ending = "h2so4"
            renpy.hide_screen("inventory_screen")
            renpy.restart_interaction()
            return

        if item.get("random_effect"):
            ds = random.randint(-50, 50)
            dh = random.randint(-10, 10)
            change_stress(ds, silent=True)
            change_hunger(dh, silent=True)
            renpy.notify("Nấm lạ: Stress {:+}%, Hunger {:+}%".format(ds, dh))
        else:
            if item["stress"] != 0:
                change_stress(item["stress"], silent=True)
            if item["hunger"] != 0:
                change_hunger(item["hunger"], silent=True)
            renpy.notify("Đã dùng {}: Stress {}%, Hunger {}%".format(item["name"], store.stress, store.hunger))

        if item["time"] > 0:
            add_time(item["time"], passive_hunger=False)
        renpy.restart_interaction()

    BREATHE_DIALOG_LINES = [
        "Hít thật sâu... thở ra chậm rãi... Đầu óc dịu lại một chút nhưng đồng hồ đã trôi qua 10 phút rồi.",
        "Cố bình tĩnh nào... Hít một hơi thật dài giữa hành lang lạnh buốt, mất 10 phút mới lấy lại nhịp thở.",
        "Hít vào... thở ra... Đứng trấn tĩnh lại mất hẳn 10 phút, mà cảm giác căng thẳng chỉ đỡ đi đôi chút.",
    ]

    def breathe_deep():
        add_time(10, passive_hunger=False)
        change_stress(-5)
        renpy.show_screen("breathe_dialog_screen", line_text=random.choice(BREATHE_DIALOG_LINES))
        renpy.restart_interaction()

    def count_mandatory_solved():
        return sum(1 for s in MANDATORY_SUBJECTS if s in store.solved_subjects)

    def count_electives_solved():
        return sum(1 for s in ELECTIVE_SUBJECTS if s in store.solved_subjects)

    def can_trigger_hidden_ending():
        return (
            count_mandatory_solved() >= 4
            and count_electives_solved() >= 8
            and len(store.found_hidden_items) >= 3
            and store.stress > 65
            and store.cleaned_star
        )
