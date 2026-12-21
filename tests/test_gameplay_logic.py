"""Kiểm thử chuyên sâu toàn bộ logic gameplay (variables, map_data, quiz_engine, minigames, assets)."""
import re
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GAME_DIR = ROOT / "game"


def _extract_init_python_blocks(rpy_path: Path):
    lines = rpy_path.read_text(encoding="utf-8").splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        if re.match(r"^init(?:\s+-?\d+)?\s+python:\s*$", lines[i]):
            i += 1
            blk = []
            while i < len(lines):
                cur = lines[i]
                if cur == "" or cur.startswith("    "):
                    blk.append(cur[4:] if cur.startswith("    ") else "")
                    i += 1
                else:
                    break
            blocks.append("\n".join(blk))
            continue
        i += 1
    return blocks


def _build_game_runtime():
    """Tạo môi trường stub tối giản cho `renpy` và `store`, nạp trực tiếp các module .rpy."""
    store_mod = types.ModuleType("store")
    ns = store_mod.__dict__

    notifications = []
    shown_screens = []
    hidden_screens = []

    class RenpyStub:
        def __init__(self):
            self.music = types.SimpleNamespace(
                play=lambda *a, **kw: None,
                stop=lambda *a, **kw: None,
                register_channel=lambda *a, **kw: None,
            )
            self.sound = types.SimpleNamespace(play=lambda *a, **kw: None)

        def notify(self, msg):
            notifications.append(msg)

        def show_screen(self, name, **kwargs):
            shown_screens.append((name, kwargs))

        def hide_screen(self, name):
            hidden_screens.append(name)

        def restart_interaction(self):
            pass

        def loadable(self, rel_path):
            return (GAME_DIR / rel_path).is_file()

    renpy_stub = RenpyStub()
    ns["store"] = store_mod
    ns["renpy"] = renpy_stub
    ns["persistent"] = types.SimpleNamespace()
    # Stub tối giản cho displayables và gettext trong runtime test
    for cls_name in ("Solid", "Fixed", "Frame", "VBox", "Text", "Transform"):
        ns[cls_name] = lambda *a, **kw: (cls_name, a, kw)
    ns["_"] = lambda s: s
    ns["__"] = lambda s: s

    # Khởi tạo toàn bộ `default ... = ...` từ core/state/defaults.rpy
    var_src = (GAME_DIR / "core" / "state" / "defaults.rpy").read_text(encoding="utf-8")
    for line in var_src.splitlines():
        m = re.match(r"^default\s+([A-Za-z0-9_.]+)\s*=\s*(.+)$", line)
        if m:
            target, expr = m.group(1), m.group(2)
            val = eval(expr, ns)
            if target.startswith("persistent."):
                setattr(ns["persistent"], target.split(".", 1)[1], val)
            else:
                ns[target] = val

    rpy_sources = [
        GAME_DIR / "core" / "assets.rpy",
        GAME_DIR / "core" / "state" / "definitions.rpy",
        GAME_DIR / "core" / "state" / "actions.rpy",
        GAME_DIR / "core" / "map" / "places_data.rpy",
        GAME_DIR / "core" / "map" / "rooms_subjects.rpy",
        GAME_DIR / "core" / "map" / "navigation.rpy",
        GAME_DIR / "curses" / "questions" / "main_subjects.rpy",
        GAME_DIR / "curses" / "questions" / "science_tech.rpy",
        GAME_DIR / "curses" / "questions" / "social_applied.rpy",
        GAME_DIR / "curses" / "quiz_engine.rpy",
        GAME_DIR / "minigames" / "mg_star_timing.rpy",
        GAME_DIR / "minigames" / "mg_push_table.rpy",
    ]
    for path in rpy_sources:
        for blk in _extract_init_python_blocks(path):
            exec(compile(blk, str(path), "exec"), ns)

    ns["_test_notifications"] = notifications
    ns["_test_shown_screens"] = shown_screens
    ns["_test_hidden_screens"] = hidden_screens
    return store_mod


