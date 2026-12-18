## Help, Confirm, Skip Indicator & Notify screens
init offset = -1

## Help screen #################################################################

screen help():

    tag menu

    default device = "basics"
    $ _is_phone_help = ux_is_phone_ui()
    $ _help_w = 1360 if _is_phone_help else 1280

    use game_menu(_("Hướng dẫn"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 16
            xsize _help_w

            hbox:
                spacing 12

                textbutton _("Cơ bản") action SetScreenVariable("device", "basics")
                textbutton _("Lưu & Tải") action SetScreenVariable("device", "save_load")
                textbutton _("Chuột") action SetScreenVariable("device", "mouse")
                textbutton _("Bàn phím") action SetScreenVariable("device", "keyboard")

                if GamepadExists():
                    textbutton _("Tay cầm") action SetScreenVariable("device", "gamepad")

            add Solid("#94a3b828") xsize _help_w ysize 1

            if device == "basics":
                use basics_help
            elif device == "save_load":
                use save_load_help
            elif device == "mouse":
                use mouse_help
            elif device == "keyboard":
                use keyboard_help
            elif device == "gamepad":
                use gamepad_help


screen basics_help():

    use help_row(_("Đọc & Chọn"), _("Chỉ cần bấm Chuột trái (hoặc chạm màn hình) vào hộp thoại để đọc tiếp, hoặc bấm thẳng vào lựa chọn muốn đi."))
    use help_row(_("Thanh công cụ"), _("Dưới đáy hộp thoại có các nút bấm nhanh (Lùi, Lịch sử, Lưu, Cài đặt, Ghi chú). Trên PC nhấn Esc hoặc Chuột phải để mở Menu."))
    use help_row(_("Chỉ số Sinh tồn"), _("Góc trên trái: giữ Căng thẳng (Stress) dưới 100% và Độ no (Hunger) trên 0%. Căng thẳng quá hãy bấm Hít thở ở góc phải."))
    use help_row(_("Bản đồ & Dẫn đường"), _("Mở Điện thoại (góc phải) -> Bản đồ, bấm vào chấm tên phòng để bật mũi tên ★ chỉ đường từng bước trên bảng Di chuyển."))
    use help_row(_("Lưu & Tải game"), _("Bấm Lưu ở thanh nhanh dưới hộp thoại (hoặc mở Menu -> Lưu game) rồi chọn một ô để lưu. Mở Tải game để chơi tiếp (xem chi tiết ở mục Lưu & Tải phía trên)."))


screen save_load_help():

    use help_row(_("1. Lưu thủ công"), _("Trong lúc chơi, bấm nút Lưu trên thanh nhanh dưới hộp thoại (hoặc mở Menu -> Lưu game), rồi chọn một ô trống để lưu. Bấm vào ô đã có sẵn để ghi đè."))
    use help_row(_("2. Các trang lưu"), _("Màn hình Lưu / Tải có các trang số 1-9 (có thể bấm vào chữ 'Trang ...' phía trên để đổi tên), trang A là Lưu tự động và trang Q là Lưu nhanh."))
    use help_row(_("3. Lưu tự động (A)"), _("Game tự động lưu vào trang A ở các mốc chuyển cảnh và sự kiện quan trọng. Nếu lỡ gặp kết cục xấu, vào Tải game -> chọn trang A để quay lại."))
    use help_row(_("4. Lưu & Tải nhanh (Q)"), _("Trên thanh nhanh dưới đáy (PC), bấm Lưu nhanh để lưu tức thì vào trang Q, và bấm Tải nhanh để nạp ngay bản lưu nhanh mới nhất."))
    use help_row(_("5. Tải lại tiến trình"), _("Ở Menu chính chọn Tải game (hoặc trong lúc chơi mở Menu -> Tải game), chọn trang 1-9, A hoặc Q rồi bấm vào ô muốn chơi tiếp."))
    use help_row(_("6. Xóa ô & Bản Web"), _("Trên PC, rê chuột vào ô lưu và bấm phím Delete để xóa. Trên trình duyệt Web, bản lưu nằm trong trình duyệt hiện tại (tránh dùng tab ẩn danh hoặc xóa cache)."))


screen help_row(key_label, desc_text):
    $ _is_phone_hr = ux_is_phone_ui()
    frame:
        background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
        padding (22, 14)
        xfill True
        hbox:
            spacing 24
            frame:
                background Frame("gui/custom/card_locked.png", Borders(12, 10, 12, 10))
                padding (16, 10)
                xsize (340 if _is_phone_hr else 320)
                yalign 0.5
                text key_label font FONT_MONO_BOLD size (23 if _is_phone_hr else 21) color "#f2c96b" outlines [(1, "#05070ae0", 0, 0)] xalign 0.5 text_align 0.5
            text desc_text font FONT_HAND_FALLBACK size (32 if _is_phone_hr else 30) color "#f7f4ee" yalign 0.5


screen keyboard_help():

    use help_row(_("Enter / Z / X"), _("Chuyển sang lời thoại tiếp theo hoặc bấm nút."))
    use help_row(_("Space"), _("Chuyển lời thoại mà không chọn đáp án."))
    use help_row(_("Phím mũi tên"), _("Di chuyển qua các nút trên giao diện."))
    use help_row(_("Escape"), _("Mở menu trò chơi."))
    use help_row(_("Ctrl"), _("Giữ để tua nhanh lời thoại."))
    use help_row(_("Tab"), _("Bật / tắt chế độ tua nhanh."))
    use help_row(_("Page Up / Lăn lên"), _("Quay lại lời thoại trước đó."))
    use help_row(_("Page Down / Lăn xuống"), _("Đi tiếp tới lời thoại sau."))
    use help_row("H", _("Ẩn / hiện giao diện."))
    use help_row("S", _("Chụp ảnh màn hình."))
    use help_row("V", _("Bật / tắt {a=https://www.renpy.org/l/voicing}đọc hỗ trợ{/a}."))
    use help_row("Shift+A", _("Mở menu trợ năng."))


screen mouse_help():

    use help_row(_("Chuột trái"), _("Chuyển sang lời thoại tiếp theo hoặc bấm nút."))
    use help_row(_("Chuột giữa"), _("Ẩn / hiện giao diện."))
    use help_row(_("Chuột phải"), _("Mở menu trò chơi."))
    use help_row(_("Cuộn lên"), _("Quay lại lời thoại trước đó."))
    use help_row(_("Cuộn xuống"), _("Đi tiếp tới lời thoại sau."))


screen gamepad_help():

    use help_row(_("Nút cò phải / A / Nút dưới"), _("Đọc lời thoại tiếp theo hoặc chọn nút."))
    use help_row(_("Nút cò trái / Nút vai trái"), _("Quay lại lời thoại trước đó."))
    use help_row(_("Nút vai phải"), _("Đi tiếp tới lời thoại sau."))
    use help_row(_("Phím điều hướng / Cần gạt"), _("Di chuyển qua các nút trên giao diện."))
    use help_row(_("Start / B / Nút phải"), _("Mở menu trò chơi."))
    use help_row(_("Y / Nút trên"), _("Ẩn / hiện giao diện."))

    textbutton _("Hiệu chỉnh tay cầm") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    padding (28, 12)
    yminimum 52
    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(12, 8, 12, 8))
    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(12, 8, 12, 8))
    selected_background Frame("gui/custom/btn_sharp_hover.png", Borders(12, 8, 12, 8))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style help_button_text:
    properties gui.text_properties("help_button")
    font FONT_HAND_FALLBACK
    size 28
    color "#d5dde5"
    hover_color "#ffe49e"
    selected_color "#f2c96b"

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0


