# AGENTS.md - Christmas Tree, Exams & Christmas (`game_noel-main`)

## 1. Project Overview
- **Title:** Cây thông, kỳ thi và Giáng sinh (*Christmas Tree, Exams & Christmas*) - Quoc Hoc Quy Nhon High School STEM Club project (event target: 25/12/2026).
- **Genre & Engine:** Survival horror / educational quiz visual novel on Ren'Py 8.x (`1920x1080`, Vietnamese primary + English UI translation in `game/tl/english/`).
- **Platform Targets:** 64-bit PC (Ren'Py 8.3.7+), 32-bit/legacy PC (Ren'Py 8.1.3 or Web HTML5), Android APK (`sensorLandscape`, signed universal APK), and Web Mobile/Tablet (iOS Safari, Android Chrome/Samsung/Firefox/Opera/UC/CocCoc; adaptive low-perf mode + 32 MB Web Mobile / 48 MB APK / 128 MB PC image cache).

## 2. Directory Structure & File Responsibilities
- **Root & `tools/`:**
  - `AGENTS.md`: Single authoritative English onboarding, rules & modular isolation guide (`<= 200` lines, `<= 1000` chars/line, zero Unicode long dashes U+2014/U+2013).
  - `README.md`, `pytest.ini`, `project.json`: Project readme, pytest config (`pythonpath = game`), and Ren'Py launcher metadata.
  - `tools/generate_ui_assets.py`: Pillow 4x-supersampled generator for "WHITE CHALK / BLACK SPACE" (`0px` OMORI x Dossier) assets in `game/gui/`.
  - `tools/optimize_assets.py`: Lossless/lossy optimizer & decoder verifier for WebP/JPEG/PNG (`oxipng`) and OGG (`ffmpeg`/`ffprobe`).
  - `tools/patch_web_build.py`: Idempotent Web HTML5 post-processor (multi-aspect `100dvh`/`visualViewport`/safe-area CSS, portrait hint bar, dynamic viewport-aware DPR + WebGL `antialias: false`, `visibilitychange`/`pagehide` IDBFS flush hook `__qhqnSyncFs`, Safari/old-iOS `AudioContext`/`createStereoPanner` polyfill, touch-safe `#overlayDiv` forwarding, OMORI `#inputDiv`, `web-presplash.jpg`).
  - `tests/`: Automated suite (`test_advance_time.py`, `test_atmosphere.py`, `test_easter_eggs.py`, `test_gameplay_logic.py`, `test_giveaway.py`, `test_lore_notes.py`, `test_minigames_pack.py`, `test_project_integrity.py`, `test_web_mobile_ux.py`).