class TestVariablesAndItems(unittest.TestCase):
    def setUp(self):
        self.s = _build_game_runtime()
        self.s.reset_game_state()

    def test_reset_and_afternoon_supplies(self):
        self.s.morning_choice = 1
        self.s.init_afternoon_supplies()
        self.assertEqual(self.s.get_inv_slot_count(), 6)
        self.assertEqual(self.s.inventory["candy"], 5)
        self.assertEqual(self.s.inventory["water"], 4)
        self.assertEqual(self.s.inventory["bread"], 4)
        self.assertEqual(self.s.inventory["snack"], 2)
        self.assertEqual(self.s.inventory["cheat_sheet"], 1)

        self.s.morning_choice = 3
        self.s.init_afternoon_supplies()
        self.assertEqual(self.s.get_inv_slot_count(), 5)
        self.assertNotIn("candy", self.s.inventory)

    def test_vital_bounds_and_endings(self):
        self.s.change_stress(-50, silent=True)
        self.assertEqual(self.s.stress, 0)
        self.s.change_stress(120, silent=True)
        self.assertEqual(self.s.stress, 100)
        self.assertEqual(self.s.pending_ending, "stress")

        self.s.reset_game_state()
        self.s.change_hunger(50, silent=True)
        self.assertEqual(self.s.hunger, 100)
        self.s.change_hunger(-150, silent=True)
        self.assertEqual(self.s.hunger, 0)
        self.assertEqual(self.s.pending_ending, "hunger")

    def test_add_time_phases_passive_carry_and_bad_ending(self):
        self.s.phase = "afternoon"
        self.s.add_time(90, passive_hunger=False)
        self.assertEqual(self.s.phase, "night")
        self.assertEqual(self.s.game_minutes, 90)

        # Khung 19:00-21:00 (120..240): tụt 20%/giờ = 1/3% mỗi phút
        self.s.game_minutes = 120
        for _ in range(3):
            self.s.add_time(1, passive_hunger=True)
        self.assertEqual(self.s.hunger, 99)

        # Pha horror cảnh báo 06:30 (810) và hết giờ 06:45 (825)
        self.s.phase = "horror"
        self.s.game_minutes = 805
        self.s.add_time(5, passive_hunger=False)
        self.assertTrue(self.s.warned_630)
        self.assertIsNone(self.s.pending_ending)

        self.s.add_time(15, passive_hunger=False)
        self.assertTrue(self.s.exam_missed)
        self.assertEqual(self.s.pending_ending, "bad")

    def test_all_11_items_via_use_item(self):
        self.assertEqual(len(self.s.ITEM_DEFS), 12)
        for removed_id in ("gingerbread", "coffee_candy", "earplugs"):
            self.assertNotIn(removed_id, self.s.ITEM_DEFS)

        # 0. mystery_bear: giữ nguyên trong túi, đóng inv, mở mystery_bear_use_screen & kiểm tra asset thật
        self.s.give_item("mystery_bear", 1)
        self.s.use_item("mystery_bear")
        self.assertEqual(self.s.inventory["mystery_bear"], 1)
        self.assertIn("inventory_screen", self.s._test_hidden_screens)
        self.assertTrue(any(sc == "mystery_bear_use_screen" for sc, _ in self.s._test_shown_screens))
        self.assertTrue(self.s.renpy.loadable(self.s.get_item_image_path("mystery_bear")))
        self.assertIsNotNone(self.s.resolve_asset("audio/sfx/mystery", self.s.AUDIO_EXTS))
        self.s.reset_game_state()

        # 1. cheat_sheet không tiêu hao khi dùng ngoài quiz; trước 00h chỉ nói về gian lận thi, từ 00h hiện mô tả giải lời nguyền
        self.assertIn("gian lận", self.s.get_cheat_sheet_desc("afternoon"))
        self.assertNotIn("lời nguyền", self.s.get_cheat_sheet_desc("afternoon"))
        self.assertIn("lời nguyền", self.s.get_cheat_sheet_desc("horror"))

        self.s.phase = "afternoon"
        self.s._test_shown_screens.clear()
        self.s.inventory = {"cheat_sheet": 1}
        self.s.use_item("cheat_sheet")
        self.assertEqual(self.s.inventory["cheat_sheet"], 1)
        _day_lines = [kw.get("line_text", "") for sc, kw in self.s._test_shown_screens if sc == "breathe_dialog_screen"]
        self.assertTrue(_day_lines and _day_lines[-1] in self.s.CHEAT_SHEET_DAY_DIALOG_LINES)

        self.s.phase = "horror"
        self.s._test_shown_screens.clear()
        self.s.use_item("cheat_sheet")
        _hor_lines = [kw.get("line_text", "") for sc, kw in self.s._test_shown_screens if sc == "breathe_dialog_screen"]
        self.assertTrue(_hor_lines and _hor_lines[-1] in self.s.CHEAT_SHEET_DIALOG_LINES)

        # 2. Các vật phẩm tiêu hao thường
        cases = [
            ("water", 50, 80, 35, 80, 0),
            ("snack", 50, 80, 50, 90, 5),
            ("bread", 50, 70, 50, 90, 10),
            ("candy", 50, 80, 45, 85, 0),
            ("half_water", 50, 80, 35, 80, 0),
            ("tea", 50, 80, 30, 75, 5),
            ("milk", 50, 80, 40, 90, 0),
            ("spoiled_milk", 20, 80, 35, 50, 0),
        ]
        for iid, st0, hu0, st1, hu1, dt in cases:
            self.s.reset_game_state()
            self.s.stress = st0
            self.s.hunger = hu0
            self.s.inventory = {iid: 1}
            self.s.use_item(iid)
            if iid in ("water", "bread", "snack"):
                # 1 chai/ổ/bì mở slot gồm 2/4/2 phần; dùng 1 lần còn lại (n-1) phần
                expected_left = {"water": 1, "bread": 3, "snack": 1}[iid]
                key_name = "water" if iid == "water" else iid
                self.assertEqual(self.s.inventory.get(key_name, 0), expected_left)
            else:
                self.assertNotIn(iid, self.s.inventory, f"{iid} phải hết sau khi dùng")
            self.assertEqual(self.s.stress, st1, f"Sai stress sau {iid}")
            self.assertEqual(self.s.hunger, hu1, f"Sai hunger sau {iid}")
            self.assertEqual(self.s.game_minutes, dt, f"Sai thời gian sau {iid}")

        # 3. mushroom (random trong biên hợp lệ)
        self.s.reset_game_state()
        self.s.stress = 50
        self.s.hunger = 50
        self.s.inventory = {"mushroom": 1}
        self.s.use_item("mushroom")
        self.assertNotIn("mushroom", self.s.inventory)
        self.assertTrue(0 <= self.s.stress <= 100)
        self.assertTrue(40 <= self.s.hunger <= 60)

        # 4. h2so4 kích hoạt ending_h2so4
        self.s.reset_game_state()
        self.s.inventory = {"h2so4": 1}
        self.s.use_item("h2so4")
        self.assertEqual(self.s.stress, 100)
        self.assertEqual(self.s.hunger, 0)
        self.assertEqual(self.s.pending_ending, "h2so4")
        self.assertIn("inventory_screen", self.s._test_hidden_screens)

    def test_inventory_slots_merge_water_discard_and_full_limit(self):
        self.s.reset_game_state()
        # Chai nước 2 lần uống, nhặt thêm nửa chai gộp lại thành chai đầy
        self.s.give_item("water", 1)
        self.assertEqual(self.s.inv_slots, [{"id": "water", "qty": 2}])
        self.s.use_item(0)
        self.assertEqual(self.s.inv_slots, [{"id": "water", "qty": 1}])
        self.s.give_item("half_water", 1)
        self.assertEqual(self.s.inv_slots, [{"id": "water", "qty": 2}])
        # Nhặt nửa chai khi không có nửa chai nào -> tạo 1 slot nửa chai mới
        self.s.give_item("half_water", 1)
        self.assertEqual(self.s.inv_slots, [{"id": "water", "qty": 2}, {"id": "water", "qty": 1}])

        # Kẹo max 5/ô, phao max 5/ô, sữa max 1/ô
        self.s.reset_game_state()
        self.s.give_item("candy", 7)
        self.s.give_item("cheat_sheet", 6)
        self.s.give_item("milk", 2)
        self.assertEqual(self.s.inv_slots, [
            {"id": "candy", "qty": 5},
            {"id": "candy", "qty": 2},
            {"id": "cheat_sheet", "qty": 5},
            {"id": "cheat_sheet", "qty": 1},
            {"id": "milk", "qty": 1},
            {"id": "milk", "qty": 1},
        ])
        # Vứt kẹo và phao -> trừ từng cái một; vứt sữa -> bay cả ô
        self.s.discard_inv_slot(0)
        self.assertEqual(self.s.inv_slots[0], {"id": "candy", "qty": 4})
        self.s.discard_inv_slot(2)
        self.assertEqual(self.s.inv_slots[2], {"id": "cheat_sheet", "qty": 4})
        self.assertEqual(self.s.inventory.get("cheat_sheet", 0), 5)
        self.s.discard_inv_slot(4)
        self.assertEqual(self.s.inventory.get("milk", 0), 1)

        # Giới hạn 12 ô
        self.s.reset_game_state()
        for _ in range(12):
            self.s.give_item("milk", 1)
        self.assertTrue(self.s.is_inventory_full())
        added = self.s.give_item("tea", 1)
        self.assertEqual(added, 0)
        self.assertEqual(self.s.get_inv_slot_count(), 12)

    def test_can_trigger_hidden_ending(self):
        self.s.solved_subjects = set(self.s.MANDATORY_SUBJECTS + self.s.ELECTIVE_SUBJECTS)
        self.s.found_hidden_items = {"key_id_card", "key_exam_5", "key_sedative"}
        self.s.stress = 66
        self.s.cleaned_star = True
        self.assertTrue(self.s.can_trigger_hidden_ending())

        # Biên stress == 65 (code yêu cầu > 65)
        self.s.stress = 65
        self.assertFalse(self.s.can_trigger_hidden_ending())
        self.s.stress = 66

        self.s.cleaned_star = False
        self.assertFalse(self.s.can_trigger_hidden_ending())
        self.s.cleaned_star = True

        self.s.found_hidden_items.remove("key_sedative")
        self.assertFalse(self.s.can_trigger_hidden_ending())
        self.s.found_hidden_items.add("key_sedative")

        self.s.solved_subjects.remove("ktpl")
        self.assertFalse(self.s.can_trigger_hidden_ending())
        self.s.solved_subjects.add("ktpl")

        self.s.solved_subjects.remove("toan")
        self.assertFalse(self.s.can_trigger_hidden_ending())

    def test_wipe_all_game_data_clears_progress_and_saves(self):
        unlinked = []
        self.s.renpy.list_slots = lambda: ["1-1", "auto-1", "quick-1"]
        self.s.renpy.unlink_save = lambda slot: unlinked.append(slot)
        self.s.persistent.achievements = {"true_end", "hidden_end"}
        self.s.persistent.dino_high_score = 420
        self.s.persistent.flappy_high_score = 33
        self.s.persistent.unlocked_notes = {"n01_chalk", "n18_watch"}
        self.s.persistent.seen_notes = {"n01_chalk"}
        self.s.persistent.unlocked_threads = {"th_nameless"}
        self.s.persistent.seen_threads = {"th_nameless"}
        self.s.persistent._seen_ever = {"label_1": True}
        self.s.stress = 80
        self.s.solved_subjects = {"van", "anh"}

        self.s.wipe_all_game_data(restart=False)

        self.assertEqual(unlinked, ["1-1", "auto-1", "quick-1"])
        self.assertEqual(self.s.persistent.achievements, set())
        self.assertEqual(self.s.persistent.dino_high_score, 0)
        self.assertEqual(self.s.persistent.flappy_high_score, 0)
        self.assertEqual(self.s.persistent.unlocked_notes, set())
        self.assertEqual(self.s.persistent.seen_notes, set())
        self.assertEqual(self.s.persistent.unlocked_threads, set())
        self.assertEqual(self.s.persistent.seen_threads, set())
        self.assertEqual(self.s.persistent._seen_ever, {})
        self.assertEqual(self.s.stress, 0)
        self.assertEqual(self.s.solved_subjects, set())


