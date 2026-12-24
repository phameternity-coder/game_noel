## Quản lý tài nguyên & Placeholder tự động cho nhóm Art/Audio
## Khi đội ngũ bỏ ảnh thật (.webp/.png/.jpg) hoặc nhạc thật (.ogg/.mp3/.wav) vào đúng thư mục,
## hệ thống sẽ tự động ưu tiên dùng file thật thay cho placeholder.

init -2 python:
    IMAGE_EXTS = (".webp", ".png", ".jpg", ".jpeg")
    AUDIO_EXTS = (".ogg", ".mp3", ".wav", ".opus")
    DOORLESS_ROOMS = {"R39", "R54"}
    _ASSET_CACHE = {}
    _HUD_STRESS_LOOPING = False
    _CURRENT_BGM_NAME = None

    if hasattr(renpy.music, "register_channel"):
        renpy.music.register_channel("sfx_loop", mixer="sfx", loop=True)
        renpy.music.register_channel("hud_stress", mixer="sfx", loop=True)
        renpy.music.register_channel("hud_warn", mixer="sfx", loop=False)

    def resolve_asset(rel_no_ext, exts):
        cache_key = (rel_no_ext, tuple(exts))
        if cache_key in _ASSET_CACHE:
            return _ASSET_CACHE[cache_key]
        for ext in exts:
            candidate = rel_no_ext + ext
            if renpy.loadable(candidate):
                _ASSET_CACHE[cache_key] = candidate
                return candidate
        _ASSET_CACHE[cache_key] = None
        return None

    def make_bg_placeholder(room_id, room_name, cur_phase, note="", fb_id=None):
        palettes = {
            "morning": ("#2b3d4f", "#e9c46a", "PHA BUỔI SÁNG - ÁNH SÁNG LỚP HỌC"),
            "afternoon": ("#4a2c18", "#f4a261", "PHA CHIỀU TỐI (17h-18h30) - HOÀNG HÔN ẤM"),
            "night": ("#0d1b2a", "#4ea8de", "PHA BUỔI TỐI (18h30-00h) - LẠNH LẼO"),
            "horror": ("#1a090d", "#c1121f", "PHA NỬA ĐÊM (00h-6h45) - ÁM ĐỎ/LAM"),
        }
        bg_hex, accent_hex, phase_title = palettes.get(cur_phase, palettes["afternoon"])
        target_folder = "afternoon" if cur_phase == "morning" else cur_phase
        hint_path = "game/images/bg/{}/{}.webp".format(target_folder, room_id)
        if fb_id:
            hint_path += "  (hoặc ảnh chung: {}.webp)".format(fb_id)

        children = [
            Solid(bg_hex, xysize=(1920, 1080)),
            Solid(accent_hex, xysize=(1920, 10)),
            # Vùng an toàn phía trên (tránh vùng chết 1/3 dưới cùng y >= 720 dành cho textbox)
            Frame(
                VBox(
                    Text(phase_title, size=24, color=accent_hex, bold=True, substitute=False),
                    Text("{} - {}".format(room_id, room_name), size=44, color="#f8fafc", bold=True, substitute=False),
                    Text("Chưa có ảnh chụp trường Quốc Học. Bỏ ảnh vào: {}".format(hint_path), size=24, color="#cbd5e1", substitute=False),
                    Text("Ghi chú góc chụp: {}".format(note if note else "Giữ cao độ 1m50-1m60, chừa 1/3 đáy cho hộp thoại."), size=22, color="#94a3b8", substitute=False),
                    spacing=10,
                ),
                background=Solid("#090f1ecc"),
                padding=(36, 28),
                xpos=120,
                ypos=135,
                xsize=1680,
            ),
            # Khung đánh dấu vùng chết 1/3 đáy để đội chụp ảnh dễ hình dung
            Frame(
                Text("VÙNG CHẾT 1/3 DƯỚI (Chừa trống cho Textbox)", size=20, color="#64748b", xalign=0.5, yalign=0.5, substitute=False),
                background=Solid("#00000044"),
                xpos=0,
                ypos=760,
                xysize=(1920, 320),
            ),
        ]
        return Fixed(*children, xysize=(1920, 1080))

    def get_stem_bg_candidates(room_id, folder):
        if room_id == "R57_1":
            angle = "1"
        elif room_id == "R57_2":
            angle = "2"
        else:
            angle = "1" if store.stem_view == "R57_1" else "2"

        done = getattr(store, "duty_done", set())
        tree_ok = getattr(store, "tree_decorated", False)
        if folder == "afternoon":
            if angle == "1":
                return ["R57_1", "R57_1_2", "R57_1_1"]
            return ["R57_2_2", "R57_2"] if "clean_board" in done else ["R57_2_1", "R57_2"]
        elif folder == "night":
            if angle == "1":
                return ["R57_1_2", "R57_1"] if "sort_boxes" in done else ["R57_1_1", "R57_1"]
            if tree_ok:
                return ["R57_2_3", "R57_2_2", "R57_2"]
            return ["R57_2_2", "R57_2"] if ("pin_poster" in done or "decor_room" in done) else ["R57_2_1", "R57_2"]
        else:
            if angle == "1":
                return ["R57_1", "R57_1_2", "R57_1_1"]
            return ["R57_2", "R57_2_2", "R57_2_1"]

    def get_room_bg(room_id, force_phase=None):
        p = force_phase or store.phase
        folder = "afternoon" if p == "morning" else p
        real_path = None
        fb = None

        if room_id in ("R57", "R57_1", "R57_2"):
            candidates = get_stem_bg_candidates(room_id, folder)
            lookup_id = candidates[0]
            for cid in candidates:
                real_path = resolve_asset("images/bg/{}/{}".format(folder, cid), IMAGE_EXTS)
                if real_path:
                    break
        else:
            lookup_id = room_id
            real_path = resolve_asset("images/bg/{}/{}".format(folder, lookup_id), IMAGE_EXTS)
            fb = store.ROOMS[room_id].get("bg_fallback") if room_id in store.ROOMS else None
            if not real_path and fb:
                real_path = resolve_asset("images/bg/{}/{}".format(folder, fb), IMAGE_EXTS)

        if real_path:
            return Transform(real_path, xysize=(1920, 1080), fit="cover")
        meta = store.ROOMS.get("R57" if room_id in ("R57_1", "R57_2") else room_id) or store.PLACES.get(room_id) or {"name": lookup_id, "note": ""}
        note = meta.get("photo_note") or meta.get("note", "")
        return make_bg_placeholder(lookup_id, meta.get("name", lookup_id), p, note, fb_id=fb)

    def get_cg_displayable(cg_id, title, desc, cur_phase="morning"):
        real_path = resolve_asset("images/cg/{}".format(cg_id), IMAGE_EXTS)
        if real_path:
            return Transform(real_path, xysize=(1920, 1080), fit="cover")
        bg_hex = "#1e293b" if cur_phase == "morning" else ("#3b2314" if cur_phase == "afternoon" else "#12070b")
        accent = "#fbbf24" if cur_phase in ("morning", "afternoon") else "#ef4444"
        return Fixed(
            Solid(bg_hex, xysize=(1920, 1080)),
            Frame(
                VBox(
                    Text("[EVENT CG PLACEHOLDER]", size=24, color=accent, bold=True, substitute=False),
                    Text(title, size=46, color="#ffffff", bold=True, substitute=False),
                    Text(desc, size=28, color="#e2e8f0", substitute=False),
                    Text("Đặt ảnh thật tại: game/images/cg/{}.webp".format(cg_id), size=22, color="#94a3b8", substitute=False),
                    spacing=14,
                ),
                background=Solid("#090f1ed9"),
                padding=(42, 32),
                xpos=160,
                ypos=160,
                xsize=1600,
            ),
            xysize=(1920, 1080),
        )

    def get_sprite_displayable(char_id, expr, label_text, color_hex):
        real_path = resolve_asset("images/sprites/{}_{}".format(char_id, expr), IMAGE_EXTS)
        if real_path:
            return Transform(real_path, xysize=(1400, 840), fit="contain")
        return Frame(
            VBox(
                Solid(color_hex, xysize=(380, 10)),
                Text(label_text, size=34, color=color_hex, bold=True, xalign=0.5, substitute=False),
                Text("Biểu cảm: {}".format(expr), size=24, color="#e2e8f0", xalign=0.5, substitute=False),
                Text("Ảnh tách nền tại:\ngame/images/sprites/{}_{}.png".format(char_id, expr), size=19, color="#94a3b8", xalign=0.5, text_align=0.5, substitute=False),
                spacing=18,
            ),
            background=Solid("#0f172ad0"),
            padding=(28, 36),
            xysize=(440, 680),
        )

    def play_bgm_safe(track_name, fadein=1.0):
        global _CURRENT_BGM_NAME
        real_path = resolve_asset("audio/bgm/{}".format(track_name), AUDIO_EXTS)
        if not real_path:
            return
        cur_playing = renpy.music.get_playing(channel="music") if hasattr(renpy.music, "get_playing") else None
        if cur_playing == real_path or (_CURRENT_BGM_NAME == track_name and cur_playing == real_path):
            _CURRENT_BGM_NAME = track_name
            return
        _CURRENT_BGM_NAME = track_name
        renpy.music.play(real_path, channel="music", fadein=fadein, loop=True)

    def stop_bgm_safe(fadeout=1.0):
        global _CURRENT_BGM_NAME
        _CURRENT_BGM_NAME = None
        renpy.music.stop(channel="music", fadeout=fadeout)

    def get_location_bgm(loc_id=None, cur_phase=None):
        """Trả về tên track BGM phù hợp theo phòng/hành lang và pha thời gian."""
        rid = getattr(store, "current_room", "R57") if loc_id is None else loc_id
        ph = getattr(store, "phase", "afternoon") if cur_phase is None else cur_phase
        if rid in ("R57", "R57_1", "R57_2"):
            return "lamp_noise"
        rooms = getattr(store, "ROOMS", {})
        if rid in rooms:
            if ph == "afternoon":
                return "aternoon"
            if ph == "night":
                return "night"
            return None
        if ph == "afternoon":
            return "aternoon"
        if ph == "night":
            return "night"
        if ph == "horror":
            return "winterwind_noise_cold"
        return None

    def sync_location_bgm(loc_id=None, cur_phase=None, fadein=0.6, fadeout=0.6):
        track = get_location_bgm(loc_id=loc_id, cur_phase=cur_phase)
        if track:
            play_bgm_safe(track, fadein=fadein)
        else:
            stop_bgm_safe(fadeout=fadeout)

    def get_main_menu_bgm_track():
        pers = globals().get("persistent") or (getattr(store, "persistent", None) if "store" in globals() else None)
        ach = set(getattr(pers, "achievements", None) or ()) if pers is not None else set()
        return "main_menu_theme_after" if "hidden_end" in ach else "main_menu_theme_before"

    def sync_main_menu_music():
        track = get_main_menu_bgm_track()
        cfg = globals().get("config")
        if cfg is not None:
            cfg.main_menu_music = "audio/bgm/{}.ogg".format(track)
        return track

    def play_main_menu_bgm_if_active():
        if not getattr(store, "main_menu", False):
            return
        track = sync_main_menu_music()
        play_bgm_safe(track, fadein=0.8)

    def _fix_main_menu_bgm_after_load():
        global _HUD_STRESS_LOOPING
        _HUD_STRESS_LOOPING = False
        renpy.music.stop(channel="hud_stress", fadeout=0.1)
        if getattr(store, "phase", "morning") in ("afternoon", "night", "horror"):
            cur = renpy.music.get_playing(channel="music") if hasattr(renpy.music, "get_playing") else None
            if cur and "main_menu_theme" in cur:
                sync_location_bgm()

    def play_sfx_safe(sfx_name, channel="sound"):
        real_path = resolve_asset("audio/sfx/{}".format(sfx_name), AUDIO_EXTS)
        if real_path:
            renpy.sound.play(real_path, channel=channel)

    def play_sfx_loop_safe(sfx_name, channel="sound"):
        real_path = resolve_asset("audio/sfx/{}".format(sfx_name), AUDIO_EXTS)
        if real_path:
            renpy.music.play(real_path, channel=channel, loop=True)

    def stop_sfx_safe(fadeout=0.2, channel="sound"):
        renpy.music.stop(channel=channel, fadeout=fadeout)

    def play_door_open(room_id):
        if room_id not in DOORLESS_ROOMS:
            play_sfx_safe("door_open")

    def play_door_close(room_id):
        if room_id not in DOORLESS_ROOMS:
            play_sfx_safe("door_close")

    def play_door_locked():
        play_sfx_safe("door_locked")

    def check_hungry_step_sfx():
        if getattr(store, "hunger", 100) <= 20:
            play_sfx_safe("hud_hungry", channel="hud_warn")

    def sync_hud_stress_sfx(should_loop):
        global _HUD_STRESS_LOOPING
        active = bool(should_loop)
        real_playing = None
        if hasattr(renpy.music, "is_playing"):
            try:
                real_playing = bool(renpy.music.is_playing(channel="hud_stress"))
            except Exception:
                real_playing = None
        if active and (not _HUD_STRESS_LOOPING or real_playing is False):
            real_path = resolve_asset("audio/sfx/hud_stress", AUDIO_EXTS)
            if real_path:
                _HUD_STRESS_LOOPING = True
                renpy.music.play(real_path, channel="hud_stress", loop=True)
        elif not active and (_HUD_STRESS_LOOPING or real_playing is True):
            _HUD_STRESS_LOOPING = False
            stop_sfx_safe(0.25, channel="hud_stress")

    def _dyn_cg(st, at, cg_id, title, desc, cur_phase):
        return get_cg_displayable(cg_id, title, desc, cur_phase), None

    def _dyn_sprite(st, at, char_id, expr, label_text, color_hex):
        return get_sprite_displayable(char_id, expr, label_text, color_hex), None

