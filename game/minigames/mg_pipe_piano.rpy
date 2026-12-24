## Minigame giải trí phụ: Đàn ống nhựa phòng STEM (+5 phút mỗi lần chơi)

init python:
    import math
    import time

    PIPE_WIDTH = 96
    PIPE_GLOW_STEPS = 15
    PIPE_BASE_IDLE = (107, 114, 128)    # #6b7280
    PIPE_BASE_HOVER = (145, 153, 166)   # #9199a6
    PIPE_FLASH_PEAK = (241, 245, 249)   # #f1f5f9
    PIPE_RIM_BASE = (75, 85, 99)        # #4b5563
    PIPE_RIM_PEAK = (218, 224, 232)     # #dae0e8

    for _ch_i in range(1, 8):
        renpy.music.register_channel("pipe_ch_{}".format(_ch_i), mixer="sfx", loop=False)

    def _lerp_hex(c1, c2, t):
        t = max(0.0, min(1.0, t))
        r = int(round(c1[0] + (c2[0] - c1[0]) * t))
        g = int(round(c1[1] + (c2[1] - c1[1]) * t))
        b = int(round(c1[2] + (c2[2] - c1[2]) * t))
        return "#{:02x}{:02x}{:02x}".format(r, g, b)

    def _make_pipe_fixed(pipe_w, pipe_h, base_rgb, glow):
        body_hex = _lerp_hex(base_rgb, PIPE_FLASH_PEAK, glow)
        rim_hex = _lerp_hex(PIPE_RIM_BASE, PIPE_RIM_PEAK, glow)
        hi_alpha = int(round(40 + glow * 110))
        hi_hex = "#ffffff{:02x}".format(hi_alpha)
        return Fixed(
            Solid(body_hex, xysize=(pipe_w, pipe_h)),
            Solid(rim_hex, xysize=(pipe_w, 12)),
            Transform(Solid(hi_hex, xysize=(12, pipe_h)), xpos=12),
            Transform(Solid("#1f293744", xysize=(14, pipe_h)), xpos=pipe_w - 14),
            xysize=(pipe_w, pipe_h),
        )

    def _build_pipe_visual_cache():
        cache = {}
        for i in range(7):
            ph = 336 - i * 26
            for step in range(PIPE_GLOW_STEPS + 1):
                glow = step / float(PIPE_GLOW_STEPS)
                cache[(i, step)] = _make_pipe_fixed(PIPE_WIDTH, ph, PIPE_BASE_IDLE, glow)
            cache[(i, -1)] = _make_pipe_fixed(PIPE_WIDTH, ph, PIPE_BASE_HOVER, 0.0)
        return cache

    PIPE_VISUAL_CACHE = _build_pipe_visual_cache()

    class PipeVisual(renpy.Displayable):
        """Hiển thị một ống đàn xám lấy từ cache RAM, hỗ trợ nảy và phát sáng reset tức thì."""

        ANIM_DURATION = 0.42

        def __init__(self, state, pipe_idx, pipe_w, pipe_h, **kwargs):
            super(PipeVisual, self).__init__(**kwargs)
            self.state = state
            self.pipe_idx = pipe_idx
            self.pipe_w = pipe_w
            self.pipe_h = pipe_h

        def visit(self):
            return [PIPE_VISUAL_CACHE[(self.pipe_idx, s)] for s in range(-1, PIPE_GLOW_STEPS + 1)]

        def render(self, width, height, st, at):
            hit_ts = self.state.hit_times[self.pipe_idx]
            hovered = (self.state.hovered_idx == self.pipe_idx)

            glow = 0.0
            bounce_y = 0
            if hit_ts > 0.0:
                elapsed = time.monotonic() - hit_ts
                if 0.0 <= elapsed < self.ANIM_DURATION:
                    p = elapsed / self.ANIM_DURATION
                    glow = (1.0 - p) ** 1.35
                    bounce_px = abs(math.sin((p * 2.5 + 0.1) * math.pi)) * ((1.0 - p) ** 1.2) * 16.0
                    bounce_y = int(round(bounce_px))
                    _step = (1.0 / 30.0) if ("ux_is_low_perf_device" in globals() and ux_is_low_perf_device()) else 0
                    renpy.redraw(self, _step)
                else:
                    self.state.hit_times[self.pipe_idx] = -1.0

            glow_step = int(round(glow * PIPE_GLOW_STEPS))
            cache_key = (self.pipe_idx, -1 if (glow_step == 0 and hovered) else glow_step)
            pipe_disp = PIPE_VISUAL_CACHE[cache_key]

            r = renpy.Render(self.pipe_w, self.pipe_h)
            frame_r = renpy.render(pipe_disp, self.pipe_w, self.pipe_h, 0, 0)
            r.blit(frame_r, (0, -bounce_y))
            return r

    PIPE_NOTE_LABELS = ["ĐỒ", "RÊ", "MI", "PHA", "SOL", "LA", "SI"]

    def grant_pipe_song_reward(song_id):
        song_def = get_pipe_song_def(song_id)
        song_title = song_def["title"] if song_def else song_id
        if song_def and is_pipe_meme_song(song_id):
            raw_quip = song_def.get("quip")
            quip = __(raw_quip) if raw_quip else __("Bạn đã gõ xong bản meme {}!").format(song_title)
            if hasattr(renpy, "notify"):
                renpy.notify(quip)
            return False, quip

        done_set = getattr(store, "pipe_songs_done", None)
        if done_set is None:
            done_set = set()
            store.pipe_songs_done = done_set
        if song_id in done_set:
            return False, __("Bạn đã hoàn thành bài {} rồi - cứ gõ thoải mái nhé!").format(song_title)

        done_set.add(song_id)
        msg = __("Hoàn thành bản nhạc {}!").format(song_title)

        if len(done_set) >= len(PIPE_SONGS):
            if hasattr(store, "unlock_achievement"):
                unlock_achievement("pipe_virtuoso")
            elif hasattr(store, "achievements") and "pipe_virtuoso" not in store.achievements:
                store.achievements.add("pipe_virtuoso")

        if hasattr(renpy, "notify"):
            renpy.notify(msg)
        return True, msg

    class PipePianoState(object):
        def __init__(self):
            self.hit_times = [-1.0] * 7
            self.hovered_idx = -1
            self.active_song_id = "jingle"
            self.step_idx = 0
            self.streak = 0
            self.demo_playing = False
            self.demo_idx = 0
            self.next_demo_at = 0.0
            self.status_msg = __("Chọn bài để luyện tập hoặc bấm Tự do để gõ ngẫu hứng.")
            self.wrong_flash_until = 0.0
            self.sound_paths = [
                resolve_asset("audio/sfx/pipe_{}".format(i), AUDIO_EXTS)
                for i in range(1, 8)
            ]
            self.widgets = [
                PipeVisual(self, i, PIPE_WIDTH, 336 - i * 26)
                for i in range(7)
            ]

        def current_song(self):
            return get_pipe_song_def(self.active_song_id)

        def expected_note(self):
            song = self.current_song()
            if not song or self.step_idx >= len(song["seq"]):
                return None
            return song["seq"][self.step_idx][0]

        def select_song(self, song_id):
            self.active_song_id = song_id
            self.step_idx = 0
            self.streak = 0
            self.demo_playing = False
            self.demo_idx = 0
            self.wrong_flash_until = 0.0
            if song_id is None:
                _is_t_pp = ("renpy" in globals() and (renpy.variant("touch") or ("ux_is_mobile_or_tablet" in globals() and ux_is_mobile_or_tablet())))
                self.status_msg = __("Chế độ Tự do - chạm trực tiếp vào các ống để gõ.") if _is_t_pp else __("Chế độ Tự do - bấm chuột hoặc phím 1 - 7 để gõ.")
            else:
                song = self.current_song()
                if not song:
                    return
                self.status_msg = __("Bài '{}': gõ theo mũi tên vàng ▼ hoặc bấm Nghe mẫu.").format(song["title"])

        def start_demo(self, now=None):
            song = self.current_song()
            if not song:
                return
            if now is None:
                now = time.monotonic()
            self.demo_playing = True
            self.demo_idx = 0
            note, dur = song["seq"][0]
            self._play_pipe(note, now=now)
            self.demo_idx = 1
            self.next_demo_at = now + dur
            self.status_msg = __("Đang phát mẫu: {}...").format(song["title"])

        def stop_demo(self):
            self.demo_playing = False
            self.demo_idx = 0
            song = self.current_song()
            if song:
                self.status_msg = __("Đến lượt bạn! Gõ tiếp nốt có dấu ▼.")

        def tick_demo(self, now=None):
            if not self.demo_playing:
                return
            song = self.current_song()
            if not song:
                self.demo_playing = False
                return
            if now is None:
                now = time.monotonic()
            if now < self.next_demo_at:
                return
            if self.demo_idx >= len(song["seq"]):
                self.demo_playing = False
                self.demo_idx = 0
                self.status_msg = __("Hết đoạn mẫu - đến lượt bạn trổ tài!")
                if hasattr(renpy, "restart_interaction"):
                    renpy.restart_interaction()
                return
            note, dur = song["seq"][self.demo_idx]
            self._play_pipe(note, now=now)
            self.demo_idx += 1
            self.next_demo_at = now + dur
            if hasattr(renpy, "restart_interaction"):
                renpy.restart_interaction()

        def _play_pipe(self, note_num, now=None):
            idx = note_num - 1
            if 0 <= idx < 7:
                path = self.sound_paths[idx]
                if path:
                    renpy.sound.play(path, channel="pipe_ch_{}".format(note_num))
                self.hit_times[idx] = time.monotonic() if now is None else now
                renpy.redraw(self.widgets[idx], 0)

        def trigger(self, note_num, from_user=True, now=None):
            cur_now = time.monotonic() if now is None else now
            self._play_pipe(note_num, now=cur_now)
            if not from_user:
                return
            if self.demo_playing:
                self.demo_playing = False
                self.demo_idx = 0
            song = self.current_song()
            if not song:
                return
            if self.step_idx >= len(song["seq"]):
                self.step_idx = 0
            exp = song["seq"][self.step_idx][0]
            if note_num == exp:
                self.step_idx += 1
                self.streak += 1
                if self.step_idx >= len(song["seq"]):
                    _ok, reward_msg = grant_pipe_song_reward(song["id"])
                    self.status_msg = reward_msg
                else:
                    nxt = song["seq"][self.step_idx][0]
                    self.status_msg = __("Chuẩn rồi! ({}/{}) - Nốt kế: [{}] {}").format(
                        self.step_idx, len(song["seq"]), nxt, PIPE_NOTE_LABELS[nxt - 1]
                    )
            else:
                self.streak = 0
                self.wrong_flash_until = cur_now + 0.35
                self.status_msg = __("Hụt nhịp chút xíu! Cần gõ ống [{}] {} nhé.").format(
                    exp, PIPE_NOTE_LABELS[exp - 1]
                )

        def set_hover(self, note_num, active):
            idx = note_num - 1
            if active:
                self.hovered_idx = idx
            elif self.hovered_idx == idx:
                self.hovered_idx = -1
            if 0 <= idx < 7:
                renpy.redraw(self.widgets[idx], 0)


