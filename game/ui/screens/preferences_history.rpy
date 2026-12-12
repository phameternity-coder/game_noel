## Preferences & Dialogue History screens
init offset = -1

## Preferences screen ##########################################################

screen preferences():

    tag menu

    use game_menu(_("Cài đặt"), scroll="viewport"):

        hbox:
            spacing 24
            xsize 1280

            ## Cột trái: Hiển thị, Ngôn ngữ, Tua nhanh & Hiệu ứng
            vbox:
                spacing 20
                xsize 610

                frame:
                    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                    padding (28, 22)
                    xfill True
                    hbox:
                        spacing 32
                        if renpy.variant("pc") or renpy.variant("web"):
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

                frame:
                    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                    padding (28, 22)
                    xfill True
                    vbox:
                        spacing 14
                        vbox:
                            style_prefix "check"
                            label _("Tua nhanh")
                            textbutton _("Chữ chưa đọc") action Preference("skip", "toggle")
                            textbutton _("Sau lựa chọn") action Preference("after choices", "toggle")
                            textbutton _("Hiệu ứng chuyển cảnh") action InvertSelected(Preference("transitions", "toggle"))

                        add Solid("#94a3b828") xsize 554 ysize 1

                        vbox:
                            style_prefix "check"
                            label _("Hiệu ứng & Trải nghiệm")
                            textbutton _("Giảm hiệu ứng nhấp nháy") action ToggleField(persistent, "reduce_motion")

            ## Cột phải: Tốc độ chữ & Âm lượng
            vbox:
                style_prefix "slider"
                spacing 20
                xsize 646

                frame:
                    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                    padding (28, 22)
                    xfill True
                    vbox:
                        spacing 8

                        label _("Tốc độ chữ")
                        bar value Preference("text speed")

                        null height 6
                        label _("Thời gian tự chuyển")
                        bar value Preference("auto-forward time")

                frame:
                    background Frame("gui/custom/card_surface.png", Borders(16, 16, 16, 16))
                    padding (28, 22)
                    xfill True
                    vbox:
                        spacing 8

                        if config.has_music:
                            label _("Âm lượng nhạc nền")
                            hbox:
                                bar value Preference("music volume")

                        if config.has_sound:
                            label _("Âm lượng hiệu ứng")
                            hbox:
                                bar value Preference("sound volume")
                                if config.sample_sound:
                                    textbutton _("Thử") action Play("sound", config.sample_sound)

                        if config.has_voice:
                            label _("Âm lượng giọng nói")
                            hbox:
                                bar value Preference("voice volume")
                                if config.sample_voice:
                                    textbutton _("Thử") action Play("voice", config.sample_voice)

                        if config.has_music or config.has_sound or config.has_voice:
                            null height 10
                            textbutton _("Tắt toàn bộ âm"):
                                action Preference("all mute", "toggle")
                                style "mute_all_button"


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
    xsize 280

style radio_vbox:
    spacing 10

style radio_button:
    properties gui.button_properties("radio_button")
    yminimum 48
    foreground "gui/button/radio_[prefix_]foreground.png"
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style radio_button_text:
    properties gui.text_properties("radio_button")
    font FONT_HAND_FALLBACK
    size 30
    yalign 0.5

style check_vbox:
    spacing 10
    xsize 560

style check_button:
    properties gui.button_properties("check_button")
    yminimum 48
    foreground "gui/button/check_[prefix_]foreground.png"
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style check_button_text:
    properties gui.text_properties("check_button")
    font FONT_HAND_FALLBACK
    size 30
    yalign 0.5

style slider_slider:
    xsize 460

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 14
    padding (24, 10)
    yminimum 46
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

    use game_menu(_("Lịch sử thoại"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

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

                            label h.who:
                                style "history_name"
                                substitute False

                                if "color" in h.who_args:
                                    text_color h.who_args["color"]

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
                        text _("25/12 — Đừng ngủ gật trong lớp nữa.") font FONT_MONO_FALLBACK size 20 color "#94a3b8"


## This determines what tags are allowed to be displayed on the history screen.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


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