class TestProgressionAndMapStates(unittest.TestCase):
    def setUp(self):
        self.s = _build_game_runtime()
        self.s.reset_game_state()

    def test_subject_unlock_tree_reaches_all_13_and_gate_code(self):
        self.s.known_subjects.add("stem_tutorial")
        queue = ["stem_tutorial"]
        while queue:
            sid = queue.pop(0)
            if sid in self.s.solved_subjects:
                continue
            self.s.solved_subjects.add(sid)
            meta = self.s.SUBJECT_META[sid]
            for rm in meta.get("unlocks_rooms", []):
                self.s.unlocked_rooms.add(rm)
            for nxt in meta.get("unlocks_subjects", []):
                self.s.known_subjects.add(nxt)
                if nxt not in self.s.solved_subjects:
                    queue.append(nxt)
            if meta.get("digit_idx") is not None:
                self.s.gate_digits[meta["digit_idx"]] = meta["digit_char"]
            if all(m in self.s.solved_subjects for m in self.s.MANDATORY_SUBJECTS):
                self.s.gate_unlocked = True

        self.assertEqual(len(self.s.solved_subjects), 13)
        self.assertEqual(self.s.gate_digits, ["2", "5", "1", "2"])
        self.assertTrue(self.s.gate_unlocked)
        self.assertNotIn("R38", self.s.unlocked_rooms)
        self.assertEqual(self.s.SUBJECT_META["cn_cn"]["name"], "Công nghệ - Lý")
        self.assertEqual(self.s.SUBJECT_META["cn_nn"]["name"], "Công nghệ - Hóa")

    def test_collect_newly_unlocked_subjects_skips_already_known_or_solved(self):
        self.s.known_subjects.update({"stem_tutorial", "ly", "tin"})
        self.s.solved_subjects.add("ly")
        # anh unlocks ["su", "tin"]: tin is already known, so only "su" is newly unlocked
        newly_anh = self.s.collect_newly_unlocked_subjects("anh")
        self.assertEqual(newly_anh, ["su"])
        self.assertIn("su", self.s.known_subjects)

        # stem_tutorial unlocks ["van", "ly"]: "ly" is already solved, so only "van" is newly unlocked
        newly_stem = self.s.collect_newly_unlocked_subjects("stem_tutorial")
        self.assertEqual(newly_stem, ["van"])

        # toan unlocks ["dia", "hoa"]: dia not yet known, hoa not yet known -> both returned
        self.s.solved_subjects.add("hoa")
        newly_toan = self.s.collect_newly_unlocked_subjects("toan")
        self.assertEqual(newly_toan, ["dia"])

    def test_room_access_states_across_phases(self):
        self.s.phase = "afternoon"
        self.assertEqual(self.s.get_room_access_state("R41"), "locked_forever")
        self.assertEqual(self.s.get_room_access_state("R57"), "unlocked")
        self.assertEqual(self.s.get_room_access_state("R36"), "door_only")
        self.assertEqual(self.s.get_room_access_state("R13"), "unlocked")
        self.assertEqual(self.s.get_room_access_state("R59"), "locked")
        self.assertEqual(self.s.get_room_access_state("R38"), "locked")

        self.s.phase = "horror"
        self.assertEqual(self.s.get_room_access_state("R13"), "locked")
        self.assertEqual(self.s.get_room_access_state("R38"), "locked")
        self.s.known_subjects.update({"van", "cn_nn", "ktpl"})
        self.assertEqual(self.s.get_room_access_state("R59"), "curse")
        self.assertEqual(self.s.get_room_access_state("R13"), "curse")
        self.assertEqual(self.s.get_room_access_state("R50"), "curse")

        self.s.solved_subjects.update({"van", "anh", "cn_nn", "ktpl"})
        self.s.unlocked_rooms.update({"R59", "R13"})
        self.assertEqual(self.s.get_room_access_state("R59"), "unlocked")
        self.assertEqual(self.s.get_room_access_state("R13"), "unlocked")
        self.assertEqual(self.s.get_room_access_state("R50"), "locked_no_interior")
        self.assertEqual(self.s.get_room_access_state("R38"), "locked")

        self.s.unlocked_rooms.add("R38")
        self.assertEqual(self.s.get_room_access_state("R38"), "unlocked")