screen pipe_piano_screen():
    modal True
    zorder 95

    key "K_ESCAPE" action Return()
    key "game_menu" action Return()

    default piano_state = PipePianoState()
    default song_tab = "main"
    $ _pipe_notes = PIPE_NOTE_LABELS
    $ _cur_song = piano_state.current_song()
    $ _exp_note = piano_state.expected_note()
    $ _done_songs = getattr(store, "pipe_songs_done", set())

    for idx in range(1, 8):
        $ _key_act = Function(piano_state.trigger, idx)
        key "K_{}".format(idx) action _key_act
        key "K_KP{}".format(idx) action _key_act

    if piano_state.demo_playing:
        timer (0.04 if ("ux_is_mobile_web" in globals() and ux_is_mobile_web()) else 0.03) repeat True action Function(piano_state.tick_demo, _update_screens=False)

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        style "hud_panel"
        background ui_panel_bg(getattr(store, "phase", "morning"), ui_effective_reduce_motion(persistent.reduce_motion))
        xalign 0.5
        yalign 0.5
        xsize 1040
        padding (34, 24)

        vbox:
            spacing 12
            xalign 0.5

            $ _is_t_pipe = renpy.variant("touch") or ux_is_mobile_or_tablet()
            text _("ĐÀN ỐNG NHỰA PHÒNG STEM") font FONT_DISPLAY_FALLBACK size 32 color "#f2c96b" xalign 0.5
            text (_("Chạm từng ống theo mũi tên vàng để luyện hoặc chơi tự do") if _is_t_pipe else _("Gõ chuẩn các bản nhạc để luyện tai nghe hoặc chơi tự do (phím 1 - 7)")) font FONT_HAND_FALLBACK size 22 color "#a8b2bd" xalign 0.5 substitute False

            ## Tab chọn nhóm bài: Bài chính (3) / Meme Tự do (10) / Gõ tự do + Nghe mẫu
            hbox:
                spacing 10
                xalign 0.5
                textbutton _("Bài chính (3)"):
                    style "hud_btn_pill"
                    action SetScreenVariable("song_tab", "main")
                    padding (16, 12 if _is_t_pipe else 7)
                    yminimum (58 if _is_t_pipe else 0)
                    text_size (21 if _is_t_pipe else 19)
                    text_color ("#f2c96b" if song_tab == "main" else "#cbd5e1")
                textbutton _("Meme Tự do (10)"):
                    style "hud_btn_pill"
                    action SetScreenVariable("song_tab", "meme")
                    padding (16, 12 if _is_t_pipe else 7)
                    yminimum (58 if _is_t_pipe else 0)
                    text_size (21 if _is_t_pipe else 19)
                    text_color ("#f2c96b" if song_tab == "meme" else "#cbd5e1")
                textbutton (__("Gõ tự do") if piano_state.active_song_id is not None else __("★ Gõ tự do")):
                    style "hud_btn_pill"
                    action Function(piano_state.select_song, None)
                    padding (16, 12 if _is_t_pipe else 7)
                    yminimum (58 if _is_t_pipe else 0)
                    text_size (21 if _is_t_pipe else 19)
                if _cur_song is not None:
                    if piano_state.demo_playing:
                        textbutton _("Dừng mẫu"):
                            style "hud_btn_pill"
                            action Function(piano_state.stop_demo)
                            padding (16, 12 if _is_t_pipe else 7)
                            yminimum (58 if _is_t_pipe else 0)
                            text_size (21 if _is_t_pipe else 19)
                            text_color "#f87171"
                    else:
                        textbutton _("> Nghe mẫu"):
                            style "hud_btn_pill"
                            action Function(piano_state.start_demo)
                            padding (16, 12 if _is_t_pipe else 7)
                            yminimum (58 if _is_t_pipe else 0)
                            text_size (21 if _is_t_pipe else 19)
                            text_color "#7cc5f8"

            if song_tab == "main":
                hbox:
                    spacing 10
                    xalign 0.5
                    for _sdef in PIPE_SONGS:
                        $ _sid = _sdef["id"]
                        $ _is_cur = (piano_state.active_song_id == _sid)
                        $ _is_done = (_sid in _done_songs)
                        $ _lbl = ("✓ " if _is_done else "") + _sdef["title"]
                        textbutton _lbl:
                            style "hud_btn_pill"
                            action Function(piano_state.select_song, _sid)
                            padding (14, 10 if _is_t_pipe else 7)
                            yminimum (58 if _is_t_pipe else 0)
                            text_size (20 if _is_t_pipe else 19)
                            text_color ("#f2c96b" if _is_cur else ("#68c28e" if _is_done else "#e6edf3"))
                            substitute False
            else:
                vpgrid:
                    cols 5
                    spacing 6
                    xalign 0.5
                    for _mdef in PIPE_MEME_SONGS:
                        $ _msid = _mdef["id"]
                        $ _mis_cur = (piano_state.active_song_id == _msid)
                        textbutton _mdef["title"]:
                            style "hud_btn_pill"
                            action Function(piano_state.select_song, _msid)
                            padding (10, 8 if _is_t_pipe else 6)
                            xsize 186
                            yminimum (58 if _is_t_pipe else 36)
                            text_size (17 if _is_t_pipe else 15)
                            text_xalign 0.5
                            text_color ("#f2c96b" if _mis_cur else "#e6edf3")
                            substitute False

            ## Dải gợi ý nốt của bài đang chọn
            if _cur_song is not None:
                frame:
                    xalign 0.5
                    xsize 960
                    padding (14, 8)
                    background "#0b111ce0"
                    vbox:
                        spacing 6
                        hbox:
                            xfill True
                            text __("Tiến độ: {}/{}").format(min(piano_state.step_idx, len(_cur_song["seq"])), len(_cur_song["seq"])) font FONT_MONO_FALLBACK size 16 color "#fde68a" yalign 0.5 substitute False
                            textbutton _("Chơi lại"):
                                style "hud_btn_pill"
                                action Function(piano_state.select_song, _cur_song["id"])
                                padding (14, 6)
                                yminimum (44 if _is_t_pipe else 32)
                                text_font FONT_MONO_BOLD
                                text_size 17
                                text_color "#7cc5f8"
                                xalign 1.0
                        hbox:
                            spacing 6
                            xalign 0.5
                            for _ni, (_n_val, _n_dur) in enumerate(_cur_song["seq"]):
                                $ _n_bg = "#1e462f" if _ni < piano_state.step_idx else ("#6b4f12" if _ni == piano_state.step_idx else "#141d2a")
                                $ _n_col = "#86efac" if _ni < piano_state.step_idx else ("#f2c96b" if _ni == piano_state.step_idx else "#94a3b8")
                                frame:
                                    padding (7, 4)
                                    background _n_bg
                                    text "{}".format(_n_val) font FONT_MONO_BOLD size 16 color _n_col substitute False

            fixed:
                xsize 830
                ysize 374
                xalign 0.5

                ## Mũi tên vàng chỉ dẫn nốt kế tiếp trên đầu ống nước
                if _exp_note is not None and not piano_state.demo_playing:
                    $ _t_idx = _exp_note - 1
                    $ _t_x = 25 + _t_idx * 114 + 34
                    $ _t_y = max(0, 374 - (336 - _t_idx * 26) - 34)
                    text "▼" xpos _t_x ypos _t_y font FONT_MONO_BOLD size 26 color "#f2c96b" substitute False

                ## 7 ống nước tông màu xám, độ dài giảm dần từ cao đến thấp
                hbox:
                    spacing 18
                    xalign 0.5
                    yalign 1.0
                    for idx, note_name in enumerate(_pipe_notes, start=1):
                        $ pipe_h = 336 - (idx - 1) * 26
                        button:
                            action Function(piano_state.trigger, idx)
                            hovered Function(piano_state.set_hover, idx, True)
                            unhovered Function(piano_state.set_hover, idx, False)
                            xysize (96, pipe_h)
                            yalign 1.0
                            padding (0, 0)
                            background None
                            hover_background None
                            add piano_state.widgets[idx - 1]

                ## Thanh gỗ ngang đi qua 7 ống nước, ghi tên nốt và số phím tắt bên dưới
                frame:
                    xpos 0
                    ypos 250
                    xsize 830
                    ysize 68
                    padding (4, 4)
                    background "#5c3415"

                    frame:
                        xfill True
                        yfill True
                        padding (0, 0)
                        background "#8b5a2b"

                        hbox:
                            spacing 18
                            xalign 0.5
                            yalign 0.5
                            for idx, note_name in enumerate(_pipe_notes, start=1):
                                button:
                                    action Function(piano_state.trigger, idx)
                                    hovered Function(piano_state.set_hover, idx, True)
                                    unhovered Function(piano_state.set_hover, idx, False)
                                    xysize (96, 60)
                                    padding (0, 0)
                                    background None
                                    hover_background Solid("#ffffff18")
                                    vbox:
                                        spacing 2
                                        xalign 0.5
                                        yalign 0.5
                                        text note_name font FONT_MONO_BOLD size (24 if _is_t_pipe else 21) color ("#f2c96b" if _exp_note == idx else "#fef3c7") xalign 0.5 substitute False
                                        text "[{}]".format(idx) font FONT_MONO_FALLBACK size (18 if _is_t_pipe else 15) color "#fde68a" xalign 0.5 substitute False

            text piano_state.status_msg font FONT_HAND_FALLBACK size (27 if _is_t_pipe else 22) color "#e6edf3" xalign 0.5 substitute False

            textbutton _("Quay lại"):
                style "hud_btn_pill"
                action Return()
                xalign 0.5
                padding ((48, 16) if _is_t_pipe else (36, 12))
                yminimum (72 if _is_t_pipe else 52)
                text_size (30 if _is_t_pipe else 25)


label play_pipe_piano_minigame:
    call screen pipe_piano_screen
    $ add_time(5, passive_hunger=False)
    call check_vital_jump from _call_check_vital_jump_6
    return
