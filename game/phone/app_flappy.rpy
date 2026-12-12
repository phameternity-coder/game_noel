## ============================================================================
## ỨNG DỤNG FLAPPY BIRD — Minigame hoàn chỉnh trong điện thoại
## ============================================================================

init python:
    import math
    import random
    import pygame

    # Palette pixel-art cho chim Flappy Bird cổ điển (17x12, px=2 -> 34x24)
    _FLAPPY_PALETTE = {
        "K": "#1c1917", "L": "#fef08a", "Y": "#facc15", "O": "#f59e0b",
        "W": "#ffffff", "G": "#cbd5e1", "R": "#f97316", "D": "#dc2626",
    }

    _FLAPPY_BIRD_FRAMES = [
        # 0: Cánh giơ lên
        [
            "......KKKKKK.....",
            "....KKLLLLYYKK...",
            "...KLLYYYKWWWWK..",
            ".KKKKKYYYKWWKWK..",
            "KWWWWWKYYKWWKWK..",
            "KWWWWGKYYYKKKK...",
            ".KKKKKYYYYKRRRRK.",
            "..KOOOOOOOKKKKKK.",
            "..KOOOOOOKDDDDDK.",
            "...KOOOOOKKKKKK..",
            "....KKKKKK.......",
            ".................",
        ],
        # 1: Cánh ngang
        [
            "......KKKKKK.....",
            "....KKLLLLYYKK...",
            "...KLLYYYKWWWWK..",
            "..KLYYYYYKWWKWK..",
            ".KWWWWKYYKWWKWK..",
            "KWWWWWWKYYKKKK...",
            "KWWWWWGKYYKRRRRK.",
            ".KKKKKKOOOKKKKKK.",
            "..KOOOOOOKDDDDDK.",
            "...KOOOOOKKKKKK..",
            "....KKKKKK.......",
            ".................",
        ],
        # 2: Cánh vỗ xuống
        [
            "......KKKKKK.....",
            "....KKLLLLYYKK...",
            "...KLLYYYKWWWWK..",
            "..KLYYYYYKWWKWK..",
            "..KYYYYYYKWWKWK..",
            ".KKKKKKYYYKKKK...",
            "KWWWWWWKYYKRRRRK.",
            "KWWWWWGKOOKKKKKK.",
            ".KKKKKKOOKDDDDDK.",
            "...KOOOOOKKKKKK..",
            "....KKKKKK.......",
            ".................",
        ],
    ]

    def _build_flappy_bird_sprite(rows, px=2):
        """Tạo sprite chim nhiều màu từ lưới ASCII bằng các dải Solid nén ngang."""
        h = len(rows) * px
        w = (len(rows[0]) if rows else 0) * px
        children = []
        for ry, row in enumerate(rows):
            x = 0
            n = len(row)
            while x < n:
                ch = row[x]
                if ch != "." and ch in _FLAPPY_PALETTE:
                    start = x
                    while x < n and row[x] == ch:
                        x += 1
                    children.append(Transform(Solid(_FLAPPY_PALETTE[ch], xysize=((x - start) * px, px)), xpos=start * px, ypos=ry * px))
                else:
                    x += 1
        return Fixed(*children, xysize=(w, h))

    _FLAPPY_BIRD_SPRITES = [_build_flappy_bird_sprite(rows, px=2) for rows in _FLAPPY_BIRD_FRAMES]

    class FlappyPointGame(renpy.Displayable):
        """Minigame Flappy Bird: điều khiển chú chim vàng bay qua khe ống."""

        WIDTH = 432
        HEIGHT = 616
        GROUND_H = 56
        PLAY_H = 560
        BIRD_X = 114
        BIRD_R = 11
        GRAVITY = 1460.0
        FLAP_VY = -440.0
        MAX_VY = 620.0
        PIPE_W = 60
        PIPE_CAP_H = 22

        def __init__(self, **kwargs):
            super(FlappyPointGame, self).__init__(**kwargs)
            self.reset(start_immediately=False)

        def reset(self, start_immediately=False):
            self.state = "running" if start_immediately else "idle"
            self.last_st = None
            self.bob_t = 0.0
            self.bird_y = float(self.PLAY_H * 0.44)
            self.bird_vy = 0.0
            self.bird_angle = 0.0
            self.flap_anim_t = 0.0
            self.score = 0
            self.is_new_best = False
            self.dead_time = 0.0
            self.flash_alpha = 0.0
            self.pipes = []
            self.spawn_dist = 150.0
            self.ground_offset = 0.0
            self.city_offset = 0.0
            self.clouds = [[48.0, 88, 76, 22], [196.0, 56, 92, 26], [340.0, 118, 68, 20]]
            renpy.redraw(self, 0)

        def flap(self):
            if self.state == "idle":
                self.state = "running"
                self.bird_vy = self.FLAP_VY
                self.flap_anim_t = 0.18
            elif self.state == "running":
                self.bird_vy = self.FLAP_VY
                self.flap_anim_t = 0.18
            elif self.state == "dead":
                if self.dead_time >= 0.30:
                    self.reset(start_immediately=True)
                    self.bird_vy = self.FLAP_VY
                    self.flap_anim_t = 0.18
            renpy.redraw(self, 0)

        def _current_speed(self):
            return min(240.0, 162.0 + self.score * 1.6)

        def _current_gap(self):
            return max(134.0, 164.0 - self.score * 0.55)

        def _spawn_pipe(self):
            gap_h = self._current_gap()
            margin = 76.0 + gap_h * 0.5
            gap_y = random.uniform(margin, self.PLAY_H - margin)
            self.pipes.append({"x": float(self.WIDTH + 12), "gap_y": gap_y, "gap_h": gap_h, "passed": False})

        def _check_collision(self):
            r = self.BIRD_R
            px1 = self.BIRD_X - r
            px2 = self.BIRD_X + r
            py1 = self.bird_y - r
            py2 = self.bird_y + r

            for pipe in self.pipes:
                ox1 = pipe["x"]
                ox2 = pipe["x"] + self.PIPE_W
                if px2 > ox1 and px1 < ox2:
                    gap_top = pipe["gap_y"] - pipe["gap_h"] * 0.5
                    gap_bot = pipe["gap_y"] + pipe["gap_h"] * 0.5
                    if py1 < gap_top or py2 > gap_bot:
                        return True
            return False

        def _trigger_dead(self):
            self.state = "dead"
            self.dead_time = 0.0
            self.flash_alpha = 0.55

        def _update(self, dt):
            if self.flash_alpha > 0.0:
                self.flash_alpha = max(0.0, self.flash_alpha - dt * 2.8)

            if self.state == "idle":
                self.bob_t += dt
                self.bird_y = float(self.PLAY_H * 0.44) + math.sin(self.bob_t * 4.2) * 9.0
                self.bird_angle = 0.0
                self.ground_offset = (self.ground_offset + 76.0 * dt) % 24.0
                self.city_offset = (self.city_offset + 14.0 * dt) % 144.0
                return

            if self.state == "dead":
                self.dead_time += dt
                if self.bird_y + self.BIRD_R < self.PLAY_H:
                    self.bird_vy = min(self.MAX_VY, self.bird_vy + self.GRAVITY * dt)
                    self.bird_y = min(float(self.PLAY_H - self.BIRD_R), self.bird_y + self.bird_vy * dt)
                self.bird_angle = min(88.0, self.bird_angle + 360.0 * dt)
                return

            spd = self._current_speed()
            dx = spd * dt
            self.ground_offset = (self.ground_offset + dx) % 24.0
            self.city_offset = (self.city_offset + dx * 0.16) % 144.0

            if self.flap_anim_t > 0.0:
                self.flap_anim_t = max(0.0, self.flap_anim_t - dt)

            for cl in self.clouds:
                cl[0] -= dx * 0.20
                if cl[0] + cl[2] < -12:
                    cl[0] = float(self.WIDTH + random.randint(15, 55))

            self.bird_vy = min(self.MAX_VY, self.bird_vy + self.GRAVITY * dt)
            self.bird_y += self.bird_vy * dt

            if self.bird_vy < 80.0:
                self.bird_angle = max(-26.0, self.bird_angle - 280.0 * dt)
            else:
                target_ang = min(78.0, (self.bird_vy - 80.0) * 0.18)
                self.bird_angle = self.bird_angle + (target_ang - self.bird_angle) * min(1.0, dt * 10.0)

            if self.bird_y < self.BIRD_R:
                self.bird_y = float(self.BIRD_R)
                self.bird_vy = 0.0

            if self.bird_y + self.BIRD_R >= self.PLAY_H:
                self.bird_y = float(self.PLAY_H - self.BIRD_R)
                self._trigger_dead()
                return

            self.spawn_dist -= dx
            if self.spawn_dist <= 0.0:
                self._spawn_pipe()
                self.spawn_dist = 232.0

            for pipe in self.pipes:
                pipe["x"] -= dx
                if not pipe["passed"] and (pipe["x"] + self.PIPE_W) < self.BIRD_X:
                    pipe["passed"] = True
                    self.score += 1
                    if self.score > store.persistent.flappy_high_score:
                        store.persistent.flappy_high_score = self.score
                        self.is_new_best = True
                        renpy.restart_interaction()

            self.pipes = [p for p in self.pipes if p["x"] > -(self.PIPE_W + 20)]

            if self._check_collision():
                self._trigger_dead()

        def _blit_rect(self, r, col, x, y, w, h, max_h=None):
            """Vẽ hình chữ nhật được cắt gọn trong khung màn hình điện thoại."""
            if max_h is None:
                max_h = self.HEIGHT
            x1 = max(0, int(x))
            y1 = max(0, int(y))
            x2 = min(self.WIDTH, int(x + w))
            y2 = min(max_h, int(y + h))
            cw = x2 - x1
            ch = y2 - y1
            if cw <= 0 or ch <= 0:
                return
            r.blit(renpy.render(Solid(col, xysize=(cw, ch)), cw, ch, 0, 0), (x1, y1))

        def _blit_text(self, r, txt, cx, y, size=18, color="#ffffff", font="fonts/Lora-Bold.ttf", shadow="#1e293b", bold=True):
            if shadow:
                t_sh = Text(txt, font=font, size=size, color=shadow, bold=bold, substitute=False)
                sr = renpy.render(t_sh, self.WIDTH, 120, 0, 0)
                r.blit(sr, (int(cx - sr.width // 2) + 2, int(y) + 2))
            t_fg = Text(txt, font=font, size=size, color=color, bold=bold, substitute=False)
            fr = renpy.render(t_fg, self.WIDTH, 120, 0, 0)
            r.blit(fr, (int(cx - fr.width // 2), int(y)))
            return fr.height

        def _draw_background(self, r):
            # Bầu trời xanh cổ điển
            self._blit_rect(r, "#38bdf8", 0, 0, self.WIDTH, 220, self.PLAY_H)
            self._blit_rect(r, "#60d3e8", 0, 220, self.WIDTH, 180, self.PLAY_H)
            self._blit_rect(r, "#93e5f0", 0, 400, self.WIDTH, self.PLAY_H - 400, self.PLAY_H)

            # Mây trắng bồng bềnh
            for cx, cy, cw, ch in self.clouds:
                self._blit_rect(r, "#ffffffcc", cx, cy, cw, ch, self.PLAY_H)
                self._blit_rect(r, "#ffffffea", cx + 10, cy - 8, cw - 20, 10, self.PLAY_H)
                self._blit_rect(r, "#e0f2feaa", cx + 6, cy + ch - 4, cw - 12, 4, self.PLAY_H)

            # Đường chân trời thành phố xa mờ
            base_y = self.PLAY_H - 22
            buildings = [(0, 26, 38), (28, 22, 54), (52, 30, 32), (84, 24, 48), (110, 32, 40)]
            start_x = -int(self.city_offset)
            while start_x < self.WIDTH:
                for bx, bw, bh in buildings:
                    px = start_x + bx
                    self._blit_rect(r, "#7dd3fc", px, base_y - bh, bw, bh, self.PLAY_H)
                    self._blit_rect(r, "#bae6fd", px + 4, base_y - bh + 6, bw - 8, 6, self.PLAY_H)
                start_x += 144

            # Bụi cây xanh dọc chân trời
            bush_x = -int(self.city_offset * 1.4) % 48 - 48
            while bush_x < self.WIDTH:
                self._blit_rect(r, "#86efac", bush_x, self.PLAY_H - 22, 44, 22, self.PLAY_H)
                self._blit_rect(r, "#4ade80", bush_x + 6, self.PLAY_H - 28, 32, 10, self.PLAY_H)
                bush_x += 48

        def _draw_pipe_body(self, r, px, y, h):
            if h <= 0:
                return
            pw = self.PIPE_W
            self._blit_rect(r, "#1c1917", px, y, pw, h, self.PLAY_H)
            self._blit_rect(r, "#73bf2e", px + 2, y, pw - 4, h, self.PLAY_H)
            self._blit_rect(r, "#9ce659", px + 7, y, 10, h, self.PLAY_H)
            self._blit_rect(r, "#d9f99d", px + 10, y, 3, h, self.PLAY_H)
            self._blit_rect(r, "#558c22", px + pw - 12, y, 10, h, self.PLAY_H)

        def _draw_pipe_cap(self, r, px, y, h):
            if h <= 0:
                return
            pw = self.PIPE_W
            self._blit_rect(r, "#1c1917", px - 4, y, pw + 8, h, self.PLAY_H)
            self._blit_rect(r, "#73bf2e", px - 2, y + 2, pw + 4, h - 4, self.PLAY_H)
            self._blit_rect(r, "#9ce659", px + 4, y + 2, 12, h - 4, self.PLAY_H)
            self._blit_rect(r, "#558c22", px + pw - 10, y + 2, 12, h - 4, self.PLAY_H)

        def _draw_pipe(self, r, pipe):
            px = int(pipe["x"])
            cap_h = self.PIPE_CAP_H
            gap_top = int(pipe["gap_y"] - pipe["gap_h"] * 0.5)
            gap_bot = int(pipe["gap_y"] + pipe["gap_h"] * 0.5)
            if gap_top > 0:
                self._draw_pipe_body(r, px, 0, max(0, gap_top - cap_h))
                self._draw_pipe_cap(r, px, max(0, gap_top - cap_h), min(cap_h, gap_top))
            if gap_bot < self.PLAY_H:
                self._draw_pipe_cap(r, px, gap_bot, min(cap_h, self.PLAY_H - gap_bot))
                self._draw_pipe_body(r, px, gap_bot + cap_h, max(0, self.PLAY_H - (gap_bot + cap_h)))

        def _draw_ground(self, r):
            self._blit_rect(r, "#543847", 0, self.PLAY_H, self.WIDTH, 2)
            self._blit_rect(r, "#73bf2e", 0, self.PLAY_H + 2, self.WIDTH, 14)
            tick_x = -int(self.ground_offset)
            while tick_x < self.WIDTH:
                self._blit_rect(r, "#9ce659", tick_x, self.PLAY_H + 3, 12, 5)
                self._blit_rect(r, "#558c22", tick_x + 12, self.PLAY_H + 8, 12, 8)
                tick_x += 24
            self._blit_rect(r, "#543847", 0, self.PLAY_H + 16, self.WIDTH, 2)
            self._blit_rect(r, "#ded895", 0, self.PLAY_H + 18, self.WIDTH, self.GROUND_H - 18)
            self._blit_rect(r, "#d0c874", 0, self.PLAY_H + 22, self.WIDTH, 4)

        def _draw_bird(self, r):
            if self.state == "idle":
                idx = int((self.bob_t * 8.0) % 3)
            elif self.state != "dead" and self.flap_anim_t > 0.0:
                idx = int((self.flap_anim_t * 18.0) % 3)
            else:
                idx = 1
            disp = Transform(_FLAPPY_BIRD_SPRITES[idx], rotate=self.bird_angle)
            br = renpy.render(disp, 64, 64, 0, 0)
            r.blit(br, (int(self.BIRD_X - br.width // 2), int(self.bird_y - br.height // 2)))

        def _draw_game_over_card(self, r):
            cw, ch = 328, 224
            cx = (self.WIDTH - cw) // 2
            cy = 152

            # Bóng đổ & khung thẻ điểm cổ điển
            self._blit_rect(r, "#0f172a88", cx + 4, cy + 6, cw, ch)
            self._blit_rect(r, "#543847", cx, cy, cw, ch)
            self._blit_rect(r, "#ded895", cx + 3, cy + 3, cw - 6, ch - 6)
            self._blit_rect(r, "#f5f0c6", cx + 5, cy + 5, cw - 10, 3)

            self._blit_text(r, "GAME OVER", self.WIDTH // 2, cy - 48, size=30, color="#fb923c", shadow="#1c1917")

            # Ô huy chương bên trái
            mx, my = cx + 24, cy + 34
            self._blit_rect(r, "#c4bc78", mx, my, 76, 76)
            self._blit_rect(r, "#e8e2a8", mx + 3, my + 3, 70, 70)
            self._blit_text(r, "HUY HIỆU", mx + 38, my + 8, size=11, color="#78350f", font="fonts/Merriweather-Bold.ttf", shadow=None)
            if self.score >= 30:
                medal_col, medal_txt = "#facc15", "VÀNG"
            elif self.score >= 20:
                medal_col, medal_txt = "#e2e8f0", "BẠC"
            elif self.score >= 10:
                medal_col, medal_txt = "#d97706", "ĐỒNG"
            else:
                medal_col, medal_txt = "#94a3b8", "—"
            self._blit_rect(r, "#543847", mx + 20, my + 28, 36, 36)
            self._blit_rect(r, medal_col, mx + 22, my + 30, 32, 32)
            self._blit_text(r, medal_txt, mx + 38, my + 39, size=10, color="#1c1917", font="fonts/Merriweather-Bold.ttf", shadow=None)

            # Điểm & Kỷ lục bên phải
            rx = cx + 216
            self._blit_text(r, "ĐIỂM", rx, cy + 24, size=13, color="#b45309", font="fonts/Merriweather-Bold.ttf", shadow=None)
            self._blit_text(r, str(self.score), rx, cy + 42, size=24, color="#ffffff", shadow="#543847")

            best_val = int(store.persistent.flappy_high_score)
            self._blit_text(r, "KỶ LỤC", rx, cy + 78, size=13, color="#b45309", font="fonts/Merriweather-Bold.ttf", shadow=None)
            self._blit_text(r, str(best_val), rx, cy + 96, size=24, color="#ffffff", shadow="#543847")

            if self.is_new_best:
                self._blit_rect(r, "#dc2626", rx + 38, cy + 77, 42, 18)
                self._blit_text(r, "MỚI!", rx + 59, cy + 79, size=11, color="#ffffff", font="fonts/Merriweather-Bold.ttf", shadow=None)

            # Nút chơi lại gọn gàng, không giãn chữ
            bx, by, bw, bh = cx + 24, cy + 150, cw - 48, 46
            self._blit_rect(r, "#543847", bx, by, bw, bh)
            self._blit_rect(r, "#0284c7", bx + 2, by + 2, bw - 4, bh - 4)
            self._blit_rect(r, "#38bdf8", bx + 2, by + 2, bw - 4, 3)
            self._blit_text(r, "↻  Chạm hoặc SPACE để chơi lại", self.WIDTH // 2, by + 13, size=15, color="#ffffff", font="fonts/Merriweather-Bold.ttf", shadow="#0c4a6e")

        def render(self, width, height, st, at):
            dt = 0.0 if self.last_st is None else max(0.0, min(0.05, st - self.last_st))
            self.last_st = st
            self._update(dt)
            r = renpy.Render(self.WIDTH, self.HEIGHT)
            self._draw_background(r)
            for pipe in self.pipes:
                self._draw_pipe(r, pipe)
            self._draw_ground(r)
            self._draw_bird(r)

            if self.state != "idle":
                self._blit_text(r, str(self.score), self.WIDTH // 2, 18, size=38, color="#ffffff", shadow="#1c1917")

            if self.state == "idle":
                self._blit_text(r, "FLAPPY BIRD", self.WIDTH // 2, 108, size=32, color="#fef08a", shadow="#1c1917")
                self._blit_text(r, "Sẵn sàng bay!", self.WIDTH // 2, 152, size=18, color="#ffffff", font="fonts/Merriweather-Bold.ttf", shadow="#0369a1")

                hx, hy, hw, hh = 56, 336, self.WIDTH - 112, 44
                self._blit_rect(r, "#1c1917cc", hx, hy, hw, hh)
                self._blit_rect(r, "#facc15", hx, hy, hw, 2)
                self._blit_text(r, "Chạm màn hình hoặc SPACE để bay", self.WIDTH // 2, hy + 13, size=14, color="#f8fafc", font="fonts/Merriweather-Bold.ttf", shadow=None)

            elif self.state == "dead":
                self._draw_game_over_card(r)

            if self.flash_alpha > 0.0:
                a_hex = "{:02x}".format(int(min(1.0, self.flash_alpha) * 255))
                self._blit_rect(r, "#ffffff" + a_hex, 0, 0, self.WIDTH, self.HEIGHT)

            if self.state in ("idle", "running") or (self.state == "dead" and self.dead_time < 0.45):
                renpy.redraw(self, 0)

            return r

        def event(self, ev, x, y, st):
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                if 0 <= x <= self.WIDTH and 0 <= y <= self.HEIGHT:
                    self.flap()
                    raise renpy.IgnoreEvent()
            return None


screen phone_app_flappy():
    default flappy_game = FlappyPointGame()

    key "K_SPACE" action Function(flappy_game.flap)
    key "K_UP" action Function(flappy_game.flap)
    key "K_w" action Function(flappy_game.flap)

    vbox:
        spacing 10
        xfill True
        yfill True

        hbox:
            xfill True
            ysize 38
            text "FLAPPY BIRD" font "fonts/Lora-Bold.ttf" size 21 color ("#ff8c99" if phase == "horror" else "#f3c969") bold True yalign 0.5 substitute False
            text "Kỷ lục: [persistent.flappy_high_score]" font "fonts/Merriweather-Bold.ttf" size 14 color "#ffe5a3" xalign 1.0 yalign 0.5

        frame:
            background Solid("#0f172a")
            xsize 432
            ysize 616
            padding (0, 0)
            clipping True
            add flappy_game

        hbox:
            spacing 10
            xfill True
            textbutton "↻ Chơi lại":
                style "hud_btn_pill"
                action Function(flappy_game.reset, False)
                xsize 132
                padding (10, 10)
                text_size 15
                text_xalign 0.5
            textbutton "Màn hình chính":
                style "hud_btn_pill"
                action SetVariable("phone_open_app", "home")
                xfill True
                padding (12, 10)
                text_size 15
                text_xalign 0.5
