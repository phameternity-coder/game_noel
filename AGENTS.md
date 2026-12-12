# AGENTS.md — Christmas Tree, Exams & Christmas (`game_noel-main`)

## 1. Project Overview
- **Title:** Cây thông, kỳ thi và Giáng sinh (*Christmas Tree, Exams & Christmas*) — Quoc Hoc Quy Nhon High School STEM Club project (target event: 25/12/2026).
- **Genre & Engine:** Survival horror / educational quiz visual novel on Ren'Py 8.x (`1920x1080`, Vietnamese primary + English UI translation in `game/tl/english/`).
- **Platform Targets:** 64-bit PC (Ren'Py 8.3.7+), 32-bit/legacy PC (Ren'Py 8.1.3 or Web HTML5), and Android/iOS (`touch`/`small` GUI variants, 64 MB mobile / 128 MB PC image cache).

## 2. Directory Structure & File Responsibilities
- **Root:**
  - `AGENTS.md`: English onboarding & architecture contract for AI agents (must stay `<= 200` lines, `<= 1000` chars/line).
  - `rule.md`, `ASSET_GUIDE.md`, `README.md`: Vietnamese project rules, art/audio placement guide, and project overview.
  - `pytest.ini`, `project.json`: Pytest config (`pythonpath = game`) and Ren'Py launcher metadata.
  - `tools/generate_ui_assets.py`: Pillow 4x-supersampled generator for the "WHITE CHALK / BLACK SPACE" (`0px` OMORI × Cinematic × Dossier) UI assets in `game/gui/` (3-frame boil boxes/panels/cursors, Polaroids, `310x24` hatched bars, `68x68` tool tiles, `36x36` hand-drawn icons).
  - `tools/optimize_assets.py`: Lossless/lossy optimizer & decoder verifier for WebP/JPEG/PNG (`oxipng`) and OGG (`ffmpeg`/`ffprobe`).
  - `tests/`: Automated suite (`test_advance_time.py`, `test_gameplay_logic.py`, `test_project_integrity.py`).
- **`game/` Root:**
  - `script.rpy`: Entrypoint only (`label start`, `label check_vital_jump`). Never place long scenes here.
  - `options.rpy`: Game metadata, mixers & audio hooks (`config.main_menu_music`, `config.sample_sound`), RAM/VRAM cache caps (`64`/`128 MB`), `.rpa` archive rules, dev-file exclusions.
  - `gui.rpy`: (`init offset = -2`) WHITE CHALK / BLACK SPACE tokens, `FontGroup` typography (`FONT_HAND_FALLBACK` Patrick Hand `42px` dialogue, `FONT_DISPLAY_FALLBACK` Shantell Sans Bold titles, `FONT_MONO_FALLBACK`/`FONT_MONO_BOLD` JetBrains Mono stats/tags, `FONT_LORA_FALLBACK` Lora exam paper, with `DejaVuSans.ttf` fallback), `history_text_width` (`980`), and `touch`/`small` variants.
- **`game/core/` (Engine, State & Campus Map):**
  - `assets.rpy`: (`init -2`) Asset resolver with `_ASSET_CACHE`, auto-fallback placeholders, ATL motion/stress transforms.
  - `characters.rpy`: (`init -1`) `Character(...)` definitions (including `ai_do` Zalgo name with `DejaVuSans.ttf`), textbleep callbacks, `[Z]`/`[X]` dismiss keymap, dynamic sprite/CG defs.
  - `state/defaults.rpy`: All mutable `default` state variables and `persistent.*` fields (`achievements`, `reduce_motion`, `dino_high_score`).
  - `state/definitions.rpy`: (`init -2`) `MANDATORY_SUBJECTS`, `ELECTIVE_SUBJECTS`, `ITEM_DEFS`, `ACHIEVEMENTS`, dialog pools.
  - `state/actions.rpy`: (`init -1`) `reset_game_state`, `add_time`, `change_stress`/`change_hunger`, `use_item`, `can_trigger_hidden_ending`.
  - `map/places_data.rpy`: (`init -2`) `PLACES` dict (49 bidirectional corridor/yard nodes).
  - `map/rooms_subjects.rpy`: (`init -1`) `ROOMS` (56 rooms), `SUBJECT_META` (12+1 unlock tree), `LOOTABLE_ROOMS` (21).
  - `map/navigation.rpy`: (`init -1`) `get_loc_name`/`get_loc_pos`, `get_room_access_state`, `bfs_path`, `bfs_distance`.
