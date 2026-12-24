## Minigame giữ nhịp tim khi chạm mặt "Ai đó" (kiểu DOORS - VSync mượt toàn màn hình)

init -1 python:
    import math
    import pygame
    import random
    import time

    HB_MAX_MISSES = 3
    HB_INTRO_SEC = 1.85
    HB_BEAT_COUNTS = [8, 10, 11, 13, 14]
    HB_TRAVEL_SECS = [1.35, 1.24, 1.14, 1.05, 0.96]
    HB_INTERVALS = [1.18, 1.06, 0.96, 0.88, 0.80]
    HB_HIT_WINDOWS = [0.19, 0.175, 0.165, 0.155, 0.145]
    HB_EARLY_ZONE = 0.36
    HB_DEBOUNCE_SEC = 0.10
    HB_CLOSE_DELAY = 0.45

    def calc_ghost_stress_penalty(base_stress, has_earplugs):
        if base_stress <= 0:
            return 0
        if has_earplugs:
            return (int(base_stress) + 1) // 2
        return int(base_stress)

    class GhostHeartbeatState(object):
        def __init__(self, encounter_num=1, stress_level=0, has_earplugs=False, max_misses=HB_MAX_MISSES, seed=None, bg_disp=None):
            self.encounter_num = max(1, int(encounter_num))
            self.stress_level = max(0, int(stress_level))
            self.has_earplugs = bool(has_earplugs)
            self.max_misses = max(1, int(max_misses))
            self.rng = random.Random(seed)
            self.bg_disp = bg_disp
            self.visual_widget = None

            idx = max(0, min(4, self.encounter_num - 1))
            self.total_beats = HB_BEAT_COUNTS[idx]
            self.travel_sec = max(0.85, HB_TRAVEL_SECS[idx] - (0.08 if self.stress_level > 60 else 0.0))
            self.base_interval = HB_INTERVALS[idx] * (0.90 if self.stress_level > 60 else 1.0)
            self.hit_window = HB_HIT_WINDOWS[idx]

            self.beats = self._generate_beats()
            self.reset_runtime()

        def _generate_beats(self):
            beats = []
            cur_t = HB_INTRO_SEC + 0.45
            prev_side = None
            same_streak = 0
            alt_chance = 0.25 + (0.12 if self.encounter_num >= 3 else 0.0) + (0.15 if self.stress_level > 60 else 0.0)
            for i in range(self.total_beats):
                if same_streak >= 3 and prev_side is not None:
                    side = "right" if prev_side == "left" else "left"
                else:
                    side = self.rng.choice(("left", "right"))
                if i > 0:
                    if (self.encounter_num >= 2 or self.stress_level > 60) and side != prev_side and self.rng.random() < alt_chance:
                        gap = max(0.44, self.base_interval * 0.64)
                    else:
                        gap = self.base_interval * self.rng.uniform(0.92, 1.12)
                    cur_t += gap
                same_streak = (same_streak + 1) if side == prev_side else 1
                prev_side = side
                beats.append({"side": side, "arrive_at": round(cur_t, 4), "state": "pending"})
            return beats

        def reset_runtime(self, now=None):
            cur = time.monotonic() if now is None else now
            self.elapsed = 0.0; self.last_tick = cur; self.last_press_time = -10.0
            self.hits = 0; self.misses = 0; self.won = False; self.failed = False; self.finished = False; self.finish_at = 0.0
            self.pulse_until = -1.0; self.miss_flash_until = -1.0; self.ghost_shake_until = -1.0
            self.left_flash_until = -1.0; self.right_flash_until = -1.0; self.left_flash_err = False; self.right_flash_err = False
            self.last_feedback = ""; self.last_feedback_col = "#fef3c7"; self.last_feedback_until = -1.0
            self.smooth_zoom = 0.96; self.smooth_vig = 0.0
            self.hit_pulse_born = -10.0; self.miss_shake_born = -10.0; self.left_wave_start = -10.0; self.right_wave_start = -10.0; self.feedback_born = -10.0
            self.rings = []; self.sparks = []

        def get_widget(self):
            if self.visual_widget is None:
                self.visual_widget = GhostHeartbeatStage(self)
            return self.visual_widget

        def _redraw(self):
            if self.visual_widget is not None:
                renpy.redraw(self.visual_widget, getattr(self.visual_widget, "_redraw_step", 0))

        def _check_win(self):
            if not self.finished and all(b["state"] != "pending" for b in self.beats):
                self.won = True; self.finished = True; self.finish_at = self.elapsed

        def _spawn_hit_fx(self):
            self.hit_pulse_born = self.elapsed
            self.rings.append({"born": self.elapsed, "delay": 0.0, "max_zoom": 1.48, "peak_alpha": 0.90})
            self.rings.append({"born": self.elapsed, "delay": 0.08, "max_zoom": 1.78, "peak_alpha": 0.50})
            for i in range(10):
                ang = i * (math.tau / 10.0) + self.rng.uniform(-0.18, 0.18)
                self.sparks.append({"born": self.elapsed, "ang": ang, "spd": self.rng.uniform(180.0, 320.0), "life": self.rng.uniform(0.36, 0.54), "sz": self.rng.uniform(0.80, 1.30)})

        def _register_miss(self, msg, side=None):
            self.misses += 1
            self.miss_flash_until = self.elapsed + 0.34
            self.ghost_shake_until = self.elapsed + 0.42
            self.miss_shake_born = self.elapsed
            self.last_feedback = msg
            self.last_feedback_col = "#fca5a5"
            self.last_feedback_until = self.elapsed + 0.52
            self.feedback_born = self.elapsed
            if side == "left":
                self.left_flash_err = True
            elif side == "right":
                self.right_flash_err = True
            if "play_sfx_safe" in globals():
                play_sfx_safe("heartbeat_miss")
            if self.misses >= self.max_misses:
                self.failed = True; self.won = False; self.finished = True; self.finish_at = self.elapsed

        def step_tick(self, now=None):
            cur = time.monotonic() if now is None else now
            dt = min(0.05, max(0.0, cur - self.last_tick))
            self.last_tick = cur
            self.elapsed += dt

            if not self.finished:
                for beat in self.beats:
                    if beat["state"] == "pending" and self.elapsed > (beat["arrive_at"] + self.hit_window):
                        beat["state"] = "missed"
                        self._register_miss(__("CHẬM NHỊP!"))
                        if self.finished:
                            break
                self._check_win()

            if dt > 0.0:
                self.smooth_zoom += (self.ghost_zoom() - self.smooth_zoom) * (1.0 - math.exp(-dt * 6.5))
                self.smooth_vig += (float(min(self.misses, 2)) - self.smooth_vig) * (1.0 - math.exp(-dt * 5.0))
            if self.rings:
                self.rings = [r for r in self.rings if (self.elapsed - r["born"] - r["delay"]) <= 0.55]
            if self.sparks:
                self.sparks = [sp for sp in self.sparks if (self.elapsed - sp["born"]) <= sp["life"]]

        def press_side(self, side, now=None):
            if self.finished or side not in ("left", "right"):
                return None
            cur = time.monotonic() if now is None else now
            if cur < self.last_press_time:
                self.last_press_time = -10.0
            if (cur - self.last_press_time) < HB_DEBOUNCE_SEC:
                return None
            self.last_press_time = cur

            if side == "left":
                self.left_flash_until = self.elapsed + 0.35
                self.left_wave_start = self.elapsed
                self.left_flash_err = False
            else:
                self.right_flash_until = self.elapsed + 0.35
                self.right_wave_start = self.elapsed
                self.right_flash_err = False

            if self.elapsed < HB_INTRO_SEC:
                self._redraw()
                return None

            target = None
            for beat in self.beats:
                if beat["state"] == "pending" and (beat["arrive_at"] - HB_EARLY_ZONE) <= self.elapsed <= (beat["arrive_at"] + self.hit_window):
                    target = beat
                    break

            if target is not None:
                diff = abs(self.elapsed - target["arrive_at"])
                if target["side"] == side and diff <= self.hit_window:
                    target["state"] = "hit"
                    self.hits += 1
                    self.pulse_until = self.elapsed + 0.36
                    self.last_feedback = __("CHUẨN!")
                    self.last_feedback_col = "#fef3c7"
                    self.last_feedback_until = self.elapsed + 0.50
                    self.feedback_born = self.elapsed
                    self._spawn_hit_fx()
                    if "play_sfx_safe" in globals():
                        play_sfx_safe("heartbeat_hit")
                    self._check_win()
                    self._redraw()
                    return True
                target["state"] = "missed"
                msg = __("NHẦM BÊN!") if target["side"] != side else __("QUÁ SỚM!")
                self._register_miss(msg, side=side)
                self._redraw()
                return False

            self._register_miss(__("LỆCH NHỊP!"), side=side)
            self._redraw()
            return False

        def ui_press(self, side):
            self.press_side(side)
            return None

        def ui_check_close(self):
            if self.finished:
                self.step_tick()
            if self.ready_to_close():
                return self.summary()
            return None

        def ready_to_close(self):
            return self.finished and (self.elapsed >= (self.finish_at + HB_CLOSE_DELAY))

        def ghost_zoom(self):
            return (0.96, 1.12, 1.30, 1.46)[min(self.misses, 3)]

        def ghost_offset(self, reduce_motion=False):
            if reduce_motion:
                return (0, 0)
            sway_x = int(round(math.sin(self.elapsed * 1.8) * (7 + self.misses * 3)))
            sway_y = int(round(math.cos(self.elapsed * 2.3) * 4))
            age_m = self.elapsed - self.miss_shake_born
            if 0.0 <= age_m < 0.45:
                decay = math.exp(-age_m * 8.0)
                sway_x += int(round(decay * math.sin(age_m * 52.0) * 20.0))
                sway_y += int(round(decay * math.cos(age_m * 44.0) * 9.0))
            return (sway_x, sway_y)

        def intro_alpha(self):
            if self.elapsed <= 1.20:
                return 1.0
            if self.elapsed >= HB_INTRO_SEC:
                return 0.0
            return max(0.0, (1.0 - (self.elapsed - 1.20) / (HB_INTRO_SEC - 1.20)) ** 1.6)

        def summary(self):
            return {"won": bool(self.won), "misses": int(self.misses), "hits": int(self.hits), "total": int(len(self.beats)), "perfect": bool(self.won and self.misses == 0)}

    class GhostHeartbeatStage(renpy.Displayable):
        def __init__(self, state):
            super(GhostHeartbeatStage, self).__init__()
            self.state = state
            self.w, self.h = 1920, 1080
            self._solids = {}
            self._prog_cache = None
            self._fb_cache = None
            self._touch = bool(renpy.variant("touch") or ("ux_is_mobile_or_tablet" in globals() and ux_is_mobile_or_tablet()))
            self._low_perf = bool("ux_is_low_perf_device" in globals() and ux_is_low_perf_device())
            self._redraw_step = (1.0 / 30.0) if (self._low_perf or ("ux_is_mobile_web" in globals() and ux_is_mobile_web())) else 0
            self.ghost_disp = get_sprite_displayable("ghost", "crying", "??? (Khóc)", "#94a3b8") if "get_sprite_displayable" in globals() else Solid("#94a3b844", xysize=(500, 700))
            self.heart_ok = self._img("gui/custom/hb_heart_center.png", "#fef3c7", (270, 250))
            self.heart_err = self._img("gui/custom/hb_heart_center_err.png", "#ef4444", (270, 250))
            self.heart_ring = self._img("gui/custom/hb_heart_ring.png", "#fef3c755", (380, 350))
            self.heart_left = self._img("gui/custom/hb_heart_left.png", "#fef3c7cc", (140, 250))
            self.heart_right = self._img("gui/custom/hb_heart_right.png", "#fef3c7cc", (140, 250))
            self.spark_img = self._img("gui/custom/hb_spark.png", "#fef3c7", (28, 28))
            self.glow_l = self._img("gui/custom/hb_side_glow_left.png", "#fef3c722", (640, 360))
            self.glow_r = self._img("gui/custom/hb_side_glow_right.png", "#fef3c722", (640, 360))
            self.glow_err_l = self._img("gui/custom/hb_side_glow_err_left.png", "#ef444433", (640, 360))
            self.glow_err_r = self._img("gui/custom/hb_side_glow_err_right.png", "#ef444433", (640, 360))
            self.vigs = [self._img("gui/custom/hb_vignette_{}.png".format(i), "#05020488", (640, 360)) for i in range(3)]
            self.textbox_bg = self._img("gui/custom/textbox_folded_horror_f0.png", "#090406e8", (1740, 238))
            self.bg_disp = state.bg_disp if state.bg_disp is not None else Solid("#050204", xysize=(1920, 1080))
            self.mote_img = self._img("gui/custom/mote_ash.png", "#fca5a588", (12, 12))
            self.mote_seeds = [(i * 158 + 70, (i * 97) % 1080, 18.0 + (i % 4) * 7.0, 0.45 + (i % 3) * 0.25, 0.8 + (i % 3) * 0.35) for i in range(12)]

            self.panel_intro = Frame("gui/custom/panel_horror_f0.png", Borders(28, 28, 28, 28)) if renpy.loadable("gui/custom/panel_horror_f0.png") else Solid("#090406e8", xysize=(860, 152))
            self.txt_title = Text(__("GIỮ NHỊP TIM"), font=FONT_DISPLAY_FALLBACK, size=24, color="#fef3c7", substitute=False)
            self.txt_miss_lbl = Text(__("Lỗi:"), font=FONT_MONO_BOLD, size=20, color="#cbd5e1", substitute=False)
            self.txt_earplugs = Text(__("Tai nghe: -50% Stress"), font=FONT_MONO_BOLD, size=18, color="#7dd3fc", substitute=False)
            self.txt_ad = Text(__("hoặc A / D"), font=FONT_MONO_BOLD, size=18, color="#cbd5e1", substitute=False)
            if self._touch:
                self.txt_kl = Text(__("CHẠM TRÁI"), font=FONT_MONO_BOLD, size=20, color="#fff8e6", substitute=False)
                self.txt_kr = Text(__("CHẠM PHẢI"), font=FONT_MONO_BOLD, size=20, color="#fff8e6", substitute=False)
                self.txt_i2 = Text(__("Chạm nửa trái hoặc phải màn hình khi nửa tim khớp vào giữa"), font=FONT_HAND_FALLBACK, size=25, color="#e2e8f0", substitute=False)
            else:
                self.txt_kl = Text("←", font=FONT_HAND_FALLBACK, size=32, color="#fff8e6", substitute=False)
                self.txt_kr = Text("→", font=FONT_HAND_FALLBACK, size=32, color="#fff8e6", substitute=False)
                self.txt_i2 = Text(__("Bấm mũi tên Trái / Phải khi nửa tim khớp vào giữa (hỗ trợ chạm nửa màn hình)"), font=FONT_HAND_FALLBACK, size=24, color="#e2e8f0", substitute=False)

        def _solid(self, col):
            d = self._solids.get(col)
            if d is None:
                d = Solid(col); self._solids[col] = d
            return d

        def visit(self):
            extra = [self.txt_title, self.txt_miss_lbl, self.txt_earplugs, self.txt_ad, self.txt_kl, self.txt_kr, self.txt_i2]
            if self._prog_cache: extra.append(self._prog_cache[1])
            if self._fb_cache: extra.append(self._fb_cache[1])
            return [self.ghost_disp, self.heart_ok, self.heart_err, self.heart_ring, self.heart_left, self.heart_right, self.spark_img, self.glow_l, self.glow_r, self.glow_err_l, self.glow_err_r, self.textbox_bg, self.bg_disp, self.mote_img, self.panel_intro] + list(self.vigs) + list(self._solids.values()) + extra

        def event(self, ev, x, y, st):
            if ev.type == pygame.MOUSEBUTTONDOWN and getattr(ev, "button", None) == 1:
                self.state.ui_press("left" if x < 960 else "right")
                raise renpy.IgnoreEvent()
            if hasattr(pygame, "FINGERDOWN") and ev.type == pygame.FINGERDOWN:
                fx = float(getattr(ev, "x", 0.5))
                self.state.ui_press("left" if fx < 0.5 else "right")
                raise renpy.IgnoreEvent()
            return None

        def _img(self, rel_path, fb_hex, size):
            return (renpy.displayable(rel_path) if hasattr(renpy, "displayable") else Image(rel_path)) if renpy.loadable(rel_path) else Solid(fb_hex, xysize=size)

        def _render_top_hud(self, r, st, at):
            t_r = renpy.render(self.txt_title, 280, 40, st, at)
            p_key = (self.state.hits, self.state.total_beats)
            if self._prog_cache is None or self._prog_cache[0] != p_key:
                self._prog_cache = (p_key, Text("{}/{}".format(p_key[0], p_key[1]), font=FONT_MONO_BOLD, size=22, color="#f2c96b", substitute=False))
            p_r = renpy.render(self._prog_cache[1], 100, 40, st, at)
            m_r = renpy.render(self.txt_miss_lbl, 110, 40, st, at)
            ep_r = renpy.render(self.txt_earplugs, 260, 40, st, at) if self.state.has_earplugs else None
            content_w = int(t_r.get_size()[0]) + 20 + int(p_r.get_size()[0]) + 22 + int(m_r.get_size()[0]) + 10 + self.state.max_misses * 30 + ((18 + int(ep_r.get_size()[0])) if ep_r else 0)
            bar_w = max(540, content_w + 52)
            bx = 960 - (bar_w // 2)
            r.blit(renpy.render(self._solid("#07050acc"), bar_w, 52, st, at), (bx, 22))
            r.blit(renpy.render(self._solid("#f4efe644"), bar_w, 2, st, at), (bx, 22))
            r.blit(renpy.render(self._solid("#f4efe644"), bar_w, 2, st, at), (bx, 72))
            cx_cur = bx + 26
            r.blit(t_r, (cx_cur, 34))
            cx_cur += int(t_r.get_size()[0]) + 20
            r.blit(p_r, (cx_cur, 35))
            cx_cur += int(p_r.get_size()[0]) + 22
            r.blit(m_r, (cx_cur, 36))
            cx_cur += int(m_r.get_size()[0]) + 10
            for i in range(self.state.max_misses):
                r.blit(renpy.render(self._solid("#ef4444" if i < self.state.misses else "#334155"), 22, 14, st, at), (cx_cur + i * 30, 41))
            if ep_r is not None:
                r.blit(ep_r, (cx_cur + self.state.max_misses * 30 + 18, 37))

        def _render_heart_stage(self, r, now_t, reduce_motion, st, at):
            cx, cy = 960, 855
            age_m = now_t - self.state.miss_shake_born
            tb_ox = int(round(math.exp(-age_m * 8.0) * math.sin(age_m * 55.0) * 6.0)) if (not reduce_motion and 0.0 <= age_m < 0.38) else 0
            r.blit(renpy.render(Transform(self.textbox_bg, xysize=(1740, 256)), 1740, 256, st, at), (90 + tb_ox, 728))
            r.blit(renpy.render(self._solid("#fef3c71c"), 1720, 2, st, at), (100, cy - 1))
            for beat in self.state.beats:
                if beat["state"] == "pending" and abs(now_t - beat["arrive_at"]) <= self.state.hit_window:
                    hr_r = renpy.render(Transform(self.heart_ring, zoom=0.88, alpha=0.28), 380, 350, st, at)
                    r.blit(hr_r, (cx - int(hr_r.get_size()[0] // 2), cy - int(hr_r.get_size()[1] // 2)))
                    break
            for ring in self.state.rings:
                rage = now_t - ring["born"] - ring["delay"]
                if 0.0 <= rage < 0.48:
                    rp = rage / 0.48
                    rz = 0.78 + (ring["max_zoom"] - 0.78) * (1.0 - (1.0 - rp) ** 2.2)
                    ra = max(0.0, ((1.0 - rp) ** 1.8) * ring["peak_alpha"])
                    rr = renpy.render(Transform(self.heart_ring, zoom=rz, alpha=ra), 760, 700, st, at)
                    r.blit(rr, (cx - int(rr.get_size()[0] // 2), cy - int(rr.get_size()[1] // 2)))
            if not reduce_motion:
                for sp in self.state.sparks:
                    sage = now_t - sp["born"]
                    if 0.0 <= sage < sp["life"]:
                        sp_p = sage / sp["life"]
                        dist = sp["spd"] * (1.0 - (1.0 - sp_p) ** 2.4)
                        sr_im = renpy.render(Transform(self.spark_img, zoom=max(0.1, sp["sz"] * (1.0 - sp_p * 0.65)), alpha=max(0.0, (1.0 - sp_p) ** 1.6)), 48, 48, st, at)
                        r.blit(sr_im, (int(round(cx + math.cos(sp["ang"]) * dist)) - int(sr_im.get_size()[0] // 2), int(round(cy + math.sin(sp["ang"]) * dist)) - int(sr_im.get_size()[1] // 2)))
            age_m = now_t - self.state.miss_shake_born
            czoom = 1.0 if reduce_motion else (1.0 + 0.022 * math.sin(now_t * 3.6))
            age_p = now_t - self.state.hit_pulse_born
            if 0.0 <= age_p < 0.38:
                czoom = max(0.92, czoom + 0.20 * math.exp(-age_p * 8.0) * math.cos(age_p * 14.0))
            mx = int(round(math.exp(-age_m * 9.0) * math.sin(age_m * 60.0) * 14.0)) if (not reduce_motion and 0.0 <= age_m < 0.36) else 0
            c_r = renpy.render(Transform(self.heart_err if (now_t < self.state.miss_flash_until) else self.heart_ok, zoom=czoom), 400, 380, st, at)
            r.blit(c_r, (cx + mx - int(c_r.get_size()[0] // 2), cy - int(c_r.get_size()[1] // 2)))
            for beat in self.state.beats:
                if beat["state"] != "pending":
                    continue
                start_t = beat["arrive_at"] - self.state.travel_sec
                if not (start_t <= now_t <= beat["arrive_at"] + self.state.hit_window):
                    continue
                prog = max(0.0, (now_t - start_t) / max(0.01, self.state.travel_sec))
                alpha = min(1.0, prog / 0.18)
                if prog > 1.0:
                    alpha *= max(0.25, 1.0 - ((now_t - beat["arrive_at"]) / max(0.01, self.state.hit_window)) * 0.65)
                hzoom = 0.88 + 0.12 * min(1.0, prog)
                is_left = (beat["side"] == "left")
                px = int(round((90 + (825 - 90) * prog) if is_left else (1690 + (955 - 1690) * prog)))
                src = self.heart_left if is_left else self.heart_right
                h_r = renpy.render(Transform(src, zoom=hzoom, alpha=alpha), 160, 280, st, at)
                r.blit(h_r, (px, cy - int(h_r.get_size()[1] // 2)))
            age_f = now_t - self.state.feedback_born
            if 0.0 <= age_f < 0.52 and self.state.last_feedback:
                fp = age_f / 0.52
                fy = 684 - int(34.0 * (1.0 - (1.0 - fp) ** 2.0))
                fa = max(0.0, min(1.0, 1.0 - max(0.0, (fp - 0.35) / 0.65)))
                f_key = (self.state.last_feedback, self.state.last_feedback_col)
                if self._fb_cache is None or self._fb_cache[0] != f_key:
                    self._fb_cache = (f_key, Text(f_key[0], font=FONT_MONO_BOLD, size=32, color=f_key[1], substitute=False))
                fb_r = renpy.render(Transform(self._fb_cache[1], alpha=fa), 420, 60, st, at)
                r.blit(fb_r, (960 - int(fb_r.get_size()[0] // 2), fy))

        def render(self, width, height, st, at):
            self.state.step_tick()
            now_t = self.state.elapsed
            reduce_motion = bool(getattr(persistent, "reduce_motion", False)) or self._low_perf
            age_m = now_t - self.state.miss_shake_born
            r = renpy.Render(self.w, self.h)

            if reduce_motion:
                r.blit(renpy.render(self.bg_disp, 1920, 1080, st, at), (0, 0))
                r.blit(renpy.render(self._solid("#04010350"), 1920, 1080, st, at), (0, 0))
            else:
                cam_z = 1.05 + 0.035 * self.state.smooth_vig + 0.012 * math.sin(now_t * 1.4)
                age_p = now_t - self.state.hit_pulse_born
                if 0.0 <= age_p < 0.28:
                    cam_z += 0.014 * (1.0 - age_p / 0.28)
                cam_x = int(round(math.sin(now_t * 1.15) * (12 + self.state.misses * 6)))
                cam_y = int(round(math.cos(now_t * 1.55) * (7 + self.state.misses * 4)))
                if 0.0 <= age_m < 0.42:
                    dec = math.exp(-age_m * 7.5)
                    cam_x += int(round(dec * math.sin(age_m * 58.0) * 26.0))
                    cam_y += int(round(dec * math.cos(age_m * 47.0) * 14.0))
                bg_r = renpy.render(Transform(self.bg_disp, zoom=cam_z), 1920, 1080, st, at)
                r.blit(bg_r, (960 + cam_x - int(bg_r.get_size()[0] // 2), 540 + cam_y - int(bg_r.get_size()[1] // 2)))
                flicker = 0.26 + 0.05 * self.state.misses + 0.05 * math.sin(now_t * 3.7) + 0.03 * max(0.0, math.sin(now_t * 23.0))
                r.blit(renpy.render(Transform(self._solid("#040103"), alpha=min(0.55, flicker)), 1920, 1080, st, at), (0, 0))
                for mx0, my0, mspd, mamp, msz in self.mote_seeds:
                    mr = renpy.render(Transform(self.mote_img, zoom=msz, alpha=0.55), 24, 24, st, at)
                    r.blit(mr, (int(mx0 + math.sin(now_t * mamp + my0) * 22.0), int((my0 - now_t * mspd) % 1080)))

            gx, gy = self.state.ghost_offset(reduce_motion)
            gr = renpy.render(Transform(self.ghost_disp, zoom=max(0.1, self.state.smooth_zoom)), 1920, 1080, st, at)
            r.blit(gr, (960 + gx - int(gr.get_size()[0] // 2), 500 + gy - int(gr.get_size()[1] // 2)))
            sv = max(0.0, min(2.0, self.state.smooth_vig))
            lo, frac = min(1, int(math.floor(sv))), max(0.0, min(1.0, sv - min(1, int(math.floor(sv)))))
            r.blit(renpy.render(Transform(self.vigs[lo], xysize=(1920, 1080), alpha=max(0.1, 1.0 - frac * 0.45)), 1920, 1080, st, at), (0, 0))
            if frac > 0.02 and not self._low_perf:
                r.blit(renpy.render(Transform(self.vigs[min(2, lo + 1)], xysize=(1920, 1080), alpha=frac), 1920, 1080, st, at), (0, 0))
            if 0.0 <= age_m < 0.36:
                r.blit(renpy.render(Transform(self._solid("#991b1b"), alpha=((1.0 - age_m / 0.36) ** 2.0) * 0.34), 1920, 1080, st, at), (0, 0))
            for wave_start, is_err, g_ok, g_err in ((self.state.left_wave_start, self.state.left_flash_err, self.glow_l, self.glow_err_l), (self.state.right_wave_start, self.state.right_flash_err, self.glow_r, self.glow_err_r)):
                age_w = now_t - wave_start
                if 0.0 <= age_w < 0.42:
                    r.blit(renpy.render(Transform(g_err if is_err else g_ok, xysize=(1920, 1080), alpha=((1.0 - age_w / 0.42) ** 2.0) * 0.88), 1920, 1080, st, at), (0, 0))
            self._render_top_hud(r, st, at)
            ia = self.state.intro_alpha()
            if ia > 0.02:
                iy = 460 - int((1.0 - ia) * 18.0)
                r.blit(renpy.render(Transform(self.panel_intro, alpha=ia), 860, 152, st, at), (530, iy))
                kw = 176 if self._touch else 64
                kx_l, kx_r, ky = 946 - kw, 974, iy + 26
                for kx, ktxt in ((kx_l, self.txt_kl), (kx_r, self.txt_kr)):
                    r.blit(renpy.render(Transform(self._solid("#140f16"), xysize=(kw, 48), alpha=ia), kw, 48, st, at), (kx, ky))
                    r.blit(renpy.render(Transform(self._solid("#f2c96baa"), xysize=(kw, 2), alpha=ia), kw, 2, st, at), (kx, ky))
                    r.blit(renpy.render(Transform(self._solid("#f2c96baa"), xysize=(kw, 2), alpha=ia), kw, 2, st, at), (kx, ky + 46))
                    kr = renpy.render(Transform(ktxt, alpha=ia), kw, 48, st, at)
                    r.blit(kr, (kx + (kw - int(kr.get_size()[0])) // 2, ky + (48 - int(kr.get_size()[1])) // 2))
                r.blit(renpy.render(Transform(self._solid("#f4efe644"), xysize=(2, 34), alpha=ia), 2, 34, st, at), (959, ky + 7))
                if not self._touch:
                    r.blit(renpy.render(Transform(self.txt_ad, alpha=ia), 140, 36, st, at), (kx_r + kw + 18, ky + 13))
                r2 = renpy.render(Transform(self.txt_i2, alpha=ia), 800, 44, st, at)
                r.blit(r2, (960 - int(r2.get_size()[0] // 2), iy + 92))
            self._render_heart_stage(r, now_t, reduce_motion, st, at)
            if not self.state.ready_to_close():
                renpy.redraw(self, self._redraw_step)
            return r

screen ghost_heartbeat_screen(st):
    modal True
    zorder 120
    $ _hb_touch = renpy.variant("touch") or ux_is_phone_ui()
    key "game_menu" action NullAction()
    key "K_ESCAPE" action NullAction()
    key ["K_LEFT", "K_a"] action Function(st.ui_press, "left")
    key ["K_RIGHT", "K_d"] action Function(st.ui_press, "right")
    timer 0.05 repeat True action Function(st.ui_check_close, _update_screens=False)
    add st.get_widget()
    if _hb_touch:
        frame:
            background Solid("#090406cc")
            xpos 46 ypos 996 xysize (260, 66)
            text _("← TRÁI") font FONT_MONO_BOLD size 28 color "#ffe49e" align (0.5, 0.5)
        frame:
            background Solid("#090406cc")
            xpos 1614 ypos 996 xysize (260, 66)
            text _("PHẢI →") font FONT_MONO_BOLD size 28 color "#ffe49e" align (0.5, 0.5)

label run_ghost_heartbeat_minigame(enc_num=1, cur_stress=0):
    $ _hb_had_hud = renpy.get_screen("survival_hud") is not None
    window hide
    $ renpy.hide_screen("survival_hud")
    hide ghost crying
    python:
        _hb_earplugs = inventory.get("earplugs", 0) > 0
        _hb_bg = get_room_bg(current_room) if "get_room_bg" in globals() else None
        _hb_state = GhostHeartbeatState(encounter_num=enc_num, stress_level=cur_stress, has_earplugs=_hb_earplugs, bg_disp=_hb_bg)
        _hb_result = renpy.call_screen("ghost_heartbeat_screen", st=_hb_state)
    if _hb_had_hud:
        $ renpy.show_screen("survival_hud")
    window auto
    return _hb_result
