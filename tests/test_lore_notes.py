"""Unit tests for core/lore_data.rpy and core/lore_engine.rpy."""
from pathlib import Path
from types import SimpleNamespace


ROOT = Path(__file__).resolve().parent.parent


def _load_lore_ns():
    ns = {
        "__": lambda s: s,
        "persistent": SimpleNamespace(
            unlocked_notes=set(),
            seen_notes=set(),
            unlocked_threads=set(),
            seen_threads=set(),
        ),
        "renpy": SimpleNamespace(notify=lambda msg: ns.setdefault("_notifies", []).append(msg)),
    }
    for rel in ("game/core/lore_data.rpy", "game/core/lore_engine.rpy"):
        lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
        code = "\n".join(line[4:] for line in lines if line.startswith("    "))
        exec(code, ns)
    return ns


class TestLoreNotesSystem:
    def test_schema_completeness_and_integrity(self):
        ns = _load_lore_ns()
        notes = ns["LORE_NOTES"]
        threads = ns["LORE_THREADS"]
        cat_map = ns["LORE_CATEGORY_MAP"]

        assert len(notes) == 18
        assert len(threads) == 4

        ids = [n["id"] for n in notes]
        assert len(ids) == len(set(ids))
        for n in notes:
            assert n["category"] in cat_map and n["category"] != "all"
            assert n["act"] == 1
            for field in ("code", "title", "source", "hint", "text"):
                val = n[field]
                assert isinstance(val, str) and val.strip()
                assert "\u2014" not in val and "\u2013" not in val
                assert "%%" not in val and "[[" not in val

        tids = [t["id"] for t in threads]
        assert len(tids) == len(set(tids))
        for t in threads:
            for nid in t.get("required_notes", ()):
                assert nid in ns["LORE_NOTE_BY_ID"], f"Missing note ref {nid}"
            for nid in t.get("required_any_notes", ()):
                assert nid in ns["LORE_NOTE_BY_ID"], f"Missing any-note ref {nid}"
            for dep in t.get("required_threads", ()):
                assert dep in ns["LORE_THREAD_BY_ID"], f"Missing thread ref {dep}"
            for field in ("code", "title", "subtitle", "summary"):
                val = t[field]
                assert "\u2014" not in val and "\u2013" not in val

    def test_unlock_synthesis_and_unread_tracking(self):
        ns = _load_lore_ns()
        unlock = ns["unlock_lore_note"]

        assert not ns["lore_has_unread"]()
        assert ns["lore_progress_stats"]() == (0, 18, 0, 4)

        # Unknown id safely ignored
        assert unlock("nonexistent") is False

        # Unlock 3 of 4 notes for Mạch I (th_nameless)
        assert unlock("n02_lights") is True
        assert len(ns["_notifies"]) == 1
        assert unlock("n02_lights") is False  # idempotent & no repeat notify
        assert len(ns["_notifies"]) == 1
        assert unlock("n03_idcard") is True
        assert "th_nameless" not in ns["persistent"].unlocked_threads
        assert unlock("n09_exam5") is True
        assert "th_nameless" in ns["persistent"].unlocked_threads
        assert ns["lore_unread_count"]() == 4  # 3 notes + 1 thread

        # Mark seen clears unread
        for nid in ("n02_lights", "n03_idcard", "n09_exam5"):
            ns["lore_mark_note_seen"](nid)
        ns["lore_mark_thread_seen"]("th_nameless")
        assert not ns["lore_has_unread"]()

        # Unlock Mạch II + Mạch III + n08_blockb -> cascades into Mạch IV
        for nid in ("n01_chalk", "n07_tea", "n11_physics"):
            unlock(nid, silent=True)
        assert "th_jasmine" in ns["persistent"].unlocked_threads

        for nid in ("n05_star", "n06_midnight", "n14_gate"):
            unlock(nid, silent=True)
        assert "th_second_birth" in ns["persistent"].unlocked_threads
        assert "th_empty_chair" not in ns["persistent"].unlocked_threads

        unlock("n08_blockb", silent=True)
        assert "th_empty_chair" in ns["persistent"].unlocked_threads
        assert ns["lore_progress_stats"]()[2:] == (4, 4)

    def test_every_lore_note_has_live_trigger_in_game(self):
        ns = _load_lore_ns()
        haystack = "\n".join(
            p.read_text(encoding="utf-8")
            for p in (ROOT / "game").rglob("*.rpy")
            if p.name not in ("lore_data.rpy", "lore_engine.rpy") and "tl" not in p.parts
        )
        missing = [
            n["id"]
            for n in ns["LORE_NOTES"]
            if f'"{n["id"]}"' not in haystack
        ]
        assert missing == [], f"Lore notes with no trigger in game/: {missing}"
