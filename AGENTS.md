# AGENTS.md - Christmas Tree, Exams & Christmas (`game_noel-main`)

## 1. Project Overview
- **Title:** Cây thông, kỳ thi và Giáng sinh (*Christmas Tree, Exams & Christmas*) - Quoc Hoc Quy Nhon High School STEM Club project (event target: 25/12/2026).
- **Genre & Engine:** Survival horror / educational quiz visual novel on Ren'Py 8.x (`1920x1080`, Vietnamese primary + English UI translation in `game/tl/english/`).
- **Platform Targets:** 64-bit PC (Ren'Py 8.3.7+), 32-bit/legacy PC (Ren'Py 8.1.3 or Web HTML5), and Android/iOS (`touch`/`small` GUI variants, 64 MB mobile / 128 MB PC cache).

## 2. Directory Structure & File Responsibilities
- **Root:**
  - `AGENTS.md`: Single authoritative English onboarding, rules & asset guide (must stay `<= 200` lines, `<= 1000` chars/line, zero Unicode long dashes U+2014/U+2013).
  - `README.md`, `pytest.ini`, `project.json`: Project readme, pytest config (`pythonpath = game`), and Ren'Py launcher metadata.
  - `tools/generate_ui_assets.py`: Pillow 4x-supersampled generator for "WHITE CHALK / BLACK SPACE" (`0px` OMORI x Dossier) assets in `game/gui/` (3-frame boil & folded boxes/panels/cursors, Polaroids & masking tape, stamps, phone battery/signal/notes icon, compass, `310x24` bars, `68x68` tool tiles, `108x108` backpack `slot_*`, `textbox_bleed_*`/`textbox_crack`, `mote_*`).
  - `tools/optimize_assets.py`: Lossless/lossy optimizer & decoder verifier for WebP/JPEG/PNG (`oxipng`) and OGG (`ffmpeg`/`ffprobe`).
  - `tests/`: Automated suite (`test_advance_time.py`, `test_atmosphere.py`, `test_easter_eggs.py`, `test_gameplay_logic.py`, `test_lore_notes.py`, `test_minigames_pack.py`, `test_project_integrity.py` incl. zero-long-dash guard).
- **`game/` Root & `core/`:**
  - `script.rpy`: Entrypoint only (`label start`, `label check_vital_jump`). Never place long scenes here.
  - `options.rpy`: Game metadata, mixers & audio hooks (`config.main_menu_music`, `config.sample_sound`), cache caps, `.rpa` archive rules, dev-file exclusions.
  - `gui.rpy`: (`init offset = -2`) Tokens & `FontGroup` typography (`PatrickHand`, `ShantellSans-Bold`, `JetBrainsMono`, `Lora`, `DejaVuSans.ttf`), `history_text_width` (`980`), `touch`/`small` variants.
  - `core/assets.rpy`: (`init -2`) Runnable-first `_ASSET_CACHE` resolver + auto-fallback placeholders, ATL motion transforms.
  - `core/atmosphere.rpy`: (`init -1`) `CHAR_PALETTE` speaker color progression, `atmo_speaker_style`, `atmo_textbox_fx` (bleed/crack/tremble), custom text tags (`shk`, `imp`, `redacted`), `screen atmosphere_overlay`.
  - `core/characters.rpy`: (`init -1`) `Character(...)` defs (`ai_do` Zalgo name with `DejaVuSans.ttf`, italic `narrator`), textbleep callbacks, `[Z]`/`[X]` dismiss keymap, dynamic sprites/CGs.
  - `core/display_adaptive.rpy`: (`init -1`) Multi-aspect adaptive windowing & taskbar-safe fitting (`ux_compute_fit_window`).
  - `core/web_mobile_ux.rpy`: (`init -1`) 5-second mobile/tablet rotate-to-landscape hint (APK + Web iOS/Android/iPad) & ultra-light (`< 1 KB`) Web cookie consent/backup (`qhqn_noel_p`).
  - `core/easter_eggs.rpy`: (`init -1`) Marginalia, uncanny phone carrier, map whispers, 7-ending hints, `06:45` clock flicker & non-saved `_EE_PEEK` corner-fold state.
  - `core/lore_data.rpy` (`init -2`) & `core/lore_engine.rpy` (`init -1`): 18 persistent philosophical fragments (`LORE_NOTES`, A+C+subtle D) & 4 auto-synthesizing case threads (`LORE_THREADS`, Act II / Part 2 expansion hooks).
  - `core/state/`: `defaults.rpy` (`default` & `persistent.*`), `definitions.rpy` (`init -2` `MANDATORY_SUBJECTS`, `ELECTIVE_SUBJECTS`, `ITEM_DEFS`, `ACHIEVEMENTS`), `actions.rpy` (`init -1` `reset_game_state`, `add_time`, `change_stress`/`change_hunger`, `use_item`, `can_trigger_hidden_ending`).
  - `core/map/`: `places_data.rpy` (`init -2`, 49 bidirectional nodes), `rooms_subjects.rpy` (`init -1`, 56 `ROOMS`, 12+1 `SUBJECT_META`, 21 `LOOTABLE_ROOMS`), `navigation.rpy` (`bfs_path`, `bfs_distance`, `get_room_access_state`).