class TestQuizAndMinigames(unittest.TestCase):
    def setUp(self):
        self.s = _build_game_runtime()
        self.s.reset_game_state()

    def test_calc_quiz_ingame_cost_thresholds(self):
        self.assertEqual(self.s.calc_quiz_ingame_cost(0, 0), (45, -20))
        self.assertEqual(self.s.calc_quiz_ingame_cost(100, 95), (10, 0))
        self.assertEqual(self.s.calc_quiz_ingame_cost(100, 90), (20, -5))
        self.assertEqual(self.s.calc_quiz_ingame_cost(100, 50), (30, -10))
        self.assertEqual(self.s.calc_quiz_ingame_cost(100, 49), (45, -20))

    def test_select_quiz_questions_all_subjects(self):
        for sid in self.s.SUBJECT_META:
            qs = self.s.select_quiz_questions(sid, 5)
            expected = 3 if sid == "stem_tutorial" else 5
            self.assertEqual(len(qs), expected, f"Sai số câu chọn cho {sid}")
            for q in qs:
                self.assertEqual(len(q["choices"]), 4)
                self.assertTrue(0 <= q["ans"] <= 3)
                self.assertFalse(q["q"].startswith("Ngữ Văn:"))
                self.assertFalse(q["q"].startswith("Bài nháp STEM"))
            if sid != "stem_tutorial":
                picked_levels = {}
                for q in qs:
                    lvl = q.get("level")
                    picked_levels[lvl] = picked_levels.get(lvl, 0) + 1
                self.assertEqual(
                    picked_levels,
                    {"easy": 2, "medium": 2, "hard": 1},
                    f"Sai tỉ lệ độ khó khi random cho {sid}: {picked_levels}",
                )

        expected_pools = {
            "van": {"easy": 4, "medium": 4, "hard": 2},
            "ly": {"easy": 3, "medium": 5, "hard": 2},
            "hoa": {"easy": 4, "medium": 4, "hard": 2},
        }
        for sid, exp_dist in expected_pools.items():
            pool_levels = {}
            for q in self.s.QUIZ_BANK[sid]:
                lvl = q.get("level")
                pool_levels[lvl] = pool_levels.get(lvl, 0) + 1
            self.assertEqual(
                pool_levels,
                exp_dist,
                f"Sai phân bố độ khó trong ngân hàng câu hỏi {sid}: {pool_levels}",
            )

    def test_timing_and_push_table_minigames(self):
        self.assertEqual(self.s._eval_timing_hit(0.5, 0.08, 0.2), "green")
        self.assertEqual(self.s._eval_timing_hit(0.62, 0.08, 0.2), "yellow")
        self.assertEqual(self.s._eval_timing_hit(0.85, 0.08, 0.2), "red")

        self.assertEqual(self.s._step_timing_cursor(0.99, 1, 0.05), (1.0, -1))
        self.assertEqual(self.s._step_timing_cursor(0.01, -1, 0.05), (0.0, 1))

        tb = self.s.TimingBarState(0.02, 0.08, 0.2)
        tb.pos = 0.5
        self.assertEqual(tb.commit_hit(now=tb.last_tick), "green")
        tb.pos = 0.62
        self.assertEqual(tb.commit_hit(now=tb.last_tick), "yellow")
        tb_src = (ROOT / "game" / "minigames" / "mg_star_timing.rpy").read_text(encoding="utf-8")
        self.assertNotIn("Return(t_state.eval_hit())", tb_src)
        self.assertIn("Function(t_state.commit_hit)", tb_src)

        rough = self.s.PushTableState("rough")
        self.assertTrue(rough.move(0, -1, now=1.0))    # (2,2)->(2,1)
        self.assertTrue(rough.move(-1, 0, now=1.1))    # push (1,1) -> (0,1)
        self.assertTrue(rough.move(1, 0, now=1.2))     # (1,1)->(2,1)
        self.assertTrue(rough.move(1, 0, now=1.3))     # rapid push (3,1) -> (5,1), screech
        self.assertGreaterEqual(rough.screeches, 1)
        self.assertTrue(rough.move(-1, 0, now=3.0))    # (3,1)->(2,1)
        self.assertTrue(rough.move(0, 1, now=3.2))     # (2,1)->(2,2)
        self.assertTrue(rough.move(1, 0, now=3.8))     # push (3,2) -> (5,2)
        self.assertTrue(rough.done())

        careful = self.s.PushTableState("careful")
        self.assertTrue(careful.move(0, -1, now=1.0))
        self.assertTrue(careful.move(-1, 0, now=2.0))  # (1,1)->(0,1)
        self.assertTrue(careful.move(1, 0, now=2.5))
        self.assertTrue(careful.move(1, 0, now=3.5))   # (3,1)->(4,1)
        self.assertTrue(careful.move(1, 0, now=4.5))   # (4,1)->(5,1)
        self.assertTrue(careful.move(-1, 0, now=5.0))
        self.assertTrue(careful.move(-1, 0, now=5.5))
        self.assertTrue(careful.move(0, 1, now=6.0))
        self.assertTrue(careful.move(1, 0, now=7.0))   # (3,2)->(4,2)
        self.assertTrue(careful.move(1, 0, now=8.0))   # (4,2)->(5,2)
        self.assertTrue(careful.done())
        self.assertTrue(careful.result_dict()["perfect"])