## Hiệu ứng chuyển động ATL (tôn trọng thiết lập persistent.reduce_motion)
transform stress_shake_light:
    linear 0.06 xoffset -4 yoffset 2
    linear 0.06 xoffset 4 yoffset -2
    linear 0.06 xoffset 0 yoffset 0

transform stress_shake_heavy:
    block:
        linear 0.04 xoffset -10 yoffset 4
        linear 0.04 xoffset 10 yoffset -4
        linear 0.04 xoffset -6 yoffset -3
        linear 0.04 xoffset 6 yoffset 3
        repeat 3
    linear 0.04 xoffset 0 yoffset 0

transform blackout_blink:
    alpha 1.0
    linear 0.08 alpha 0.05
    pause 0.12
    linear 0.06 alpha 0.85
    linear 0.08 alpha 0.02
    pause 0.35
    linear 0.25 alpha 1.0

transform vital_text_distort:
    alpha 0.96
    xoffset 0
    linear 0.18 alpha 0.78 xoffset 1
    linear 0.18 alpha 0.94 xoffset -1
    repeat

transform ghost_fade:
    alpha 0.0
    linear 0.5 alpha 1.0

init 999 python:
    sync_main_menu_music()
    if "config" in globals() and hasattr(config, "after_load_callbacks"):
        if _fix_main_menu_bgm_after_load not in config.after_load_callbacks:
            config.after_load_callbacks.append(_fix_main_menu_bgm_after_load)