- **`game/logic/` (Pure Python, No `renpy` Import, Python 3.9+ Compatible):**
  - `balance_config.py`, `models.py`, `advance_time.py`: Immutable dataclasses, passive drain windows, time dilation math.
- **`game/ui/`, `game/curses/`, `game/minigames/`, `game/phone/`, `game/story/`, `game/tl/`:**
  - `ui/screens/` (`init -1`): `styles.rpy` (3-frame boil & folded helpers + `reduce_motion` guard), `dialogue.rpy`, `main_menu.rpy`, `game_menu.rpy`, `notes_menu.rpy` (lore scraps & case files), `preferences_history.rpy`, `help_system.rpy`, `mobile.rpy`.
  - `ui/hud/` (`0`): `styles.rpy`, `survival_hud.rpy`, `phone_map.rpy`, `inventory_achievements.rpy` (12-slot sandbox grid + 3-slot relic hotbar + docked inspector), `explore_hub.rpy`, `dialogs_keypad.rpy`.
  - `curses/`: `quiz_engine.rpy`, `questions/{main_subjects,science_tech,social_applied}.rpy` (13 subjects, 123 questions; each item needs `q`, 4x `choices`, `ans` `0..3`, `hint`).
  - `minigames/`: `mg_pipe_piano.rpy` (3 guided/meme songs + demo), `mg_push_table.rpy` (classic 10-press desk push), `mg_star_timing.rpy`, `mg_wipe_board.rpy`, `mg_lockpick.rpy` (4-ring concentric lockpick for `R38`), `chrome_dino/{sprites,engine,screen}.rpy`.
  - `phone/`: `phone_shell.rpy` (map-locked after 00h), `app_map.rpy`, `app_browser.rpy`, `app_gallery.rpy`, `app_flappy.rpy`.
  - `story/`: `01_intro_morning.rpy`, `02a_duty_helpers.rpy`, `02b_duty_afternoon.rpy`, `02c_duty_evening.rpy`, `02d_duty_tree_midnight.rpy`, `03_night_explore.rpy`, `04_endings.rpy`.
  - `tl/english/`: `ui_strings.rpy`, `hud_phone_strings.rpy`, `story_content_strings.rpy`, `phone_app_strings.rpy`, `easter_strings.rpy`, `lore_strings.rpy`, `minigame_strings.rpy`, `release_strings.rpy` (all `<= 500` lines).

## 3. Preserved Dev Intentions & Runtime Invariants
- **Signature Elements (Do Not Alter Intent):**
  - `game/gui/main_menu.jpg`: STEM club rain photo stays untouched and unobstructed on the right.
  - `chrome_dino/screen.rpy`: Intentional Google Chrome offline parody (`chrome://dino`).
  - `curse_quiz_screen`: Authentic Vietnamese exam sheet (`DE KIEM TRA HOC KY I`, code `2412`, `Phao cuu sinh` rule).
  - `pipe_piano_screen`: 7 grey PVC pipes on a wooden rack with bounce/glow animations.
  - `phone_map_screen` / `phone_screen`: Exact `1024x601` `images/ui/school_map.webp` coordinates, shortest-path highlight, pinned mini-map, and red `"BẠN"` pin.
