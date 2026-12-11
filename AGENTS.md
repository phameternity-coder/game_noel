# AGENTS.md — Christmas Tree, Exams & Christmas (`game_noel-main`)

## 1. Project Overview
- **Title:** Cây thông, kỳ thi và Giáng sinh (*Christmas Tree, Exams & Christmas*).
- **Genre & Premise:** Survival horror / educational quiz visual novel set at Quoc Hoc Quy Nhon High School on Dec 24-25 (target event: 25/12/2026). Player survives overnight STEM duty, solves 12+1 cursed subjects, and escapes before 06:45.
- **Engine & Resolution:** Ren'Py 8.x, `1920x1080`, UTF-8 Vietnamese primary + English UI translation (`game/tl/english/`).
- **Platform Targets:** 64-bit Windows/Linux/macOS (Ren'Py 8.3.7+), 32-bit/legacy Windows (Ren'Py 8.1.3 or Web HTML5), and future Android/iOS builds (`touch`/`small` GUI variants, 64 MB mobile / 128 MB PC image cache).

## 2. Directory Structure & File Responsibilities
- **Root:**
  - `AGENTS.md`: English onboarding and architecture contract for AI agents (must stay <= 200 lines).
  - `rule.md` & `.agents/rules/rule.md`: Project rules in Vietnamese (must remain respected).
  - `ASSET_GUIDE.md` & `OPTIMIZATION_REPORT.md`: Art/audio placement guide & optimization history.
  - `pytest.ini` & `project.json`: Pytest config (`pythonpath = game`) and Ren'Py launcher metadata.
  - `tools/optimize_assets.py`: Reusable WebP/JPEG/PNG (`oxipng`) and OGG (`ffmpeg`) optimizer + verifier.
  - `tests/`: Automated tests (`test_advance_time.py`, `test_project_integrity.py`, `test_gameplay_logic.py`).
- **`game/` Root:**
  - `script.rpy`: Entrypoint only (`label start`, `label check_vital_jump`). Never put long scenes here.
  - `options.rpy`: Game metadata, RAM/VRAM cache caps (`64`/`128 MB`), `.rpa` archive rules, dev-file exclusions.
  - `gui.rpy`: Colors, fonts (`DejaVuSans`, `Lora`, `Merriweather`), sizing, and `touch`/`small` GUI variants.
- **`game/core/` (Engine, State & Campus Map):**
  - `assets.rpy`: Asset resolver with `_ASSET_CACHE`, auto-fallback placeholders, ATL motion transforms.
  - `characters.rpy`: `Character(...)` definitions, textbleep callbacks, `[Z]`/`[X]` keymap, dynamic sprite/CG defs.
  - `state/defaults.rpy`: All mutable `default` state variables and `persistent.*` fields.
  - `state/definitions.rpy`: (`init -2`) `MANDATORY_SUBJECTS`, `ELECTIVE_SUBJECTS`, `ITEM_DEFS`, `ACHIEVEMENTS`, dialog pools.
  - `state/actions.rpy`: (`init -1`) `reset_game_state`, `add_time`, `change_stress/hunger`, `use_item`, `can_trigger_hidden_ending`.
  - `map/places_data.rpy`: (`init -2`) `PLACES` dict (49 two-way connected corridor/yard nodes).
  - `map/rooms_subjects.rpy`: (`init -1`) `ROOMS` (56 rooms), `SUBJECT_META` (12+1 unlock tree), `LOOTABLE_ROOMS` (21).
  - `map/navigation.rpy`: (`init -1`) `get_loc_name/pos`, `get_room_access_state`, `bfs_path`, `bfs_distance`.
- **`game/logic/` (Pure Python, No `renpy` Import, Python 3.9+ Compatible):**
  - `balance_config.py`, `models.py`, `advance_time.py`: Immutable dataclasses, passive drain windows, time dilation math.
- **`game/ui/` (Modular Screens & HUD):**
  - `screens/` (ALL files keep `init offset = -1`): `styles.rpy`, `dialogue.rpy`, `main_menu.rpy`, `game_menu.rpy`, `preferences_history.rpy`, `help_system.rpy`, `mobile.rpy`.
  - `hud/`: `styles.rpy`, `survival_hud.rpy`, `phone_map.rpy`, `inventory_achievements.rpy`, `explore_hub.rpy`, `dialogs_keypad.rpy`.
- **`game/curses/` (Curse Quiz System):**
  - `quiz_engine.rpy`: Time-cost scaling, question sampling, `curse_quiz_screen`, `run_curse_quiz`.
  - `questions/`: (`init -2`) `main_subjects.rpy` (`stem_tutorial`, `van`, `anh`, `su`, `toan`), `science_tech.rpy` (`ly`, `hoa`, `sinh`, `tin`), `social_applied.rpy` (`dia`, `ktpl`, `cn_cn`, `cn_nn`).
- **`game/minigames/`:**
  - `mg_pipe_piano.rpy`, `mg_push_table.rpy`, `mg_star_timing.rpy`: Pipe piano, push-table, and tree/star timing minigames.
  - `chrome_dino/`: `sprites.rpy` (`init -1`), `engine.rpy` (`ChromeDinoGame`), `screen.rpy` (browser UI + touch buttons).
