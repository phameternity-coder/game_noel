"""Kiem thu rieng cho Pipe Piano v2 va Lockpick 4 vong dong tam (R38)."""
import sys
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
if str(TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(TESTS_DIR))

from test_gameplay_logic import GAME_DIR, _build_game_runtime, _extract_init_python_blocks


def _build_minigame_runtime():
    s = _build_game_runtime()
    ns = s.__dict__
    s.renpy.Displayable = object
    s.renpy.redraw = lambda *a, **kw: None
    s.renpy.display = type("D", (), {"render": type("R", (), {"Render": lambda *a, **kw: None})()})()
    ns.setdefault("Composite", lambda *a, **kw: ("Composite", a, kw))
    ns.setdefault("AlphaMask", lambda *a, **kw: ("AlphaMask", a, kw))
    ns.setdefault("Image", lambda *a, **kw: ("Image", a, kw))

    mg_files = [
        GAME_DIR / "minigames" / "mg_pipe_piano.rpy",
        GAME_DIR / "minigames" / "mg_lockpick.rpy",
        GAME_DIR / "minigames" / "mg_trash_sort.rpy",
        GAME_DIR / "minigames" / "mg_toolbox.rpy",
        GAME_DIR / "minigames" / "mg_toolbox_shelf.rpy",
        GAME_DIR / "minigames" / "mg_decor_window.rpy",
        GAME_DIR / "minigames" / "mg_pin_poster.rpy",
    ]
    for path in mg_files:
        for blk in _extract_init_python_blocks(path):
            exec(compile(blk, str(path), "exec"), ns)

    s.reset_game_state()
    return s


