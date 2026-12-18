## Minigame Đẩy bàn (khung 17h-19h): bấm 10 lần để đẩy bàn vào đúng chỗ
##  - mode "careful" (Bưng bàn cẩn thận): mỗi lần bấm cách nhau 1 giây
##  - mode "rough"   (Đẩy bàn mạnh bạo):   bấm liên tục, không delay
## Minigame chỉ lo phần chơi. Thời gian, hunger, stress vẫn do story gọi như cũ.

init python:
    import time

    PUSH_TABLE_TARGET = 10                                  # số lần bấm cần đạt
    PUSH_TABLE_COOLDOWN = {"careful": 1.0, "rough": 0.0}    # giây chờ giữa 2 lần bấm

    class PushTableState(object):
        def __init__(self, mode):
            self.mode = mode if mode in PUSH_TABLE_COOLDOWN else "rough"
            self.presses = 0
            self.last_press = -999.0

        def cooldown(self):
            return PUSH_TABLE_COOLDOWN[self.mode]

        def remaining(self):
            # Số giây còn phải chờ trước khi bấm được tiếp (0 nếu bấm được ngay)
            left = self.cooldown() - (time.time() - self.last_press)
            return max(0.0, left)

        def ready(self):
            return self.remaining() <= 0.0

        def done(self):
            return self.presses >= PUSH_TABLE_TARGET

        def press(self):
            # Trả True nếu lần bấm được tính
            if self.done() or not self.ready():
                return False
            self.presses += 1
            self.last_press = time.time()
            return True

    def push_table_press(st):
        if st.press():
            if "play_sfx_safe" in globals():
                play_sfx_safe("push_small" if st.mode == "careful" else "push_big")
        if st.done():
            return True     # trả giá trị -> kết thúc call_screen
        return None         # trả None -> Ren'Py chỉ vẽ lại màn hình

    def push_table_tick():
        # Chạy 20 lần/giây để thanh chờ (cooldown) được vẽ lại mượt
        return None


