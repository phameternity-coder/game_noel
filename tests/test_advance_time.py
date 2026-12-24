"""Chạy từ root:  cd c:\\DATAMT\\game_noel  &&  py -m unittest test_advance_time -v"""
import unittest
from dataclasses import replace

from logic.advance_time import (advance_time, apply_delta, create_initial_state,
                                curse_real_seconds, start_curse_timer, remaining_seconds)
from logic.models import StoryFlags


def at(minutes, **kw):
    kw.setdefault("phase", "DECOR_HEAVY")
    return replace(create_initial_state(), game_minutes=minutes, **kw)


def has(events, t):
    return any(e.type == t for e in events)


class TestAdvanceTime(unittest.TestCase):
    def test_17_19_khong_tut_hunger(self):
        s, _ = advance_time(replace(create_initial_state(), phase_checklist_done=True), 60)
        self.assertEqual(s.hunger, 100)
        self.assertEqual(s.game_minutes, 60)

    def test_19_21_tut_10_moi_30p(self):
        s = at(120, phase_checklist_done=True)
        self.assertAlmostEqual(advance_time(s, 30)[0].hunger, 90)
        self.assertAlmostEqual(advance_time(s, 120)[0].hunger, 60)

    def test_vat_qua_21h_chi_tinh_phan_giao(self):
        s = at(230, phase_checklist_done=True)
        r, _ = advance_time(s, 20)  # 10p @20/h + 10p @5/h
        self.assertAlmostEqual(r.hunger, 100 - 10 / 60 * 20 - 10 / 60 * 5)
        self.assertAlmostEqual(r.stress, 10 / 60 * 5)

    def test_tre_han_19h_phat_va_don_viec(self):
        r, ev = advance_time(replace(create_initial_state(), phase_checklist_done=False), 130)
        self.assertGreaterEqual(r.stress, 20)
        self.assertTrue(r.carry_over)
        self.assertTrue(has(ev, "DEADLINE_PENALTY"))

    def test_buoc_nhay_lon_khong_bo_sot_00h(self):
        s = replace(at(400), phase="TREE_BUILD", phase_checklist_done=True)
        r, ev = advance_time(s, 30)
        self.assertTrue(has(ev, "RESENTMENT"))
        self.assertEqual(r.phase, "ESCAPE_HUNT")

    def test_cay_xong_khong_oan_khi(self):
        s = at(400, phase_checklist_done=True, flags=StoryFlags(tree_decorated=True))
        self.assertFalse(has(advance_time(s, 30)[1], "RESENTMENT"))

    def test_0630_rung_0645_exam_missed(self):
        s = at(800, phase="ESCAPE_HUNT", flags=StoryFlags(tree_decorated=True))
        r, ev = advance_time(s, 30)
        self.assertTrue(has(ev, "WARNING_SHAKE"))
        self.assertTrue(r.flags.exam_missed)

    def test_chet_doi_dung_ngay(self):
        r, _ = advance_time(at(130, hunger=3), 60)
        self.assertEqual(r.death_ending, "HUNGER")


class TestSurvivalAndDilation(unittest.TestCase):
    def test_clamp_va_chet_stress(self):
        self.assertEqual(apply_delta(create_initial_state(), stress=150).death_ending, "STRESS")
        self.assertEqual(apply_delta(create_initial_state(), stress=-50).stress, 0)

    def test_time_dilation(self):
        self.assertEqual(curse_real_seconds(10), 300)
        self.assertEqual(curse_real_seconds(24.5), 300)
        self.assertEqual(curse_real_seconds(25), 180)
        self.assertEqual(curse_real_seconds(49.5), 180)
        self.assertEqual(curse_real_seconds(50), 120)
        self.assertEqual(curse_real_seconds(74.5), 120)
        self.assertEqual(curse_real_seconds(75), 60)
        self.assertEqual(curse_real_seconds(99), 60)
        self.assertEqual(curse_real_seconds(100), 60)

    def test_timer_dung_deadline(self):
        deadline, total = start_curse_timer(30, now=1000.0)
        self.assertEqual(total, 180)
        self.assertEqual(remaining_seconds(deadline, 1100.0), 80)
        self.assertEqual(remaining_seconds(deadline, 9999.0), 0)


if __name__ == "__main__":
    unittest.main()