class TestAssetResolutionAndStemBg(unittest.TestCase):
    def setUp(self):
        self.s = _build_game_runtime()
        self.s.reset_game_state()

    def test_stem_bg_candidates_resolve_to_real_files(self):
        for folder in ("afternoon", "night", "horror"):
            for done_combo in (set(), {"clean_board", "sort_boxes", "pin_poster"}):
                for tree_ok in (False, True):
                    self.s.duty_done = set(done_combo)
                    self.s.tree_decorated = tree_ok
                    for rid in ("R57_1", "R57_2"):
                        cands = self.s.get_stem_bg_candidates(rid, folder)
                        resolved = [
                            self.s.resolve_asset(f"images/bg/{folder}/{cid}", self.s.IMAGE_EXTS)
                            for cid in cands
                        ]
                        self.assertTrue(
                            any(resolved),
                            f"Không tìm thấy ảnh STEM cho {folder}/{rid}, done={done_combo}, tree={tree_ok}",
                        )
        self.assertIsNotNone(self.s.resolve_asset("images/bg/night/R57_before", self.s.IMAGE_EXTS))
        self.assertIsNotNone(self.s.resolve_asset("images/bg/night/R57_after", self.s.IMAGE_EXTS))

    def test_asset_cache_stores_hits_and_misses(self):
        self.s._ASSET_CACHE.clear()
        hit = self.s.resolve_asset("images/bg/afternoon/PGATE", self.s.IMAGE_EXTS)
        self.assertEqual(hit, "images/bg/afternoon/PGATE.webp")
        self.assertIn(("images/bg/afternoon/PGATE", self.s.IMAGE_EXTS), self.s._ASSET_CACHE)
        miss = self.s.resolve_asset("images/bg/afternoon/NO_SUCH_ROOM", self.s.IMAGE_EXTS)
        self.assertIsNone(miss)
        self.assertIn(("images/bg/afternoon/NO_SUCH_ROOM", self.s.IMAGE_EXTS), self.s._ASSET_CACHE)

    def test_mystery_bear_mishap_and_achievement(self):
        self.s.reset_game_state()
        self.s.persistent.achievements = set()
        # Chưa có gấu -> không nổ sự kiện 25%, không mở thành tựu
        self.assertFalse(self.s.should_trigger_mystery_bear_mishap(0.05))
        self.s.check_mystery_companion_achievement()
        self.assertNotIn("mystery_companion", self.s.persistent.achievements)

        # Có gấu -> xác suất < 0.25 mới nổ, >= 0.25 không nổ
        self.s.give_item("mystery_bear", 1)
        self.assertTrue(self.s.should_trigger_mystery_bear_mishap(0.24))
        self.assertFalse(self.s.should_trigger_mystery_bear_mishap(0.25))

        # Thoát nạn khi giữ gấu -> mở thành tựu mystery_companion
        self.s.check_mystery_companion_achievement()
        self.assertIn("mystery_companion", self.s.persistent.achievements)

        # Vứt gấu đi -> không còn giữ -> không nổ sự kiện nữa
        self.s.discard_inv_slot(0)
        self.assertEqual(self.s.inventory.get("mystery_bear", 0), 0)
        self.assertFalse(self.s.should_trigger_mystery_bear_mishap(0.01))

        # Stress 100% hoặc Hunger 0% do 'Ai đó' -> chuyển sang Bad Ending
        self.s.reset_game_state()
        self.assertEqual(self.s.bad_end_cause, "late")
        self.s.change_stress(100, silent=True)
        self.assertTrue(self.s.resolve_ghost_vital_ending())
        self.assertEqual(self.s.pending_ending, "bad")
        self.assertEqual(self.s.bad_end_cause, "ghost_stress")

        self.s.reset_game_state()
        self.s.change_hunger(-100, silent=True)
        self.assertTrue(self.s.resolve_ghost_vital_ending())
        self.assertEqual(self.s.pending_ending, "bad")
        self.assertEqual(self.s.bad_end_cause, "ghost_hunger")

    def test_new_sfx_assets_and_triggers(self):
        expected_sfx = (
            "clock", "door_close", "door_open", "door_locked", "drinking",
            "eating", "ghost_idle", "hud_hungry", "hud_stress", "push_big",
            "push_small", "scream", "school_bell", "solve_correct", "solve_wrong",
        )
        for name in expected_sfx:
            self.assertIsNotNone(
                self.s.resolve_asset(f"audio/sfx/{name}", self.s.AUDIO_EXTS),
                f"Thiếu file SFX mới: {name}",
            )

        played = []
        looped = []
        stopped = []
        self.s.renpy.sound.play = lambda p, channel="sound": played.append((p, channel))
        self.s.renpy.music.play = lambda p, channel="sound", **kw: looped.append((p, channel, kw.get("loop")))
        self.s.renpy.music.stop = lambda channel="sound", **kw: stopped.append(channel)

        # Cửa phòng có cửa vs ngoài trời (R39, R54)
        self.s.play_door_open("R57")
        self.s.play_door_open("R39")
        self.s.play_door_close("R54")
        self.s.play_door_close("R01")
        self.s.play_door_locked()
        self.assertEqual([p[0] for p in played], [
            "audio/sfx/door_open.ogg",
            "audio/sfx/door_close.ogg",
            "audio/sfx/door_locked.ogg",
        ])

        # Hunger <= 20 khi đi 1 bước & Stress >= 80 loop liên tục
        played.clear()
        self.s.hunger = 21
        self.s.check_hungry_step_sfx()
        self.assertEqual(played, [])
        self.s.hunger = 20
        self.s.check_hungry_step_sfx()
        self.assertEqual(played, [("audio/sfx/hud_hungry.ogg", "hud_warn")])

        self.s.sync_hud_stress_sfx(False)
        looped.clear()
        stopped.clear()
        self.s.sync_hud_stress_sfx(True)
        self.s.sync_hud_stress_sfx(True)  # không phát chồng lặp lại nếu đang bật
        self.assertEqual(looped, [("audio/sfx/hud_stress.ogg", "hud_stress", True)])
        self.s.sync_hud_stress_sfx(False)
        self.assertEqual(stopped, ["hud_stress"])

        # Ăn & uống trong Balo
        played.clear()
        self.s.reset_game_state()
        self.s.give_item("water", 1)
        self.s.give_item("bread", 1)
        self.s.use_item(0)
        self.s.use_item(1)
        self.assertEqual([p[0] for p in played], [
            "audio/sfx/drinking.ogg",
            "audio/sfx/eating.ogg",
        ])

    def test_location_bgm_by_room_and_phase(self):
        self.assertIsNotNone(self.s.resolve_asset("audio/bgm/night", self.s.AUDIO_EXTS))
        self.assertIsNotNone(self.s.resolve_asset("audio/bgm/lamp_noise", self.s.AUDIO_EXTS))
        self.assertIsNotNone(self.s.resolve_asset("audio/bgm/aternoon", self.s.AUDIO_EXTS))
        self.assertIsNotNone(self.s.resolve_asset("audio/bgm/winterwind_noise_cold", self.s.AUDIO_EXTS))

        # Phòng STEM luôn dùng lamp_noise ở mọi pha
        for ph in ("afternoon", "night", "horror"):
            self.assertEqual(self.s.get_location_bgm("R57", ph), "lamp_noise")
            self.assertEqual(self.s.get_location_bgm("R57_2", ph), "lamp_noise")

        # Các phòng khác: chiều -> aternoon, tối -> night, sau 00h (horror) -> im lặng (None)
        self.assertEqual(self.s.get_location_bgm("R01", "afternoon"), "aternoon")
        self.assertEqual(self.s.get_location_bgm("R01", "night"), "night")
        self.assertIsNone(self.s.get_location_bgm("R01", "horror"))

        # Ngoài hành lang / sân: chiều -> aternoon, tối -> night, sau 00h -> gió lạnh
        self.assertEqual(self.s.get_location_bgm("PA1", "afternoon"), "aternoon")
        self.assertEqual(self.s.get_location_bgm("PA1", "night"), "night")
        self.assertEqual(self.s.get_location_bgm("PA1", "horror"), "winterwind_noise_cold")

        # Không phát lại nếu cùng bài BGM đang chạy trên channel music
        bgm_plays = []
        bgm_stops = []
        cur_playing = [None]
        self.s.renpy.music.get_playing = lambda channel="music": cur_playing[0]
        def _fake_play(path, channel="music", **kw):
            bgm_plays.append(path)
            if channel == "music":
                cur_playing[0] = path
        def _fake_stop(channel="music", **kw):
            bgm_stops.append(channel)
            if channel == "music":
                cur_playing[0] = None
        self.s.renpy.music.play = _fake_play
        self.s.renpy.music.stop = _fake_stop

        self.s.reset_game_state()
        bgm_plays.clear()
        bgm_stops.clear()
        self.s.sync_location_bgm("PT14", "horror")
        self.s.sync_location_bgm("PA3", "horror")
        self.assertEqual(bgm_plays, ["audio/bgm/winterwind_noise_cold.ogg"])
        self.s.sync_location_bgm("R01", "horror")
        self.assertEqual(bgm_stops, ["music"])
        self.s.sync_location_bgm("R57", "horror")
        self.assertEqual(bgm_plays[-1], "audio/bgm/lamp_noise.ogg")

    def test_main_menu_music_switches_on_hidden_end(self):
        import types
        self.assertIsNotNone(self.s.resolve_asset("audio/bgm/main_menu_theme_before", self.s.AUDIO_EXTS))
        self.assertIsNotNone(self.s.resolve_asset("audio/bgm/main_menu_theme_after", self.s.AUDIO_EXTS))
        self.s.config = types.SimpleNamespace(main_menu_music="audio/bgm/main_menu_theme_before.ogg")

        self.s.persistent.achievements = set()
        self.assertEqual(self.s.sync_main_menu_music(), "main_menu_theme_before")
        self.assertEqual(self.s.config.main_menu_music, "audio/bgm/main_menu_theme_before.ogg")

        self.s.persistent.achievements = {"true_end"}
        self.assertEqual(self.s.sync_main_menu_music(), "main_menu_theme_before")

        self.s.persistent.achievements = {"hidden_end"}
        self.assertEqual(self.s.sync_main_menu_music(), "main_menu_theme_after")
        self.assertEqual(self.s.config.main_menu_music, "audio/bgm/main_menu_theme_after.ogg")

        self.s.wipe_all_game_data(restart=False)
        self.assertEqual(self.s.config.main_menu_music, "audio/bgm/main_menu_theme_before.ogg")

        # Đảm bảo trong lúc đang chơi (main_menu=False) không bao giờ phát nhạc main menu
        mm_plays = []
        self.s.renpy.music.play = lambda path, channel="music", **kw: mm_plays.append(path)
        self.s.renpy.music.get_playing = lambda channel="music": None
        self.s.main_menu = False
        self.s.play_main_menu_bgm_if_active()
        self.assertEqual(mm_plays, [])
        self.s.main_menu = True
        self.s.play_main_menu_bgm_if_active()
        self.assertEqual(mm_plays, ["audio/bgm/main_menu_theme_before.ogg"])