- **`game/` Root & `core/`:**
  - `script.rpy`: Entrypoint only (`label start`, `label check_vital_jump`). Never place long scenes here.
  - `options.rpy`: Game metadata, mixers & audio hooks, adaptive cache/predict caps (`32/48/128` MB & `4/8/32` statements), `.rpa` archive rules, dev-file exclusions.
  - `gui.rpy`: (`init offset = -2`) Tokens & `FontGroup` typography (`PatrickHand`, `ShantellSans-Bold`, `JetBrainsMono`, `Lora`, `DejaVuSans.ttf`), `touch`/`small` variants.
  - `core/00_mobile_variants.rpy`: (`init -999`, runs before `gui.rpy`) Normalizes `config.variants` so 6.1"-6.9" Android phones (APK) and non-Chrome Android/iOS browsers (Web) always get `"touch"`/`"small"`/`"mobile"`; owns shared device/perf contract (`ux_is_low_perf_device`, `ux_safe_inset_x`, `ux_low_perf_label`, `ux_cycle_low_perf_mode`).
  - `core/assets.rpy`: (`init -2`) Runnable-first `_ASSET_CACHE` resolver + auto-fallback placeholders, ATL motion transforms.
  - `core/atmosphere.rpy`: (`init -1`) `CHAR_PALETTE`, `atmo_speaker_style`, `atmo_textbox_fx`, custom text tags (`shk`, `imp`, `redacted`), `screen atmosphere_overlay` (auto-skips `SnowBlossom` on mobile/low-perf/modals).
  - `core/characters.rpy`: (`init -1`) `Character(...)` defs (`ai_do` Zalgo name with `DejaVuSans.ttf`, italic `narrator`), cached textbleep callbacks, `[Z]`/`[X]` dismiss keymap, dynamic sprites/CGs.
  - `core/display_adaptive.rpy`: (`init -1`) Multi-aspect desktop windowing & taskbar-safe fitting (`ux_compute_fit_window`).
  - `core/web_mobile_ux.rpy`: (`init -1`) Session-cached platform probes (`ux_is_mobile_or_tablet`, `ux_is_mobile_web`, `ux_is_phone_ui`, `ux_can_fullscreen`), 5s rotate hint, compact (`< 1 KB`) dual `localStorage`+`cookie` Web persistence (`qhqn_noel_p_v1` / `qhqn_noel_p`).
  - `core/save_simple.rpy`: (`init -1`) Simplified 4-slot + quick/auto Save/Load manager (`ux_quick_save_now`, `ux_save_manual_slot`, `ux_delete_save_slot`, `ux_continue_latest_action`) and 3-layer Web save mirroring (`IDBFS` + `localStorage` `qhqn_noel_save_v1` + `__qhqnSyncFs` flush) for cross-origin itch.io iframes.
  - `core/giveaway.rpy`: (`init -1`) Cross-platform Hidden Ending giveaway form, offline pending queue & Apps Script submission.
  - `core/easter_eggs.rpy`: (`init -1`) Marginalia, uncanny phone carrier, map whispers, 7-ending hints, `06:45` clock flicker & non-saved `_EE_PEEK` corner-fold state.
  - `core/lore_data.rpy` (`init -2`) & `core/lore_engine.rpy` (`init -1`): 18 persistent fragments (`LORE_NOTES`) & 4 auto-synthesizing case threads (`LORE_THREADS`).
  - `core/state/`: `defaults.rpy` (`default` & `persistent.*`, incl. `persistent.low_perf_mode`), `definitions.rpy` (`init -2`), `actions.rpy` (`init -1`).
  - `core/map/`: `places_data.rpy` (`init -2`, 49 bidirectional nodes), `rooms_subjects.rpy` (`init -1`, 56 `ROOMS`, 12+1 `SUBJECT_META`, 21 `LOOTABLE_ROOMS`), `navigation.rpy` (`bfs_path`, `bfs_distance`, `get_room_access_state`).
- **`game/logic/` (Pure Python, No `renpy` Import, Python 3.9+ Compatible):**
  - `balance_config.py`, `models.py`, `advance_time.py`: Immutable dataclasses, passive drain windows, time dilation math.