class TestPipePianoV2(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()
        self.s.persistent.achievements = set()

    def test_songs_and_rewards_and_achievement(self):
        st = self.s.PipePianoState()
        self.assertEqual(len(self.s.PIPE_SONGS), 3)

        st.select_song("jingle")
        seq = [n for n, _ in st.current_song()["seq"]]
        st.trigger(7, now=1.0)
        self.assertEqual(st.step_idx, 0)
        self.assertEqual(st.streak, 0)

        t = 2.0
        for n in seq:
            st.trigger(n, now=t)
            t += 0.1
        self.assertIn("jingle", self.s.pipe_songs_done)
        self.assertEqual(self.s.inventory, {})
        self.assertNotIn("pipe_virtuoso", self.s.persistent.achievements)

        st.select_song("jingle")
        for n in seq:
            st.trigger(n, now=t)
            t += 0.1
        self.assertEqual(self.s.inventory, {})

        for sid in ("rickroll", "coffin"):
            st.select_song(sid)
            for n, _ in st.current_song()["seq"]:
                st.trigger(n, now=t)
                t += 0.1
            self.assertIn(sid, self.s.pipe_songs_done)
            self.assertEqual(self.s.inventory, {})

        self.assertIn("pipe_virtuoso", self.s.persistent.achievements)

    def test_demo_playback_ticks_and_cancels_on_user_input(self):
        st = self.s.PipePianoState()
        st.select_song("coffin")
        st.start_demo(now=10.0)
        self.assertTrue(st.demo_playing)
        self.assertEqual(st.demo_idx, 1)
        st.tick_demo(now=10.5)
        self.assertEqual(st.demo_idx, 2)
        first_note = st.current_song()["seq"][0][0]
        st.trigger(first_note, now=10.6)
        self.assertFalse(st.demo_playing)
        self.assertEqual(st.step_idx, 1)


class TestConcentricLockpick(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()
        self.s.persistent.achievements = set()

    def test_ui_attempt_pick_returns_none_and_does_not_win_at_phase1(self):
        lp = self.s.LockpickState(max_misses=3, seed=11)
        lp.needle_deg = lp.target_deg
        rv = lp.ui_attempt_pick()
        self.assertIsNone(rv)
        self.assertEqual(lp.pin_idx, 1)
        self.assertFalse(lp.won)

    def test_4_rings_difficulty_miss_drop_and_fail(self):
        lp = self.s.LockpickState(max_misses=3, seed=11)
        t = 100.0
        lp.reset_game(now=t)

        # Vong trong ngay cang nho, hep va nhanh hon
        for i in range(3):
            self.assertGreater(self.s.LOCKPICK_RADII[i], self.s.LOCKPICK_RADII[i + 1])
            self.assertGreater(self.s.LOCKPICK_ARCS[i], self.s.LOCKPICK_ARCS[i + 1])
            self.assertLess(self.s.LOCKPICK_SPEEDS[i], self.s.LOCKPICK_SPEEDS[i + 1])
        self.assertGreaterEqual(self.s.LOCKPICK_RADII[3], 70.0)

        # Mo vong 1 va vong 2
        lp.needle_deg = lp.target_deg
        self.assertTrue(lp.attempt_pick(now=t))
        self.assertEqual(lp.pin_idx, 1)
        self.assertFalse(lp.won)

        lp.needle_deg = lp.target_deg
        self.assertTrue(lp.attempt_pick(now=t))
        self.assertEqual(lp.pin_idx, 2)
        self.assertFalse(lp.won)

        # Truot -> rot 1 vong (2 -> 1)
        lp.needle_deg = (lp.target_deg + 180.0) % 360.0
        self.assertFalse(lp.attempt_pick(now=t))
        self.assertEqual(lp.pin_idx, 1)
        self.assertEqual(lp.misses, 1)

        # Hoan thanh not vong 2, 3, 4 moi thang
        for _ in range(3):
            lp.needle_deg = lp.target_deg
            self.assertTrue(lp.attempt_pick(now=t))
        self.assertTrue(lp.won)

        # 3 loi -> gay que
        bad = self.s.LockpickState(max_misses=3, seed=12)
        bad.reset_game(now=t)
        for _ in range(3):
            bad.needle_deg = (bad.target_deg + 180.0) % 360.0
            self.assertFalse(bad.attempt_pick(now=t))
        self.assertTrue(bad.failed)


class TestTrashSort(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()

    def test_place_remove_and_submit_flow(self):
        ts = self.s.TrashSortState(seed=7)
        self.assertEqual(len(ts.items), 6)
        self.assertFalse(ts.done())

        # Bo nham mon 0 vao thung khac loai, sau do lay ra va bo lai dung thung
        wrong_kind = "recycle" if ts.items[0][1] == "organic" else "organic"
        ts.select(0)
        self.assertIsNone(ts.place(wrong_kind))
        self.assertEqual(ts.choice[0], wrong_kind)
        self.assertIsNone(ts.remove_item(0))
        self.assertIsNone(ts.choice[0])

        # Xep dung ca 6 mon
        for idx, (_name, kind) in enumerate(ts.items):
            ts.select(idx)
            ts.place(kind)
        self.assertTrue(ts.done())
        self.assertFalse(ts.submitted)
        self.assertIsNone(ts.submit())
        self.assertTrue(ts.submitted)
        self.assertTrue(ts.perfect())

        # Sau khi da xac nhan thi khong lay ra duoc nua
        ts.remove_item(0)
        self.assertIsNotNone(ts.choice[0])

    def test_wrong_sort_returns_not_perfect(self):
        ts = self.s.TrashSortState(seed=3)
        for idx, (_name, kind) in enumerate(ts.items):
            ts.select(idx)
            if idx == 0:
                ts.place("recycle" if kind != "recycle" else "organic")
            else:
                ts.place(kind)
        ts.submit()
        self.assertTrue(ts.submitted)
        self.assertEqual(ts.correct_count(), 5)
        self.assertFalse(ts.perfect())


class TestToolbox(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()

    def test_pack_puzzles_all_3_solvable_without_rotation(self):
        for box_n, layout in self.s.TOOLBOX_LAYOUTS.items():
            puz = self.s.PackPuzzle(layout, seed=box_n)
            # Moi manh giu nguyen huong goc va khit hoan hao theo layout goc
            anchors = {}
            for y, row in enumerate(layout):
                for x, ch in enumerate(row):
                    if ch not in anchors:
                        anchors[ch] = (x, y)
                    else:
                        ax, ay = anchors[ch]
                        anchors[ch] = (min(ax, x), min(ay, y))
            for pid in puz.ids:
                self.assertEqual(puz.cells[pid], puz.base[pid])
                gx, gy = anchors[pid]
                self.assertTrue(puz.fits(pid, gx, gy))
                puz.place(pid, gx, gy)
            self.assertTrue(puz.done())
            puz.reset_all()
            self.assertEqual(puz.filled(), 0)

    def test_unified_shelf_rejects_wrong_slot_and_accepts_all_3(self):
        sh = self.s.ShelfPuzzle(seed=10)
        self.assertFalse(sh.done())
        for b in (1, 2, 3):
            right_slot = sh.labels.index(b)
            wrong_slot = (right_slot + 1) % 3
            self.assertFalse(sh.drop(b, wrong_slot))
            self.assertIsNone(sh.placed[b])
            self.assertTrue(sh.drop(b, right_slot))
            self.assertEqual(sh.placed[b], right_slot)
        self.assertEqual(sh.mistakes, 3)
        self.assertTrue(sh.done())


class TestDecorWindow(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()

    def test_outcome_tiers_and_pane_bounds(self):
        self.assertEqual(self.s.calc_decor_window_outcome(5)[:3], (10, 0, 0))
        self.assertEqual(self.s.calc_decor_window_outcome(9)[:3], (10, 0, 0))
        self.assertEqual(self.s.calc_decor_window_outcome(10)[:3], (15, -5, -5))
        self.assertEqual(self.s.calc_decor_window_outcome(19)[:3], (15, -5, -5))
        self.assertEqual(self.s.calc_decor_window_outcome(20)[:3], (20, -10, -10))
        self.assertEqual(self.s.calc_decor_window_outcome(30)[:3], (20, -10, -10))

        dw = self.s.DecorWindowState(seed=7)
        self.assertEqual(len(self.s.DECOR_WINDOW_PANES), 4)
        self.assertFalse(dw.can_finish())
        # Ngoài vùng 4 ô kính (cột giữa hoặc mép tường) -> từ chối
        self.assertFalse(dw.place_from_box(40, 300))
        self.assertFalse(dw.place_from_box(450, 300))
        self.assertEqual(len(dw.placed), 0)

        # Dán lần lượt vào cả 4 ô kính đến 5 sticker -> đủ điều kiện hoàn thành
        for i, (x0, y0, x1, y1) in enumerate(self.s.DECOR_WINDOW_PANES):
            self.assertTrue(dw.place_from_box((x0 + x1) // 2, (y0 + y1) // 2))
        x0, y0, x1, y1 = self.s.DECOR_WINDOW_PANES[0]
        self.assertTrue(dw.place_from_box((x0 + x1) // 2, (y0 + y1) // 2 + 40))
        self.assertEqual(len(dw.placed), 5)
        self.assertTrue(dw.can_finish())

        # Dời vị trí, hoàn tác, và chặn ở mức tối đa 30 sticker
        self.assertTrue(dw.move_placed(0, (x0 + x1) // 2, (y0 + y1) // 2 - 40))
        self.assertFalse(dw.move_placed(0, 10, 10))
        dw.undo_last()
        self.assertEqual(len(dw.placed), 4)
        self.assertFalse(dw.can_finish())

        while len(dw.placed) < self.s.DECOR_MAX_STICKERS:
            self.assertTrue(dw.place_from_box((x0 + x1) // 2, (y0 + y1) // 2))
        self.assertTrue(dw.is_full())
        self.assertFalse(dw.place_from_box((x0 + x1) // 2, (y0 + y1) // 2))


class TestPinPoster(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()

    def test_board_bounds_badge_no_overlap_and_two_modes(self):
        for mode in ("careful", "tape"):
            pp = self.s.PinPosterState(mode=mode)
            self.assertEqual(pp.mode, mode)
            self.assertFalse(pp.done())

            # Ngoài viền bảng gỗ -> từ chối
            self.assertFalse(pp.place("p1", 10, 50))
            # Đè lên huy hiệu trường (198..266, 78..146) -> từ chối
            self.assertFalse(pp.place("p1", 150, 60))

            # Đặt 3 poster ở góc trên-trái, trên-phải và phía dưới huy hiệu -> hợp lệ
            self.assertTrue(pp.place("p1", 68, 52))
            # Chồng lên p1 -> từ chối
            self.assertFalse(pp.place("p2", 90, 80))
            self.assertTrue(pp.place("p2", 270, 52))
            self.assertTrue(pp.place("p3", 170, 260))
            self.assertTrue(pp.done())

            # Dời p3 sang vị trí hợp lệ khác vẫn OK
            self.assertTrue(pp.place("p3", 140, 320))
            self.assertTrue(pp.done())

            # Gỡ gần nhất
            self.assertEqual(pp.undo_last(), "p3")
            self.assertFalse(pp.done())
