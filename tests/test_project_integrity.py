"""Kiểm thử toàn vẹn dự án: bản đồ, câu hỏi, quy chuẩn AGENTS.md và tài nguyên ảnh/âm thanh."""
import ast
import os
import re
import subprocess
import unittest
import warnings
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
GAME_DIR = ROOT / "game"


def _extract_init_python_blocks(rpy_path: Path):
    """Tách các khối `init ... python:` từ file .rpy để kiểm tra/thực thi bằng Python."""
    text = rpy_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^init(?:\s+-?\d+)?\s+python:\s*$", line):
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
    return blocks


def _load_map_namespace():
    ns = {}
    for mfile in ("places_data.rpy", "rooms_subjects.rpy", "navigation.rpy"):
        p = GAME_DIR / "core" / "map" / mfile
        for blk in _extract_init_python_blocks(p):
            exec(compile(blk, str(p), "exec"), ns)
    return ns


def _load_quiz_bank():
    ns = {}
    for p in sorted((GAME_DIR / "curses" / "questions").glob("*.rpy")):
        for blk in _extract_init_python_blocks(p):
            exec(compile(blk, str(p), "exec"), ns)
    return ns["QUIZ_BANK"]


class TestMapIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ns = _load_map_namespace()
        cls.places = cls.ns["PLACES"]
        cls.rooms = cls.ns["ROOMS"]
        cls.subjects = cls.ns["SUBJECT_META"]
        cls.lootable = cls.ns["LOOTABLE_ROOMS"]

    def test_counts(self):
        self.assertEqual(len(self.places), 49)
        self.assertEqual(len(self.rooms), 56)
        self.assertEqual(len(self.subjects), 13)
        self.assertEqual(len(self.lootable), 27)

    def test_bidirectional_connections(self):
        for pid, pdata in self.places.items():
            for nxt in pdata["connections"]:
                self.assertIn(nxt, self.places, f"{pid} nối tới điểm không tồn tại: {nxt}")
                self.assertIn(
                    pid,
                    self.places[nxt]["connections"],
                    f"Kết nối một chiều: {pid} -> {nxt}",
                )

    def test_bfs_reachability_from_pt14(self):
        visited = set()
        queue = ["PT14"]
        while queue:
            cur = queue.pop(0)
            if cur in visited:
                continue
            visited.add(cur)
            for nxt in self.places[cur]["connections"]:
                if nxt not in visited:
                    queue.append(nxt)
        self.assertEqual(visited, set(self.places.keys()))

    def test_all_rooms_have_valid_exits(self):
        for rid, rdata in self.rooms.items():
            exits = rdata.get("exits", [])
            self.assertTrue(len(exits) > 0, f"Phòng {rid} không có lối ra")
            for ex in exits:
                self.assertIn(ex, self.places, f"Phòng {rid} có exit không hợp lệ: {ex}")


class TestQuizBankIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.subjects = _load_map_namespace()["SUBJECT_META"]
        cls.quiz_bank = _load_quiz_bank()

    def test_subjects_match_and_count(self):
        self.assertEqual(set(self.quiz_bank.keys()), set(self.subjects.keys()))
        total = sum(len(qs) for qs in self.quiz_bank.values())
        self.assertEqual(total, 123)

    def test_all_questions_valid(self):
        for sid, qs in self.quiz_bank.items():
            for idx, q in enumerate(qs):
                for key in ("q", "choices", "ans", "hint"):
                    self.assertIn(key, q, f"Thiếu khóa {key} ở {sid}[{idx}]")
                self.assertEqual(len(q["choices"]), 4, f"{sid}[{idx}] không đủ 4 đáp án")
                self.assertIsInstance(q["ans"], int, f"{sid}[{idx}] ans phải là int")
                self.assertTrue(0 <= q["ans"] <= 3, f"{sid}[{idx}] ans ngoài [0..3]")
                self.assertTrue(str(q["q"]).strip(), f"{sid}[{idx}] câu hỏi rỗng")
                self.assertTrue(str(q["hint"]).strip(), f"{sid}[{idx}] hint rỗng")


