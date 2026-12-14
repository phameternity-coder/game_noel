## Survival state mutations, inventory actions & progression checks

init -1 python:
    import random
    # Hàm tính tự tụt hunger/stress, lấy từ thư mục logic
    from logic.advance_time import passive_delta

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
        store.lore_flags = set()
        store.pipe_songs_done = set()
        store.hunger_carry = 0.0
        store.stress_carry = 0.0
        store.giveaway_run_code = ""
        store.giveaway_submitted = False
        store.giveaway_sending = False
        store.giveaway_status = ""
        store.giveaway_error = ""

    def wipe_all_game_data(restart=True):
        """Xóa toàn bộ file save, tiến trình persistent và reset trạng thái về mới."""
        if "renpy" in globals() and hasattr(renpy, "list_slots") and hasattr(renpy, "unlink_save"):
            for slot in list(renpy.list_slots()):
                try:
                    renpy.unlink_save(slot)
                except Exception:
                    pass
        pers = globals().get("persistent") or (getattr(store, "persistent", None) if "store" in globals() else None)
        if pers is not None:
            pers.achievements = set()
            pers.dino_high_score = 0
            pers.flappy_high_score = 0
            pers.unlocked_notes = set()
            pers.seen_notes = set()
            pers.unlocked_threads = set()
            pers.seen_threads = set()
            for attr in ("_seen_ever", "_seen_images", "_seen_audio"):
                val = getattr(pers, attr, None)
                if isinstance(val, dict):
                    val.clear()
        if "_EE_PEEK" in globals() and isinstance(_EE_PEEK, dict):
            _EE_PEEK.clear()
        reset_game_state()
        if restart and "renpy" in globals():
            if hasattr(renpy, "save_persistent"):
                renpy.save_persistent()
            if hasattr(renpy, "full_restart"):
                renpy.full_restart()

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

    def _t(s):
        return __(s) if "__" in globals() else s

    def unlock_achievement(ach_id):
        if ach_id not in ACHIEVEMENTS:
            return
        if ach_id not in persistent.achievements:
            persistent.achievements.add(ach_id)
            title = _t(ACHIEVEMENTS[ach_id][0])
            renpy.notify("{}: {}".format(_t("Thành tựu mới"), title))

    def change_stress(delta, silent=False):
        store.stress = max(0, min(100, int(store.stress) + int(delta)))
        if not silent and delta != 0:
            sign = "+" if delta > 0 else ""
            renpy.notify("{} {}{}% ({}: {}%)".format(_t("Căng thẳng"), sign, delta, _t("Hiện tại"), store.stress))
        if store.stress >= 100 and store.pending_ending is None:
            store.pending_ending = "stress"

    def change_hunger(delta, silent=False):
        store.hunger = max(0, min(100, int(store.hunger) + int(delta)))
        if not silent and delta != 0:
            sign = "+" if delta > 0 else ""
            renpy.notify("{} {}{}% ({}: {}%)".format(_t("Độ no"), sign, delta, _t("Hiện tại"), store.hunger))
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
                renpy.notify(_t("CẢNH BÁO 06:30! Thời gian sắp hết, hãy mau thoát ra!"))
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
        name = _t(ITEM_DEFS.get(item_id, {}).get("name", item_id))
        renpy.notify("{}: {} x{}".format(_t("Nhận được"), name, qty))

    def collect_hidden_item(key_id):
        if key_id not in store.found_hidden_items:
            store.found_hidden_items.add(key_id)
            label = _t(HIDDEN_ITEM_LABELS.get(key_id, key_id))
            renpy.notify("{}: {} ({}/3)".format(_t("Nhặt được kỷ vật"), label, len(store.found_hidden_items)))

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
            renpy.notify("{}: {} {:+}%, {} {:+}%".format(_t("Nấm lạ"), _t("Căng thẳng"), ds, _t("Độ no"), dh))
        else:
            if item["stress"] != 0:
                change_stress(item["stress"], silent=True)
            if item["hunger"] != 0:
                change_hunger(item["hunger"], silent=True)
            renpy.notify("{} {}: {} {}%, {} {}%".format(_t("Đã dùng"), _t(item["name"]), _t("Căng thẳng"), store.stress, _t("Độ no"), store.hunger))

        if item["time"] > 0:
            add_time(item["time"], passive_hunger=False)
        renpy.restart_interaction()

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
