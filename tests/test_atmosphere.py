"""Unit tests for Phase 4 progressive atmosphere, speaker colors & horror FX."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATMO_RPY = ROOT / "game" / "core" / "atmosphere.rpy"


def _load_atmo_ns():
    lines = ATMO_RPY.read_text(encoding="utf-8").splitlines()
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
        exec(compile(b, str(ATMO_RPY), "exec"), ns)
    return ns


class TestAtmosphere(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.atmo = _load_atmo_ns()

    def test_speaker_palette_evolution_and_fallback(self):
        fn = self.atmo["atmo_speaker_style"]

        mc_m = fn("Bạn", "morning", 10)
        mc_n = fn("Bạn", "night", 30)
        mc_h = fn("Bạn", "horror", 50)
        mc_p = fn("Bạn", "horror", 80)
        self.assertEqual(mc_m["name_color"], "#ffe8a3")
        self.assertEqual(mc_n["name_color"], "#e2e8f0")
        self.assertEqual(mc_h["name_color"], "#f2d0d4")
        self.assertFalse(mc_h["bleed"])
        self.assertEqual(mc_p["name_color"], "#ff7b89")
        self.assertTrue(mc_p["bleed"])

        gv_m = fn("Thầy giáo", "morning", 0)
        ban_m = fn("Bạn Cùng Bàn", "morning", 0)
        sys_h = fn("Hệ Thống", "horror", 60)
        self.assertNotEqual(gv_m["name_color"], ban_m["name_color"])
        self.assertNotEqual(ban_m["name_color"], mc_m["name_color"])
        self.assertEqual(sys_h["name_color"], "#f87171")

        ghost_h = fn("A\u0336i \u0335đ\u0334ó", "horror", 70)
        self.assertEqual(ghost_h["name_color"], "#ff1e38")
        self.assertTrue(ghost_h["bleed"])
        self.assertTrue(ghost_h["glitch"])

        future_a = fn("Bác bảo vệ", "morning", 0)
        future_b = fn("Bác bảo vệ", "morning", 0)
        self.assertEqual(future_a, future_b)
        self.assertTrue(future_a["name_color"].startswith("#"))

    def test_textbox_fx_progression_and_guards(self):
        fn = self.atmo["atmo_textbox_fx"]

        morn = fn("morning", 85, 10, "A\u0336i", "máu", 0, False, False)
        self.assertEqual(morn, {"bleed": None, "crack": False, "tremble": False})

        night = fn("night", 40, 80, "Bạn", "Trời tối rồi", 200, False, False)
        self.assertIsNone(night["bleed"])
        self.assertFalse(night["crack"])
        self.assertFalse(night["tremble"])

        hor_soft = fn("horror", 65, 70, "Bạn", "Nghe tiếng bước chân lạnh lẽo", 600, False, False)
        self.assertEqual(hor_soft["bleed"], "a")
        self.assertFalse(hor_soft["crack"])

        hor_max = fn("horror", 85, 15, "A\u0336i", "CÙNG TÔI MÃI MÃI", 815, False, False)
        self.assertEqual(hor_max["bleed"], "b")
        self.assertTrue(hor_max["crack"])
        self.assertTrue(hor_max["tremble"])

        reduced = fn("horror", 85, 15, "A\u0336i", "CÙNG TÔI MÃI MÃI", 815, True, False)
        self.assertFalse(reduced["tremble"])
        self.assertEqual(reduced["bleed"], "b")

        epi = fn("horror", 95, 5, "A\u0336i", "máu", 815, False, True)
        self.assertEqual(epi, {"bleed": None, "crack": False, "tremble": False})

    def test_english_horror_keywords_and_ghost_combining_threshold(self):
        fn = self.atmo["atmo_textbox_fx"]
        en_fx = fn("horror", 60, 50, "You", "I hear footsteps and blood in the dark", 600, False, False)
        self.assertTrue(en_fx["crack"] or en_fx["bleed"] == "b")

        sp = self.atmo["atmo_speaker_style"]
        # Normal Vietnamese speaker with 2 diacritics must NOT be misclassified as ghost
        vn_norm = sp("Cô giáo", "horror", 50)
        self.assertFalse(vn_norm["glitch"])
        ghost = sp("A\u0336i \u0335đ\u0334ó", "horror", 70)
        self.assertTrue(ghost["glitch"])

        import types
        atmo = dict(self.atmo)
        atmo["store"] = types.SimpleNamespace(persistent=types.SimpleNamespace(reduce_motion=False))
        atmo["renpy"] = types.SimpleNamespace(TEXT_TEXT=0, TEXT_DISPLAYABLE=1, get_screen=lambda s: None)
        atmo["Text"] = lambda val, **kw: ("Text", val, kw)
        atmo["At"] = lambda d, tr: ("At", d, tr)
        atmo["ui_word_jitter"] = "jitter"
        atmo["ux_is_low_perf_device"] = lambda: True
        self.atmo["_atmo_tag_shk"].__globals__.update(atmo)
        shk_low = self.atmo["_atmo_tag_shk"]("shk", None, [(0, "RUN")])
        self.assertEqual(shk_low[0][0], 1)
        self.assertEqual(shk_low[0][1][0], "Text")


if __name__ == "__main__":
    unittest.main()