- **`game/logic/` (Pure Python, No `renpy` Import, Python 3.9+ Compatible):**
  - `balance_config.py`, `models.py`, `advance_time.py`: Immutable dataclasses, passive drain windows, time dilation math.
- **`game/ui/` (WHITE CHALK / BLACK SPACE Dual-Atmosphere `0px` UI):**
  - `screens/` (`init offset = -1`): `styles.rpy` (3-frame boil helpers `ui_textbox_bg`/`ui_namebox_bg`/`ui_panel_bg`/`ui_hand_cursor`/`ui_chalk_rule` — static in morning/afternoon, animated in night/horror, frozen on Frame 0 when `persistent.reduce_motion` is enabled — plus `ui_modal_pop`, `ui_choice_fade`, `ui_hand_bob`, `horror_vignette_pulse`), `dialogue.rpy` (`say`, `input`, hand-pointer `choice` strips, borderless `quick_menu`), `main_menu.rpy` (typographic `FILE` dossier rail leaving `main_menu.jpg` faces clear + Red Hand/title shift on `hidden_end`), `game_menu.rpy` (boiling sidebar + Polaroid `file_slots` + `about` hint), `preferences_history.rpy` (`<= 1280px` width, `check_vbox` `560px`, sound-test button, notebook-ruled `history` + achievement hint), `help_system.rpy` (`help`, hand-pointer `confirm` + horror gate note, `skip_indicator`, `notify`), `mobile.rpy`.
  - `hud/` (offset `0`): `styles.rpy` (`hud_panel*`, `hud_card*`, `hud_btn_*` 0px sharp buttons, `hud_circle_btn` `68x68` square tiles), `survival_hud.rpy` (direct `310x24` hatched bars, `[!]` stress pulse, `alt` tool buttons, `vignette_sketch_horror.png`), `phone_map.rpy` (redirect -> `phone_screen`), `inventory_achievements.rpy` (horror margin whispers), `explore_hub.rpy`, `dialogs_keypad.rpy`.
- **`game/curses/` (Curse Quiz System):**
  - `quiz_engine.rpy`: Time-cost scaling, question sampling, `curse_quiz_screen` (authentic THPT Quoc Hoc exam sheet), `run_curse_quiz`.
  - `questions/`: (`init -2`) `main_subjects.rpy`, `science_tech.rpy`, `social_applied.rpy` (13 subjects, 123 questions).
- **`game/minigames/`:**
  - `mg_pipe_piano.rpy`, `mg_push_table.rpy`, `mg_star_timing.rpy`: PVC pipe piano, push-table, and tree/star timing minigames.
  - `chrome_dino/`: `sprites.rpy` (`init -1`), `engine.rpy` (`ChromeDinoGame`), `screen.rpy` (intentional Chrome offline parody + touch controls).
- **`game/phone/` (Smartphone Shell & Apps):** `phone_shell.rpy` (`phone_screen` portrait/landscape + Home 4+1 apps + `phone_app_info`), `app_map.rpy` (`phone_app_map`, `pinned_map_phone_widget`), `app_browser.rpy` (`phone_app_browser` offline Dino), `app_gallery.rpy` & `app_flappy.rpy` (extensible stubs).
- **`game/story/`:**
  - `01_intro_morning.rpy`, `02a_duty_helpers.rpy`, `02b_duty_afternoon.rpy`, `02c_duty_evening.rpy`, `02d_duty_tree_midnight.rpy`, `03_night_explore.rpy`, `04_endings.rpy` (`ending_summary_screen` + 7 endings).
- **`game/images/`, `game/audio/`, `game/fonts/`, `game/gui/`, `game/tl/`:** Media, fonts (`PatrickHand`, `ShantellSans-Bold`, `JetBrainsMono`, `Lora`), `0px` supersampled UI PNGs, and EN translations (`ui_strings.rpy`).

## 3. Preserved Dev Intentions & Runtime Invariants
- **Preserved Easter Eggs & Signature Elements (Do Not Alter Intent):**
  - `game/gui/main_menu.jpg`: STEM club rain photo stays untouched and visually unobstructed on the right.
  - `chrome_dino/screen.rpy`: Intentional Google Chrome offline browser parody (`chrome://dino`).
  - `curse_quiz_screen`: Authentic Vietnamese exam-paper sheet (`ĐỀ KIỂM TRA HỌC KỲ I`, `Mã đề: 2412`, `Thí sinh không được sử dụng tài liệu (trừ Phao cứu sinh)`).
  - `pipe_piano_screen`: 7 grey PVC pipes on a wooden rack with bounce/glow animations.
  - `phone_map_screen` / `phone_screen`: Exact `1024x601` `images/ui/school_map.webp` coordinates, shortest-path highlight, pinned mini-map, and red `"BẠN"` pin.