- **`game/ui/`, `game/curses/`, `game/minigames/`, `game/phone/`, `game/story/`, `game/tl/`:**
  - `ui/screens/` (`init -1`): `styles.rpy` (`ui_effective_reduce_motion` + 3-frame boil & folded helpers), `dialogue.rpy`, `main_menu.rpy`, `game_menu.rpy`, `notes_menu.rpy`, `preferences_history.rpy` (includes Smooth Mode toggle), `help_system.rpy`, `credits.rpy`, `mobile.rpy`.
  - `ui/hud/` (`0`): `styles.rpy`, `survival_hud.rpy` (uses `ux_safe_inset_x()`), `phone_map.rpy`, `inventory_achievements.rpy`, `explore_hub.rpy`, `dialogs_keypad.rpy`.
  - `curses/`: `quiz_engine.rpy` (responsive mobile exam sheet), `questions/{main_subjects,science_tech,social_applied}.rpy` (13 subjects, 123 questions).
  - `minigames/`: 14 isolated modules - `mg_pipe_songs.rpy` (3 main + 10 free-play meme songs), `mg_pipe_piano.rpy`, `mg_push_table.rpy` (6x4 STEM Sokoban + balance/noise), `mg_star_timing.rpy`, `mg_wipe_board.rpy` (100% goal + hint), `mg_lockpick.rpy`, `mg_toolbox.rpy`, `mg_toolbox_shelf.rpy`, `mg_trash_sort.rpy`, `mg_decor_window.rpy`, `mg_pin_poster.rpy`, `mg_tree_ornaments.rpy`, `mg_ghost_heartbeat.rpy`, `chrome_dino/{sprites,engine,screen}.rpy`.
  - `phone/`: `phone_shell.rpy` (map-locked after 00h), `app_map.rpy`, `app_browser.rpy`, `app_gallery.rpy` (swipe + viewer), `app_flappy.rpy`.
  - `story/`: `01_intro_morning.rpy`, `02a_duty_helpers.rpy`, `02b_duty_afternoon.rpy`, `02c_duty_evening.rpy`, `02d_duty_tree_midnight.rpy`, `03_night_explore.rpy`, `04_endings.rpy`.
  - `tl/english/`: 8 string files (`ui`, `hud_phone`, `story_content`, `phone_app`, `easter`, `lore`, `minigame`, `release`), all `<= 500` lines.

