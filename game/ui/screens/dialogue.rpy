## Dialogue, Input, Choice & Quick Menu screens (OMORI Black Box + Borderless Quick Menu)
init offset = -1

## Say screen ##################################################################

init -1 python:
    def _is_folded_dialogue(who_val, cur_phase, cur_star, cur_mins, hidden_items):
        if who_val in ("Hệ Thống", "System"):
            return True
        if who_val is None and (cur_phase in ("night", "horror") or cur_star or cur_mins >= 810 or len(hidden_items) > 0):
            return True
        return False

    def _is_pivotal_choice(caption_txt, cur_phase):
        low = str(caption_txt).lower()
        keys = ("ngôi sao", "từ từ", "trốn thoát", "nín thở", "chạy thục mạng", "kiểm tra", "lục tìm")
        if any(k in low for k in keys):
            return True
        return cur_phase == "horror"

    QUICK_MODAL_HIDE_SCREENS = (
        "phone_screen", "inventory_screen", "achievements_screen",
        "chrome_dino_browser_screen", "wipe_board_screen", "push_table_screen",
        "lockpick_screen", "ghost_heartbeat_screen", "gate_keypad_screen",
        "curse_quiz_screen", "pipe_piano_screen", "timing_bar_screen",
        "decor_window_screen", "pin_poster_screen", "toolbox_pack_screen",
        "toolbox_shelf_screen", "trash_sort_screen", "tree_ornaments_screen",
        "ending_summary_screen", "giveaway_form_screen", "credits_screen",
        "credits_replay_screen",
    )


screen say(who, what):

    $ _is_horror = (phase == "horror")
    $ _use_fold = _is_folded_dialogue(who, phase, cleaned_star, game_minutes, found_hidden_items)
    $ _spk = atmo_speaker_style(who, phase, stress)
    $ _dlg_rm = ui_effective_reduce_motion(persistent.reduce_motion)
    $ _fx = atmo_textbox_fx(phase, stress, hunger, who, what, game_minutes, _dlg_rm, epilogue_calm_text)
    $ _narr_col = "#f0eadc" if phase in ("morning", "afternoon") else ("#dce3ee" if phase == "night" else "#f3d7da")

    $ _is_phone_dlg = ux_is_phone_ui()
    $ _tb_y = 700 if _is_phone_dlg else 780
    $ _tb_h = 276 if _is_phone_dlg else 238
    $ _tb_bg = ui_textbox_folded_bg(phase, stress, _dlg_rm) if _use_fold else ui_textbox_bg(phase, stress, _dlg_rm)

    window at (ui_horror_tremble if _fx["tremble"] else ui_no_motion):
        id "window"
        background (Transform(_tb_bg, xysize=(1800, _tb_h)) if _is_phone_dlg else _tb_bg)

        if who is not None:

            window:
                id "namebox"
                style "namebox"
                background Frame(ui_namebox_bg(phase, persistent.reduce_motion), Borders(22, 12, 20, 12))
                hbox:
                    spacing 10
                    yalign 0.5
                    add Solid(_spk["bar_color"], xysize=(4, 28)) yalign 0.5
                    if _spk["glitch"]:
                        text who id "who" style "say_label" font "DejaVuSans.ttf" color _spk["name_color"] yalign 0.5
                    else:
                        text who id "who" style "say_label" color _spk["name_color"] yalign 0.5

        if (stress >= 75 or hunger <= 25) and not ui_effective_reduce_motion(persistent.reduce_motion) and not epilogue_calm_text:
            if who is None:
                text what id "what" style "say_dialogue" color _narr_col at vital_text_distort
            else:
                text what id "what" style "say_dialogue" at vital_text_distort
        else:
            if who is None:
                text what id "what" style "say_dialogue" color _narr_col
            else:
                text what id "what" style "say_dialogue"

    if _fx["crack"]:
        add (Transform("gui/custom/textbox_crack.png", xysize=(1800, _tb_h)) if _is_phone_dlg else "gui/custom/textbox_crack.png") xalign 0.5 ypos _tb_y at (ui_horror_tremble if _fx["tremble"] else ui_no_motion)

    if _fx["bleed"] == "b":
        add (Transform("gui/custom/textbox_bleed_b.png", xysize=(1800, _tb_h)) if _is_phone_dlg else "gui/custom/textbox_bleed_b.png") xalign 0.5 ypos _tb_y at (ui_horror_tremble if _fx["tremble"] else ui_no_motion)
    elif _fx["bleed"] == "a":
        add (Transform("gui/custom/textbox_bleed_a.png", xysize=(1800, _tb_h)) if _is_phone_dlg else "gui/custom/textbox_bleed_a.png") xalign 0.5 ypos _tb_y at (ui_horror_tremble if _fx["tremble"] else ui_no_motion)

    if not _is_phone_dlg:
        add SideImage() xalign 0.0 yalign 1.0

    key "c" action ShowMenu("history")

    if not _is_phone_dlg:
        text _("Click chuột hoặc bấm phím bất kỳ để tiếp") font FONT_MONO_FALLBACK size 19 color "#e6e1d6" outlines [(2, "#05070af2", 0, 0)] xpos 1824 xanchor 1.0 ypos 1026