class TestCodeRulesCompliance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rpy_files = sorted(GAME_DIR.rglob("*.rpy"))
        cls.py_files = sorted(GAME_DIR.rglob("*.py"))

    def test_no_tabs_in_game_scripts(self):
        for path in self.rpy_files + self.py_files:
            content = path.read_text(encoding="utf-8")
            self.assertNotIn("\t", content, f"Phát hiện ký tự Tab trong {path.relative_to(ROOT)}")

    def test_no_text_substitute_false(self):
        for path in self.rpy_files:
            content = path.read_text(encoding="utf-8")
            self.assertNotIn(
                "text_substitute False",
                content,
                f"Cấm dùng text_substitute False trong {path.relative_to(ROOT)}",
            )

    def test_core_labels_and_screens_exist(self):
        all_text = "\n".join(p.read_text(encoding="utf-8") for p in self.rpy_files)
        found_labels = set(re.findall(r"^label\s+([A-Za-z0-9_]+)", all_text, flags=re.M))
        found_screens = set(re.findall(r"^screen\s+([A-Za-z0-9_]+)", all_text, flags=re.M))

        required_labels = {
            "start",
            "check_vital_jump",
            "intro_morning",
            "afternoon_duty_start",
            "night_explore_start",
            "night_explore_loop",
            "run_curse_quiz",
            "run_tree_timing_minigame",
            "ending_true",
            "ending_survival",
            "ending_bad",
            "ending_stress",
            "ending_hunger",
            "ending_hidden",
            "ending_h2so4",
        }
        required_screens = {
            "survival_hud",
            "phone_map_screen",
            "inventory_screen",
            "achievements_screen",
            "room_explore_hub",
            "gate_keypad_screen",
            "curse_quiz_screen",
            "timing_bar_screen",
            "pipe_piano_screen",
            "push_table_screen",
            "chrome_dino_browser_screen",
        }
        self.assertTrue(
            required_labels.issubset(found_labels),
            f"Thiếu label cốt lõi: {required_labels - found_labels}",
        )
        self.assertTrue(
            required_screens.issubset(found_screens),
            f"Thiếu screen cốt lõi: {required_screens - found_screens}",
        )

    def test_python_logic_py39_compatible(self):
        """Đảm bảo mã Python trong game/logic/ tương thích Python 3.9+ (Ren'Py 8.1.3 32-bit & 8.3+)."""
        logic_dir = GAME_DIR / "logic"
        for py_path in sorted(logic_dir.glob("*.py")):
            src = py_path.read_text(encoding="utf-8")
            tree = ast.parse(src, filename=str(py_path))
            for node in ast.walk(tree):
                self.assertFalse(
                    type(node).__name__ == "Match",
                    f"Không dùng match/case (Python 3.10+) trong {py_path.name}",
                )
                if isinstance(node, ast.FunctionDef) or isinstance(node, ast.AnnAssign):
                    # Kiểm tra annotation không dùng toán tử `X | Y` (PEP 604 - Python 3.10+)
                    ann_nodes = []
                    if isinstance(node, ast.AnnAssign) and node.annotation:
                        ann_nodes.append(node.annotation)
                    if isinstance(node, ast.FunctionDef):
                        if node.returns:
                            ann_nodes.append(node.returns)
                        for arg in node.args.args + node.args.kwonlyargs:
                            if arg.annotation:
                                ann_nodes.append(arg.annotation)
                    for ann in ann_nodes:
                        for sub in ast.walk(ann):
                            if isinstance(sub, ast.BinOp) and isinstance(sub.op, ast.BitOr):
                                self.fail(f"Không dùng type union `|` (Python 3.10+) trong {py_path.name}")

    def test_zero_syntax_warnings(self):
        """Đảm bảo 0 SyntaxWarning trên toàn bộ khối Python trong .rpy và .py của game/."""
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always", SyntaxWarning)
            for py_path in self.py_files:
                compile(py_path.read_text(encoding="utf-8"), str(py_path), "exec")
            for rpy_path in self.rpy_files:
                for idx, blk in enumerate(_extract_init_python_blocks(rpy_path)):
                    compile(blk, f"{rpy_path}:{idx}", "exec")
        syntax_warns = [w for w in caught if issubclass(w.category, SyntaxWarning)]
        self.assertEqual(
            len(syntax_warns),
            0,
            f"Phát hiện SyntaxWarning: {[(w.filename, w.lineno, str(w.message)) for w in syntax_warns]}",
        )

    def test_no_double_escape_with_substitute_false(self):
        for rpy_path in self.rpy_files:
            for idx, line in enumerate(rpy_path.read_text(encoding="utf-8").splitlines(), 1):
                if "substitute False" in line:
                    self.assertNotIn("[[", line, f"Thừa `[[` khi đã có substitute False ở {rpy_path.name}:{idx}")
                    self.assertNotIn("%%", line, f"Thừa `%%` khi đã có substitute False ở {rpy_path.name}:{idx}")

    def test_no_global_helper_shadowing(self):
        bad_re = re.compile(r"^\s*(?:for\s+(_t|add_time|change_stress|change_hunger)\s+in\b|\$\s*(_t|add_time|change_stress|change_hunger)\s*=)", re.MULTILINE)
        for p in self.rpy_files:
            m = bad_re.search(p.read_text(encoding="utf-8"))
            self.assertIsNone(m, f"Global helper shadowed in {p.name}: {m.group(0) if m else ''}")

    def test_audio_references_exist(self):
        audio_exts = (".ogg", ".mp3", ".wav", ".opus")
        allowed_missing_sfx = {"crying"}
        for rpy_path in self.rpy_files:
            txt = rpy_path.read_text(encoding="utf-8")
            for name in re.findall(r'play_bgm_safe\("([^"]+)"\)', txt):
                self.assertTrue(
                    any((GAME_DIR / "audio" / "bgm" / (name + ext)).is_file() for ext in audio_exts),
                    f"Thiếu file BGM `{name}` gọi từ {rpy_path.name}",
                )
            for name in re.findall(r'play_sfx(?:_loop)?_safe\("([^"]+)"\)', txt):
                if name in allowed_missing_sfx:
                    continue
                self.assertTrue(
                    any((GAME_DIR / "audio" / "sfx" / (name + ext)).is_file() for ext in audio_exts),
                    f"Thiếu file SFX `{name}` gọi từ {rpy_path.name}",
                )

    def test_module_line_limits(self):
        """Mọi file .rpy trong game/ đều giữ <= 500 dòng theo chuẩn module."""
        for rpy_path in self.rpy_files:
            n_lines = len(rpy_path.read_text(encoding="utf-8").splitlines())
            self.assertLessEqual(
                n_lines,
                500,
                f"File {rpy_path.relative_to(ROOT)} vượt quá 500 dòng ({n_lines})",
            )

    def test_no_long_dashes_in_game_scripts(self):
        """Toàn bộ .rpy trong game/, tools/, tests/, README.md và AGENTS.md chỉ dùng '-', cấm U+2014/U+2013."""
        scan_files = (
            sorted(GAME_DIR.rglob("*.rpy"))
            + sorted((ROOT / "tools").rglob("*.py"))
            + sorted((ROOT / "tools").rglob("*.js"))
            + sorted((ROOT / "tests").rglob("*.py"))
            + [ROOT / "AGENTS.md", ROOT / "README.md"]
        )
        for path in scan_files:
            if not path.is_file():
                continue
            txt = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", txt, f"Còn em-dash trong {path.relative_to(ROOT)}")
            self.assertNotIn("\u2013", txt, f"Còn en-dash trong {path.relative_to(ROOT)}")

    def test_agents_md_constraints(self):
        """AGENTS.md tồn tại, <= 200 dòng và mỗi dòng <= 1000 ký tự."""
        agents_path = ROOT / "AGENTS.md"
        self.assertTrue(agents_path.is_file(), "Thiếu file AGENTS.md ở root dự án")
        lines = agents_path.read_text(encoding="utf-8").splitlines()
        self.assertGreater(len(lines), 0)
        self.assertLessEqual(len(lines), 200, f"AGENTS.md vượt quá 200 dòng ({len(lines)})")
        for idx, line in enumerate(lines, 1):
            self.assertLessEqual(
                len(line),
                1000,
                f"AGENTS.md dòng {idx} vượt quá 1000 ký tự ({len(line)})",
            )