################################################################################
## Additional screens
################################################################################


## Confirm screen ##############################################################

screen confirm(message, yes_action, no_action):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    zorder 200

    default confirm_hover = "yes"
    $ _cur_phase = "morning" if main_menu else getattr(store, "phase", "morning")
    $ _is_horror = (not main_menu) and (_cur_phase == "horror")
    $ _panel_disp = ui_panel_bg(_cur_phase, persistent.reduce_motion)
    $ _rule_disp = ui_chalk_rule(_is_horror, persistent.reduce_motion, _cur_phase)
    $ _hand_disp = ui_hand_cursor(_is_horror, persistent.reduce_motion, _cur_phase)

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        background Frame(_panel_disp, Borders(28, 28, 28, 28))

        vbox:
            xalign .5
            yalign .5
            spacing 24
            xsize 740

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            if _is_horror:
                text _("Cổng trường vẫn đang khóa.") font FONT_MONO_FALLBACK size 19 color "#ff8c99" xalign 0.5

            add _rule_disp xsize 520 ysize 8 xalign 0.5

            hbox:
                xalign 0.5
                spacing 44

                hbox:
                    spacing 10
                    fixed:
                        xysize (48, 64)
                        yalign 0.5
                        if confirm_hover == "yes":
                            add _hand_disp xalign 0.5 yalign 0.5 at (ui_no_motion if persistent.reduce_motion else ui_hand_bob)
                    textbutton _("Có"):
                        action yes_action
                        hovered SetScreenVariable("confirm_hover", "yes")
                        xsize 220
                        ysize 64
                        idle_background Frame("gui/custom/btn_danger_idle.png" if _is_horror else "gui/custom/btn_sharp_hover.png", Borders(12, 8, 12, 8))
                        hover_background Frame("gui/custom/btn_danger_hover.png" if _is_horror else "gui/custom/card_active.png", Borders(12, 8, 12, 8))
                        text_color ("#ffb4be" if _is_horror else "#ffe49e")
                        text_hover_color "#ffffff"
                        text_xalign 0.5

                hbox:
                    spacing 10
                    fixed:
                        xysize (48, 64)
                        yalign 0.5
                        if confirm_hover == "no":
                            add _hand_disp xalign 0.5 yalign 0.5 at (ui_no_motion if persistent.reduce_motion else ui_hand_bob)
                    textbutton _("Không"):
                        action no_action
                        hovered SetScreenVariable("confirm_hover", "no")
                        xsize 220
                        ysize 64
                        idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(12, 8, 12, 8))
                        hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(12, 8, 12, 8))
                        text_color "#e6e1d6"
                        text_hover_color "#ffe49e"
                        text_xalign 0.5

    ## Right-click and escape answer "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame("gui/custom/panel_sketch_f0.png", Borders(28, 28, 28, 28))
    padding (48, 38)
    xalign .5
    yalign .5

style confirm_prompt_text:
    font FONT_HAND_FALLBACK
    size 36
    color "#f7f4ee"
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style confirm_button_text:
    properties gui.text_properties("confirm_button")
    font FONT_HAND_FALLBACK
    size 30


## Skip indicator screen #######################################################

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("Đang tua")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    xpos 22
    ypos 94
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding (26, 10, 20, 10)

style skip_text:
    font FONT_MONO_FALLBACK
    size 21
    color "#ffe49e"

style skip_triangle:
    ## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE
    ## glyph in it.
    font "DejaVuSans.ttf"


## Notify screen ###############################################################

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at (ui_no_motion if persistent.reduce_motion else notify_appear):
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    xpos 24
    ypos 126

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding (26, 10, 24, 10)

style notify_text:
    properties gui.text_properties("notify")
    font FONT_MONO_FALLBACK
    size 22
    color "#f7f4ee"
