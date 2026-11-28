## Minigame trình duyệt Chrome & Chrome Dino (Khủng long mất mạng)

init python:
    import random
    import pygame

    # Ma trận pixel-art cho Chrome Dino (px = 3 -> kích thước gọn, sắc nét)
    DINO_SPRITE_IDLE = [
        "............########..",
        "...........##########.",
        "...........##.#######.",
        "...........##########.",
        "...........##########.",
        "...........#####......",
        "...........########...",
        "#.........#####.......",
        "#.......#######.......",
        "##....###########.....",
        "###..##########.#.....",
        "###############.......",
        "###############.......",
        ".############.........",
        "..###########.........",
        "...#########..........",
        "....#######...........",
        ".....###.##...........",
        ".....##...#...........",
        ".....#....#...........",
        ".....##...##..........",
        "......................",
    ]

    DINO_SPRITE_RUN1 = [
        "............########..",
        "...........##########.",
        "...........##.#######.",
        "...........##########.",
        "...........##########.",
        "...........#####......",
        "...........########...",
        "#.........#####.......",
        "#.......#######.......",
        "##....###########.....",
        "###..##########.#.....",
        "###############.......",
        "###############.......",
        ".#############........",
        "..############........",
        "...##########.........",
        "....########..........",
        ".....###...###........",
        ".....##...............",
        ".....#................",
        ".....##...............",
        "......................",
    ]

    DINO_SPRITE_RUN2 = [
        "............########..",
        "...........##########.",
        "...........##.#######.",
        "...........##########.",
        "...........##########.",
        "...........#####......",
        "...........########...",
        "#.........#####.......",
        "#.......#######.......",
        "##....###########.....",
        "###..##########.#.....",
        "###############.......",
        "###############.......",
        ".############.........",
        "..###########.........",
        "...#########..........",
        "....#######...........",
        ".....##..##...........",
        "......##..#...........",
        "..........#...........",
        "..........##..........",
        "......................",
    ]

    DINO_SPRITE_DEAD = [
        "............########..",
        "...........##########.",
        "...........##...#####.",
        "...........##.#.#####.",
        "...........##...#####.",
        "...........########...",
        "...........#####......",
        "#.........#####.......",
        "#.......#######.......",
        "##....###########.....",
        "###..##########.#.....",
        "###############.......",
        "###############.......",
        ".############.........",
        "..###########.........",
        "...#########..........",
        "....#######...........",
        ".....###.##...........",
        ".....##...#...........",
        ".....#....#...........",
        ".....##...##..........",
        "......................",
    ]

    DINO_SPRITE_DUCK1 = [
        "................########..",
        "...............##########.",
        "#.............###.#######.",
        "##...........############.",
        "###....##################.",
        "#########################.",
        ".######################...",
        "..##################.#....",
        "....##############........",
        "......####..###...........",
        "......##.....##...........",
        "......#...................",
        "......##..................",
        "..........................",
    ]

    DINO_SPRITE_DUCK2 = [
        "................########..",
        "...............##########.",
        "#.............###.#######.",
        "##...........############.",
        "###....##################.",
        "#########################.",
        ".######################...",
        "..##################.#....",
        "....##############........",
        "......####..###...........",
        "......###...##............",
        "............#.............",
        "............##............",
        "..........................",
    ]

    CACTUS_SMALL_1 = [
        "....##....",
        "...####...",
        "...####...",
        "#..####...",
        "##.####.#.",
        "##.####.##",
        "##.####.##",
        "#######.##",
        ".######.##",
        "...#######",
        "...######.",
        "...####...",
        "...####...",
        "...####...",
        "...####...",
        "...####...",
        "...####...",
        "...####...",
    ]

    CACTUS_SMALL_2 = [
        "....##.......##....",
        "...####.....####...",
        "...####.....####...",
        "#..####.....####.#.",
        "##.####.#.#.####.##",
        "##.####.########.##",
        "#######.##.#####.##",
        ".######.##..#######",
        "...#######...#####.",
        "...######....####..",
        "...####......####..",
        "...####......####..",
        "...####......####..",
        "...####......####..",
        "...####......####..",
        "...####......####..",
        "...####......####..",
        "...####......####..",
    ]

    CACTUS_TALL_1 = [
        ".....###.....",
        "....#####....",
        "....#####....",
        ".#..#####....",
        "###.#####..#.",
        "###.#####.###",
        "###.#####.###",
        "###.#####.###",
        "#########.###",
        ".########.###",
        "....#########",
        "....########.",
        "....#####....",
        "....#####....",
        "....#####....",
        "....#####....",
        "....#####....",
        "....#####....",
        "....#####....",
        "....#####....",
        "....#####....",
        "....#####....",
        "....#####....",
        "....#####....",
    ]

    CACTUS_TALL_2 = [
        ".....###........###.....",
        "....#####......#####....",
        "....#####......#####....",
        ".#..#####..#...#####....",
        "###.#########.######..#.",
        "###.#########.######.###",
        "#########.###.######.###",
        ".########.###.##########",
        "....#########.########..",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
        "....#####.....#####.....",
    ]

    PTERO_1 = [
        ".........##...........",
        "........####..........",
        ".......######.........",
        "......#######.........",
        "..###.########........",
        ".#####.#########......",
        "##################....",
        "....################..",
        "......#############...",
        "........#########.....",
        "..........#####.......",
        "......................",
        "......................",
        "......................",
    ]

    PTERO_2 = [
        "......................",
        "......................",
        "......................",
        "..###.................",
        ".#####................",
        "##################....",
        "....################..",
        "......#############...",
        ".......##########.....",
        "........######........",
        "........#####.........",
        ".........###..........",
        "..........##..........",
        "......................",
    ]

    CLOUD_SPRITE = [
        "..........######........",
        "........##########......",
        "....##################..",
        "..######################",
        "########################",
        ".######################.",
    ]

    MOON_SPRITE = [
        "....####..",
        "..#####...",
        ".#####....",
        "#####.....",
        "#####.....",
        "#####.....",
        ".#####....",
        "..#####...",
        "....####..",
    ]

    def build_pixel_sprite(rows, color_hex, px=3):
        """Chuyển lưới ASCII thành Fixed các dải Solid nén ngang để render nhanh."""
        h = len(rows) * px
        w = (len(rows[0]) if rows else 0) * px
        children = []
        for ry, row in enumerate(rows):
            x = 0
            n = len(row)
            while x < n:
                if row[x] == "#":
                    start = x
                    while x < n and row[x] == "#":
                        x += 1
                    children.append(
                        Transform(
                            Solid(color_hex, xysize=((x - start) * px, px)),
                            xpos=start * px,
                            ypos=ry * px,
                        )
                    )
                else:
                    x += 1
        return Fixed(*children, xysize=(w, h)), w, h

    def _build_dino_sprite_cache(px=3):
        sprite_defs = {
            "dino_idle": DINO_SPRITE_IDLE,
            "dino_run1": DINO_SPRITE_RUN1,
            "dino_run2": DINO_SPRITE_RUN2,
            "dino_dead": DINO_SPRITE_DEAD,
            "dino_duck1": DINO_SPRITE_DUCK1,
            "dino_duck2": DINO_SPRITE_DUCK2,
            "cactus_s1": CACTUS_SMALL_1,
            "cactus_s2": CACTUS_SMALL_2,
            "cactus_t1": CACTUS_TALL_1,
            "cactus_t2": CACTUS_TALL_2,
            "ptero1": PTERO_1,
            "ptero2": PTERO_2,
            "cloud": CLOUD_SPRITE,
            "moon": MOON_SPRITE,
        }
        cache = {}
        for theme, fg, cloud_col in [("day", "#535353", "#d4d4d8"), ("night", "#d4d4d8", "#4b5563")]:
            for name, grid in sprite_defs.items():
                col = cloud_col if name == "cloud" else fg
                cache[(theme, name)] = build_pixel_sprite(grid, col, px)
        cache[("day", "favicon")] = build_pixel_sprite(DINO_SPRITE_IDLE, "#535353", 1)
        return cache

    DINO_SPRITE_CACHE = _build_dino_sprite_cache(3)

    class ChromeDinoGame(renpy.Displayable):
        """Minigame Chrome Dino chạy mượt theo delta-time trong Ren'Py."""

        WIDTH = 1060
        HEIGHT = 320
        GROUND_Y = 266
        DINO_X = 86
        JUMP_VEL = -780.0
        GRAVITY = 2350.0

        def __init__(self, **kwargs):
            super(ChromeDinoGame, self).__init__(**kwargs)
            self.px = 3
            self.best_session_score = 0
            self.reset(start_immediately=False)

        @staticmethod
        def _get_sprite(theme, name):
            return DINO_SPRITE_CACHE[(theme, name)]

        def reset(self, start_immediately=False):
            was_night = getattr(self, "score", 0) // 700 % 2 == 1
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
            self.clouds = [
                [260.0, 62.0, 0.22],
                [640.0, 96.0, 0.18],
                [940.0, 48.0, 0.25],
            ]
            self.stars = [
                (140, 52), (310, 88), (470, 44), (620, 74),
                (790, 58), (920, 92), (1010, 40),
            ]
            self.bumps = [
                [i * 75 + random.randint(0, 35), random.choice([4, 8, 12]), random.choice([4, 8])]
                for i in range(16)
            ]
            if was_night:
                renpy.restart_interaction()
            renpy.redraw(self, 0)

        def is_night_mode(self):
            return (self.score // 700) % 2 == 1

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
            self.dino_vy = self.JUMP_VEL
            self.on_ground = False
            self.ducking = False
            self.dino_y = float(self.GROUND_Y - 66)

        def set_duck(self, active):
            if self.state == "idle" and active:
                return
            self.ducking = bool(active)
            if self.ducking and self.on_ground and self.state == "running":
                self.dino_y = float(self.GROUND_Y - 42)
            elif not self.ducking and self.on_ground and self.state != "dead":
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

            # Mây & mặt đất
            for c in self.clouds:
                c[0] -= move_dx * c[2]
                if c[0] < -90:
                    c[0] = float(self.WIDTH + random.randint(20, 140))
                    c[1] = float(random.randint(36, 128))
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
                self.state = "dead"
                self.dead_time = 0.0
                if not self.on_ground:
                    self.dino_y = min(self.dino_y, float(self.GROUND_Y - 66))

        def render(self, width, height, st, at):
            if self.last_st is None:
                dt = 0.0
            else:
                dt = max(0.0, min(0.05, st - self.last_st))
            self.last_st = st

            self._update(dt)

            night = self.is_night_mode()
            theme = "night" if night else "day"
            bg_col = "#202124" if night else "#ffffff"
            fg_col = "#d4d4d8" if night else "#535353"
            muted_col = "#9ca3af" if night else "#757575"

            r = renpy.Render(self.WIDTH, self.HEIGHT)
            r.blit(renpy.render(Solid(bg_col, xysize=(self.WIDTH, self.HEIGHT)), self.WIDTH, self.HEIGHT, 0, 0), (0, 0))

            # Trăng & sao khi vào chế độ ban đêm
            if night:
                for sx, sy in self.stars:
                    r.blit(renpy.render(Solid("#9ca3af", xysize=(3, 3)), 3, 3, 0, 0), (sx, sy))
                moon_disp, mw, mh = self._get_sprite(theme, "moon")
                r.blit(renpy.render(moon_disp, mw, mh, 0, 0), (830, 42))

            # Mây trôi
            cloud_disp, cw, ch = self._get_sprite(theme, "cloud")
            cloud_r = renpy.render(cloud_disp, cw, ch, 0, 0)
            for cx, cy, _ in self.clouds:
                r.blit(cloud_r, (int(cx), int(cy)))

            # Đường mặt đất & sỏi
            r.blit(renpy.render(Solid(fg_col, xysize=(self.WIDTH, 2)), self.WIDTH, 2, 0, 0), (0, self.GROUND_Y))
            for bx, bw, by_off in self.bumps:
                if 0 <= bx <= self.WIDTH:
                    r.blit(renpy.render(Solid(muted_col, xysize=(int(bw), 2)), int(bw), 2, 0, 0), (int(bx), self.GROUND_Y + by_off))

            # Chướng ngại vật
            for ob in self.obstacles:
                if ob["kind"] == "ptero":
                    key_name = "ptero1" if self.anim_frame == 0 else "ptero2"
                else:
                    key_name = ob["kind"]
                sp_disp, sw, sh = self._get_sprite(theme, key_name)
                r.blit(renpy.render(sp_disp, sw, sh, 0, 0), (int(ob["x"]), int(ob["y"])))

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

            d_disp, dw, dh = self._get_sprite(theme, d_key)
            r.blit(renpy.render(d_disp, dw, dh, 0, 0), (self.DINO_X, int(dy)))

            # Bảng điểm góc phải trên
            hi = int(store.persistent.dino_high_score)
            shown_score = self.milestone_val if (self.milestone_timer > 0.0 and int(self.milestone_timer * 10) % 2 == 0) else self.score
            score_txt = Text("HI {:05d}   {:05d}".format(hi, shown_score), size=24, color=fg_col, bold=True, substitute=False)
            sr = renpy.render(score_txt, 400, 40, 0, 0)
            r.blit(sr, (self.WIDTH - sr.width - 24, 18))

            # Thông báo trạng thái
            if self.state == "idle":
                hint_txt = Text("Nhấn SPACE / ↑ hoặc Click vào đây để bắt đầu!", size=20, color=muted_col, bold=True, substitute=False)
                hr = renpy.render(hint_txt, 600, 32, 0, 0)
                r.blit(hr, ((self.WIDTH - hr.width) // 2, 118))
            elif self.state == "dead":
                go_txt = Text("G A M E   O V E R", size=30, color=fg_col, bold=True, substitute=False)
                gr = renpy.render(go_txt, 500, 40, 0, 0)
                r.blit(gr, ((self.WIDTH - gr.width) // 2, 92))

                re_btn = Frame(
                    Text("↻  Chơi lại (SPACE / Click)", size=22, color="#ffffff", bold=True, substitute=False),
                    background=Solid("#3b82f6"),
                    padding=(24, 10),
                )
                rr = renpy.render(re_btn, 400, 60, 0, 0)
                r.blit(rr, ((self.WIDTH - rr.width) // 2, 148))

            if self.state == "running" or (self.state == "dead" and self.dead_time < 0.3):
                renpy.redraw(self, 0)

            return r

        def event(self, ev, x, y, st):
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                if 0 <= x <= self.WIDTH and 0 <= y <= self.HEIGHT:
                    self.press_jump()
                    raise renpy.IgnoreEvent()
            elif ev.type == pygame.KEYUP and ev.key in (pygame.K_DOWN, pygame.K_s):
                self.set_duck(False)
            return None


screen chrome_dino_browser_screen():
    modal True
    zorder 98

    default dino_game = ChromeDinoGame()
    $ is_night = dino_game.is_night_mode()
    $ page_bg = "#202124" if is_night else "#ffffff"
    $ page_fg = "#e8eaed" if is_night else "#202124"
    $ page_sub = "#9aa0a6" if is_night else "#5f6368"

    ## Phím điều khiển game & thoát trình duyệt
    key "K_SPACE" action Function(dino_game.press_jump)
    key "K_UP" action Function(dino_game.press_jump)
    key "K_w" action Function(dino_game.press_jump)
    key "K_DOWN" action Function(dino_game.set_duck, True)
    key "K_s" action Function(dino_game.set_duck, True)
    key "keyup_K_DOWN" action Function(dino_game.set_duck, False)
    key "keyup_K_s" action Function(dino_game.set_duck, False)
    key "K_ESCAPE" action Return(max(dino_game.best_session_score, dino_game.score))

    add Solid("#020617cc")

    ## Khung cửa sổ trình duyệt Google Chrome
    frame:
        background Solid("#dadce0")
        xalign 0.5
        yalign 0.5
        xsize 1480
        ysize 880
        padding (2, 2)

        vbox:
            spacing 0
            xfill True

            ## 1. Thanh tiêu đề & Tab của Chrome
            frame:
                background Solid("#dee1e6")
                xfill True
                ysize 52
                padding (12, 8, 0, 0)

                hbox:
                    xfill True
                    yalign 1.0

                    ## Tab đang mở
                    hbox:
                        spacing 8
                        frame:
                            background Solid("#ffffff")
                            xsize 360
                            ysize 44
                            padding (16, 0)
                            hbox:
                                spacing 10
                                yalign 0.5
                                xfill True
                                add DINO_SPRITE_CACHE[("day", "favicon")][0] yalign 0.5
                                text "Không có kết nối Internet" size 18 color "#202124" yalign 0.5 substitute False
                                textbutton "×":
                                    action Return(max(dino_game.best_session_score, dino_game.score))
                                    xalign 1.0
                                    yalign 0.5
                                    padding (8, 2)
                                    background None
                                    hover_background Solid("#e8eaed")
                                    text_size 20
                                    text_color "#5f6368"
                                    text_hover_color "#202124"

                        textbutton "+":
                            action Notify("Không thể mở tab mới khi mất kết nối Internet!")
                            yalign 0.5
                            padding (12, 4)
                            background None
                            hover_background Solid("#cbd5e1")
                            text_size 22
                            text_color "#5f6368"

                    ## Nút điều khiển cửa sổ (— □ ✕) ở góc phải trên
                    hbox:
                        spacing 0
                        xalign 1.0
                        yalign 0.0
                        textbutton "—":
                            action Notify("Đang thu nhỏ? Bấm ✕ để thoát trình duyệt nhé!")
                            xysize (56, 44)
                            background None
                            hover_background Solid("#cbd5e1")
                            text_size 18
                            text_color "#202124"
                            text_xalign 0.5
                            text_yalign 0.5
                        textbutton "□":
                            action NullAction()
                            xysize (56, 44)
                            background None
                            hover_background Solid("#cbd5e1")
                            text_size 18
                            text_color "#202124"
                            text_xalign 0.5
                            text_yalign 0.5
                        textbutton "✕":
                            action Return(max(dino_game.best_session_score, dino_game.score))
                            xysize (62, 44)
                            background None
                            hover_background Solid("#e81123")
                            text_size 20
                            text_color "#202124"
                            text_hover_color "#ffffff"
                            text_xalign 0.5
                            text_yalign 0.5

            ## 2. Thanh công cụ & thanh địa chỉ (Omnibox)
            frame:
                background Solid("#ffffff")
                xfill True
                ysize 58
                padding (14, 8)

                hbox:
                    spacing 10
                    yalign 0.5
                    xfill True

                    textbutton "←":
                        action Return(max(dino_game.best_session_score, dino_game.score))
                        xysize (40, 38)
                        background None
                        hover_background Solid("#f1f3f4")
                        text_size 22
                        text_color "#5f6368"
                        text_xalign 0.5
                        text_yalign 0.5
                    textbutton "→":
                        action NullAction()
                        xysize (40, 38)
                        background None
                        text_size 22
                        text_color "#bdc1c6"
                        text_xalign 0.5
                        text_yalign 0.5
                    textbutton "↻":
                        action Function(dino_game.reset, False)
                        xysize (40, 38)
                        background None
                        hover_background Solid("#f1f3f4")
                        text_size 22
                        text_color "#5f6368"
                        text_xalign 0.5
                        text_yalign 0.5

                    frame:
                        background Solid("#f1f3f4")
                        xfill True
                        ysize 40
                        padding (16, 0)
                        hbox:
                            spacing 10
                            yalign 0.5
                            text "⚠" size 18 color "#5f6368" substitute False
                            text "chrome://dino" size 18 color "#202124" substitute False
                            text "(Không có kết nối Internet)" size 16 color "#80868b" yalign 0.5 substitute False

                    textbutton "Thoát trình duyệt":
                        action Return(max(dino_game.best_session_score, dino_game.score))
                        ysize 40
                        padding (16, 0)
                        background Solid("#f1f3f4")
                        hover_background Solid("#fee2e2")
                        text_size 17
                        text_color "#3c4043"
                        text_hover_color "#b91c1c"
                        text_yalign 0.5

            add Solid("#dadce0", xysize=(1476, 1))

            ## 3. Nội dung trang web Chrome Offline + Trò chơi Dino
            frame:
                background Solid(page_bg)
                xfill True
                ysize 765
                padding (80, 42)

                vbox:
                    spacing 18
                    xalign 0.5
                    xsize 1080

                    ## Vùng trò chơi Dino
                    frame:
                        background Solid(page_bg)
                        xalign 0.5
                        padding (4, 4)
                        add dino_game

                    ## Phần chữ lỗi mất mạng chuẩn giao diện Chrome
                    vbox:
                        spacing 12
                        xsize 760
                        xpos 10

                        text "Không có kết nối Internet" size 32 color page_fg bold True substitute False
                        text "Hãy thử:" size 20 color page_sub substitute False
                        vbox:
                            spacing 6
                            xpos 24
                            text "• Kiểm tra lại cáp mạng, modem và bộ định tuyến" size 19 color page_sub substitute False
                            text "• Kết nối lại với Wi-Fi" size 19 color page_sub substitute False
                            text "• Nhấn SPACE / ↑ / Click chuột để nhảy, giữ ↓ để cúi né chim" size 19 color page_sub substitute False

                        text "ERR_INTERNET_DISCONNECTED" size 15 color page_sub substitute False

                    null height 14

                    frame:
                        background Solid("#2b2d31" if is_night else "#f8f9fa")
                        xfill True
                        padding (18, 12)
                        hbox:
                            xfill True
                            text "Mẹo: SPACE / ↑ / Click = Nhảy  |  ↓ = Cúi (hoặc hạ nhanh)  |  Kỷ lục: [persistent.dino_high_score] điểm" size 18 color page_sub yalign 0.5
                            text "Bấm ✕ hoặc ESC để thoát" size 18 color page_sub xalign 1.0 yalign 0.5 substitute False


label play_chrome_dino_minigame:
    $ _dino_best_run = renpy.call_screen("chrome_dino_browser_screen")
    $ add_time(15, passive_hunger=False)
    $ change_stress(-10)
    if _dino_best_run >= 500:
        mc "Chơi Chrome Dino đạt tận [_dino_best_run] điểm! Đầu óc tỉnh táo hẳn ra luôn."
    elif _dino_best_run > 0:
        mc "Làm vài ván Chrome Dino được [_dino_best_run] điểm, giải tỏa căng thẳng cũng ổn áp phết!"
    else:
        mc "Mở trình duyệt Chrome ngó qua con khủng long mất mạng chút rồi quay lại làm tiếp."
    call check_vital_jump
    return
