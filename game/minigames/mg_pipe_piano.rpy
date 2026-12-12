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
                    renpy.redraw(self, 0)
                else:
                    self.state.hit_times[self.pipe_idx] = -1.0

            glow_step = int(round(glow * PIPE_GLOW_STEPS))
            cache_key = (self.pipe_idx, -1 if (glow_step == 0 and hovered) else glow_step)
            pipe_disp = PIPE_VISUAL_CACHE[cache_key]

            r = renpy.Render(self.pipe_w, self.pipe_h)
            frame_r = renpy.render(pipe_disp, self.pipe_w, self.pipe_h, 0, 0)
            r.blit(frame_r, (0, -bounce_y))
            return r

    class PipePianoState(object):
        def __init__(self):
            self.hit_times = [-1.0] * 7
            self.hovered_idx = -1
            self.sound_paths = [
                resolve_asset("audio/sfx/pipe_{}".format(i), AUDIO_EXTS)
                for i in range(1, 8)
            ]
            self.widgets = [
                PipeVisual(self, i, PIPE_WIDTH, 336 - i * 26)
                for i in range(7)
            ]

        def trigger(self, note_num):
            idx = note_num - 1
            if 0 <= idx < 7:
                path = self.sound_paths[idx]
                if path:
                    renpy.sound.play(path, channel="pipe_ch_{}".format(note_num))
                self.hit_times[idx] = time.monotonic()
                renpy.redraw(self.widgets[idx], 0)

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

    default piano_state = PipePianoState()
    $ _pipe_notes = ["ĐỒ", "RÊ", "MI", "PHA", "SOL", "LA", "SI"]

    for idx in range(1, 8):
        $ _key_act = Function(piano_state.trigger, idx)
        key "K_{}".format(idx) action _key_act
        key "K_KP{}".format(idx) action _key_act

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "morning"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 980
        padding (40, 32)

        vbox:
            spacing 18
            xalign 0.5

            text "ĐÀN ỐNG NHỰA PHÒNG STEM" font FONT_DISPLAY_FALLBACK size 34 color "#f2c96b" xalign 0.5 substitute False
            text "Bấm chuột vào từng ống để gõ  (hoặc nhấn phím 1 - 7)" font FONT_HAND_FALLBACK size 26 color "#a8b2bd" xalign 0.5 substitute False

            fixed:
                xsize 830
                ysize 360
                xalign 0.5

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
                    ypos 236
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
                                fixed:
                                    xysize (96, 60)
                                    vbox:
                                        spacing 2
                                        xalign 0.5
                                        yalign 0.5
                                        text note_name font FONT_MONO_BOLD size 21 color "#fef3c7" xalign 0.5 substitute False
                                        text "[{}]".format(idx) font FONT_MONO_FALLBACK size 15 color "#fde68a" xalign 0.5 substitute False

            textbutton "Không chơi nữa":
                style "hud_btn_pill"
                action Return()
                xalign 0.5
                padding (36, 14)
                yminimum 56
                text_size 27


label play_pipe_piano_minigame:
    call screen pipe_piano_screen
    $ add_time(5, passive_hunger=False)
    call check_vital_jump
    return
