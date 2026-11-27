## Trạng thái trò chơi, vật phẩm, thành tựu và hàm tính toán sinh tồn

default stress = 0
default hunger = 100
default game_minutes = 0
default phase = "morning"
default hud_visible = False
default current_room = "R01"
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

init -1 python:
    import random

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
            "name": "Viên kẹo bạn cho",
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
            "name": "Phao thi / Đề cương sót",
            "desc": "Dùng trong lúc giải lời nguyền để loại 2 đáp án sai và xem gợi ý.",
            "time": 0,
            "stress": 0,
            "hunger": 0,
            "consumable": False,
        },
    }

    HIDDEN_ITEM_LABELS = {
        "key_id_card": "Thẻ học sinh bị gạch tên",
        "key_exam_5": "Bài kiểm tra 5 điểm dưới gầm tủ",
        "key_sedative": "Lọ thuốc an thần cũ",
    }

    ACHIEVEMENTS = {
        "true_end": ("Học sinh xuất sắc", "Đạt được True Ending (4 môn chính + ít nhất 4 môn phụ, thoát trước 6h45)."),
        "survival_end": ("Học sinh khá", "Đạt được Survival Ending (4 môn chính, thoát trước 6h45)."),
        "bad_end": ("Học sinh lưu ban", "Đạt được Bad Ending (không thoát kịp trước 6h45)."),
        "stress_end": ("Thư giãn nào", "Đạt được Stress Ending (Stress đạt 100%)."),
        "hunger_end": ("Đói quá", "Đạt được Hunger Ending (Hunger tụt về 0%)."),
        "hidden_end": ("Vòng lặp đêm Giáng sinh", "Mở khóa và hoàn thành Hidden Ending."),
        "scholar": ("Bác học tương lai", "Phá giải thành công toàn bộ 12/12 lời nguyền môn học."),
        "speedrunner": ("Speedrunner", "Thoát khỏi trường trước 04h00 sáng."),
    }

    def reset_game_state():
        store.stress = 0
        store.hunger = 100
        store.game_minutes = 0
        store.phase = "morning"
        store.hud_visible = False
        store.current_room = "R01"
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
        store.unlocked_rooms = {"R01", "R02", "R06", "R08", "R09", "R10", "R12", "R16", "R17", "R22"}
        store.gate_digits = [" ", " ", " ", " "]
        store.gate_unlocked = False
        store.duty_done = set()
        store.ghost_encounters = 0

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
            "afternoon": "Chiều tối (17h-19h)",
            "night": "Buổi tối (19h-00h)",
            "horror": "Đêm kinh dị (00h-6h45)",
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
        # Chiều -> Tối lúc 19:00 (120 phút)
        if store.phase == "afternoon" and store.game_minutes >= 120:
            store.phase = "night"

        # Tối -> Kinh dị lúc 00:00 (420 phút) + Oán khí nếu chưa trang trí xong cây thông
        if store.phase == "night" and old_m < 420 and store.game_minutes >= 420:
            store.phase = "horror"
            if not store.tree_decorated:
                change_stress(50, silent=True)
                change_hunger(-25, silent=True)
                renpy.notify("⚠ Oán khí bùng phát! Stress +50%, Hunger -25% (Chưa trang trí xong cây thông!)")

        # --- Passive hunger drain ---
        # 19:00–21:00 (120–240 phút): đói nhanh hơn (-20%/giờ)
        if passive_hunger and 120 <= old_m < 240:
            overlap = min(store.game_minutes, 240) - max(old_m, 120)
            if overlap > 0:
                change_hunger(-max(1, int(round(overlap * 20 / 60))), silent=True)
        # 21:00–23:45 (240–405 phút): đói nhẹ (-5%/giờ) và stress tăng nhẹ
        if passive_hunger and 240 <= old_m < 405:
            overlap = min(store.game_minutes, 405) - max(old_m, 240)
            if overlap > 0:
                change_hunger(-max(1, int(round(overlap * 5 / 60))), silent=True)
                change_stress(max(1, int(round(overlap * 5 / 60))), silent=True)
        # 00:00+ (420+ phút): đói nhẹ (-5%/giờ)
        if passive_hunger and old_m >= 420:
            overlap = store.game_minutes - old_m
            if overlap > 0:
                change_hunger(-max(1, int(round(overlap * 5 / 60))), silent=True)

        # --- Mốc exam_missed tại 06:45 (825 phút) ---
        if not store.exam_missed and store.game_minutes >= 825:
            store.exam_missed = True

        # --- Cảnh báo 06:30 (810 phút) & Hết hạn 06:45 (825 phút) ---
        if store.phase == "horror":
            if store.game_minutes >= 810 and not store.warned_630:
                store.warned_630 = True
                renpy.notify("CẢNH BÁO 06:30! Thời gian sắp hết, hãy mau thoát ra!")
            if store.game_minutes >= 825 and store.pending_ending is None:
                if store.current_room == "R23" and store.gate_unlocked:
                    store.pending_ending = "late"
                else:
                    store.pending_ending = "bad"

    def give_item(item_id, qty=1):
        store.inventory[item_id] = store.inventory.get(item_id, 0) + qty
        name = ITEM_DEFS.get(item_id, {}).get("name", item_id)
        renpy.notify("Nhận được: {} x{}".format(name, qty))

    def collect_hidden_item(key_id):
        if key_id not in store.found_hidden_items:
            store.found_hidden_items.add(key_id)
            label = HIDDEN_ITEM_LABELS.get(key_id, key_id)
            renpy.notify("Nhặt vật phẩm bí ẩn: {} ({}/3)".format(label, len(store.found_hidden_items)))

    def use_item(item_id):
        count = store.inventory.get(item_id, 0)
        item = ITEM_DEFS.get(item_id)
        if not item or not item.get("consumable") or count <= 0:
            return
        store.inventory[item_id] = count - 1
        if store.inventory[item_id] <= 0:
            del store.inventory[item_id]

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

    def breathe_deep():
        add_time(5, passive_hunger=False)
        change_stress(-5)
        renpy.restart_interaction()

    def count_mandatory_solved():
        return sum(1 for s in MANDATORY_SUBJECTS if s in store.solved_subjects)

    def count_electives_solved():
        return sum(1 for s in ELECTIVE_SUBJECTS if s in store.solved_subjects)

    def can_trigger_hidden_ending():
        return (
            store.cleaned_star
            and count_mandatory_solved() >= 4
            and len(store.found_hidden_items) >= 3
            and store.stress >= 65
        )
