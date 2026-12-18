"""Unit tests cho Web Cookie lưu tiến trình (< 1 KB), gợi ý xoay ngang Mobile/Tablet (5s) & iOS Fullscreen guard."""
import types
import unittest
from pathlib import Path

from tests.test_project_integrity import _extract_init_python_blocks

ROOT = Path(__file__).resolve().parent.parent
UX_RPY = ROOT / "game" / "core" / "web_mobile_ux.rpy"


def _load_ux_namespace(variants=None, android=False, ios=False, js_int_rv=0):
    variants = set(variants or ())
    pers = types.SimpleNamespace(
        rotate_hint_seen=False,
        web_cookie_consent=None,
        reduce_motion=False,
        achievements=set(),
        unlocked_notes=set(),
        giveaway_pending=None,
    )
    store = types.SimpleNamespace(
        _preferences=types.SimpleNamespace(language=None),
        persistent=pers,
    )
    shown_screens = set()
    notifications = []
    js_calls = []

    class FakeRenpy:
        def __init__(self):
            self.android = android
            self.ios = ios

        def variant(self, name):
            return name in variants

        def show_screen(self, name):
            shown_screens.add(name)

        def hide_screen(self, name):
            shown_screens.discard(name)

        def get_screen(self, name):
            return name if name in shown_screens else None

        def notify(self, msg):
            notifications.append(msg)

        def save_persistent(self):
            pass

        def restart_interaction(self):
            pass

        def change_language(self, lang):
            store._preferences.language = lang

    ns = {
        "renpy": FakeRenpy(),
        "store": store,
        "persistent": pers,
        "_t": lambda s: s,
    }
    for blk in _extract_init_python_blocks(UX_RPY):
        exec(compile(blk, str(UX_RPY), "exec"), ns)

    ns["_ux_run_js_int"] = lambda code, default=0: js_int_rv
    ns["_ux_run_js"] = lambda code: (js_calls.append(code) or True)
    ns["_ux_run_js_str"] = lambda code, default="": ""
    ns["_shown_screens"] = shown_screens
    ns["_js_calls"] = js_calls
    ns["_notifications"] = notifications
    return ns


