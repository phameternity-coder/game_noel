## Preferences & Dialogue History screens
init offset = -1

## Preferences screen ##########################################################

init -1 python:
    def _ux_step_text_cps(delta):
        cur = int(getattr(_preferences, "text_cps", 45))
        if delta > 0:
            nxt = 0 if (cur == 0 or cur + delta > 200) else cur + delta
        else:
            nxt = 175 if cur == 0 else max(15, cur + delta)
        _preferences.text_cps = nxt

    def _ux_step_afm(delta):
        cur = float(getattr(_preferences, "afm_time", 15.0))
        nxt = max(2.0, min(30.0, round(cur + delta, 1)))
        _preferences.afm_time = nxt


screen pref_volume_row(label_text, mixer_name, pref_key, sample_chan=None, sample_snd=None):
    $ _vol_pct = int(round(_preferences.get_volume(mixer_name) * 100))
    $ _vol_cur = _preferences.get_volume(mixer_name)
    $ _pf_m = ux_is_phone_ui()
    vbox:
        spacing 6
        xfill True
        hbox:
            xfill True
            label label_text yalign 0.5
            text "{}%".format(_vol_pct) font FONT_MONO_BOLD size (25 if _pf_m else 19) color "#e6e1d6" xalign 1.0 yalign 0.5 substitute False
        hbox:
            spacing 10
            xfill True
            textbutton "−":
                style "slider_step_button"
                action SetMixer(mixer_name, max(0.0, round(_vol_cur - 0.1, 2)))
            bar:
                value Preference(pref_key)
                xsize ((260 if _pf_m else 320) if sample_snd else (390 if _pf_m else 440))
                yalign 0.5
            textbutton "+":
                style "slider_step_button"
                action SetMixer(mixer_name, min(1.0, round(_vol_cur + 0.1, 2)))
            if sample_snd:
                textbutton _("Thử âm") action Play(sample_chan, sample_snd)