- **Init Order:** `gui.rpy` (`-2`) -> `assets.rpy`, `state/definitions.rpy`, `map/places_data.rpy`, `questions/*` (`-2`) -> `characters.rpy`, `state/actions.rpy`, `map/rooms_subjects.rpy`, `map/navigation.rpy`, `chrome_dino/sprites.rpy`, `ui/screens/*` (`-1`) -> `quiz_engine.rpy`, `ui/hud/*`, `chrome_dino/engine.rpy` (`0`). Keep `ui/hud/styles.rpy` at default offset `0` to inherit `ui/screens/styles.rpy` (`-1`).
- **Protected Labels:** `start`, `check_vital_jump`, `intro_morning`, `afternoon_duty_start`, `night_explore_start`, `night_explore_loop`, `run_curse_quiz`, `run_tree_timing_minigame`, `ending_true`, `ending_survival`, `ending_bad`, `ending_stress`, `ending_hunger`, `ending_hidden`, `ending_h2so4`.
- **Protected Screens:** `survival_hud`, `phone_map_screen`, `inventory_screen`, `achievements_screen`, `room_explore_hub`, `gate_keypad_screen`, `curse_quiz_screen`, `timing_bar_screen`, `pipe_piano_screen`, `push_table_screen`, `chrome_dino_browser_screen`.
- **Gameplay Rules:** Main gate code is `2512` (`van`, `anh`, `su`, `toan`). Hidden ending requires `cleaned_star`, all 4 mandatory + 8 elective subjects, 3 hidden items (`key_id_card`, `key_exam_5`, `key_sedative`), and `stress > 65`. Keep placeholder fallbacks in `core/assets.rpy` intact.

## 4. Strict Coding, Asset & Verification Standards
- **Formatting & Ren'Py Rules:** 4 spaces only (no Tabs); every `.rpy` file `<= 500` lines; space-separated screen properties (`bold True`, never `bold=True`); never use `text_substitute False`; avoid conflicting position properties (`config.check_conflicting_properties = True`); never double-escape (`[[`/`%%`) on widgets with `substitute False`; `default` for mutable state, `define` for constants.
- **Pure Python (`game/logic/`):** No `renpy` imports; Python 3.9+ compatible (no `match/case`, no `X | Y` type unions).
- **Asset Budgets:** `bg/`/`cg/` WebP lossy scaled to cover `1920x1080`; `school_map.webp` exact `1024x601`; `images/items/*.png` exact `64x64 RGBA`; audio OGG Vorbis `<= 44.1 kHz`. Optimize PNGs/media via `tools/optimize_assets.py`.
- **Verification Commands:**
  - Pytest (44+ tests, 0 warnings): `python -m pytest -v`
  - Ren'Py 8.3.7 SDK (`C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk`):
    ```powershell
    $py = "C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk\lib\py3-windows-x86_64\python.exe"
    $rpy = "C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk\renpy.py"
    & $py $rpy . compile; & $py $rpy . lint
    $env:SDL_VIDEODRIVER="dummy"; $env:SDL_AUDIODRIVER="dummy"; & $py $rpy . quit
    ```
- **Audio & Pre-Push Notes:** Keep `AGENTS.md` at repo root (`test_agents_md_constraints`). If a Windows player reports no sound, verify active playback device & Volume Mixer, test via Preferences `"Thử"` (`config.sample_sound`), or launch with `SDL_AUDIODRIVER=directsound`/`winmm`. Known benign items: `03_night_explore.rpy` calls `play_sfx_safe("crying")` (optional SFX, skipped safely), and `define sys` in `characters.rpy` yields a benign Ren'Py lint notice. Before committing/pushing, remove `game/cache/`, `*.rpyc`, `*.rpymc`, `errors.txt`, `log.txt`, `traceback.txt`, `.pytest_cache/`, and `**/__pycache__/`, then verify `pytest` and Ren'Py `compile`/`lint`/`quit` pass 100%.