init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label

style window:
    xalign 0.5
    xsize 1740
    ypos 780
    yanchor 0.0
    ysize 238
    background "gui/custom/textbox_normal_f0.png"

style namebox:
    xpos 28
    xanchor 0.0
    xsize gui.namebox_width
    ypos 10
    yanchor 1.0
    yminimum 58
    background Frame("gui/custom/namebox_normal_f0.png", Borders(22, 12, 20, 12))
    padding (18, 6, 24, 6)

style say_label:
    properties gui.text_properties("name", accent=True)
    bold True
    xalign 0.0
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")
    xpos gui.dialogue_xpos
    xsize 1644
    ypos 32
    line_spacing 5
    adjust_spacing False


## Input screen ################################################################

screen input(prompt):
    style_prefix "input"
    $ _is_mobile_inp = ux_is_phone_ui()
    $ _inp_bg = ui_textbox_bg(phase, stress, persistent.reduce_motion)

    window:
        style "window"
        ypos (180 if _is_mobile_inp else 780)
        ysize (276 if _is_mobile_inp else 238)
        background (Transform(_inp_bg, xysize=(1800, 276)) if _is_mobile_inp else _inp_bg)

        vbox:
            xanchor 0.0
            xpos 48
            xsize 1644
            ypos 26
            spacing 8

            text prompt style "input_prompt"
            input id "input"
            add Solid("#f2c96b99") xsize 620 ysize 2
            if _is_mobile_inp:
                text _("(Chạm vào ô bên trên để gõ tên)") font FONT_MONO_FALLBACK size 18 color "#94a3b8"

style input_prompt is default

style input_prompt:
    xalign 0.0
    properties gui.text_properties("input_prompt")

style input:
    xalign 0.0
    xmaximum 1648
    color "#ffe49e"


## Choice screen ###############################################################