screen preferences():
    tag menu
    default wipe_btn_hov = False
    $ _pf_mob = ux_is_phone_ui()
    use game_menu(_("Cài đặt"), scroll="viewport"):

        hbox:
            spacing 20
            xsize 1272

            ## Cột trái: Hiển thị, Ngôn ngữ, Tua nhanh & Hiệu ứng
            vbox:
                spacing 20
                xsize 616

                frame:
                    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                    padding (26, 22)
                    xsize 616
                    vbox:
                        spacing 12
                        hbox:
                            spacing 24
                            if ux_can_fullscreen():
                                vbox:
                                    style_prefix "radio"
                                    label _("Hiển thị")
                                    textbutton _("Cửa sổ") action Preference("display", "window")
                                    textbutton _("Toàn màn hình") action Preference("display", "fullscreen")

                            vbox:
                                style_prefix "radio"
                                label _("Ngôn ngữ / Language")
                                textbutton "Tiếng Việt" action Language(None)
                                textbutton "English" action Language("english")
                        if renpy.variant("web"):
                            use web_preferences_notice()
                        elif renpy.variant("pc") and not _preferences.fullscreen:
                            $ _wm = ux_get_window_metrics()
                            add Solid("#94a3b828") xsize 564 ysize 1
                            vbox:
                                spacing 6
                                hbox:
                                    xfill True
                                    text _("Cỡ cửa sổ:") font FONT_MONO_BOLD size 15 color "#f2c96b" yalign 0.5
                                    text "{}×{} ({})".format(_wm["w"], _wm["h"], _wm["ratio_label"]) font FONT_MONO_FALLBACK size 15 color "#e6e1d6" xalign 1.0 yalign 0.5 substitute False
                                hbox:
                                    spacing 8
                                    textbutton _("Vừa màn hình"):
                                        style "pref_preset_button"
                                        action Function(ux_fit_window_to_screen)
                                    textbutton "1600×900":
                                        style "pref_preset_button"
                                        action Function(ux_set_window_preset, 1600, 900)
                                    textbutton "1280×720":
                                        style "pref_preset_button"
                                        action Function(ux_set_window_preset, 1280, 720)
                                    textbutton "960×540":
                                        style "pref_preset_button"
                                        action Function(ux_set_window_preset, 960, 540)
                                if _wm["is_wide_mismatch"]:
                                    text _("Tỷ lệ cửa sổ đang khác 16:9 - bấm 'Vừa màn hình' để vừa khung đẹp nhất.") font FONT_HAND_FALLBACK size 19 color "#ffe49e" xmaximum 564
                        else:
                            text _("Bạn có thể đổi ngôn ngữ bất cứ lúc nào.") font FONT_HAND_FALLBACK size 21 color "#94a3b8" xmaximum 564

                $ _left_min_h = (420 if _wm["is_wide_mismatch"] else 444) if (renpy.variant("pc") and not _preferences.fullscreen) else 498
                frame:
                    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                    padding (26, 22)
                    xsize 616
                    yminimum _left_min_h
                    vbox:
                        spacing 14
                        vbox:
                            style_prefix "check"
                            label _("Tua nhanh")
                            textbutton _("Chữ chưa đọc") action Preference("skip", "toggle")
                            textbutton _("Sau lựa chọn") action Preference("after choices", "toggle")
                            textbutton _("Hiệu ứng chuyển cảnh") action InvertSelected(Preference("transitions", "toggle"))

                        add Solid("#94a3b828") xsize 564 ysize 1

                        vbox:
                            style_prefix "check"
                            label _("Hiệu ứng & Trải nghiệm")
                            textbutton _("Giảm hiệu ứng nhấp nháy") action ToggleField(persistent, "reduce_motion")
                            text _("Bật mục này nếu bạn thấy chữ rung hoặc chớp sáng khó đọc.") font FONT_HAND_FALLBACK size (25 if _pf_mob else 21) color "#94a3b8" xmaximum 564
                            hbox:
                                spacing 10
                                xfill True
                                yalign 0.5
                                text _("Chế độ mượt (máy yếu):") font FONT_MONO_BOLD size (22 if _pf_mob else 16) color "#f2c96b" yalign 0.5
                                textbutton ux_low_perf_label() style "pref_preset_button" xalign 1.0 action Function(ux_cycle_low_perf_mode) substitute False

            ## Cột phải: Tốc độ chữ, Âm lượng & Xóa dữ liệu
            vbox:
                style_prefix "slider"
                spacing 20
                xsize 636

                frame:
                    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                    padding (28, 22)
                    xfill True
                    vbox:
                        spacing 8

                        hbox:
                            xfill True
                            label _("Tốc độ chữ") yalign 0.5
                            $ _cps_val = int(getattr(_preferences, "text_cps", 45))
                            $ _cps_txt = __("Hiện ngay") if _cps_val == 0 else "{} {}".format(_cps_val, __("chữ/s"))
                            text _cps_txt font FONT_MONO_BOLD size (25 if _pf_mob else 19) color "#e6e1d6" xalign 1.0 yalign 0.5 substitute False
                        hbox:
                            spacing 10
                            xfill True
                            textbutton "−":
                                style "slider_step_button"
                                action Function(_ux_step_text_cps, -25)
                            bar value Preference("text speed") yalign 0.5
                            textbutton "+":
                                style "slider_step_button"
                                action Function(_ux_step_text_cps, 25)
                        hbox:
                            xfill True
                            text _("Chậm") font FONT_MONO_FALLBACK size (21 if _pf_mob else 15) color "#94a3b8"
                            text _("Nhanh (hết cỡ = hiện ngay)") font FONT_MONO_FALLBACK size (21 if _pf_mob else 15) color "#94a3b8" xalign 1.0

                        null height 8
                        hbox:
                            xfill True
                            label _("Thời gian tự chuyển") yalign 0.5
                            text "{:.0f}s".format(float(getattr(_preferences, "afm_time", 15.0))) font FONT_MONO_BOLD size (25 if _pf_mob else 19) color "#e6e1d6" xalign 1.0 yalign 0.5 substitute False
                        hbox:
                            spacing 10
                            xfill True
                            textbutton "−":
                                style "slider_step_button"
                                action Function(_ux_step_afm, -3.0)
                            bar value Preference("auto-forward time") yalign 0.5
                            textbutton "+":
                                style "slider_step_button"
                                action Function(_ux_step_afm, 3.0)
                        hbox:
                            xfill True
                            text _("Chờ ít (nhanh)") font FONT_MONO_FALLBACK size (21 if _pf_mob else 15) color "#94a3b8"
                            text _("Chờ lâu (chậm)") font FONT_MONO_FALLBACK size (21 if _pf_mob else 15) color "#94a3b8" xalign 1.0

                frame:
                    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                    padding (28, 22)
                    xfill True
                    vbox:
                        spacing 10

                        if config.has_music:
                            use pref_volume_row(_("Âm lượng nhạc nền"), "music", "music volume")

                        if config.has_sound:
                            use pref_volume_row(_("Âm lượng hiệu ứng"), "sfx", "sound volume", "sound", config.sample_sound)

                        if config.has_voice:
                            use pref_volume_row(_("Âm lượng giọng nói"), "voice", "voice volume", "voice", config.sample_voice)

                        if config.has_music or config.has_sound or config.has_voice:
                            null height 6
                            textbutton _("Tắt toàn bộ âm"):
                                action Preference("all mute", "toggle")
                                style "mute_all_button"

                button at (ui_danger_hover_shake if (wipe_btn_hov and not persistent.reduce_motion) else ui_no_motion):
                    xfill True
                    padding (24, 16)
                    idle_background Frame("gui/custom/card_horror.png", Borders(16, 16, 16, 16))
                    hover_background Frame("gui/custom/btn_danger_hover.png", Borders(12, 8, 12, 8))
                    hovered SetScreenVariable("wipe_btn_hov", True)
                    unhovered SetScreenVariable("wipe_btn_hov", False)
                    hover_sound "audio/sfx/hover.ogg"
                    activate_sound "audio/sfx/click.ogg"
                    action Show("wipe_confirm_step1")
                    vbox:
                        spacing 4
                        xalign 0.5
                        hbox:
                            spacing 10
                            xalign 0.5
                            text "⚠" font "DejaVuSans.ttf" size 22 color ("#fef08a" if wipe_btn_hov else "#ff6b78") yalign 0.5 substitute False
                            text _("XÓA DỮ LIỆU & CHƠI LẠI TỪ ĐẦU") font FONT_MONO_BOLD size 19 color ("#ffffff" if wipe_btn_hov else "#ffcbd1") yalign 0.5
                        text _("Cảnh báo: Xóa toàn bộ file lưu, thành tựu, ghi chú và kỷ lục.") font FONT_HAND_FALLBACK size 19 color ("#ffe4e6" if wipe_btn_hov else "#94a3b8") xalign 0.5 text_align 0.5


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin 4
    bottom_margin 6