## 3. Modular Extension & Feature Isolation Rules (For Future Devs & AI Agents)
- **Golden Rule - Add New Features Without Touching Existing Ones:**
  - **New Minigame:** Create a single self-contained `game/minigames/mg_<name>.rpy` (`<= 500` lines) with its own `State` class, `Displayable` (if needed), `screen` (`modal True`), and `label run_<name>_minigame` returning results via `Return(...)`. Never mutate unrelated screens or global caches. Guard shared helpers via `globals()` fallbacks (`ux_is_phone_ui`, `ux_is_low_perf_device`, `ui_effective_reduce_motion`) so the module stays unit-testable in isolation.
  - **New Phone App:** Create `game/phone/app_<name>.rpy` defining `screen phone_app_<name>()` and register 1 icon entry in `phone_shell.rpy` (keep `phone_open_app` routing clean; respect post-00h map lock).
  - **New UI Screen / Overlay:** Keep state in screen `default` variables, use `ux_is_phone_ui()` + `ux_safe_inset_x()` for mobile sizing (min body `>= 24px`, buttons `>= 64px` high on phone), and never add polling `timer` loops unless actively animating - call `renpy.restart_interaction()` only when state changes.
  - **New Room / Story Event:** Add bidirectional `connections` in `places_data.rpy` / `rooms_subjects.rpy`, keep `add_time`/`change_stress`/`change_hunger`/`call check_vital_jump` intact, and add EN strings to `game/tl/english/release_strings.rpy` (or a new `<feature>_strings.rpy` file).
  - **Custom `renpy.Displayable` Safety Rules:**
    1. NEVER cache `renpy.Render` objects across `render()` calls (Ren'Py kills them on GC, breaking sprites) - cache `Displayable`s (`Solid`, `Text`, `Fixed`, `Flatten`) instead.
    2. `visit()` MUST ONLY return `Displayable` instances (NEVER raw `str` paths - wrap via `renpy.displayable(path)` or `Image(path)`).
    3. Support BOTH drag-and-drop AND 1-tap / tap-select-then-place for touch browsers; throttle `renpy.redraw` to `1.0 / 30.0` when `ux_is_low_perf_device()` is True.
  - **Web Build Changes:** Always run `python tools/patch_web_build.py <web_dir> <out_zip>` after `web_build` rather than hand-editing `index.html`/`renpy-pre.js`.

## 4. Preserved Dev Intentions & Runtime Invariants
- **Signature Elements (Do Not Alter Intent):** `game/gui/main_menu.jpg` unobstructed on right; `chrome://dino` offline parody; authentic Vietnamese exam sheet (`DE KIEM TRA HOC KY I`, code `2412`, `Phao cuu sinh`); 7 grey PVC pipes on wooden rack; exact `1024x601` `images/ui/school_map.webp` coordinates & red `"BẠN"` pin.
- **Init Order:** `00_mobile_variants.rpy` (`-999`) -> `gui.rpy` (`-2`) -> `assets.rpy`, `lore_data.rpy`, `state/definitions.rpy`, `map/places_data.rpy`, `questions/*` (`-2`) -> `atmosphere.rpy`, `characters.rpy`, `display_adaptive.rpy`, `easter_eggs.rpy`, `giveaway.rpy`, `lore_engine.rpy`, `web_mobile_ux.rpy`, `state/actions.rpy`, `map/rooms_subjects.rpy`, `map/navigation.rpy`, `chrome_dino/sprites.rpy`, `ui/screens/*` (`-1`) -> `options.rpy`, `quiz_engine.rpy`, `ui/hud/*`, `chrome_dino/engine.rpy` (`0`).
- **Protected Labels & Screens:**
  - Labels: `start`, `check_vital_jump`, `intro_morning`, `afternoon_duty_start`, `night_explore_start`, `night_explore_loop`, `run_curse_quiz`, `run_tree_timing_minigame`, `ending_true`, `ending_survival`, `ending_bad`, `ending_stress`, `ending_hunger`, `ending_hidden`, `ending_h2so4`.
  - Screens: `survival_hud`, `phone_map_screen`, `inventory_screen`, `achievements_screen`, `room_explore_hub`, `gate_keypad_screen`, `curse_quiz_screen`, `timing_bar_screen`, `pipe_piano_screen`, `push_table_screen`, `chrome_dino_browser_screen`.
- **Gameplay Guardrails:** Gate code `2512` (`van`, `anh`, `su`, `toan`). Hidden ending requires `cleaned_star`, 4 core + 8 elective subjects, 3 hidden items (`key_id_card`, `key_exam_5`, `key_sedative`), and `stress > 65`. Keep placeholder fallbacks in `core/assets.rpy` intact ("Runnable First").

## 5. Strict Coding, Asset & Verification Standards
- **Formatting, Dashes & Ren'Py Rules:** 4 spaces only (no Tabs); every `.rpy` file `<= 500` lines; **always use short hyphens `-`** (never Unicode long dashes U+2014 or U+2013); space-separated screen properties (`bold True`); never `text_substitute False`; avoid conflicting position properties; escape literal `[`/`%` as `[[`/`%%` (never double-escape when `substitute False`).
- **Asset Placement & Budgets:** `game/images/bg/{afternoon,night,horror}/` & `game/images/cg/`: exact `1920x1080` WebP (`< 250 KB`, bottom 1/3 clear for textbox); `game/images/sprites/`: transparent `.png`/`.webp`; `game/images/items/*.png`: exact `64x64 RGBA`; `game/images/ui/school_map.webp`: exact `1024x601`; `game/audio/{bgm,sfx}/`: OGG Vorbis `<= 44.1 kHz`. Optimize via `python tools/optimize_assets.py`.
- **Mandatory Regression Verification Before Commit/Push:**
  1. `python -m pytest -v` (0 warnings, all tests green).
  2. Ren'Py 8.3.7 SDK (`C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk`):
     ```powershell
     $py = "C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk\lib\py3-windows-x86_64\python.exe"
     $rpy = "C:\Users\kishikuun\Tools\renpy-sdk\renpy-8.3.7-sdk\renpy.py"
     & $py $rpy . compile; & $py $rpy . lint
     $env:SDL_VIDEODRIVER="dummy"; $env:SDL_AUDIODRIVER="dummy"; & $py $rpy . quit
     ```
  3. Clean `game/cache/`, `*.rpyc`, `*.rpymc`, `errors.txt`, `log.txt`, `traceback.txt`, `.pytest_cache/`, `**/__pycache__/` before committing/pushing. Benign known lint: `define sys` in `characters.rpy`.
