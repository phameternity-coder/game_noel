"""Unit tests for Phase 3 easter eggs & uncanny micro-detail helpers."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EASTER_RPY = ROOT / "game" / "core" / "easter_eggs.rpy"


def _load_easter_ns():
    lines = EASTER_RPY.read_text(encoding="utf-8").splitlines()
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
    ns = {}
    for b in blocks:
        exec(compile(b, str(EASTER_RPY), "exec"), ns)
    return ns


class TestEasterEggs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ee = _load_easter_ns()

    def test_main_menu_profile_states(self):
        fn = self.ee["ee_main_menu_profile"]
        fresh = fn(set())
        self.assertEqual(fresh["marginalia"], "")
        self.assertFalse(fresh["red_accent"])

        fail = fn({"bad_end"})
        self.assertIn("TRỰC NHẬT CHƯA XONG", fail["tag"])
        self.assertTrue(len(fail["marginalia"]) > 0)

        h2 = fn({"h2so4_end"})
        self.assertIn("PHÒNG THÍ NGHIỆM", h2["tag"])

        surv = fn({"survival_end"})
        self.assertIn("TRỐN KHỎI", surv["tag"])

        true_p = fn({"true_end"})
        self.assertIn("BÌNH MINH", true_p["tag"])
        self.assertFalse(true_p["red_accent"])

        hid = fn({"hidden_end", "true_end"})
        self.assertIn("NGƯỜI GÁC ĐÊM MỚI", hid["tag"])
        self.assertTrue(hid["red_accent"])

        all12 = fn({
            "true_end", "survival_end", "bad_end", "stress_end", "hunger_end",
            "hidden_end", "h2so4_end", "speedrunner", "scholar",
            "pipe_virtuoso", "steady_heart", "mystery_companion",
        })
        self.assertIn("HỒ SƠ KHÉP LẠI", all12["tag"])
        self.assertTrue(all12["red_accent"])

    def test_credits_replay_mode_unlock_order(self):
        fn = self.ee["ee_credits_replay_mode"]
        self.assertIsNone(fn(set()))
        self.assertIsNone(fn({"survival_end"}))
        self.assertEqual(fn({"true_end"}), "true")
        self.assertEqual(fn({"hidden_end"}), "hidden")
        self.assertEqual(fn({"true_end", "hidden_end"}), "hidden")

    def test_ending_hints_cover_all_7_endings(self):
        fn = self.ee["ee_ending_hint"]
        self.assertIn("02:00", fn("HIDDEN ENDING", {"hidden_end"}, True, 3, 4, 8))
        self.assertIn("bình minh", fn("HIDDEN ENDING", {"hidden_end", "speedrunner"}, True, 3, 4, 8))

        self.assertIn("bụi", fn("TRUE ENDING", {"true_end"}, False, 0, 4, 8))
        self.assertIn("kỷ vật", fn("TRUE ENDING", {"true_end"}, True, 1, 4, 8))
        self.assertIn("căng thẳng", fn("TRUE ENDING", {"true_end"}, True, 3, 4, 8))
        self.assertIn("Quốc Học", fn("TRUE ENDING", {"true_end", "hidden_end"}, True, 3, 4, 8))

        self.assertIn("8 dãy phòng phụ", fn("SURVIVAL ENDING", {"survival_end"}, False, 0, 4, 2))
        self.assertIn("06:45", fn("BAD ENDING", {"bad_end"}, False, 0, 1, 0))
        self.assertIn("Hít thở", fn("STRESS ENDING", {"stress_end"}, False, 0, 1, 0))
        self.assertIn("bánh kẹo", fn("HUNGER ENDING", {"hunger_end"}, False, 0, 1, 0))
        self.assertIn("Hóa", fn("H2SO4 ENDING", {"h2so4_end"}, False, 0, 1, 0))

    def test_phone_carrier_priority(self):
        fn = self.ee["ee_phone_carrier"]
        self.assertEqual(fn("afternoon", 10, 100, False, set()), ("Quốc Học", False))
        self.assertEqual(fn("horror", 40, 600, False, set()), ("Không có tín hiệu", False))
        self.assertEqual(fn("horror", 40, 810, False, set()), ("06:45 // SẮP HẾT GIỜ", True))
        self.assertEqual(fn("horror", 90, 700, False, set()), ("ĐỪNG QUAY LẠI", True))
        self.assertEqual(fn("horror", 40, 700, True, set()), ("STEM // ĐANG GỌI...", True))
        self.assertEqual(fn("horror", 40, 700, True, {"hidden_end"}), ("Không có tín hiệu", False))

    def test_map_whispers_and_notes(self):
        mw = self.ee["ee_map_room_whisper"]
        self.assertIn("nghiêng", mw("R57", "afternoon", False, False, set(), 10))
        self.assertEqual(mw("PC3", "horror", False, False, set(), 50), "")
        self.assertIn("2512", mw("R57", "horror", True, True, set(), 50))
        self.assertIn("ánh nhìn", mw("R57", "horror", False, True, set(), 50))
        self.assertIn("hắc", mw("R55", "horror", False, False, set(), 50))
        self.assertIn("gầm bàn", mw("R59", "horror", False, False, set(), 50))
        self.assertIn("trống không", mw("R59", "horror", False, False, {"key_exam_5"}, 50))
        self.assertIn("Bộ môn", mw("R38", "horror", False, False, set(), 50))
        self.assertIn("trà nhài", mw("R40", "horror", False, False, set(), 50))
        self.assertIn("sổ điểm danh", mw("R47", "horror", False, False, set(), 50))
        self.assertIn("4 số", mw("PGATE", "horror", False, False, set(), 50))
        self.assertIn("đã mở", mw("PGATE", "horror", True, False, set(), 50))

        self.assertIn("lau sạch", self.ee["ee_about_peek_note"](set()))
        self.assertIn("dòng cuối", self.ee["ee_about_peek_note"]({"hidden_end"}))
        self.assertIn("hàng ghế cuối", self.ee["ee_history_margin_note"](set(), "horror", 80))
        self.assertEqual(self.ee["ee_save_footer_note"]("horror", 50), "")
        self.assertTrue(len(self.ee["ee_save_footer_note"]("horror", 75)) > 0)

    def test_clock_flicker_and_gallery_unlock(self):
        clk = self.ee["ee_clock_display"]
        self.assertEqual(clk("06:32", "horror", 812, 70, False, 0), "06:32")
        self.assertEqual(clk("06:32", "horror", 812, 70, False, 9), "06:45")
        self.assertEqual(clk("06:32", "horror", 812, 70, True, 9), "06:32")
        self.assertEqual(clk("05:00", "horror", 720, 70, False, 9), "05:00")

        gal = self.ee["ee_gallery_extra_unlocked"]
        self.assertFalse(gal("afternoon", False, set(), set()))
        self.assertFalse(gal("afternoon", True, set(), set()))
        self.assertFalse(gal("horror", False, set(), set()))
        self.assertFalse(gal("afternoon", False, {"key_id_card"}, set()))
        self.assertFalse(gal("horror", True, {"key_id_card"}, {"bad_end", "stress_end"}))
        self.assertTrue(gal("afternoon", False, set(), {"true_end"}))
        self.assertTrue(gal("afternoon", False, set(), {"survival_end"}))
        self.assertTrue(gal("afternoon", False, set(), {"hidden_end"}))

        is_p = self.ee["ee_is_peek"]
        tog_p = self.ee["ee_toggle_peek"]
        rst_p = self.ee["ee_reset_peek"]
        rst_p("about")
        self.assertFalse(is_p("about"))
        self.assertIsNone(tog_p("about"))
        self.assertTrue(is_p("about"))
        rst_p("about")
        self.assertFalse(is_p("about"))


if __name__ == "__main__":
    unittest.main()
