## ChromeDinoGame Displayable engine

init python:
    import random
    import pygame

    class ChromeDinoGame(renpy.Displayable):
        """Minigame Chrome Dino chạy mượt theo delta-time trong Ren'Py."""

        WIDTH = 1060
        HEIGHT = 320
        GROUND_Y = 266
        DINO_X = 86
        JUMP_VEL = -780.0
        GRAVITY = 2350.0

        def __init__(self, width=1060, height=320, ground_y=266, dino_x=86, **kwargs):
            super(ChromeDinoGame, self).__init__(**kwargs)
            self.WIDTH = int(width)
            self.HEIGHT = int(height)
            self.GROUND_Y = int(ground_y)
            self.DINO_X = int(dino_x)
            self.best_session_score = 0
            self._dcache = {}
            self._redraw_step = (1.0 / 30.0) if (("ux_is_low_perf_device" in globals() and ux_is_low_perf_device()) or ("ux_is_mobile_web" in globals() and ux_is_mobile_web())) else 0
            self.reset(start_immediately=False)

        @staticmethod
        def _get_sprite(theme, name):
            return DINO_SPRITE_CACHE[(theme, name)]

        def _disp(self, key, builder):
            d = self._dcache.get(key)
            if d is None:
                d = builder()
                self._dcache[key] = d
            return d

        def _solid_r(self, col, w, h, st, at):
            w, h = int(w), int(h)
            d = self._disp(("solid", col, w, h), lambda: Solid(col, xysize=(w, h)))
            return renpy.render(d, w, h, st, at)

        def _sprite_r(self, theme, name, st, at):
            disp, sw, sh = self._get_sprite(theme, name)
            return renpy.render(disp, sw, sh, st, at)

        def visit(self):
            items = list(self._dcache.values())
            if "DINO_SPRITE_CACHE" in globals():
                items.extend(v[0] for v in DINO_SPRITE_CACHE.values())
            return items

        def _blit_score_row(self, r, theme, fg_col, hi, shown_score, st, at):
            line = "HI {:05d}   {:05d}".format(hi, shown_score)
            glyphs = []
            total_w = 0
            for ch in line:
                if ch == " ":
                    total_w += 9
                    glyphs.append((None, 9))
                else:
                    gd = self._disp(
                        ("g", theme, ch),
                        lambda c=ch: Text(c, size=24, color=fg_col, bold=True, substitute=False),
                    )
                    gr = renpy.render(gd, 40, 40, st, at)
                    glyphs.append((gr, gr.width))
                    total_w += gr.width
            x = self.WIDTH - total_w - 24
            for gr, gw in glyphs:
                if gr is not None:
                    r.blit(gr, (x, 18))
                x += gw

        def reset(self, start_immediately=False):
            was_night = getattr(self, "score", 0) // 700 % 2 == 1
            was_ducking = getattr(self, "ducking", False)
            self.state = "running" if start_immediately else "idle"
            self.last_st = None
            self.dino_y = float(self.GROUND_Y - 66)
            self.dino_vy = 0.0
            self.on_ground = True
            self.ducking = False
            self.speed = 430.0
            self.distance = 0.0
            self.score = 0
            self.anim_timer = 0.0
            self.anim_frame = 0
            self.dead_time = 0.0
            self.milestone_timer = 0.0
            self.milestone_val = 0
            self.obstacles = []
            self.spawn_cooldown = 0.65
            self.stars = [
                (sx, sy) for (sx, sy) in [
                    (140, 52), (310, 88), (470, 44), (620, 74),
                    (790, 58), (920, 92), (1010, 40),
                ] if sx < self.WIDTH - 30
            ]
            bump_count = max(10, self.WIDTH // 65)
            self.bumps = [
                [i * 75 + random.randint(0, 35), random.choice([4, 8, 12]), random.choice([4, 8])]
                for i in range(bump_count)
            ]
            if was_night or was_ducking:
                renpy.restart_interaction()
            renpy.redraw(self, 0)

        def is_night_mode(self):
            return (self.score // 700) % 2 == 1

        def commit_exit(self):
            return max(self.best_session_score, self.score)

        def _dino_dims(self):
            if self.ducking and self.on_ground and self.state != "dead":
                return 78, 42
            return 60, 66

        def press_jump(self):
            if self.state == "idle":
                self.state = "running"
                self._do_jump()
            elif self.state == "running":
                if self.on_ground:
                    self._do_jump()
            elif self.state == "dead":
                if self.dead_time >= 0.22:
                    self.reset(start_immediately=True)
                    self._do_jump()
            renpy.redraw(self, 0)

        def _do_jump(self):
            was_ducking = self.ducking
            self.dino_vy = self.JUMP_VEL
            self.on_ground = False
            self.ducking = False
            self.dino_y = float(self.GROUND_Y - 66)
            if was_ducking:
                renpy.restart_interaction()

        def set_duck(self, active):
            if self.state != "running":
                return
            self.ducking = bool(active)
            if self.ducking and self.on_ground:
                self.dino_y = float(self.GROUND_Y - 42)
            elif not self.ducking and self.on_ground:
                self.dino_y = float(self.GROUND_Y - 66)
            renpy.redraw(self, 0)

        def _spawn_obstacle(self):
            if self.score >= 220 and random.random() < 0.28:
                # Chim thằn lằn bay ở 3 độ cao: cao (cúi), vừa (cúi hoặc nhảy), thấp (nhảy)
                kind = "ptero"
                w, h = 66, 42
                y_choices = [
                    self.GROUND_Y - 102,  # Cao: cúi né
                    self.GROUND_Y - 86,   # Vừa: cúi né hoặc nhảy
                    self.GROUND_Y - 48,   # Thấp: nhảy qua
                ]
                oy = float(random.choice(y_choices))
                self.obstacles.append({"kind": kind, "x": float(self.WIDTH + 30), "y": oy, "w": w, "h": h})
            else:
                pool = ["cactus_s1", "cactus_s2", "cactus_t1"]
                if self.score >= 120:
                    pool.append("cactus_t2")
                kind = random.choice(pool)
                _, w, h = self._get_sprite("day", kind)
                self.obstacles.append({
                    "kind": kind,
                    "x": float(self.WIDTH + 30),
                    "y": float(self.GROUND_Y - h),
                    "w": w,
                    "h": h,
                })

        def _check_collisions(self):
            dw, dh = self._dino_dims()
            # Hitbox nới nhẹ để cảm giác chơi công bằng như Chrome Dino thật
            dx1 = self.DINO_X + 10
            dy1 = self.dino_y + 8
            dx2 = self.DINO_X + dw - 10
            dy2 = self.dino_y + dh - 6

            for ob in self.obstacles:
                ox1 = ob["x"] + 6
                oy1 = ob["y"] + 6
                ox2 = ob["x"] + ob["w"] - 6
                oy2 = ob["y"] + ob["h"] - 4
                if dx1 < ox2 and dx2 > ox1 and dy1 < oy2 and dy2 > oy1:
                    return True
            return False

        def _update(self, dt):
            if self.state == "dead":
                self.dead_time += dt
                return
            if self.state != "running":
                return

            self.anim_timer += dt
            if self.anim_timer >= 0.095:
                self.anim_timer -= 0.095
                self.anim_frame = 1 - self.anim_frame

            if self.milestone_timer > 0.0:
                self.milestone_timer = max(0.0, self.milestone_timer - dt)

            self.speed = min(920.0, 430.0 + self.distance * 0.013)
            move_dx = self.speed * dt
            self.distance += move_dx

            old_hundreds = self.score // 100
            old_night = self.is_night_mode()
            self.score = int(self.distance * 0.024)
            if self.score > self.best_session_score:
                self.best_session_score = self.score
            if self.score > store.persistent.dino_high_score:
                store.persistent.dino_high_score = self.score
            if (self.score // 100) > old_hundreds and self.score >= 100:
                self.milestone_val = (self.score // 100) * 100
                self.milestone_timer = 0.85
            if self.is_night_mode() != old_night:
                renpy.restart_interaction()

            # Vật lý nhảy / hạ nhanh
            if not self.on_ground:
                grav = self.GRAVITY * (2.8 if self.ducking else 1.0)
                self.dino_vy += grav * dt
                self.dino_y += self.dino_vy * dt
                target_y = float(self.GROUND_Y - (42 if self.ducking else 66))
                if self.dino_y >= target_y:
                    self.dino_y = target_y
                    self.dino_vy = 0.0
                    self.on_ground = True

            # Mặt đất
            for b in self.bumps:
                b[0] -= move_dx
                if b[0] < -20:
                    b[0] = float(self.WIDTH + random.randint(10, 60))

            # Chướng ngại vật
            for ob in self.obstacles:
                spd_mul = 1.08 if ob["kind"] == "ptero" else 1.0
                ob["x"] -= move_dx * spd_mul
            self.obstacles = [ob for ob in self.obstacles if ob["x"] > -120]

            self.spawn_cooldown -= dt
            if self.spawn_cooldown <= 0.0:
                self._spawn_obstacle()
                min_gap = max(0.58, 1.28 - (self.speed - 430.0) / 850.0)
                self.spawn_cooldown = random.uniform(min_gap, min_gap + 0.65)

            if self._check_collisions():
                was_ducking = self.ducking
                self.ducking = False
                self.state = "dead"
                self.dead_time = 0.0
                if not self.on_ground:
                    self.dino_y = min(self.dino_y, float(self.GROUND_Y - 66))
                if was_ducking:
                    renpy.restart_interaction()

        def render(self, width, height, st, at):
            if self.last_st is None:
                dt = 0.0
            else:
                dt = max(0.0, min(0.06, st - self.last_st))
            self.last_st = st

            self._update(dt)

            night = self.is_night_mode()
            theme = "night" if night else "day"
            bg_col = "#202124" if night else "#ffffff"
            fg_col = "#d4d4d8" if night else "#535353"
            muted_col = "#9ca3af" if night else "#757575"

            r = renpy.Render(self.WIDTH, self.HEIGHT)
            r.blit(self._solid_r(bg_col, self.WIDTH, self.HEIGHT, st, at), (0, 0))

            # Trăng & sao khi vào chế độ ban đêm
            if night:
                star_r = self._solid_r("#9ca3af", 3, 3, st, at)
                for sx, sy in self.stars:
                    r.blit(star_r, (sx, sy))
                r.blit(self._sprite_r(theme, "moon", st, at), (max(120, self.WIDTH - 230), 42))

            # Đường mặt đất & sỏi
            r.blit(self._solid_r(fg_col, self.WIDTH, 2, st, at), (0, self.GROUND_Y))
            for bx, bw, by_off in self.bumps:
                if 0 <= bx <= self.WIDTH:
                    r.blit(self._solid_r(muted_col, int(bw), 2, st, at), (int(bx), self.GROUND_Y + by_off))

            # Chướng ngại vật
            for ob in self.obstacles:
                if ob["kind"] == "ptero":
                    key_name = "ptero1" if self.anim_frame == 0 else "ptero2"
                else:
                    key_name = ob["kind"]
                r.blit(self._sprite_r(theme, key_name, st, at), (int(ob["x"]), int(ob["y"])))

            # Khủng long
            if self.state == "dead":
                d_key = "dino_dead"
                dy = min(self.dino_y, float(self.GROUND_Y - 66))
            elif self.state == "idle":
                d_key = "dino_idle"
                dy = float(self.GROUND_Y - 66)
            elif not self.on_ground:
                d_key = "dino_idle"
                dy = self.dino_y
            elif self.ducking:
                d_key = "dino_duck1" if self.anim_frame == 0 else "dino_duck2"
                dy = float(self.GROUND_Y - 42)
            else:
                d_key = "dino_run1" if self.anim_frame == 0 else "dino_run2"
                dy = float(self.GROUND_Y - 66)

            r.blit(self._sprite_r(theme, d_key, st, at), (self.DINO_X, int(dy)))

            # Bảng điểm góc phải trên
            hi = int(store.persistent.dino_high_score)
            shown_score = self.milestone_val if (self.milestone_timer > 0.0 and int(self.milestone_timer * 10) % 2 == 0) else self.score
            self._blit_score_row(r, theme, fg_col, hi, shown_score, st, at)

            # Thông báo trạng thái
            _cur_lang = getattr(getattr(store, "_preferences", None), "language", None) if "store" in globals() else None
            if self.state == "idle":
                _is_t_lbl = self.WIDTH < 700 or ("renpy" in globals() and (renpy.variant("touch") or ("ux_is_mobile_or_tablet" in globals() and ux_is_mobile_or_tablet())))
                hd = self._disp(
                    ("idle", theme, self.WIDTH, _is_t_lbl, _cur_lang),
                    lambda: Text(
                        __("Chạm vùng chơi hoặc bấm NHẢY!") if _is_t_lbl else __("Nhấn SPACE / ↑ hoặc Click vào đây để bắt đầu!"),
                        size=20, color=muted_col, bold=True, substitute=False,
                    ),
                )
                hr = renpy.render(hd, max(300, self.WIDTH - 40), 32, st, at)
                r.blit(hr, ((self.WIDTH - hr.width) // 2, int(self.HEIGHT * 0.36)))
            elif self.state == "dead":
                gd = self._disp(
                    ("go", theme),
                    lambda: Text("G A M E   O V E R", size=30, color=fg_col, bold=True, substitute=False),
                )
                gr = renpy.render(gd, max(300, self.WIDTH - 40), 40, st, at)
                r.blit(gr, ((self.WIDTH - gr.width) // 2, int(self.HEIGHT * 0.28)))

                rd = self._disp(
                    ("retry", theme, _cur_lang),
                    lambda: Frame(
                        Text("↻  " + __("Chơi lại"), size=22, color="#ffffff", bold=True, substitute=False),
                        background=Solid("#3b82f6"),
                        padding=(28, 10),
                    ),
                )
                rr = renpy.render(rd, max(300, self.WIDTH - 40), 60, st, at)
                r.blit(rr, ((self.WIDTH - rr.width) // 2, int(self.HEIGHT * 0.46)))

            if self.state == "running" or (self.state == "dead" and self.dead_time < 0.3):
                renpy.redraw(self, self._redraw_step)

            return r

        def event(self, ev, x, y, st):
            if ev.type == pygame.MOUSEBUTTONDOWN and getattr(ev, "button", 1) == 1:
                if 0 <= x <= self.WIDTH and 0 <= y <= self.HEIGHT:
                    self.press_jump()
                    raise renpy.IgnoreEvent()
            elif ev.type == pygame.KEYUP and ev.key in (pygame.K_DOWN, pygame.K_s):
                self.set_duck(False)
            return None