- **Init Order:** `gui.rpy` (`-2`) -> `assets.rpy`, `lore_data.rpy`, `state/definitions.rpy`, `map/places_data.rpy`, `questions/*` (`-2`) -> `atmosphere.rpy`, `characters.rpy`, `display_adaptive.rpy`, `easter_eggs.rpy`, `lore_engine.rpy`, `state/actions.rpy`, `map/rooms_subjects.rpy`, `map/navigation.rpy`, `chrome_dino/sprites.rpy`, `ui/screens/*` (`-1`) -> `quiz_engine.rpy`, `ui/hud/*`, `chrome_dino/engine.rpy` (`0`). Keep `ui/hud/styles.rpy` at `0` to inherit `ui/screens/styles.rpy` (`-1`).
- **Protected Labels & Screens:**
  - Labels: `start`, `check_vital_jump`, `intro_morning`, `afternoon_duty_start`, `night_explore_start`, `night_explore_loop`, `run_curse_quiz`, `run_tree_timing_minigame`, `ending_true`, `ending_survival`, `ending_bad`, `ending_stress`, `ending_hunger`, `ending_hidden`, `ending_h2so4`.
  - Screens: `survival_hud`, `phone_map_screen`, `inventory_screen`, `achievements_screen`, `room_explore_hub`, `gate_keypad_screen`, `curse_quiz_screen`, `timing_bar_screen`, `pipe_piano_screen`, `push_table_screen`, `chrome_dino_browser_screen`.
- **Gameplay & Story Guardrails:** Gate code is `2512` (`van`, `anh`, `su`, `toan`). Hidden ending requires `cleaned_star`, 4 core + 8 elective subjects, 3 hidden items (`key_id_card`, `key_exam_5`, `key_sedative`), and `stress > 65`. Never remove `add_time`, `change_stress`, `change_hunger`, or `call check_vital_jump` when editing story text. Any added room in `ROOMS`/`PLACES` must have bidirectional `connections`. Keep placeholder fallbacks in `core/assets.rpy` intact ("Runnable First").

## 4. Strict Coding, Asset & Verification Standards
- **Formatting, Dashes & Ren'Py Rules:**
  - 4 spaces only (no Tabs); every `.rpy` file `<= 500` lines; **always use short hyphens `-`** (never Unicode long dashes U+2014 or U+2013).
  - Space-separated screen properties (`bold True`, never `bold=True`); never use `text_substitute False`; avoid conflicting position properties (`config.check_conflicting_properties = True`); `default` for mutable state, `define` for constants.
  - Escaping: literal `[` and `%` inside dialogue/menu/`renpy.notify` must be escaped as `[[` and `%%`; never double-escape (`[[`/`%%`) on widgets that use `substitute False`.
- **Asset Placement & Budgets (Merged Asset Guide):**
  - `game/images/bg/{afternoon,night,horror}/`: `1920x1080` WebP/PNG/JPG (`< 250 KB`, keep bottom 1/3 clear for textbox); filenames match `R01..R60`, progressive STEM (`R57_1..R57_after`), 49 nodes (`PGATE`, `PA1..PA10`, `PB1..PB6`, `PC1..PC7`, `PD1..PD6`, `PT1..PT19`), shared fallbacks (`classroom_a`, `classroom_c`).
  - `game/images/sprites/`: transparent `.png`/`.webp` (`teacher_*`, `friend_*`, `ghost_*`, `new_student_*`).
  - `game/images/cg/`: `1920x1080` WebP (`classroom_morning`, `gate_noon`, `gate_dawn`, `PB3_morning`, `ending_bad`, `ending_h2so4`).
  - `game/images/items/*.png`: exact `64x64 RGBA`; `game/images/ui/school_map.webp`: exact `1024x601`.
  - `game/audio/{bgm,sfx}/`: OGG Vorbis `<= 44.1 kHz` (`morning_lofi`, `xmas_duty`, `horror_drone`, `ending_dawn`, `bell_midnight`, `scream_noise_high`, `foot_step`, `ringtone`, `pipe_1..7`); optional `crying` is skipped safely if absent.
  - Optimize via `python tools/optimize_assets.py`.
- **Verification & Pre-Push Hygiene:**
  - Pytest: `python -m pytest -v` (0 warnings).
  - Ren'Py 8.3.7 SDK (`C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk`):
    ```powershell
    $py = "C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk\lib\py3-windows-x86_64\python.exe"
    $rpy = "C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk\renpy.py"
    & $py $rpy . compile; & $py $rpy . lint
    $env:SDL_VIDEODRIVER="dummy"; $env:SDL_AUDIODRIVER="dummy"; & $py $rpy . quit
    ```
  - Windows no-sound checks: verify active playback device & Volume Mixer, test Preferences `"Thử"` (`config.sample_sound`), or launch with `SDL_AUDIODRIVER=directsound`/`winmm`. Benign known lint: `define sys` in `characters.rpy`.
  - Before commit/push: pull/rebase on target branch cleanly, remove `game/cache/`, `*.rpyc`, `*.rpymc`, `errors.txt`, `log.txt`, `traceback.txt`, `.pytest_cache/`, `**/__pycache__/`, and rerun tests + `compile`/`lint`/`quit`.
