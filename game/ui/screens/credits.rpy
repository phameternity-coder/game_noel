## Màn hình Ghi danh (Credits) - True Ending & Hidden Ending

init python:
    import pygame
    import time

    CREDITS_SECTIONS = [
        ("Quản lý & Định hướng", [
            ("Project Manager", ["Huỳnh Gia An", "Phạm Tấn Phát"]),
            ("Game Director", ["Huỳnh Gia An", "Nguyễn Duy Khoa"]),
        ]),
        ("Kịch bản & Nội dung", [
            ("Game Designer", ["Nguyễn Duy Khoa"]),
            ("Story & Endings Writer", ["Nguyễn Duy Khoa"]),
            ("Dialogue Writer", ["Nguyễn Duy Khoa", "Huỳnh Gia An", "Phan Anh Khoa"]),
        ]),
        ("Hình ảnh & Nhiếp ảnh", [
            ("Visual Director", ["Nguyễn Duy Khoa"]),
            ("Background & CG Photographer", ["Phan Thanh Hằng", "Nguyễn Phú Hưng"]),
            ("Character & Item Photographer", ["Nguyễn Phú Hưng", "Nguyễn Duy Khoa"]),
            ("Photo Editor", ["Nguyễn Duy Khoa", "Phạm Minh Hoàng", "Nguyễn Hiền Bảo Trâm", "Bùi Mai Gia Bảo", "Trần Mai Mi Khánh"]),
        ]),
        ("Diễn viên", [
            ("Thầy giáo", ["Võ Quốc Khôi Nguyên"]),
            ("Bạn cùng bàn", ["Huỳnh Gia An"]),
            ("\"Ai đó\"", ["Nguyễn Duy Khoa"]),
            ("Học sinh", ["Nguyễn Lâm Khang"]),
        ]),
        ("Lập trình & Kỹ thuật", [
            ("UI Designer", ["Phan Anh Khoa", "Huỳnh Gia An", "Bùi Mai Gia Bảo", "Nguyễn Duy Khoa"]),
            ("HUD & Icon Designer", ["Huỳnh Gia An", "Phan Anh Khoa", "Nguyễn Duy Khoa", "Bùi Mai Gia Bảo"]),
            ("Gameplay Programmer", ["Huỳnh Gia An", "Nguyễn Duy Khoa", "Phan Anh Khoa", "Nguyễn Minh Triều"]),
            ("Scripting", ["Huỳnh Gia An", "Nguyễn Duy Khoa", "Phan Anh Khoa", "Trần Mai Mi Khánh"]),
        ]),
        ("Âm thanh", [
            ("Audio Director", ["Nguyễn Duy Khoa"]),
            ("Audio Sourcing & Editing", ["Phạm Minh Hoàng", "Nguyễn Duy Khoa"]),
        ]),
        ("Nguồn âm thanh & Nhạc nền", [
            ("Jingle Bells", ["Kevin MacLeod"]),
            ("Deck the Halls", ["Jingle Punks"]),
        ]),
        ("Tài nguyên & Công cụ", [
            ("Game Engine", ["Ren'Py"]),
            ("Typography / Fonts", ["Lora, JetBrains Mono", "Patrick Hand, Shantell Sans (SIL OFL)"]),
            ("BGM & SFX", ["Pixabay", "YouTube Audio"]),
            ("AI Assistance", ["Gemini: Hỗ trợ biên tập, thiết kế & chỉnh sửa hình ảnh", "Antigravity: Hỗ trợ lập trình & dịch thuật EN"]),
        ]),
    ]

    CREDITS_SPECIAL_THANKS = [
        "Huỳnh Gia An",
        "Phan Anh Khoa",
        "Nguyễn Phú Hưng",
        "Phan Thanh Hằng",
        "Võ Quốc Khôi Nguyên",
    ]

    CREDITS_BG_SLIDES = {
        "true": [
            "images/bg/afternoon/PT10.webp",
            "images/bg/afternoon/PT14.webp",
            "images/bg/afternoon/PA2.webp",
            "images/bg/afternoon/PB3.webp",
            "images/bg/afternoon/PC4.webp",
            "images/bg/afternoon/R53.webp",
            "images/bg/afternoon/R57_1.webp",
            "images/bg/afternoon/R57_2_2.webp",
        ],
        "hidden": [
            "images/bg/horror/R57_1.webp",
            "images/bg/horror/PT14.webp",
            "images/bg/horror/PA2.webp",
            "images/bg/horror/PB3.webp",
            "images/bg/horror/PC3.webp",
            "images/bg/horror/R59.webp",
            "images/bg/horror/R38.webp",
            "images/bg/horror/PGATE.webp",
        ],
    }

    CREDITS_FINAL_BG = {
        "true": "images/cg/gate_dawn.webp",
        "hidden": "images/bg/night/R57_after.webp",
    }

    CREDITS_THANK_YOU = {
        "true": "Cảm ơn BẠN vì đã chơi!!!",
        "hidden": "Cảm ơn BẠN - người đang cầm chuột (hoặc chạm màn hình) vì đã trải nghiệm con game này! Chúc bạn một mùa thi suôn sẻ, điểm cao chót vót và một đêm Noel nồng choáy!!!",
    }

    class CreditsController(object):
        """Điều khiển 3 pha Credits: cuộn 2 cột + slideshow nền -> lời cảm ơn (chờ click) -> mờ dần kết thúc."""

        def __init__(self, mode="true", roll_speed=52.0, fast_mult=3.0):
            self.mode = "hidden" if mode == "hidden" else "true"
            self.roll_speed = float(roll_speed)
            self.fast_mult = float(fast_mult)
            self.stage = "roll"
            self.scroll_y = 0.0
            self.total_h = 3200.0
            self.view_h = 900.0
            self.slide_elapsed = 0.0
            self.slide_interval = 7.5
            self.slide_fade_sec = 1.4
            self.pointer_down = False

        def is_fast_forward(self):
            try:
                keys = pygame.key.get_pressed()
                mouse_down = pygame.mouse.get_pressed()[0]
                return bool(self.pointer_down or mouse_down or keys[pygame.K_SPACE] or keys[pygame.K_DOWN] or keys[pygame.K_RETURN])
            except Exception:
                return bool(self.pointer_down)

        def slide_pair(self):
            slides = CREDITS_BG_SLIDES.get(self.mode, CREDITS_BG_SLIDES["true"])
            n = len(slides)
            if n <= 1:
                p = slides[0] if slides else CREDITS_FINAL_BG[self.mode]
                return (p, p, 1.0)
            idx = int(self.slide_elapsed // self.slide_interval) % n
            prev_idx = (idx - 1) % n
            in_slide = self.slide_elapsed % self.slide_interval
            if self.slide_elapsed < self.slide_fade_sec:
                return (slides[idx], slides[idx], 1.0)
            alpha = min(1.0, max(0.0, in_slide / self.slide_fade_sec))
            return (slides[prev_idx], slides[idx], alpha)

        def step(self, dt, fast=False):
            dt = max(0.0, min(0.06, float(dt)))
            if self.stage == "roll":
                self.slide_elapsed += dt
                mult = self.fast_mult if fast else 1.0
                self.scroll_y += self.roll_speed * mult * dt
                if self.scroll_y >= self.view_h + self.total_h - 30.0:
                    self.stage = "thankyou"
                    self.pointer_down = False
                    return True
            return False

        def trigger_fadeout(self):
            if self.stage == "thankyou":
                self.stage = "fadeout"
                return True
            return False

        def ui_trigger_fadeout(self):
            """Wrapper cho Ren'Py Function(): luôn trả None để không làm thoát ui.interact() trên Main Menu."""
            self.trigger_fadeout()
            return None

    def _build_credits_vbox(mode):
        is_hidden = (mode == "hidden")
        hdr_col = "#ff6b78" if is_hidden else "#f2c96b"
        role_col = "#cbd5e1"
        name_col = "#f7f4ee"
        sub_col = "#e2e8f0"
        rule_col = "#ff6b7866" if is_hidden else "#f2c96b66"

        items = [
            Text(_("Cây thông, kỳ thi và Giáng sinh"), font=FONT_DISPLAY_FALLBACK, size=50, color="#ffffff", xalign=0.5),
            Solid("#00000000", xysize=(1, 6)),
            Text("AIoT × EPIC 2.0", font=FONT_MONO_BOLD, size=22, color=sub_col, xalign=0.5, substitute=False),
            Solid("#00000000", xysize=(1, 16)),
            Solid(rule_col, xysize=(640, 2), xalign=0.5),
        ]

        for sec_title, rows in CREDITS_SECTIONS:
            items.append(Solid("#00000000", xysize=(1, 96)))
            items.append(Text(__(sec_title), font=FONT_DISPLAY_FALLBACK, size=38, color=hdr_col, xalign=0.5, substitute=False))
            items.append(Solid("#00000000", xysize=(1, 10)))
            items.append(Solid(rule_col, xysize=(420, 2), xalign=0.5))
            items.append(Solid("#00000000", xysize=(1, 32)))

            for r_idx, (role_lbl, names) in enumerate(rows):
                if r_idx > 0:
                    items.append(Solid("#00000000", xysize=(1, 40)))
                left_col = VBox(
                    Solid("#00000000", xysize=(1, 5)),
                    Text(__(role_lbl), font=FONT_MONO_BOLD, size=22, color=role_col, xalign=1.0, text_align=1.0, substitute=False),
                    xsize=580,
                )
                name_widgets = [
                    Text(__(person), font=FONT_HAND_FALLBACK, size=31, color=name_col, xalign=0.0, text_align=0.0, substitute=False)
                    for person in names
                ]
                right_col = VBox(*name_widgets, spacing=10, xsize=580)
                items.append(HBox(left_col, right_col, spacing=48, xalign=0.5))

        items.append(Solid("#00000000", xysize=(1, 104)))
        items.append(Text(_("Special Thanks"), font=FONT_DISPLAY_FALLBACK, size=40, color=hdr_col, xalign=0.5))
        items.append(Solid("#00000000", xysize=(1, 10)))
        items.append(Solid(rule_col, xysize=(420, 2), xalign=0.5))
        items.append(Solid("#00000000", xysize=(1, 32)))
        for sp_name in CREDITS_SPECIAL_THANKS:
            items.append(Text(__(sp_name), font=FONT_HAND_FALLBACK, size=32, color=name_col, xalign=0.5, substitute=False))
            items.append(Solid("#00000000", xysize=(1, 18)))
        items.append(Solid("#00000000", xysize=(1, 60)))

        return VBox(*items, spacing=4, xalign=0.5, xsize=1280)

    class CreditsBackdropDisplayable(renpy.Displayable):
        """Slideshow phông nền toàn màn hình có chuyển cảnh mượt giữa các ảnh."""

        def __init__(self, ctrl, **kwargs):
            super(CreditsBackdropDisplayable, self).__init__(**kwargs)
            self.ctrl = ctrl
            self._slides = {}

        def _slide_disp(self, path):
            d = self._slides.get(path)
            if d is None:
                d = Transform(path, xysize=(1920, 1080), fit="cover")
                self._slides[path] = d
            return d

        def visit(self):
            return list(self._slides.values())

        def event(self, ev, x, y, st):
            if ev.type == pygame.MOUSEBUTTONDOWN and getattr(ev, "button", None) == 1:
                self.ctrl.pointer_down = True
            elif ev.type == pygame.MOUSEBUTTONUP and getattr(ev, "button", None) == 1:
                self.ctrl.pointer_down = False
            return None

        def render(self, width, height, st, at):
            prev_p, cur_p, alpha = self.ctrl.slide_pair()
            rv = renpy.Render(1920, 1080)
            r_prev = renpy.render(self._slide_disp(prev_p), 1920, 1080, st, at)
            rv.blit(r_prev, (0, 0))
            if cur_p != prev_p and alpha > 0.01:
                r_cur = renpy.render(Transform(self._slide_disp(cur_p), alpha=alpha), 1920, 1080, st, at)
                rv.blit(r_cur, (0, 0))
            _step = 1.0 / 30.0 if (("ux_is_mobile_web" in globals() and ux_is_mobile_web()) or ("ux_is_low_perf_device" in globals() and ux_is_low_perf_device())) else 0
            renpy.redraw(self, _step)
            return rv

    class CreditsRollDisplayable(renpy.Displayable):
        """Viewport cuộn mượt 60fps căn giữa toàn màn hình cho danh sách ghi danh."""

        def __init__(self, ctrl, **kwargs):
            super(CreditsRollDisplayable, self).__init__(**kwargs)
            self.ctrl = ctrl
            self.child = _build_credits_vbox(ctrl.mode)
            self.last_st = None
            self.width = 1360
            self.height = 900

        def visit(self):
            return [self.child]

        def render(self, width, height, st, at):
            if self.last_st is None:
                self.last_st = st
            dt = max(0.0, min(0.06, st - self.last_st))
            self.last_st = st

            cr = renpy.render(self.child, self.width, 16000, st, at)
            self.ctrl.total_h = float(cr.height)
            self.ctrl.view_h = float(self.height)

            changed = self.ctrl.step(dt, fast=self.ctrl.is_fast_forward())
            if changed:
                renpy.restart_interaction()

            rv = renpy.Render(self.width, self.height)
            y_pos = int(round(self.height - self.ctrl.scroll_y))
            rv.blit(cr, ((self.width - cr.width) // 2, y_pos))
            _step = 1.0 / 30.0 if (("ux_is_mobile_web" in globals() and ux_is_mobile_web()) or ("ux_is_low_perf_device" in globals() and ux_is_low_perf_device())) else 0
            renpy.redraw(self, _step)
            return rv


transform credits_fade_in:
    alpha 0.0
    linear 1.2 alpha 1.0

transform credits_fade_out:
    alpha 1.0
    linear 0.85 alpha 0.0


screen credits_content(ctrl, exit_action, skip_action, skip_label):

    $ _is_hidden = (ctrl.mode == "hidden")
    $ _accent_col = "#ff6b78" if _is_hidden else "#f2c96b"
    $ _final_bg = CREDITS_FINAL_BG[ctrl.mode]
    $ _scrim_col = "#05070dd8" if _is_hidden else "#090f1cc0"

    $ _is_touch_cr = renpy.variant("touch") or ux_is_mobile_or_tablet()
    $ _cr_rm = ui_effective_reduce_motion(persistent.reduce_motion)
    default _cr_bg_disp = CreditsBackdropDisplayable(ctrl)
    default _cr_roll_disp = CreditsRollDisplayable(ctrl)
    if _cr_bg_disp.ctrl is not ctrl:
        $ _cr_bg_disp = CreditsBackdropDisplayable(ctrl)
        $ _cr_roll_disp = CreditsRollDisplayable(ctrl)
    key "K_ESCAPE" action skip_action
    key "game_menu" action skip_action

    if ctrl.stage == "roll":
        add _cr_bg_disp
        add Solid(_scrim_col)

        viewport:
            xalign 0.5
            ypos 64
            xsize 1360
            ysize 900
            clipping True
            add _cr_roll_disp

        text (_("Giữ màn hình để tua nhanh 3x") if _is_touch_cr else _("Giữ chuột hoặc phím Space để tua nhanh 3x")) font FONT_MONO_FALLBACK size (20 if _is_touch_cr else 16) color "#cbd5e1" xalign 0.5 ypos 996 substitute False

    else:
        add Solid("#05070a")
        add Transform(_final_bg, xysize=(1920, 1080), fit="cover") at (ui_no_motion if _cr_rm else (credits_fade_out if ctrl.stage == "fadeout" else credits_fade_in))
        add Solid(_scrim_col) at (ui_no_motion if _cr_rm else (credits_fade_out if ctrl.stage == "fadeout" else credits_fade_in))

        if ctrl.stage == "thankyou":
            key "K_SPACE" action Function(ctrl.ui_trigger_fadeout)
            key "K_RETURN" action Function(ctrl.ui_trigger_fadeout)
            key "dismiss" action Function(ctrl.ui_trigger_fadeout)
            button:
                xysize (1920, 1080)
                padding (0, 0)
                background None
                action Function(ctrl.ui_trigger_fadeout)

        vbox at (ui_no_motion if _cr_rm else (credits_fade_out if ctrl.stage == "fadeout" else credits_fade_in)):
            spacing 20
            xalign 0.5
            yalign 0.5
            xsize 1220

            text _("Và cuối cùng...") font FONT_MONO_BOLD size 22 color _accent_col xalign 0.5
            add Solid("#ff6b7866" if _is_hidden else "#f2c96b66", xysize=(380, 2)) xalign 0.5
            text __(CREDITS_THANK_YOU[ctrl.mode]) font FONT_HAND_FALLBACK size 38 color "#f7f4ee" xalign 0.5 text_align 0.5 line_spacing 10 outlines [(2, "#05070ae0", 0, 0)] substitute False
            add Solid("#00000000", xysize=(1, 18))
            text _("Cây thông, kỳ thi và Giáng sinh") font FONT_DISPLAY_FALLBACK size 44 color "#ffffff" xalign 0.5 outlines [(3, "#05070ae8", 0, 0)]
            add Solid("#00000000", xysize=(1, 12))
            if ctrl.stage == "thankyou":
                text (_("(Chạm màn hình để tiếp tục)") if _is_touch_cr else _("(Click chuột hoặc bấm phím bất kỳ để tiếp tục)")) font FONT_MONO_FALLBACK size 18 color "#cbd5e1" xalign 0.5 substitute False

        if ctrl.stage == "fadeout":
            timer (0.15 if persistent.reduce_motion else 0.9) action exit_action

    ## Nút thoát / skip gọn ở góc dưới phải
    if ctrl.stage != "fadeout":
        textbutton skip_label:
            style "hud_btn_pill"
            action skip_action
            xalign 0.97
            yalign 0.96
            padding ((26, 14) if _is_touch_cr else (20, 10))
            yminimum (64 if _is_touch_cr else 0)
            text_size (24 if _is_touch_cr else 20)


screen credits_screen(ctrl):
    modal True
    zorder 125
    $ _skip_lbl = _("Bỏ qua → Giveaway (Esc)") if ctrl.mode == "hidden" else _("Bỏ qua (Esc)")
    use credits_content(ctrl, Return("done"), Return("skip"), _skip_lbl)


screen credits_replay_screen(mode="true"):
    tag menu
    modal True
    default ctrl = CreditsController(mode=mode)
    on "show" action [SetScreenVariable("ctrl", CreditsController(mode=mode)), Function(play_bgm_safe, "credit_theme_after" if mode == "hidden" else "credit_theme_before", fadein=1.2)]
    key "game_menu" action ShowMenu("main_menu")
    use credits_content(ctrl, ShowMenu("main_menu"), ShowMenu("main_menu"), _("Quay lại (Esc)"))


label play_credits(mode="true"):
    $ stop_sfx_safe(0.1, channel="sfx_loop")
    if "sync_hud_stress_sfx" in globals():
        $ sync_hud_stress_sfx(False)
    $ _cr_track = "credit_theme_after" if mode == "hidden" else "credit_theme_before"
    $ play_bgm_safe(_cr_track, fadein=1.2)
    $ _cr_ctrl = CreditsController(mode=mode)
    call screen credits_screen(_cr_ctrl)
    return