class TestWebMobileUx(unittest.TestCase):
    def test_rotate_hint_desktop_pc_hidden(self):
        ns = _load_ux_namespace(variants={"pc"})
        self.assertFalse(ns["ux_is_mobile_or_tablet"]())
        self.assertFalse(ns["ux_should_show_rotate_hint"]())

    def test_rotate_hint_android_apk_shows_once_then_never(self):
        ns = _load_ux_namespace(variants={"android", "touch"}, android=True)
        self.assertTrue(ns["ux_is_mobile_or_tablet"]())
        self.assertTrue(ns["ux_should_show_rotate_hint"]())
        ns["ux_on_main_menu_show"]()
        self.assertIn("rotate_landscape_hint_screen", ns["_shown_screens"])
        ns["ux_dismiss_rotate_hint"]()
        self.assertNotIn("rotate_landscape_hint_screen", ns["_shown_screens"])
        self.assertTrue(ns["persistent"].rotate_hint_seen)
        self.assertFalse(ns["ux_should_show_rotate_hint"]())

    def test_rotate_hint_web_ipad_coarse_pointer_detected(self):
        ns = _load_ux_namespace(variants={"web"}, js_int_rv=1)
        self.assertTrue(ns["ux_is_mobile_or_tablet"]())
        self.assertTrue(ns["ux_should_show_rotate_hint"]())

    def test_cookie_payload_under_1kb_and_roundtrip_restore(self):
        ns = _load_ux_namespace(variants={"web"})
        p = ns["persistent"]
        p.rotate_hint_seen = True
        p.reduce_motion = True
        p.achievements = {"ending_true", "ending_hidden", "speedrun_night"}
        p.unlocked_notes = {f"N{i:02d}" for i in range(1, 19)}
        p.giveaway_pending = {
            "run_code": "QH-1234-ABCD",
            "name": "Nguyen Van A",
            "student_class": "11A1",
            "school": "THPT Quoc Hoc Quy Nhon",
            "submitted": False,
        }
        encoded = ns["web_cookie_build_payload"]()
        self.assertLessEqual(len(encoded.encode("ascii")), 1024)

        ns2 = _load_ux_namespace(variants={"web"})
        data = ns2["web_cookie_parse_payload"](encoded)
        self.assertIsNotNone(data)
        self.assertTrue(ns2["web_cookie_apply_payload"](data))
        p2 = ns2["persistent"]
        self.assertTrue(p2.web_cookie_consent)
        self.assertTrue(p2.rotate_hint_seen)
        self.assertTrue(p2.reduce_motion)
        self.assertIn("ending_hidden", p2.achievements)
        self.assertEqual(len(p2.unlocked_notes), 18)
        self.assertEqual(p2.giveaway_pending["run_code"], "QH-1234-ABCD")

    def test_cookie_decline_writes_no_data_and_hides_prompt(self):
        ns = _load_ux_namespace(variants={"web"})
        self.assertTrue(ns["web_cookie_should_prompt"]())
        ns["ux_on_main_menu_show"]()
        self.assertIn("web_cookie_consent_screen", ns["_shown_screens"])
        ns["web_cookie_decline"]()
        self.assertNotIn("web_cookie_consent_screen", ns["_shown_screens"])
        self.assertFalse(ns["web_cookie_should_prompt"]())
        self.assertFalse(ns["web_cookie_sync_if_allowed"]())

    def test_cookie_accept_writes_compact_cookie_and_stops_prompt(self):
        ns = _load_ux_namespace(variants={"web"})
        ns["web_cookie_accept"]()
        self.assertTrue(ns["persistent"].web_cookie_consent)
        self.assertFalse(ns["web_cookie_should_prompt"]())
        self.assertTrue(any("qhqn_noel_p=" in c for c in ns["_js_calls"]))

    def test_fullscreen_guard_blocks_ios_web_and_allows_pc(self):
        ns_pc = _load_ux_namespace(variants={"pc"})
        self.assertTrue(ns_pc["ux_can_fullscreen"]())
        self.assertFalse(ns_pc["ux_is_mobile_web"]())

        ns_ios = _load_ux_namespace(variants={"web", "touch"}, js_int_rv=0)
        self.assertFalse(ns_ios["ux_can_fullscreen"]())
        self.assertTrue(ns_ios["ux_is_mobile_web"]())

        ns_web_pc = _load_ux_namespace(variants={"web"}, js_int_rv=0)
        ns_web_pc["_ux_run_js_int"] = lambda code, default=0: 1 if "fullscreenEnabled" in code else 0
        self.assertTrue(ns_web_pc["ux_can_fullscreen"]())
        self.assertFalse(ns_web_pc["ux_is_mobile_web"]())

    def test_early_mobile_variants_normalization_covers_6_5_inch_android_and_browsers(self):
        mv_rpy = ROOT / "game" / "core" / "00_mobile_variants.rpy"
        ns = {
            "renpy": types.SimpleNamespace(android=False, ios=False, emscripten=False, variant=lambda v: False),
            "config": types.SimpleNamespace(variants=["large", "pc"]),
            "persistent": types.SimpleNamespace(low_perf_mode="auto"),
        }
        for block in _extract_init_python_blocks(mv_rpy):
            exec(block, ns)
        norm = ns["_normalize_mobile_variants"]

        # 6.7" Android phone (Ren'Py SDK wrongly tagged tablet/medium instead of small!)
        v_apk = norm(["medium", "tablet", "touch", "android", "mobile"], is_android=True, diag_inches=6.7, min_side_inches=2.9)
        self.assertIn("small", v_apk)
        self.assertIn("phone", v_apk)
        self.assertIn("touch", v_apk)

        # 10.5" Android tablet stays medium/tablet without forcing small
        v_tab = norm(["medium", "tablet", "touch", "android", "mobile"], is_android=True, diag_inches=10.5, min_side_inches=6.2)
        self.assertNotIn("small", v_tab)
        self.assertIn("touch", v_tab)

        # Non-Chrome Android browser on Web (SamsungBrowser/Firefox/Opera/CocCoc)
        v_web = norm(["large", "web"], is_web=True, web_is_mobile=True, web_is_touch=True, web_min_css_side=390)
        self.assertIn("small", v_web)
        self.assertIn("touch", v_web)
        self.assertIn("mobile", v_web)

        # Desktop PC remains completely untouched
        v_pc = norm(["large", "pc"], is_android=False, is_ios=False, is_web=False)
        self.assertEqual(v_pc, ["large", "pc"])

    def test_low_perf_mode_toggle_and_auto_detection(self):
        mv_rpy = ROOT / "game" / "core" / "00_mobile_variants.rpy"
        pers = types.SimpleNamespace(low_perf_mode="auto")
        ns = {
            "renpy": types.SimpleNamespace(android=False, ios=False, emscripten=False, variant=lambda v: v in ("web", "mobile", "touch")),
            "config": types.SimpleNamespace(variants=["web", "mobile", "touch"]),
            "persistent": pers,
            "ux_is_mobile_or_tablet": lambda: True,
        }
        for block in _extract_init_python_blocks(mv_rpy):
            exec(block, ns)
        self.assertTrue(ns["ux_is_low_perf_device"]())
        ns["ux_cycle_low_perf_mode"]()
        self.assertEqual(pers.low_perf_mode, "on")
        self.assertTrue(ns["ux_is_low_perf_device"]())
        ns["ux_cycle_low_perf_mode"]()
        self.assertEqual(pers.low_perf_mode, "off")
        self.assertFalse(ns["ux_is_low_perf_device"]())
        ns["ux_cycle_low_perf_mode"]()
        self.assertEqual(pers.low_perf_mode, "auto")