style pref_label_text:
    font FONT_MONO_BOLD
    size 22
    kerning 1
    color "#f2c96b"
    yalign 1.0

style pref_vbox:
    xsize 264

style radio_vbox:
    spacing 10

style radio_button:
    properties gui.button_properties("radio_button")
    yminimum 48
    right_padding 14
    foreground "gui/button/radio_[prefix_]foreground.png"
    hover_background Solid("#f2c96b18")
    selected_hover_background Solid("#f2c96b22")
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style radio_button_text:
    properties gui.text_properties("radio_button")
    font FONT_HAND_FALLBACK
    size 30
    yalign 0.5

style check_vbox:
    spacing 10
    xsize 578

style check_button:
    properties gui.button_properties("check_button")
    yminimum 48
    right_padding 14
    foreground "gui/button/check_[prefix_]foreground.png"
    hover_background Solid("#f2c96b18")
    selected_hover_background Solid("#f2c96b22")
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style check_button_text:
    properties gui.text_properties("check_button")
    font FONT_HAND_FALLBACK
    size 30
    yalign 0.5

style slider_slider:
    xsize 460

style slider_step_button is button:
    xysize (46, 42)
    yalign 0.5
    padding (0, 0)
    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(8, 8, 8, 8))
    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(8, 8, 8, 8))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style pref_preset_button is button:
    padding (12, 6)
    yminimum 36
    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(8, 6, 8, 6))
    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(8, 6, 8, 6))
    selected_background Frame("gui/custom/btn_sharp_hover.png", Borders(8, 6, 8, 6))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style pref_preset_button_text is button_text:
    font FONT_HAND_FALLBACK
    size 20
    color "#e6e1d6"
    hover_color "#ffe49e"
    selected_color "#f2c96b"

