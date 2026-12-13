"""Kiem thu rieng cho goi minigame moi (Pipe Piano v2, Push Table v2, v.v.)."""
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
        GAME_DIR / "minigames" / "mg_circuit_bridge.rpy",
        GAME_DIR / "minigames" / "mg_simon_signal.rpy",
        GAME_DIR / "minigames" / "mg_lockpick.rpy",
        GAME_DIR / "minigames" / "mg_stealth_breathe.rpy",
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

        # Play Jingle Bells cleanly
        st.select_song("jingle")
        seq = [n for n, _ in st.current_song()["seq"]]
        # Wrong note keeps position & resets streak
        st.trigger(7, now=1.0)
        self.assertEqual(st.step_idx, 0)
        self.assertEqual(st.streak, 0)

        t = 2.0
        for n in seq:
            st.trigger(n, now=t)
            t += 0.1
        self.assertIn("jingle", self.s.pipe_songs_done)
        self.assertEqual(self.s.inventory.get("gingerbread", 0), 1)
        self.assertNotIn("pipe_virtuoso", self.s.persistent.achievements)

        # Replay same song does not grant duplicate reward
        st.select_song("jingle")
        for n in seq:
            st.trigger(n, now=t)
            t += 0.1
        self.assertEqual(self.s.inventory.get("gingerbread", 0), 1)

        # Complete Rickroll & Coffin Dance -> full pack + pipe_virtuoso
        for sid, expected_item in (("rickroll", "earplugs"), ("coffin", "coffee_candy")):
            st.select_song(sid)
            for n, _ in st.current_song()["seq"]:
                st.trigger(n, now=t)
                t += 0.1
            self.assertIn(sid, self.s.pipe_songs_done)
            self.assertEqual(self.s.inventory.get(expected_item, 0), 1)

        self.assertIn("pipe_virtuoso", self.s.persistent.achievements)

    def test_demo_playback_ticks_and_cancels_on_user_input(self):
        st = self.s.PipePianoState()
        st.select_song("coffin")
        st.start_demo(now=10.0)
        self.assertTrue(st.demo_playing)
        self.assertEqual(st.demo_idx, 1)
        st.tick_demo(now=10.5)
        self.assertEqual(st.demo_idx, 2)
        # User note interrupts demo and counts as progress
        first_note = st.current_song()["seq"][0][0]
        st.trigger(first_note, now=10.6)
        self.assertFalse(st.demo_playing)
        self.assertEqual(st.step_idx, 1)


