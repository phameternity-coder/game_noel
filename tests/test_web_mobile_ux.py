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

    def test_dual_localstorage_and_cookie_writes_and_reads(self):
        ns = _load_ux_namespace(variants={"web"})
        ns["web_cookie_accept"]()
        joined = "\n".join(ns["_js_calls"])
        self.assertIn("qhqn_noel_p_v1", joined)
        self.assertIn("localStorage.setItem", joined)
        self.assertIn("qhqn_noel_p=", joined)

    def test_simple_save_helper_summary_mirror_and_restore(self):
        import tempfile

        save_rpy = ROOT / "game" / "core" / "save_simple.rpy"
        with tempfile.TemporaryDirectory() as tmpdir:
            ls_mem = {}
            saved_slots = {}
            notifs = []

            class FakeRenpy:
                def variant(self, name):
                    return name == "web"

                def save(self, slot, extra_info=""):
                    p = Path(tmpdir) / f"{slot}-LT1.save"
                    p.write_bytes(b"FAKE_SAVE_BYTES_" + slot.encode("utf-8"))
                    saved_slots[slot] = extra_info

                def can_load(self, slot):
                    return (Path(tmpdir) / f"{slot}-LT1.save").exists()

                def newest_slot(self, regexp=None):
                    return "quick-1" if self.can_load("quick-1") else None

                def slot_mtime(self, slot):
                    return 1700000000

                def slot_json(self, slot):
                    return {"_save_name": saved_slots.get(slot, "")}

                def unlink_save(self, slot):
                    p = Path(tmpdir) / f"{slot}-LT1.save"
                    if p.exists():
                        p.unlink()

                def scan_saved_games(self):
                    pass

                def restart_interaction(self):
                    pass

                def notify(self, msg):
                    notifs.append(msg)

            def fake_run_js(code):
                import re

                if "localStorage.setItem(" in code:
                    m = re.search(r'setItem\("([^"]+)",("(?:[^"\\]|\\.)*")\)', code)
                    if m:
                        import json as _j
                        ls_mem[m.group(1)] = _j.loads(m.group(2))
                if "localStorage.removeItem(" in code:
                    ls_mem.pop("qhqn_noel_save_v1", None)
                return True

            def fake_run_js_str(code, default=""):
                return ls_mem.get("qhqn_noel_save_v1", default)

            ns = {
                "renpy": FakeRenpy(),
                "store": types.SimpleNamespace(current_room="PT14", save_name=""),
                "config": types.SimpleNamespace(savedir=tmpdir),
                "format_game_time": lambda: "17:30",
                "get_phase_label": lambda: "Chiều",
                "get_loc_name": lambda r: "Phòng STEM",
                "_t": lambda s: s,
                "_ux_run_js": fake_run_js,
                "_ux_run_js_str": fake_run_js_str,
                "FileLoad": lambda slot_name, confirm=True, slot=False: ("load", slot_name, confirm, slot),
                "NullAction": lambda: ("null",),
            }
            for blk in _extract_init_python_blocks(save_rpy):
                exec(compile(blk, str(save_rpy), "exec"), ns)

            ns["ux_quick_save_now"]()
            self.assertEqual(ns["ux_build_save_summary"](), "17:30 - Chiều - Phòng STEM")
            self.assertTrue(ns["ux_has_any_save"]())
            self.assertIn("qhqn_noel_save_v1", ls_mem)
            # ux_continue_latest_action MUST pass slot=True so Ren'Py does not prepend page prefix!
            act = ns["ux_continue_latest_action"]()
            self.assertEqual(act[0], "load")
            self.assertEqual(act[1], "quick-1")
            self.assertTrue(act[3], "FileLoad must be called with slot=True")

            # Simulate browser wiping IDBFS file while localStorage survives
            (Path(tmpdir) / "quick-1-LT1.save").unlink()
            ns["ux_refresh_save_cache"](force=True)
            self.assertFalse(ns["ux_slot_exists"]("quick-1"))
            ns["_UX_SAVE_RESTORED"] = False
            self.assertTrue(ns["ux_restore_web_save_if_needed"]())
            self.assertTrue(ns["ux_slot_exists"]("quick-1"))

            # Delete removes both file and mirror
            ns["ux_delete_save_slot"]("quick-1")
            self.assertFalse(ns["ux_slot_exists"]("quick-1"))
            self.assertNotIn("qhqn_noel_save_v1", ls_mem)

    def test_patch_web_build_has_dynamic_dpr_and_syncfs_hooks(self):
        src = (ROOT / "tools" / "patch_web_build.py").read_text(encoding="utf-8")
        self.assertIn("recomputeDpr", src)
        self.assertIn("maxPx = 750000", src)
        self.assertIn("isIOS", src)
        self.assertIn("__qhqnSyncFs", src)
        self.assertIn("__qhqnMirrorSave", src)
        self.assertIn("__qhqnRestoreSave", src)
        self.assertIn("visibilitychange", src)
        self.assertIn("pagehide", src)

    def test_web_mobile_runtime_guards_b3_b4_b5_b6(self):
        chars = (ROOT / "game" / "core" / "characters.rpy").read_text(encoding="utf-8")
        self.assertIn("ux_is_mobile_web", chars)
        dlg = (ROOT / "game" / "ui" / "screens" / "dialogue.rpy").read_text(encoding="utf-8")
        self.assertIn("ui_effective_reduce_motion", dlg)
        styles = (ROOT / "game" / "ui" / "screens" / "styles.rpy").read_text(encoding="utf-8")
        self.assertIn("ux_is_mobile_web", styles)
        opts = (ROOT / "game" / "options.rpy").read_text(encoding="utf-8")
        self.assertIn("config.framerate = 30", opts)
        self.assertIn("config.window_show_transition = None", opts)
        self.assertNotIn("config.gl_powersave", opts)

    def test_save_load_slot_true_and_merged_continue_menu(self):
        import re

        for path in (
            ROOT / "game" / "core" / "save_simple.rpy",
            ROOT / "game" / "ui" / "screens" / "game_menu.rpy",
        ):
            src = path.read_text(encoding="utf-8")
            for m in re.finditer(r"\b(FileLoad|FileScreenshot)\(([^\n]+)", src):
                call = m.group(0)
                self.assertIn("slot=True", call, f"{path.name} missing slot=True in {call}")

        mm = (ROOT / "game" / "ui" / "screens" / "main_menu.rpy").read_text(encoding="utf-8")
        self.assertNotIn("Tải game", mm)
        self.assertIn("Tiếp tục chơi", mm)

        gm = (ROOT / "game" / "ui" / "screens" / "game_menu.rpy").read_text(encoding="utf-8")
        self.assertIn('use file_slots(_("Tiếp tục chơi"))', gm)
        self.assertLessEqual(len(gm.splitlines()), 500)

        for mg_name in ("mg_decor_window.rpy", "mg_tree_ornaments.rpy"):
            mg_src = (ROOT / "game" / "minigames" / mg_name).read_text(encoding="utf-8")
            self.assertNotIn('textbutton _("Đổi mẫu"):', mg_src)
            self.assertIn("Bốc mẫu khác", mg_src)

    def test_cookie_roundtrip_works_when_renpy_shadows_dict_and_list(self):
        class FakeRevertableDict(dict):
            pass

        class FakeRevertableList(list):
            pass

        ns = _load_ux_namespace(variants={"web"})
        ns["dict"] = FakeRevertableDict
        ns["list"] = FakeRevertableList
        p = ns["persistent"]
        p.rotate_hint_seen = True
        p.reduce_motion = True
        p.achievements = {"ending_true", "ending_hidden"}
        p.unlocked_notes = {"N01", "N02"}
        p.giveaway_pending = {
            "run_code": "QH-5678-WXYZ",
            "name": "Nguyen Van A",
            "student_class": "11A4",
            "school": "THPT Quoc Hoc Quy Nhon",
            "submitted": False,
        }
        encoded = ns["web_cookie_build_payload"]()
        self.assertIn("%22g%22", encoded)

        ns2 = _load_ux_namespace(variants={"web"})
        ns2["dict"] = FakeRevertableDict
        ns2["list"] = FakeRevertableList
        data = ns2["web_cookie_parse_payload"](encoded)
        self.assertIsNotNone(data)
        self.assertTrue(ns2["web_cookie_apply_payload"](data))
        p2 = ns2["persistent"]
        self.assertTrue(p2.web_cookie_consent)
        self.assertIn("ending_hidden", p2.achievements)
        self.assertIn("N02", p2.unlocked_notes)
        self.assertEqual(p2.giveaway_pending["run_code"], "QH-5678-WXYZ")

    def test_mobile_variants_shadowed_list_and_desktop_opera_coccoc_excluded(self):
        class FakeRevertableList(list):
            pass

        mv_rpy = ROOT / "game" / "core" / "00_mobile_variants.rpy"
        ns = {
            "list": FakeRevertableList,
            "renpy": types.SimpleNamespace(android=False, ios=False, emscripten=False, variant=lambda v: False),
            "config": types.SimpleNamespace(variants=["large", "web"]),
            "persistent": types.SimpleNamespace(low_perf_mode="auto"),
        }
        for block in _extract_init_python_blocks(mv_rpy):
            exec(block, ns)

        # builtins.list must still be recognized even when Ren'Py shadows `list`
        out = ns["_normalize_mobile_variants"](["large", "web"], is_web=True, web_is_mobile=True, web_is_touch=True, web_min_css_side=390)
        self.assertIn("small", out)
        self.assertIn("mobile", out)
        self.assertIn("touch", out)

        # Bare desktop Opera/CocCoc tokens must not be in mobile UA regexes
        mv_src = mv_rpy.read_text(encoding="utf-8")
        web_src = (ROOT / "game" / "core" / "web_mobile_ux.rpy").read_text(encoding="utf-8")
        patch_src = (ROOT / "tools" / "patch_web_build.py").read_text(encoding="utf-8")
        for label, src in (("00_mobile_variants.rpy", mv_src), ("web_mobile_ux.rpy", web_src), ("patch_web_build.py", patch_src)):
            self.assertNotIn("OPR|", src, f"Bare OPR| found in {label}")
            self.assertNotIn("|Opera|", src, f"Bare |Opera| found in {label}")
            self.assertNotIn("|CocCoc", src, f"Bare |CocCoc found in {label}")

    def test_cookie_low_perf_lore_threads_and_hidden_end_music(self):
        ns = _load_ux_namespace(variants={"web"})
        synced = []
        music_calls = []
        ns["sync_lore_threads"] = lambda silent=True: synced.append(silent)
        ns["sync_main_menu_music"] = lambda: music_calls.append("sync")
        ns["play_main_menu_bgm_if_active"] = lambda: music_calls.append("play")

        ns["persistent"].low_perf_mode = "off"
        ns["persistent"].unlocked_notes = {"n01_chalk"}
        ns["persistent"].achievements = {"hidden_end"}
        encoded = ns["web_cookie_build_payload"]()
        self.assertIn("%22lp%22", encoded)

        ns2 = _load_ux_namespace(variants={"web"})
        ns2["sync_lore_threads"] = lambda silent=True: synced.append(silent)
        ns2["sync_main_menu_music"] = lambda: music_calls.append("sync")
        ns2["play_main_menu_bgm_if_active"] = lambda: music_calls.append("play")
        data = ns2["web_cookie_parse_payload"](encoded)
        self.assertTrue(ns2["web_cookie_apply_payload"](data))
        self.assertEqual(ns2["persistent"].low_perf_mode, "off")
        self.assertTrue(synced)
        self.assertIn("sync", music_calls)
        self.assertIn("play", music_calls)

    def test_wrapped_save_and_flush_fallback_and_patch_markers(self):
        save_src = (ROOT / "game" / "core" / "save_simple.rpy").read_text(encoding="utf-8")
        self.assertIn("_orig_save(filename, extra_info, *args, **kwargs)", save_src)
        self.assertIn("ux_clear_all_web_save_mirrors", save_src)
        self.assertIn('return "native"', save_src)
        self.assertIn("os.makedirs(sdir, exist_ok=True)", save_src)

        actions_src = (ROOT / "game" / "core" / "state" / "actions.rpy").read_text(encoding="utf-8")
        self.assertIn('hasattr(val, "clear")', actions_src)
        self.assertIn("ux_clear_all_web_save_mirrors", actions_src)
        self.assertIn("ux_reset_session_flags", actions_src)

        patch_src = (ROOT / "tools" / "patch_web_build.py").read_text(encoding="utf-8")
        self.assertIn("--qhqn-vw", patch_src)
        self.assertIn("--qhqn-vh", patch_src)
        self.assertIn("mkdirTree", patch_src)
        self.assertIn("_qhqnSyncPending", patch_src)
        self.assertIn("pointerType", patch_src)