screen choice(items):
    style_prefix "choice"
    default hovered_choice = 0
    $ _is_horror = (phase == "horror")
    $ _ch_rm = ui_effective_reduce_motion(persistent.reduce_motion)
    $ _hand_disp = ui_hand_cursor(_is_horror, _ch_rm, phase)

    add Solid("#04020488" if _is_horror else "#05070a66")

    vbox at (ui_choice_fade if not _ch_rm else ui_no_motion):
        for idx, i in enumerate(items):
            $ _is_hov = (hovered_choice == idx)
            hbox:
                spacing 14
                xalign 0.5
                fixed:
                    xysize (48, 70)
                    yalign 0.5
                    if _is_hov:
                        add _hand_disp xalign 0.5 yalign 0.5 at (ui_no_motion if _ch_rm else ui_hand_bob)
                $ _is_piv = _is_pivotal_choice(i.caption, phase)
                if _is_piv:
                    $ _idle_img = "gui/custom/btn_choice_folded_horror_idle.png" if _is_horror else "gui/custom/btn_choice_folded_idle.png"
                    $ _hov_img = "gui/custom/btn_choice_folded_horror_hover.png" if _is_horror else "gui/custom/btn_choice_folded_hover.png"
                else:
                    $ _idle_img = "gui/custom/btn_choice_horror_idle.png" if _is_horror else "gui/custom/btn_choice_idle.png"
                    $ _hov_img = "gui/custom/btn_choice_horror_hover.png" if _is_horror else "gui/custom/btn_choice_hover.png"
                textbutton i.caption:
                    action i.action
                    hovered SetScreenVariable("hovered_choice", idx)
                    idle_background Frame(_hov_img if _is_hov else _idle_img, Borders(18, 12, 18, 12))
                    hover_background Frame(_hov_img, Borders(18, 12, 18, 12))
                    text_color ("#ff8c99" if (_is_hov and _is_horror) else ("#ffe49e" if _is_hov else "#f7f4ee"))
                    text_hover_color ("#ff8c99" if _is_horror else "#ffe49e")
                fixed:
                    xysize (48, 70)


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 395
    yanchor 0.5
    spacing 18

style choice_button is default:
    properties gui.button_properties("choice_button")
    xsize 1100
    yminimum 70
    padding (38, 16)
    idle_background Frame("gui/custom/btn_choice_idle.png", Borders(18, 12, 18, 12))
    hover_background Frame("gui/custom/btn_choice_hover.png", Borders(18, 12, 18, 12))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style choice_button_text is default:
    properties gui.text_properties("choice_button")
    font FONT_HAND_FALLBACK
    size 35
    color "#f7f4ee"
    hover_color "#ffe49e"
    xalign 0.5


## Quick Menu screen (Borderless Editorial Subtitle Line) #######################

screen quick_menu():

    zorder 100

    $ _hide_quick_modal = any(renpy.get_screen(_ms) for _ms in QUICK_MODAL_HIDE_SCREENS)
    if quick_menu and not _hide_quick_modal:

        hbox:
            style_prefix "quick"
            style "quick_menu"

            textbutton _("Lùi") action Rollback()
            textbutton _("Lịch sử") action ShowMenu('history')
            textbutton _("Tua") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Tự động") action Preference("auto-forward", "toggle")
            textbutton _("Lưu") action ShowMenu('save')
            textbutton _("Lưu nhanh") action Function(ux_quick_save_now)
            textbutton _("Tải nhanh") action QuickLoad()
            textbutton _("Cài đặt") action ShowMenu('preferences')

            $ _q_notes_unread = lore_has_unread()
            button:
                style "quick_button"
                action ShowMenu('notes_screen')
                hbox:
                    spacing 6
                    yalign 0.5
                    text _("Ghi chú") font FONT_MONO_BOLD size 18 color ("#ffe49e" if _q_notes_unread else "#e6e1d6") yalign 0.5
                    if _q_notes_unread:
                        add Solid("#ef4444", xysize=(8, 8)) yalign 0.5


define config.overlay_screens += [ "quick_menu" ]

default quick_menu = True

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xpos 96
    ypos 1020
    spacing 8

style quick_button:
    properties gui.button_properties("quick_button")
    padding (12, 5)
    yminimum 36
    idle_background Frame("gui/custom/btn_sharp_idle.png", Borders(8, 6, 8, 6))
    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(8, 6, 8, 6))
    selected_background Frame("gui/custom/btn_sharp_hover.png", Borders(8, 6, 8, 6))
    insensitive_background Frame(Transform("gui/custom/btn_sharp_idle.png", alpha=0.45), Borders(8, 6, 8, 6))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style quick_button_text:
    properties gui.text_properties("quick_button")
    font FONT_MONO_BOLD
    size 18
    color "#e6e1d6"
    hover_color "#ffe49e"
    selected_color "#f2c96b"
    insensitive_color "#64748b"
    outlines [(2, "#05070af2", 0, 0)]