class TestAssetsIntegrity(unittest.TestCase):
    def test_all_images_decode_cleanly(self):
        img_exts = {".webp", ".png", ".jpg", ".jpeg"}
        checked = 0
        for root_dir in (GAME_DIR / "images", GAME_DIR / "gui"):
            for path in sorted(root_dir.rglob("*")):
                if path.is_file() and path.suffix.lower() in img_exts:
                    checked += 1
                    self.assertGreater(path.stat().st_size, 0, f"File rỗng: {path}")
                    with Image.open(path) as im:
                        im.load()
                        w, h = im.size
                        self.assertGreater(w, 0, f"Width <= 0: {path}")
                        self.assertGreater(h, 0, f"Height <= 0: {path}")
        self.assertGreaterEqual(checked, 315)

    def test_school_map_exact_size(self):
        map_path = GAME_DIR / "images" / "ui" / "school_map.webp"
        self.assertTrue(map_path.exists())
        with Image.open(map_path) as im:
            self.assertEqual(im.size, (1024, 601))

    def test_item_icons_size_and_rgba(self):
        items = sorted((GAME_DIR / "images" / "items").glob("*.png"))
        self.assertEqual(len(items), 11)
        for path in items:
            with Image.open(path) as im:
                im.load()
                self.assertEqual(im.size, (64, 64), f"Sai kích thước icon: {path.name}")
                self.assertEqual(im.mode, "RGBA", f"Icon không phải RGBA: {path.name}")

    def test_sprites_have_alpha(self):
        sprites = sorted((GAME_DIR / "images" / "sprites").glob("*.webp"))
        self.assertEqual(len(sprites), 11)
        for path in sprites:
            with Image.open(path) as im:
                im.load()
                self.assertIn("A", im.getbands(), f"Sprite thiếu kênh alpha: {path.name}")

    def test_all_audio_decode_with_ffprobe(self):
        ogg_files = sorted((GAME_DIR / "audio").rglob("*.ogg"))
        self.assertEqual(len(ogg_files), 47)
        for path in ogg_files:
            res = subprocess.run(
                [
                    "ffprobe",
                    "-v",
                    "error",
                    "-show_entries",
                    "format=duration:stream=codec_name",
                    "-of",
                    "compact=p=0:nk=1",
                    str(path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res.returncode, 0, f"ffprobe lỗi với {path.name}: {res.stderr}")
            out = res.stdout.strip().splitlines()
            self.assertGreaterEqual(len(out), 2, f"Thiếu metadata audio: {path.name}")
            self.assertEqual(out[0].strip(), "vorbis", f"Không phải vorbis: {path.name}")
            self.assertGreater(float(out[1].strip()), 0.0, f"Duration <= 0: {path.name}")

    def test_options_audio_paths_exist(self):
        options_txt = (GAME_DIR / "options.rpy").read_text(encoding="utf-8")
        for key in ("sample_sound", "main_menu_music"):
            m = re.search(rf'^define\s+config\.{key}\s*=\s*"([^"]+)"', options_txt, flags=re.M)
            self.assertIsNotNone(m, f"Thiếu define config.{key} trong options.rpy")
            rel_path = m.group(1)
            self.assertTrue(rel_path.endswith(".ogg"), f"config.{key} không phải .ogg: {rel_path}")
            self.assertTrue((GAME_DIR / rel_path).is_file(), f"File audio không tồn tại cho config.{key}: {rel_path}")