screen push_table_screen(st):
    modal True
    zorder 95

    if st.cooldown() > 0 and not st.ready():
        timer (0.12 if ("ux_is_low_perf_device" in globals() and ux_is_low_perf_device()) else 0.05) repeat True action Function(push_table_tick)
    key "K_SPACE" action Function(push_table_press, st)

    add Solid("#05080fd6")

    $ _is_t_pt = ux_is_phone_ui() or renpy.variant("touch")

    frame at (ui_modal_pop if not ui_effective_reduce_motion(persistent.reduce_motion) else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "morning"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize (1320 if _is_t_pt else 1060)
        padding ((48, 36) if _is_t_pt else (44, 34))

        vbox:
            spacing 18
            xalign 0.5

            if st.mode == "careful":
                text _("Bưng bàn cẩn thận") font FONT_DISPLAY_FALLBACK size (42 if _is_t_pt else 34) color "#f2c96b" xalign 0.5
                text (_("Mỗi lần bưng cần nghỉ 1 giây cho vững. Chạm vào bàn hoặc nút BƯNG!") if _is_t_pt else _("Mỗi lần bưng cần nghỉ 1 giây cho vững. Bấm chuột vào nút BƯNG! (hoặc phím Space)")) font FONT_HAND_FALLBACK size (31 if _is_t_pt else 25) color "#86efac" xalign 0.5 text_align 0.5 substitute False
            else:
                text _("Đẩy bàn mạnh bạo") font FONT_DISPLAY_FALLBACK size (42 if _is_t_pt else 34) color "#f2c96b" xalign 0.5
                text (_("Không cần nghỉ, cứ chạm liên tục vào bàn hoặc nút ĐẨY!") if _is_t_pt else _("Không cần nghỉ, cứ bấm chuột liên tục vào nút ĐẨY! (hoặc phím Space)")) font FONT_HAND_FALLBACK size (31 if _is_t_pt else 25) color "#fca5a5" xalign 0.5 text_align 0.5 substitute False

            frame:
                style "hud_card"
                padding (22, 10)
                xalign 0.5
                text "{}: {}/{}".format(__("Đã đẩy"), st.presses, PUSH_TABLE_TARGET) font FONT_MONO_BOLD size (28 if _is_t_pt else 22) color "#f7f4ee" substitute False

            ## Đường trượt: cái bàn gỗ chạy dần sang vùng đích bên phải (chạm trực tiếp cũng đẩy được)
            $ track_w = 900
            $ table_w = 148
            $ table_x = int((track_w - table_w) * st.presses / float(PUSH_TABLE_TARGET))

            button:
                style "hud_card_locked"
                xalign 0.5
                padding (16, 14)
                sensitive st.ready()
                action Function(push_table_press, st)
                fixed:
                    xsize track_w
                    ysize 100

                    add Solid("#0b111a", xysize=(track_w, 16)) ypos 80
                    add Solid("#10b98144", xysize=(table_w, 84)) xpos (track_w - table_w) ypos 0
                    add Solid("#34d399aa", xysize=(table_w, 4)) xpos (track_w - table_w) ypos 80

                    fixed:
                        xpos table_x
                        ypos 2
                        xsize table_w
                        ysize 78
                        add Solid("#b47b44", xysize=(table_w, 10)) ypos 0
                        add Solid("#7c4d25", xysize=(table_w, 36)) ypos 10
                        add Solid("#523115", xysize=(14, 32)) xpos 12 ypos 46
                        add Solid("#523115", xysize=(14, 32)) xpos (table_w - 26) ypos 46
                        text "BÀN" font FONT_MONO_BOLD size 22 color "#fef3c7" xalign 0.5 ypos 14 substitute False

            ## 10 ô tiến độ
            hbox:
                spacing 8
                xalign 0.5
                for i in range(PUSH_TABLE_TARGET):
                    add Solid("#22c55e" if i < st.presses else "#1e293b", xysize=(68 if _is_t_pt else 64, 18 if _is_t_pt else 16))

            ## Thanh chờ (chỉ hiện ở chế độ cẩn thận)
            if st.cooldown() > 0:
                $ cd_w = 460 if _is_t_pt else 400
                $ cd_fill = max(1, int(cd_w * (1.0 - st.remaining() / st.cooldown())))
                vbox:
                    spacing 6
                    xalign 0.5
                    fixed:
                        xsize cd_w
                        ysize 20
                        xalign 0.5
                        add Frame("gui/custom/hud_bar_bg.png", Borders(4, 2, 4, 2)) xysize (cd_w, 20)
                        add Solid("#4ade80" if st.ready() else "#f59e0b", xysize=(cd_fill, 14)) xpos 2 ypos 3
                    if st.ready():
                        text _("Sẵn sàng!") font FONT_MONO_BOLD size (26 if _is_t_pt else 20) color "#86efac" xalign 0.5
                    else:
                        text _("Đang lấy sức...") font FONT_MONO_BOLD size (26 if _is_t_pt else 20) color "#f2c96b" xalign 0.5

            textbutton (__("BƯNG!") if st.mode == "careful" else __("ĐẨY!")):
                style "hud_btn_success"
                action Function(push_table_press, st)
                sensitive st.ready()
                xalign 0.5
                padding ((96, 22) if _is_t_pt else (60, 18))
                yminimum (94 if _is_t_pt else 64)
                insensitive_background Frame("gui/custom/btn_sharp_idle.png", Borders(12, 8, 12, 8))
                text_font FONT_MONO_BOLD
                text_size (36 if _is_t_pt else 27)
                text_color "#ffffff"
                text_insensitive_color "#64748b"


label run_push_table_minigame(mode="rough"):
    $ _pt = PushTableState(mode)
    $ renpy.call_screen("push_table_screen", _pt)
    $ _pt = None
    $ renpy.notify(__("Bàn ghế đã vào đúng chỗ!"))
    return