- **`game/story/`:**
  - `01_intro_morning.rpy`: Morning classroom intro, choice, noon gate scene, walk to STEM room.
  - `02a_duty_helpers.rpy`, `02b_duty_afternoon.rpy`, `02c_duty_evening.rpy`, `02d_duty_tree_midnight.rpy`: Stages 1-3 duty, roam, overtime, phone call, Christmas tree build, midnight transformation.
  - `03_night_explore.rpy`: Horror exploration loop, ghost encounters, room loot, main gate keypad flow.
  - `04_endings.rpy`: `ending_summary_screen` + 7 endings (`true`, `survival`, `bad`, `stress`, `hunger`, `hidden` + epilogue, `h2so4`).
- **`game/images/`, `game/audio/`, `game/fonts/`, `game/tl/`:** Compressed WebP/PNG/JPG assets, OGG Vorbis BGM/SFX, TTF fonts, localization.

## 3. Architecture & Runtime Invariants
- **Init Order:** `gui.rpy` (`offset -2`) -> `assets.rpy`, `state/definitions.rpy`, `map/places_data.rpy`, `questions/*` (`-2`) -> `characters.rpy`, `state/actions.rpy`, `map/rooms_subjects.rpy`, `map/navigation.rpy`, `chrome_dino/sprites.rpy`, `ui/screens/*` (`-1`) -> `quiz_engine.rpy`, `ui/hud/*`, `chrome_dino/engine.rpy` (`0`). Keep `ui/hud/styles.rpy` at default offset `0` so it inherits `ui/screens/styles.rpy` (`-1`).
- **Protected Labels (Never Rename):** `start`, `check_vital_jump`, `intro_morning`, `afternoon_duty_start`, `night_explore_start`, `night_explore_loop`, `run_curse_quiz`, `run_tree_timing_minigame`, `ending_true`, `ending_survival`, `ending_bad`, `ending_stress`, `ending_hunger`, `ending_hidden`, `ending_h2so4`.
- **Protected Screens (Never Rename):** `survival_hud`, `phone_map_screen`, `inventory_screen`, `achievements_screen`, `room_explore_hub`, `gate_keypad_screen`, `curse_quiz_screen`, `timing_bar_screen`, `pipe_piano_screen`, `push_table_screen`, `chrome_dino_browser_screen`.
- **Gameplay Rules:** Main gate code is `2512` (from `van`, `anh`, `su`, `toan`). Hidden ending requires `cleaned_star`, all 4 mandatory + 8 elective subjects, 3 hidden items (`key_id_card`, `key_exam_5`, `key_sedative`), and `stress > 65`. Preserve `$ add_time`, `$ change_stress`, `$ change_hunger`, and `call check_vital_jump` in story flows.
- **Runnable-First Assets:** Keep the placeholder fallback system in `game/core/assets.rpy` intact.

## 4. Strict Coding & Asset Standards
- **Formatting & Modularity:** 4 spaces only (zero Tabs `\t`). Keep every `.rpy` file <= 500 lines and single-responsibility.
- **Ren'Py Screen Language:** Use space-separated properties (`bold True`, never `bold=True`), never place `text_substitute False` on `textbutton`, and avoid conflicting position attributes (`config.check_conflicting_properties = True`).
- **String Escaping:** Escape literal `[` as `[[` and `%` as `%%` in dialogue, `menu:`, and `renpy.notify(...)`. Never double-escape (`[[`/`%%`) on widgets that already set `substitute False`.
- **State vs Constants:** Mutable gameplay state must use `default` (`core/state/defaults.rpy`); constants/`Character` use `define`.
- **Pure Python Logic (`game/logic/`):** Must remain Ren'Py-free and Python 3.9+ compatible (no `match/case`, no `X | Y` type unions).
- **Asset Budgets:** Backgrounds/CGs should be WebP lossy scaled proportionally to cover `1920x1080`; `school_map.jpg` must stay `1024x780`; item icons stay `64x64 RGBA` PNG; audio uses OGG Vorbis <= 44.1 kHz. Optimize new assets via `tools/optimize_assets.py`.

## 5. Verification & Tooling Commands
- **Run full automated test suite (42+ tests, must pass with 0 warnings):**
  ```powershell
  python -m pytest -v
  ```
- **Run Ren'Py 8.3.7 SDK checks (installed outside repo at `C:\Users\kishikuun\Tools\renpy-sdk`):**
  ```powershell
  $py = "C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk\lib\py3-windows-x86_64\python.exe"
  $rpy = "C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk\renpy.py"
  & $py $rpy . compile; & $py $rpy . lint
  $env:SDL_VIDEODRIVER="dummy"; $env:SDL_AUDIODRIVER="dummy"; & $py $rpy . quit
  ```
- **Optimize newly added art/audio:** `python tools/optimize_assets.py --mode all --dry-run` then `--mode all`.

## 6. Next-Agent Checklist & Known Items
- Before editing: read this file and `rule.md`; identify the target module (`state/`, `map/`, `ui/`, `curses/`, `minigames/`, `story/`).
- When adding rooms/questions/assets: keep `PLACES` connections bidirectional, verify 4-key quiz schema (`q`, `choices` x4, `ans` 0..3, `hint`), run `tools/optimize_assets.py` on new media, and exclude non-runtime docs/tools in `options.rpy`.
- Known pre-existing items kept intact: `game/audio/sfx/crying.ogg` is referenced in `03_night_explore.rpy` (no file yet; skipped safely by `play_sfx_safe`), and `define sys` in `characters.rpy` produces a benign Ren'Py lint notice (kept for story script compatibility).
- Before finishing any task: clean `game/cache/`, `*.rpyc`, `*.rpymc`, `errors.txt`, `log.txt`, and `__pycache__/`, then verify `pytest` (0 warnings) and Ren'Py `compile`/`lint`/`quit` all pass 100%.
