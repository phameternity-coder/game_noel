"""Unit tests for Hidden Ending Google Sheet giveaway helpers."""
import re
import types
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GIVEAWAY_RPY = ROOT / "game" / "core" / "giveaway.rpy"


def _load_giveaway_ns():
    lines = GIVEAWAY_RPY.read_text(encoding="utf-8").splitlines()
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

    store = types.SimpleNamespace(
        player_name="An",
        giveaway_run_code="",
        giveaway_submitted=False,
        giveaway_sending=False,
        giveaway_status="",
        giveaway_error="",
        giveaway_name="",
        giveaway_class="",
        giveaway_school="",
    )
    ns = {
        "store": store,
        "persistent": types.SimpleNamespace(giveaway_pending=None),
        "_t": lambda s: s,
        "format_game_time": lambda: "01:45",
        "renpy": types.SimpleNamespace(
            restart_interaction=lambda: None,
            save_persistent=lambda: None,
            variant=lambda v: False,
        ),
    }
    for b in blocks:
        exec(compile(b, str(GIVEAWAY_RPY), "exec"), ns)
    return ns, store


class TestGiveaway(unittest.TestCase):
    def test_run_code_format_and_prepare(self):
        ns, store = _load_giveaway_ns()
        code = ns["giveaway_make_run_code"]("tester")
        self.assertRegex(code, r"^QH-[0-9A-F]{4}-[0-9A-F]{4}$")

        ns["giveaway_prepare_run"]()
        self.assertRegex(store.giveaway_run_code, r"^QH-[0-9A-F]{4}-[0-9A-F]{4}$")
        first_code = store.giveaway_run_code
        ns["giveaway_prepare_run"]()
        self.assertEqual(store.giveaway_run_code, first_code)
        self.assertTrue(ns["giveaway_has_pending_unsent"]())

    def test_validate_fields(self):
        ns, _ = _load_giveaway_ns()
        validate = ns["giveaway_validate_fields"]
        self.assertFalse(validate("", "11A1", "Quoc Hoc")[0])
        self.assertFalse(validate("Nguyen Van A", "   ", "Quoc Hoc")[0])
        self.assertFalse(validate("Nguyen Van A", "11A1", "")[0])
        self.assertFalse(validate("ok", "11A1", "Quoc Hoc")[0])
        self.assertFalse(validate("a   b", "11A1", "Quoc Hoc")[0])
        self.assertFalse(validate("Nguyen Van A", "1", "Quoc Hoc")[0])
        self.assertFalse(validate("Nguyen Van A", "11A1", "ab")[0])
        self.assertEqual(validate("Le An", "6A", "QHQN"), (True, ""))
        self.assertEqual(validate("Nguyen Van A", "11A1", "Quoc Hoc"), (True, ""))

    def test_build_payload(self):
        ns, _ = _load_giveaway_ns()
        payload = ns["giveaway_build_payload"]("  An  ", " 11T ", " Quoc Hoc ", "01:45", "QH-1234-ABCD")
        self.assertEqual(payload["name"], "An")
        self.assertEqual(payload["student_class"], "11T")
        self.assertEqual(payload["school"], "Quoc Hoc")
        self.assertEqual(payload["ending"], "HIDDEN ENDING")
        self.assertEqual(payload["game_time"], "01:45")
        self.assertEqual(payload["run_code"], "QH-1234-ABCD")
        self.assertEqual(payload["token"], ns["GIVEAWAY_APP_TOKEN"])

    def test_fetch_text_plain_cors_and_offline_retry(self):
        ns, store = _load_giveaway_ns()
        calls = []

        def fake_fetch_fail(url, **kwargs):
            calls.append((url, kwargs))
            raise OSError("Network unreachable")

        ns["renpy"].fetch = fake_fetch_fail
        ns["giveaway_prepare_run"]()
        saved_code = store.giveaway_run_code
        store.giveaway_name = "Nguyen Van A"
        store.giveaway_class = "11A4"
        store.giveaway_school = "THPT Quoc Hoc Quy Nhon"

        # Offline submit preserves ticket in persistent for later retry
        ns["giveaway_submit"]()
        self.assertFalse(store.giveaway_submitted)
        self.assertTrue(ns["giveaway_has_pending_unsent"]())
        self.assertIn("text/plain", calls[0][1]["content_type"])

        # Simulate reopening game after offline quit -> reload pending -> retry online
        store.giveaway_run_code = ""
        store.giveaway_name = ""
        ns["giveaway_load_pending_for_retry"]()
        self.assertEqual(store.giveaway_run_code, saved_code)
        self.assertEqual(store.giveaway_name, "Nguyen Van A")

        ns["renpy"].fetch = lambda url, **kw: '{"ok": true}'
        ns["giveaway_submit"]()
        self.assertTrue(store.giveaway_submitted)
        self.assertFalse(ns["giveaway_has_pending_unsent"]())
        self.assertIn(saved_code, ns["giveaway_format_receipt_text"]())

    def test_prepare_preserves_retry_status_and_apps_script_contract(self):
        ns, store = _load_giveaway_ns()
        ns["persistent"].giveaway_pending = {
            "run_code": "QH-ABCD-1234",
            "name": "Tran Thi B",
            "student_class": "11A2",
            "school": "THPT Quoc Hoc Quy Nhon",
            "game_time": "03:15",
            "submitted": False,
        }
        ns["giveaway_load_pending_for_retry"]()
        self.assertTrue(store.giveaway_status)
        saved_msg = store.giveaway_status
        ns["giveaway_prepare_run"]()
        self.assertEqual(store.giveaway_status, saved_msg)

        apps_script = (ROOT / "tools" / "giveaway_apps_script.js").read_text(encoding="utf-8")
        self.assertIn(ns["GIVEAWAY_APP_TOKEN"], apps_script)
        self.assertIn("duplicate: true", apps_script)
        self.assertIn("duplicate_person: true", apps_script)
        self.assertIn("EVENT_CLOSED", apps_script)
        self.assertIn("_sanitizeSheetCell", apps_script)
        self.assertIn("_studentKey", apps_script)
        self.assertIn("doPost", apps_script)
        ns["_giveaway_apply_result"](data={"ok": True, "duplicate": True}, failed=False)
        self.assertTrue(store.giveaway_submitted)
        self.assertEqual(store.giveaway_error, "")

    def test_apply_result_duplicate_person_and_closed(self):
        ns, store = _load_giveaway_ns()
        ns["giveaway_prepare_run"]()
        ns["_giveaway_apply_result"](data={"ok": True, "duplicate": True, "duplicate_person": True}, failed=False)
        self.assertTrue(store.giveaway_submitted)
        self.assertEqual(store.giveaway_error, "")
        self.assertIn("1 lần", store.giveaway_status)

        store.giveaway_submitted = False
        store.giveaway_status = ""
        ns["_giveaway_apply_result"](data={"ok": False, "closed": True}, failed=False)
        self.assertFalse(store.giveaway_submitted)
        self.assertIn("đã kết thúc", store.giveaway_error)
        self.assertTrue(ns["giveaway_has_pending_unsent"]())

    def test_plain_dict_works_when_renpy_shadows_dict(self):
        class FakeRevertableDict(dict):
            pass

        ns, store = _load_giveaway_ns()
        ns["dict"] = FakeRevertableDict
        ns["persistent"].giveaway_pending = {
            "run_code": "QH-9999-AAAA",
            "name": "Nguyen Van B",
            "student_class": "11A4",
            "school": "THPT Quoc Hoc Quy Nhon",
            "game_time": "02:30",
            "submitted": False,
        }
        self.assertTrue(ns["giveaway_has_pending_unsent"]())
        ns["giveaway_load_pending_for_retry"]()
        self.assertEqual(store.giveaway_run_code, "QH-9999-AAAA")
        self.assertEqual(store.giveaway_name, "Nguyen Van B")
        self.assertIn("02:30", ns["giveaway_format_receipt_text"]())

        captured = {}

        def fake_fetch(url, **kwargs):
            captured["data"] = kwargs["data"]
            return '{"ok": true}'

        ns["renpy"].fetch = fake_fetch
        ns["persistent"].giveaway_pending = {
            "run_code": "QH-9999-AAAA",
            "name": "Nguyen Van B",
            "student_class": "11A4",
            "school": "THPT Quoc Hoc Quy Nhon",
            "game_time": "02:30",
            "submitted": False,
        }
        ns["giveaway_submit"]()
        self.assertIn(b'"game_time": "02:30"', captured["data"])
        self.assertTrue(store.giveaway_submitted)
        self.assertFalse(ns["giveaway_has_pending_unsent"]())