style slider_step_button_text is button_text:
    font FONT_MONO_BOLD
    size 24
    color "#f7f4ee"
    hover_color "#ffe49e"
    xalign 0.5
    yalign 0.5

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 6
    padding (16, 8)
    yminimum 42
    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(12, 8, 12, 8))
    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(12, 8, 12, 8))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style slider_button_text:
    properties gui.text_properties("slider_button")
    font FONT_MONO_BOLD
    size 21
    color "#f7f4ee"
    hover_color "#ffe49e"

style slider_vbox:
    xsize 590


## History screen ##############################################################

screen history():

    tag menu

    ## Avoid predicting this screen, as it can be very large.
    predict False
    on "hide" action Function(ee_reset_peek, "history")

    use game_menu(_("Lịch sử thoại"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        frame:
            background Frame("gui/custom/card_surface.png", Borders(12, 10, 12, 10))
            padding (24, 10)
            xsize 1280
            hbox:
                xfill True
                if ee_is_peek("history"):
                    text ee_history_margin_note(persistent.achievements, phase, stress) font FONT_HAND_FALLBACK size 21 color ("#ff9aa6" if (phase == "horror" and stress >= 75) else "#cbd5e1") yalign 0.5 substitute False
                else:
                    text _("Trang vở ghi chép lời thoại") font FONT_MONO_FALLBACK size 17 color "#94a3b8" yalign 0.5
                textbutton _("// Gấp góc"):
                    xalign 1.0
                    yalign 0.5
                    padding (10, 4)
                    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(8, 6, 8, 6))
                    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(8, 6, 8, 6))
                    action Function(ee_toggle_peek, "history")
                    text_font FONT_MONO_BOLD
                    text_size 15
                    text_idle_color "#f2c96b"
                    text_hover_color "#ffffff"

        for h in _history_list:

            frame:
                background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                padding (28, 16)
                xsize 1280

                vbox:
                    spacing 10

                    fixed:
                        yfit True

                        if h.who:

                            $ _h_spk = atmo_speaker_style(h.who, phase, stress)
                            label h.who:
                                style "history_name"
                                substitute False
                                if _h_spk["glitch"]:
                                    text_font "DejaVuSans.ttf"
                                elif "font" in h.who_args:
                                    text_font h.who_args["font"]
                                text_color (h.who_args["color"] if "color" in h.who_args else _h_spk["name_color"])

                        $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                        text what:
                            substitute False

                    add Solid("#f4efe61f") xsize 1224 ysize 1

        if not _history_list:
            frame:
                background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                padding (36, 28)
                xsize 1280
                vbox:
                    spacing 8
                    label _("Chưa có lịch sử hội thoại nào.")
                    if len(persistent.achievements) > 0:
                        text ee_history_margin_note(persistent.achievements, phase, stress) font FONT_MONO_FALLBACK size 20 color "#94a3b8" substitute False


define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art", "b", "i", "u", "s", "color", "shk", "imp", "redacted" }

style history_window is empty
style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text
style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    font FONT_HAND_FALLBACK
    bold True
    size 32
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    font FONT_HAND_FALLBACK
    size 32
    line_spacing 6
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5
    color "#9aa6b5"
