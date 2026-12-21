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
    ns.setdefault("HBox", lambda *a, **kw: ("HBox", a, kw))
    ns.setdefault("FONT_DISPLAY_FALLBACK", "Lora-Bold.ttf")
    ns.setdefault("FONT_HAND_FALLBACK", "PatrickHand-Regular.ttf")
    ns.setdefault("FONT_MONO_BOLD", "JetBrainsMono-Bold.ttf")

    mg_files = [
        GAME_DIR / "minigames" / "mg_pipe_songs.rpy",
        GAME_DIR / "minigames" / "mg_pipe_piano.rpy",
        GAME_DIR / "minigames" / "mg_lockpick.rpy",
        GAME_DIR / "minigames" / "mg_trash_sort.rpy",
        GAME_DIR / "minigames" / "mg_toolbox.rpy",
        GAME_DIR / "minigames" / "mg_toolbox_shelf.rpy",
        GAME_DIR / "minigames" / "mg_decor_window.rpy",
        GAME_DIR / "minigames" / "mg_pin_poster.rpy",
        GAME_DIR / "minigames" / "mg_ghost_heartbeat.rpy",
        GAME_DIR / "minigames" / "mg_tree_ornaments.rpy",
        GAME_DIR / "minigames" / "mg_wipe_board.rpy",
        GAME_DIR / "minigames" / "chrome_dino" / "sprites.rpy",
        GAME_DIR / "minigames" / "chrome_dino" / "engine.rpy",
        GAME_DIR / "phone" / "app_flappy.rpy",
        GAME_DIR / "ui" / "screens" / "credits.rpy",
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

        for sid in ("rickroll", "yi_jian_mei"):
            st.select_song(sid)
            for n, _ in st.current_song()["seq"]:
                st.trigger(n, now=t)
                t += 0.1
            self.assertIn(sid, self.s.pipe_songs_done)
            self.assertEqual(self.s.inventory, {})

        self.assertIn("pipe_virtuoso", self.s.persistent.achievements)
        # Meme free-play songs (10 songs) grant no achievement/stat reward
        self.assertEqual(len(self.s.PIPE_MEME_SONGS), 10)
        st.select_song("do_toc_2")
        for n, _ in st.current_song()["seq"]:
            st.trigger(n, now=t)
            t += 0.1
        self.assertNotIn("do_toc_2", self.s.pipe_songs_done)

    def test_demo_playback_ticks_and_cancels_on_user_input(self):
        st = self.s.PipePianoState()
        st.select_song("yi_jian_mei")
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
        self.assertIsNone(dw.ui_undo_last())
        self.assertEqual(len(dw.placed), 3)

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

            # Gỡ gần nhất (ui_undo_last phải trả None để Function() không thoát screen)
            self.assertIsNone(pp.ui_undo_last())
            self.assertFalse(pp.done())


class TestGhostHeartbeat(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()

    def _advance_to(self, st, target_elapsed, now_ref):
        while st.elapsed < target_elapsed:
            step = min(0.04, target_elapsed - st.elapsed)
            if step <= 1e-6:
                break
            now_ref[0] += step
            st.step_tick(now=now_ref[0])
        return now_ref[0]

    def test_scaling_and_single_side_beats(self):
        st1 = self.s.GhostHeartbeatState(encounter_num=1, stress_level=10, seed=42)
        st5 = self.s.GhostHeartbeatState(encounter_num=5, stress_level=10, seed=42)
        st5_high = self.s.GhostHeartbeatState(encounter_num=5, stress_level=80, seed=42)

        self.assertEqual(len(st1.beats), 8)
        self.assertEqual(len(st5.beats), 14)
        self.assertGreater(st1.travel_sec, st5.travel_sec)
        self.assertGreater(st1.base_interval, st5.base_interval)
        self.assertGreater(st1.hit_window, st5.hit_window)
        self.assertGreater(st5.travel_sec, st5_high.travel_sec)
        self.assertGreater(st5.base_interval, st5_high.base_interval)

        prev_t = 0.0
        streak = 0
        prev_side = None
        for b in st5_high.beats:
            self.assertIn(b["side"], ("left", "right"))
            self.assertGreater(b["arrive_at"], prev_t)
            prev_t = b["arrive_at"]
            streak = (streak + 1) if b["side"] == prev_side else 1
            prev_side = b["side"]
            self.assertLessEqual(streak, 3)

    def test_intro_grace_and_perfect_clear(self):
        st = self.s.GhostHeartbeatState(encounter_num=1, stress_level=0, seed=9)
        t_ref = [100.0]
        st.reset_runtime(now=t_ref[0])

        # Nhan nham trong luc intro hien huong dan -> bo qua, khong tinh loi
        self.assertIsNone(st.press_side("left", now=t_ref[0]))
        self.assertEqual(st.misses, 0)

        for beat in st.beats:
            cur_now = self._advance_to(st, beat["arrive_at"], t_ref)
            cur_now += 0.20
            t_ref[0] = cur_now
            self.assertTrue(st.press_side(beat["side"], now=cur_now))

        # ui_press luon tra ve None de khong thoat screen som
        st_ui = self.s.GhostHeartbeatState(encounter_num=1, stress_level=0, seed=9)
        self.assertIsNone(st_ui.ui_press("right"))

        self.assertTrue(st.won)
        self.assertFalse(st.failed)
        self.assertEqual(st.misses, 0)
        self.assertTrue(st.summary()["perfect"])
        self.assertFalse(st.ready_to_close())
        self.assertIsNone(st.ui_check_close())

        self._advance_to(st, st.finish_at + self.s.HB_CLOSE_DELAY + 0.02, t_ref)
        self.assertTrue(st.ready_to_close())
        res = st.ui_check_close()
        self.assertIsInstance(res, dict)
        self.assertTrue(res["won"])

    def test_wrong_early_late_and_three_misses_fail(self):
        st = self.s.GhostHeartbeatState(encounter_num=2, stress_level=0, seed=15)
        t_ref = [200.0]
        st.reset_runtime(now=t_ref[0])

        # 1) Nham ben -> chi tinh 1 loi, khong tinh them khi troi qua tam
        b0 = st.beats[0]
        wrong_side = "right" if b0["side"] == "left" else "left"
        cur_now = self._advance_to(st, b0["arrive_at"], t_ref)
        cur_now += 0.20
        t_ref[0] = cur_now
        self.assertFalse(st.press_side(wrong_side, now=cur_now))
        self.assertEqual(st.misses, 1)
        self.assertEqual(b0["state"], "missed")

        # Cho troi qua han b0 -> khong bi phat kep
        self._advance_to(st, b0["arrive_at"] + st.hit_window + 0.05, t_ref)
        self.assertEqual(st.misses, 1)

        # 2) Bam qua som trong HB_EARLY_ZONE
        b1 = st.beats[1]
        cur_now = self._advance_to(st, b1["arrive_at"] - st.hit_window - 0.08, t_ref)
        cur_now += 0.20
        t_ref[0] = cur_now
        self.assertFalse(st.press_side(b1["side"], now=cur_now))
        self.assertEqual(st.misses, 2)
        self.assertEqual(b1["state"], "missed")

        # 3) Bo quen nhip thu 3 -> loi thu 3 va that bai
        b2 = st.beats[2]
        self._advance_to(st, b2["arrive_at"] + st.hit_window + 0.05, t_ref)
        self.assertEqual(st.misses, 3)
        self.assertTrue(st.failed)
        self.assertFalse(st.won)
        self.assertTrue(st.finished)

    def test_earplug_stress_halving(self):
        self.assertEqual(self.s.calc_ghost_stress_penalty(0, True), 0)
        self.assertEqual(self.s.calc_ghost_stress_penalty(6, True), 3)
        self.assertEqual(self.s.calc_ghost_stress_penalty(35, True), 18)
        self.assertEqual(self.s.calc_ghost_stress_penalty(35, False), 35)


class TestTreeOrnaments(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()

    def test_canopy_bounds_8_items_tiers_and_cap(self):
        self.assertEqual(len(self.s.TREE_ORN_IDS), 8)
        self.assertEqual(self.s.calc_tree_ornaments_outcome(5)[:2], (10, 0))
        self.assertEqual(self.s.calc_tree_ornaments_outcome(6)[:2], (13, -2))
        self.assertEqual(self.s.calc_tree_ornaments_outcome(10)[:2], (13, -2))
        self.assertEqual(self.s.calc_tree_ornaments_outcome(11)[:2], (15, -5))

        tr = self.s.TreeOrnamentsState(seed=11)
        self.assertFalse(tr.can_finish())
        # Ngoai tan la (goc tren-trai va duoi than cay) -> bi tu choi
        self.assertFalse(tr.place_from_box(100, 100))
        self.assertFalse(tr.place_from_box(450, 560))

        # Gan 5 qua chau + chuong hop le tren cac tang tan la -> du dieu kien
        coords = [(450, 140), (420, 250), (480, 260), (410, 360), (490, 460)]
        for x, y in coords:
            self.assertTrue(tr.place_from_box(x, y))
        self.assertEqual(len(tr.placed), 5)
        self.assertTrue(tr.can_finish())

        # Doi vi tri, hoan tac va chan toi da 24 vat trang tri
        self.assertTrue(tr.move_placed(0, 450, 320))
        self.assertFalse(tr.move_placed(0, 100, 100))
        tr.undo_last()
        self.assertEqual(len(tr.placed), 4)
        self.assertFalse(tr.can_finish())

        while len(tr.placed) < self.s.TREE_ORN_MAX:
            self.assertTrue(tr.place_from_box(450, 320))
        self.assertTrue(tr.is_full())
        self.assertFalse(tr.place_from_box(450, 320))


class TestCredits(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()

    def test_assets_vbox_and_progression(self):
        self.assertIsNotNone(self.s.resolve_asset("audio/bgm/credit_theme_before", self.s.AUDIO_EXTS))
        self.assertIsNotNone(self.s.resolve_asset("audio/bgm/credit_theme_after", self.s.AUDIO_EXTS))
        for mode in ("true", "hidden"):
            self.assertIn(mode, self.s.CREDITS_THANK_YOU)
            self.assertIn(mode, self.s.CREDITS_FINAL_BG)
            self.assertTrue(self.s.renpy.loadable(self.s.CREDITS_FINAL_BG[mode]))
            for rel_img in self.s.CREDITS_BG_SLIDES[mode]:
                self.assertTrue(self.s.renpy.loadable(rel_img), f"Thieu anh slide credit: {rel_img}")
            vbox_disp = self.s._build_credits_vbox(mode)
            self.assertIsNotNone(vbox_disp)

        ctrl = self.s.CreditsController(mode="hidden", roll_speed=100.0, fast_mult=3.0)
        ctrl.total_h = 200.0
        ctrl.view_h = 100.0
        self.assertEqual(ctrl.stage, "roll")

        curr_img, next_img, blend = ctrl.slide_pair()
        self.assertTrue(curr_img)
        self.assertTrue(next_img)
        self.assertGreaterEqual(blend, 0.0)

        # Tua nhanh 3x -> qua 270px (16 * 0.06 * 300 = 288px)
        for _ in range(16):
            ctrl.step(0.06, fast=True)
        self.assertEqual(ctrl.stage, "thankyou")

        # Giai doan fade in loi cam on -> cho click -> ui_trigger_fadeout() phai tra None
        self.assertIsNone(ctrl.ui_trigger_fadeout())
        self.assertEqual(ctrl.stage, "fadeout")
        self.assertFalse(ctrl.trigger_fadeout())


class TestRenderSafety(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()
        self.s.persistent.flappy_high_score = 0
        self.s.persistent.dino_high_score = 0
        self.s.store = type("S", (), {"persistent": self.s.persistent})()
        self.s.renpy.variant = lambda name: False
        self.s.renpy.restart_interaction = lambda: None

    def _install_strict_renderer(self):
        issued = []

        class StrictRender(object):
            def __init__(self, w, h):
                self.width = int(w)
                self.height = int(h)
                self.killed = False
                issued.append(self)

            def blit(self, child, pos):
                if child.killed:
                    raise AssertionError("Reused killed Render across frames!")

            def subsurface(self, rect):
                if self.killed:
                    raise AssertionError("Subsurface called on killed Render!")
                return StrictRender(rect[2], rect[3])

        def fake_render(d, w, h, st, at):
            return StrictRender(w, h)

        self.s.renpy.Render = StrictRender
        self.s.renpy.render = fake_render
        return issued

    def test_flappy_dino_wipe_never_reuse_killed_renders(self):
        issued = self._install_strict_renderer()

        flappy = self.s.FlappyPointGame()
        dino = self.s.ChromeDinoGame()
        wipe = self.s.WipeBoard("careful")
        wipe.pos = (120, 120)
        wipe.grid.wipe_rect(120, 120, 40, 40)

        # Frame 1
        flappy.render(flappy.WIDTH, flappy.HEIGHT, 0.1, 0.1)
        dino.render(dino.WIDTH, dino.HEIGHT, 0.1, 0.1)
        wipe.render(1120, 560, 0.1, 0.1)
        self.assertGreater(len(flappy.visit()), 0)
        self.assertGreater(len(dino.visit()), 0)
        self.assertEqual(len(wipe.visit()), 5)

        # Gia lap Ren'Py kill() cuoi frame
        for rr in issued:
            rr.killed = True

        # Frame 2: khong duoc tai su dung bat ky Render nao da bi kill
        flappy.flap()
        flappy.render(flappy.WIDTH, flappy.HEIGHT, 0.2, 0.2)
        dino.press_jump()
        dino.render(dino.WIDTH, dino.HEIGHT, 0.2, 0.2)
        wipe.render(1120, 560, 0.2, 0.2)

    def test_tree_ornaments_ui_undo_returns_none_and_non_int_guard(self):
        tr = self.s.TreeOrnamentsState(seed=5)
        self.assertTrue(tr.place_from_box(450, 140))
        self.assertEqual(len(tr.placed), 1)
        self.assertIsNone(tr.ui_undo_last())
        self.assertEqual(len(tr.placed), 0)
        self.assertEqual(self.s.calc_tree_ornaments_outcome({"id": "red"})[:2], (10, 0))

    def test_flappy_solid_cache_bounded_across_pipes(self):
        self._install_strict_renderer()
        flappy = self.s.FlappyPointGame()
        flappy.flap()
        for i in range(1, 61):
            flappy.render(flappy.WIDTH, flappy.HEIGHT, i * 0.04, i * 0.04)
            if i % 15 == 0:
                flappy.flap()
        self.assertLessEqual(len(flappy._solids), 25)
        self.assertIsNotNone(flappy._score_cache)

    def test_dino_jump_clears_ducking_and_restarts_interaction(self):
        restarts = [0]
        self.s.renpy.restart_interaction = lambda: restarts.__setitem__(0, restarts[0] + 1)
        dino = self.s.ChromeDinoGame()
        dino.state = "running"
        dino.on_ground = True
        dino.set_duck(True)
        self.assertTrue(dino.ducking)
        dino.press_jump()
        self.assertFalse(dino.ducking)
        self.assertGreaterEqual(restarts[0], 1)