class TestPushTableV2(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()
        self.s.persistent.achievements = set()

    def test_careful_nudge_and_tick(self):
        st = self.s.PushTableState("careful")
        st.tilt = 0.8
        st.nudge(-1)
        self.assertLess(st.tilt, 0.8)
        st.tilt = 0.0
        st.step_tick(now=st.last_tick + 0.04)
        self.assertTrue(-1.0 <= st.tilt <= 1.0)


class TestCircuitBridge(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()

    def test_generated_boards_are_always_solvable_by_rotations(self):
        # Verify 20 random seeds each have at least one rotation per tile that connects (0,0)->(4,4)
        from collections import deque

        dirs = [(-1, 0, 1, 4), (0, 1, 2, 8), (1, 0, 4, 1), (0, -1, 8, 2)]
        for seed in range(20):
            g = self.s.CircuitGrid(size=5, max_moves=22, seed=seed)
            self.assertFalse(g.won, f"Seed {seed} unexpectedly started solved")
            # Every cell (r,c) can assume up to 4 rotations; BFS over cell reachability with all-rotations available
            seen = {(0, 0)}
            q = deque([(0, 0)])
            while q:
                r, c = q.popleft()
                # Check if some rotation of (r,c) and some rotation of neighbor can face each other
                rot_a = [g.masks[r][c]] if g.locked[r][c] else [self.s.circuit_rotate_mask(g.masks[r][c], k) for k in range(4)]
                for dr, dc, bit_a, bit_b in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < 5 and 0 <= nc < 5 and (nr, nc) not in seen:
                        rot_b = [g.masks[nr][nc]] if g.locked[nr][nc] else [self.s.circuit_rotate_mask(g.masks[nr][nc], k) for k in range(4)]
                        if any(m & bit_a for m in rot_a) and any(m & bit_b for m in rot_b):
                            seen.add((nr, nc))
                            q.append((nr, nc))
            self.assertIn((4, 4), seen, f"Seed {seed} cannot reach (4,4)")

    def test_win_and_move_limit(self):
        g = self.s.CircuitGrid(size=5, max_moves=4, seed=7)
        self.assertFalse(g.rotate_tile(0, 0))
        self.assertFalse(g.rotate_tile(4, 4))
        for k in range(4):
            g.rotate_tile(0, 1 + (k % 3))
        if not g.won:
            self.assertTrue(g.lost)


class TestSimonSignal(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()

    def test_five_rounds_decoys_and_mistakes(self):
        st = self.s.SimonSignalState(max_mistakes=3, seed=42)
        t = 100.0
        st.start_round(0, now=t)
        for r in range(5):
            if r >= 2:
                self.assertTrue(any(item["decoy"] for item in st.sequence))
            self.assertEqual(
                len(st.expected_pads),
                sum(1 for item in st.sequence if not item["decoy"]),
            )
            # Advance showing phase to input phase
            for _ in range(40):
                t += 0.35
                st.step_tick(now=t)
                if st.phase == "input":
                    break
            self.assertEqual(st.phase, "input")
            for p in list(st.expected_pads):
                self.assertTrue(st.click_pad(p, now=t))
                t += 0.1
            if r < 4:
                self.assertEqual(st.phase, "between")
                t += 0.7
                st.step_tick(now=t)
                self.assertEqual(st.round_idx, r + 1)
        self.assertTrue(st.won)

        # Fail on 3 wrong clicks
        bad = self.s.SimonSignalState(max_mistakes=3, seed=9)
        bad.start_round(0, now=1.0)
        tt = 1.0
        while bad.phase == "showing":
            tt += 0.35
            bad.step_tick(now=tt)
        wrong_pad = (bad.expected_pads[0] + 1) % 9
        for _ in range(3):
            self.assertFalse(bad.click_pad(wrong_pad, now=tt))
        self.assertTrue(bad.failed)


class TestHardAndVeryHardMinigames(unittest.TestCase):
    def setUp(self):
        self.s = _build_minigame_runtime()
        self.s.persistent.achievements = set()

    def test_lockpick_4_pins_miss_drop_and_fail(self):
        lp = self.s.LockpickState(max_misses=3, seed=11)
        t = 100.0
        lp.reset_game(now=t)
        # Lock pin 1 and pin 2 accurately
        lp.needle_deg = lp.target_deg
        self.assertTrue(lp.attempt_pick(now=t))
        self.assertEqual(lp.pin_idx, 1)
        lp.needle_deg = lp.target_deg
        self.assertTrue(lp.attempt_pick(now=t))
        self.assertEqual(lp.pin_idx, 2)

        # Miss drops 1 pin (2 -> 1)
        lp.needle_deg = (lp.target_deg + 180.0) % 360.0
        self.assertFalse(lp.attempt_pick(now=t))
        self.assertEqual(lp.pin_idx, 1)
        self.assertEqual(lp.misses, 1)

        # Complete pins 2, 3, 4
        for _ in range(3):
            lp.needle_deg = lp.target_deg
            self.assertTrue(lp.attempt_pick(now=t))
        self.assertTrue(lp.won)

        # 3 misses breaks pick
        bad = self.s.LockpickState(max_misses=3, seed=12)
        bad.reset_game(now=t)
        for _ in range(3):
            bad.needle_deg = (bad.target_deg + 180.0) % 360.0
            self.assertFalse(bad.attempt_pick(now=t))
        self.assertTrue(bad.failed)

    def test_stealth_breathe_dodge_scan_and_survival(self):
        sb = self.s.StealthBreatheState(duration=4.0, max_mistakes=3, seed=5)
        t = 200.0
        sb.reset_game(now=t)
        # Trigger eye scan cleanly and hold breath within 0.65s
        sb.scan_state = "scan"
        sb.scan_until = t + 1.15
        sb.held_breath = False
        sb.hold_breath(now=t + 0.1)
        self.assertTrue(sb.held_breath)
        # Moving during active scan causes mistake on next tick
        sb.step_move(1, now=t + 0.2)
        self.assertTrue(sb.moved_during_scan)
        sb.step_tick(now=t + 0.23)
        self.assertEqual(sb.mistakes, 1)

        # Full clear marks campus_tinkerer only when all 4 regions cleared
        self.assertTrue(self.s.mark_minigame_cleared("circuit_r37"))
        self.assertTrue(self.s.mark_minigame_cleared("simon_pt4"))
        self.assertTrue(self.s.mark_minigame_cleared("lockpick_pc3"))
        self.assertNotIn("campus_tinkerer", self.s.persistent.achievements)
        self.assertTrue(self.s.mark_minigame_cleared("stealth_pb3"))
        self.assertFalse(self.s.mark_minigame_cleared("stealth_pb3"))
        self.assertIn("campus_tinkerer", self.s.persistent.achievements)
