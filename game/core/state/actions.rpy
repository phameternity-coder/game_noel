## Survival state mutations, inventory actions & progression checks

init -1 python:
    import builtins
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
        store.bad_end_cause = "late"
        store.tree_decorated = False
        store.blamed_friend = False
        store.used_far_trash_bin = False
        store.exam_missed = False
        store.inv_slots = []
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
        store.giveaway_name = ""
        store.giveaway_class = ""
        store.giveaway_school = ""
        store.dino_tilted = False
        store.dino_record_hit = False
        store.phone_open_app = "home"
        store.nav_target = None
        store.map_pinned = False
        if "sync_hud_stress_sfx" in globals(): sync_hud_stress_sfx(False)
        if "stop_sfx_safe" in globals(): stop_sfx_safe(0.05, channel="sfx_loop")
        if "_CURRENT_BGM_NAME" in globals(): globals()["_CURRENT_BGM_NAME"] = None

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
            pers.giveaway_pending = None
            pers.rotate_hint_seen = False
            pers.web_cookie_consent = None
            if "web_cookie_clear" in globals(): web_cookie_clear()
            for attr in ("_seen_ever", "_seen_images", "_seen_audio"):
                val = getattr(pers, attr, None)
                if hasattr(val, "clear"): val.clear()
        if "_EE_PEEK" in globals() and hasattr(_EE_PEEK, "clear"): _EE_PEEK.clear()
        for fn_nm in ("ux_clear_all_web_save_mirrors", "ux_reset_session_flags"):
            if callable(globals().get(fn_nm)): globals()[fn_nm]()
        if "renpy" in globals() and hasattr(renpy, "scan_saved_games"):
            try: renpy.scan_saved_games()
            except Exception: pass
        reset_game_state()
        if "sync_main_menu_music" in globals(): sync_main_menu_music()
        if restart and "renpy" in globals():
            if hasattr(renpy, "save_persistent"): renpy.save_persistent()
            if hasattr(renpy, "full_restart"): renpy.full_restart()

    def _sync_inventory_dict():
        slots = getattr(store, "inv_slots", None)
        if not isinstance(slots, builtins.list):
            slots = []; store.inv_slots = slots
        elif not isinstance(slots, list):
            slots = list(slots); store.inv_slots = slots
        summary = {}
        for slot in slots:
            iid, q = slot.get("id"), int(slot.get("qty", 0))
            if iid and q > 0: summary[iid] = summary.get(iid, 0) + q
        store.inventory = summary
        return summary

    def _ensure_inv_slots():
        slots, inv = getattr(store, "inv_slots", None), getattr(store, "inventory", None)
        if not isinstance(slots, builtins.list):
            slots = []; store.inv_slots = slots
        elif not isinstance(slots, list):
            slots = list(slots); store.inv_slots = slots
        if not slots and hasattr(inv, "items") and inv:
            for iid, qty in list(inv.items()):
                q = int(qty)
                if q <= 0: continue
                if iid == "half_water":
                    for _ in range(q):
                        if len(slots) < INV_MAX_SLOTS: slots.append({"id": "water", "qty": 1})
                elif iid in ("water", "bread", "snack"):
                    mu = {"water": 2, "bread": 4, "snack": 2}[iid]
                    for _ in range(q):
                        if len(slots) < INV_MAX_SLOTS: slots.append({"id": iid, "qty": mu})
                else:
                    smax = ITEM_DEFS.get(iid, {}).get("stack_max", 1)
                    while q > 0 and len(slots) < INV_MAX_SLOTS:
                        take = min(smax, q); slots.append({"id": iid, "qty": take}); q -= take
            _sync_inventory_dict()
        return store.inv_slots

    def get_inv_slot_count():
        return len(_ensure_inv_slots())

    def is_inventory_full():
        return get_inv_slot_count() >= INV_MAX_SLOTS

    def init_afternoon_supplies():
        store.inv_slots = [
            {"id": "water", "qty": 2},
            {"id": "water", "qty": 2},
            {"id": "snack", "qty": 2},
            {"id": "bread", "qty": 4},
            {"id": "cheat_sheet", "qty": 1},
        ]
        if store.morning_choice != 3:
            store.inv_slots.append({"id": "candy", "qty": 5})
        _sync_inventory_dict()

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
            if ach_id == "hidden_end" and "sync_main_menu_music" in globals(): sync_main_menu_music()
            if "renpy" in globals() and hasattr(renpy, "save_persistent"):
                try: renpy.save_persistent()
                except Exception: pass
            renpy.notify("{}: {}".format(_t("Thành tựu mới"), _t(ACHIEVEMENTS[ach_id][0])))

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
        slots = _ensure_inv_slots()
        qty = int(qty)
        if qty <= 0:
            return 0

        added_units = 0
        merged_water = 0
        overflow = 0

        if item_id == "half_water":
            for _ in range(qty):
                half_slot = next((s for s in slots if s["id"] == "water" and s["qty"] == 1), None)
                if half_slot is not None:
                    half_slot["qty"] = 2
                    added_units += 1
                    merged_water += 1
                elif len(slots) < INV_MAX_SLOTS:
                    slots.append({"id": "water", "qty": 1})
                    added_units += 1
                else:
                    overflow += 1
        elif item_id in ("water", "bread", "snack"):
            per_slot = ITEM_DEFS[item_id].get("max_uses", 1)
            for _ in range(qty):
                if len(slots) < INV_MAX_SLOTS:
                    slots.append({"id": item_id, "qty": per_slot})
                    added_units += 1
                else:
                    overflow += 1
        else:
            smax = ITEM_DEFS.get(item_id, {}).get("stack_max", 1)
            remain = qty
            if smax > 1:
                for s in slots:
                    if s["id"] == item_id and s["qty"] < smax and remain > 0:
                        take = min(smax - s["qty"], remain)
                        s["qty"] += take
                        remain -= take
                        added_units += take
            while remain > 0:
                if len(slots) < INV_MAX_SLOTS:
                    take = min(smax, remain)
                    slots.append({"id": item_id, "qty": take})
                    remain -= take
                    added_units += take
                else:
                    overflow = remain
                    break

        _sync_inventory_dict()
        name = _t(ITEM_DEFS.get(item_id, {}).get("name", item_id))
        if item_id == "half_water" and merged_water > 0 and added_units == merged_water and overflow == 0:
            renpy.notify(_t("Đã gộp nửa chai nước thành 1 chai đầy!"))
        elif added_units > 0:
            renpy.notify("{}: {} x{}".format(_t("Nhận được"), name, added_units))
        if overflow > 0:
            renpy.notify(_t("Túi đồ đã đầy (12/12 ô), không thể nhận thêm!"))
        return added_units

    def consume_item(item_id, qty=1):
        """Tiêu hao trực tiếp qty đơn vị của item_id (ví dụ dùng Phao khi thi)."""
        slots = _ensure_inv_slots()
        remain = int(qty)
        if remain <= 0:
            return 0
        # Ưu tiên trừ từ slot có số lượng nhỏ nhất để giải phóng ô sớm
        matching = sorted(
            [(idx, s["qty"]) for idx, s in enumerate(slots) if s["id"] == item_id and s["qty"] > 0],
            key=lambda x: x[1],
        )
        used = 0
        to_remove = []
        for idx, sqty in matching:
            if remain <= 0:
                break
            take = min(sqty, remain)
            slots[idx]["qty"] -= take
            remain -= take
            used += take
            if slots[idx]["qty"] <= 0:
                to_remove.append(idx)
        for idx in sorted(to_remove, reverse=True):
            slots.pop(idx)
        _sync_inventory_dict()
        return used

    def discard_inv_slot(slot_idx):
        """Vứt bỏ ô hành trang đang chọn (riêng kẹo và phao thi vứt từng cái một)."""
        slots = _ensure_inv_slots()
        if not isinstance(slot_idx, int) or slot_idx < 0 or slot_idx >= len(slots):
            return
        slot = slots[slot_idx]
        iid = slot["id"]
        if iid in ("candy", "cheat_sheet") and slot["qty"] > 1:
            slot["qty"] -= 1
            renpy.notify("{}: {} x1".format(_t("Đã vứt"), _t(ITEM_DEFS[iid]["name"])))
        else:
            removed = slots.pop(slot_idx)
            disp_id = "half_water" if (iid == "water" and removed["qty"] == 1) else iid
            disp_name = _t(ITEM_DEFS.get(disp_id, {}).get("name", iid))
            renpy.notify("{}: {}".format(_t("Đã vứt bỏ"), disp_name))
        _sync_inventory_dict()
        renpy.restart_interaction()

    def collect_hidden_item(key_id):
        if key_id not in store.found_hidden_items:
            store.found_hidden_items.add(key_id)
            label = _t(HIDDEN_ITEM_LABELS.get(key_id, key_id))
            renpy.notify("{}: {} ({}/3)".format(_t("Nhặt được kỷ vật"), label, len(store.found_hidden_items)))

    def use_item(slot_or_id):
        slots = _ensure_inv_slots()
        slot_idx = None
        if isinstance(slot_or_id, int):
            if 0 <= slot_or_id < len(slots):
                slot_idx = slot_or_id
        elif isinstance(slot_or_id, str):
            target_id = "water" if slot_or_id == "half_water" else slot_or_id
            if slot_or_id == "half_water":
                for i, s in enumerate(slots):
                    if s["id"] == "water" and s["qty"] == 1:
                        slot_idx = i
                        break
            if slot_idx is None:
                for i, s in enumerate(slots):
                    if s["id"] == target_id and s["qty"] > 0:
                        slot_idx = i
                        break
        if slot_idx is None:
            return

        slot = slots[slot_idx]
        item_id = slot["id"]
        item = ITEM_DEFS.get(item_id)
        if not item or slot["qty"] <= 0:
            return
        if item_id == "cheat_sheet":
            _cs_lines = CHEAT_SHEET_DIALOG_LINES if store.phase == "horror" else CHEAT_SHEET_DAY_DIALOG_LINES
            renpy.show_screen("breathe_dialog_screen", line_text=random.choice(_cs_lines))
            renpy.restart_interaction()
            return
        if item_id == "mystery_bear":
            renpy.hide_screen("inventory_screen")
            play_sfx_safe("mystery")
            renpy.show_screen("mystery_bear_use_screen")
            renpy.restart_interaction()
            return
        if not item.get("consumable"):
            return

        disp_id = "half_water" if (item_id == "water" and slot["qty"] == 1) else item_id
        slot["qty"] -= 1
        if slot["qty"] <= 0:
            slots.pop(slot_idx)
        _sync_inventory_dict()

        if item_id in ("water", "half_water", "tea", "milk", "spoiled_milk"):
            play_sfx_safe("drinking")
        elif item_id in ("snack", "bread", "candy", "mushroom"):
            play_sfx_safe("eating")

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
            disp_name = _t(ITEM_DEFS.get(disp_id, item).get("name", item["name"]))
            renpy.notify("{} {}: {} {}%, {} {}%".format(_t("Đã dùng"), disp_name, _t("Căng thẳng"), store.stress, _t("Độ no"), store.hunger))

        if item["time"] > 0:
            add_time(item["time"], passive_hunger=False)
        if store.pending_ending is not None: renpy.hide_screen("inventory_screen")
        renpy.restart_interaction()
    def breathe_deep():
        add_time(10, passive_hunger=False)
        if store.pending_ending is not None:
            renpy.restart_interaction()
            return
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

    def should_trigger_mystery_bear_mishap(rng_roll=None):
        """Trả về True (xác suất 25%) nếu có Gấu bông bí ẩn khi vừa thoát khỏi 'Ai đó'."""
        if store.inventory.get("mystery_bear", 0) <= 0:
            return False
        val = random.random() if rng_roll is None else float(rng_roll)
        return val < 0.25

    def check_mystery_companion_achievement():
        """Mở thành tựu nếu hoàn tất lượt chơi sống sót khi vẫn mang Gấu bông bí ẩn."""
        if store.inventory.get("mystery_bear", 0) > 0:
            unlock_achievement("mystery_companion")

    def resolve_ghost_vital_ending():
        """Nếu Stress chạm 100% hoặc Độ no tụt 0% do chạm trán 'Ai đó' -> chuyển sang Bad Ending."""
        if store.pending_ending == "stress" or store.stress >= 100:
            store.pending_ending = "bad"
            store.bad_end_cause = "ghost_stress"
            return True
        if store.pending_ending == "hunger" or store.hunger <= 0:
            store.pending_ending = "bad"
            store.bad_end_cause = "ghost_hunger"
            return True
        if store.pending_ending == "bad" or store.game_minutes >= 825:
            store.pending_ending = "bad"
            store.bad_end_cause = "late"
            return True
        return False
