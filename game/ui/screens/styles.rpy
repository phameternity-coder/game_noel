################################################################################
## Initialization & OMORI Boil Animation System ("WHITE CHALK / BLACK SPACE")
################################################################################

init offset = -1

init -1 python:
    def ui_is_horror(cur_phase):
        return cur_phase == "horror"

    def ui_effective_reduce_motion(reduce_motion=None):
        rm = bool(getattr(persistent, "reduce_motion", False)) if reduce_motion is None else bool(reduce_motion)
        if rm:
            return True
        fn_mw = globals().get("ux_is_mobile_web", None)
        if callable(fn_mw):
            try:
                if fn_mw():
                    return True
            except Exception:
                pass
        fn = globals().get("ux_is_low_perf_device", None)
        if callable(fn):
            try:
                return bool(fn())
            except Exception:
                return False
        return False

    def ui_is_boil_active(cur_phase, reduce_motion):
        return (not ui_effective_reduce_motion(reduce_motion)) and cur_phase in ("night", "horror")

    def ui_textbox_bg(cur_phase, cur_stress, reduce_motion):
        rm = ui_effective_reduce_motion(reduce_motion)
        if cur_phase == "horror":
            if rm:
                return "gui/custom/textbox_horror_f0.png"
            if cur_stress >= 75:
                return "ui_textbox_panic_boil"
            return "ui_textbox_horror_boil"
        if cur_phase == "night" and not rm:
            return "ui_textbox_night_boil"
        return "gui/custom/textbox_normal_f0.png"

    def ui_textbox_folded_bg(cur_phase, cur_stress, reduce_motion):
        rm = ui_effective_reduce_motion(reduce_motion)
        if cur_phase == "horror":
            if rm:
                return "gui/custom/textbox_folded_horror_f0.png"
            if cur_stress >= 75:
                return "ui_textbox_folded_panic_boil"
            return "ui_textbox_folded_horror_boil"
        if cur_phase == "night" and not rm:
            return "ui_textbox_folded_night_boil"
        return "gui/custom/textbox_folded_f0.png"

    def ui_namebox_bg(cur_phase, reduce_motion):
        rm = ui_effective_reduce_motion(reduce_motion)
        if cur_phase == "horror":
            return "gui/custom/namebox_horror_f0.png" if rm else "ui_namebox_horror_boil"
        if cur_phase == "night" and not rm:
            return "ui_namebox_night_boil"
        return "gui/custom/namebox_normal_f0.png"

    def ui_panel_bg(cur_phase, reduce_motion):
        rm = ui_effective_reduce_motion(reduce_motion)
        if cur_phase == "horror":
            return Frame("gui/custom/panel_horror_f0.png", Borders(28, 28, 28, 28)) if rm else "ui_panel_horror_boil"
        if cur_phase == "night" and not rm:
            return "ui_panel_night_boil"
        return Frame("gui/custom/panel_sketch_f0.png", Borders(28, 28, 28, 28))

    def ui_hand_cursor(is_red, reduce_motion, cur_phase="morning"):
        boil = (not ui_effective_reduce_motion(reduce_motion)) and (is_red or cur_phase in ("night", "horror"))
        if is_red:
            return "ui_hand_red_boil" if boil else "gui/custom/cursor_hand_red_f0.png"
        return "ui_hand_white_boil" if boil else "gui/custom/cursor_hand_white_f0.png"

    def ui_chalk_rule(is_red, reduce_motion, cur_phase="morning"):
        boil = (not ui_effective_reduce_motion(reduce_motion)) and (is_red or cur_phase in ("night", "horror"))
        if is_red:
            return "ui_rule_red_boil" if boil else "gui/custom/chalk_rule_red_f0.png"
        return "ui_rule_gold_boil" if boil else "gui/custom/chalk_rule_gold_f0.png"


## 3-Frame Hand-Drawn Boiling Images (Night = gentle, Horror = tense, Panic = erratic)
image ui_textbox_night_boil:
    "gui/custom/textbox_normal_f0.png"
    pause 0.24
    "gui/custom/textbox_normal_f1.png"
    pause 0.24
    "gui/custom/textbox_normal_f2.png"
    pause 0.24
    repeat

image ui_textbox_horror_boil:
    "gui/custom/textbox_horror_f0.png"
    pause 0.18
    "gui/custom/textbox_horror_f1.png"
    pause 0.18
    "gui/custom/textbox_horror_f2.png"
    pause 0.18
    repeat

image ui_textbox_panic_boil:
    "gui/custom/textbox_horror_f0.png"
    pause 0.10
    "gui/custom/textbox_horror_f1.png"
    pause 0.14
    "gui/custom/textbox_horror_f2.png"
    pause 0.09
    repeat

image ui_namebox_night_boil:
    Frame("gui/custom/namebox_normal_f0.png", Borders(22, 12, 20, 12))
    pause 0.24
    Frame("gui/custom/namebox_normal_f1.png", Borders(22, 12, 20, 12))
    pause 0.24
    Frame("gui/custom/namebox_normal_f2.png", Borders(22, 12, 20, 12))
    pause 0.24
    repeat

image ui_namebox_horror_boil:
    Frame("gui/custom/namebox_horror_f0.png", Borders(22, 12, 20, 12))
    pause 0.17
    Frame("gui/custom/namebox_horror_f1.png", Borders(22, 12, 20, 12))
    pause 0.17
    Frame("gui/custom/namebox_horror_f2.png", Borders(22, 12, 20, 12))
    pause 0.17
    repeat

image ui_panel_night_boil:
    Frame("gui/custom/panel_sketch_f0.png", Borders(28, 28, 28, 28))
    pause 0.24
    Frame("gui/custom/panel_sketch_f1.png", Borders(28, 28, 28, 28))
    pause 0.24
    Frame("gui/custom/panel_sketch_f2.png", Borders(28, 28, 28, 28))
    pause 0.24
    repeat

image ui_panel_horror_boil:
    Frame("gui/custom/panel_horror_f0.png", Borders(28, 28, 28, 28))
    pause 0.18
    Frame("gui/custom/panel_horror_f1.png", Borders(28, 28, 28, 28))
    pause 0.18
    Frame("gui/custom/panel_horror_f2.png", Borders(28, 28, 28, 28))
    pause 0.18
    repeat

image ui_hand_white_boil:
    "gui/custom/cursor_hand_white_f0.png"
    pause 0.18
    "gui/custom/cursor_hand_white_f1.png"
    pause 0.18
    "gui/custom/cursor_hand_white_f2.png"
    pause 0.18
    repeat

image ui_hand_red_boil:
    "gui/custom/cursor_hand_red_f0.png"
    pause 0.14
    "gui/custom/cursor_hand_red_f1.png"
    pause 0.14
    "gui/custom/cursor_hand_red_f2.png"
    pause 0.14
    repeat

image ui_rule_gold_boil:
    "gui/custom/chalk_rule_gold_f0.png"
    pause 0.22
    "gui/custom/chalk_rule_gold_f1.png"
    pause 0.22
    "gui/custom/chalk_rule_gold_f2.png"
    pause 0.22
    repeat

image ui_rule_red_boil:
    "gui/custom/chalk_rule_red_f0.png"
    pause 0.16
    "gui/custom/chalk_rule_red_f1.png"
    pause 0.16
    "gui/custom/chalk_rule_red_f2.png"
    pause 0.16
    repeat

image ui_textbox_folded_night_boil:
    "gui/custom/textbox_folded_f0.png"
    pause 0.24
    "gui/custom/textbox_folded_f1.png"
    pause 0.24
    "gui/custom/textbox_folded_f2.png"
    pause 0.24
    repeat

image ui_textbox_folded_horror_boil:
    "gui/custom/textbox_folded_horror_f0.png"
    pause 0.18
    "gui/custom/textbox_folded_horror_f1.png"
    pause 0.18
    "gui/custom/textbox_folded_horror_f2.png"
    pause 0.18
    repeat

image ui_textbox_folded_panic_boil:
    "gui/custom/textbox_folded_horror_f0.png"
    pause 0.10
    "gui/custom/textbox_folded_horror_f1.png"
    pause 0.14
    "gui/custom/textbox_folded_horror_f2.png"
    pause 0.09
    repeat


################################################################################
## Shared Motion Transforms (respect persistent.reduce_motion)
################################################################################

transform ui_no_motion:
    alpha 1.0

transform ui_modal_pop:
    alpha 0.0
    linear 0.12 alpha 1.0

transform ui_static_zoom(z=1.0):
    zoom z
    alpha 1.0

transform ui_modal_zoom_pop(z=1.0):
    zoom z
    alpha 0.0
    linear 0.12 alpha 1.0

transform ui_fade_in:
    alpha 0.0
    linear 0.14 alpha 1.0

transform ui_choice_fade:
    alpha 0.0
    linear 0.12 alpha 1.0

transform ui_hand_bob:
    xoffset 0
    linear 0.28 xoffset 4
    linear 0.28 xoffset 0
    repeat

transform ui_map_pulse:
    alpha 0.45
    block:
        easein 0.65 alpha 0.95
        easeout 0.65 alpha 0.45
        repeat

transform horror_vignette_pulse:
    alpha 0.58
    block:
        easein_quad 1.4 alpha 0.92
        easeout_quad 1.4 alpha 0.58
        repeat

transform ui_horror_tremble:
    xoffset 0
    yoffset 0
    block:
        linear 0.06 xoffset -2 yoffset 1
        linear 0.06 xoffset 2 yoffset -1
        linear 0.06 xoffset -1 yoffset -1
        linear 0.06 xoffset 1 yoffset 1
        linear 0.08 xoffset 0 yoffset 0
        pause 0.35
        repeat

transform ui_word_jitter:
    xoffset 0
    yoffset 0
    block:
        linear 0.05 xoffset -1 yoffset 1
        linear 0.05 xoffset 1 yoffset -1
        linear 0.05 xoffset 1 yoffset 1
        linear 0.05 xoffset -1 yoffset 0
        repeat

transform ui_danger_hover_shake:
    xoffset 0
    yoffset 0
    block:
        linear 0.04 xoffset -2 yoffset 1
        linear 0.04 xoffset 2 yoffset -1
        linear 0.04 xoffset -1 yoffset -1
        linear 0.04 xoffset 2 yoffset 1
        repeat

transform ui_mm_item_hover:
    easeout_cubic 0.15 xoffset 12 alpha 1.0

transform ui_mm_item_idle:
    easeout_cubic 0.14 xoffset 0 alpha 0.68

transform ui_mm_item_hover_static:
    xoffset 0
    alpha 1.0

transform ui_mm_item_idle_static:
    xoffset 0
    alpha 0.72

transform ui_mm_hand_in:
    alpha 0.0
    xoffset -6
    parallel:
        linear 0.12 alpha 1.0
    parallel:
        easeout_cubic 0.14 xoffset 0
    block:
        linear 0.28 xoffset 4
        linear 0.28 xoffset 0
        repeat

transform ui_mm_rule_draw:
    xanchor 0.0
    xzoom 0.0
    alpha 0.0
    parallel:
        easeout_cubic 0.18 xzoom 1.0
    parallel:
        linear 0.14 alpha 1.0

transform ui_mm_sub_hover:
    easeout_cubic 0.12 yoffset -2 alpha 1.0

transform ui_mm_sub_idle:
    easeout_cubic 0.12 yoffset 0 alpha 0.78

transform ui_mm_icon_hover:
    subpixel True
    easeout_cubic 0.14 zoom 1.15 alpha 1.0

transform ui_mm_icon_idle:
    subpixel True
    easeout_cubic 0.14 zoom 1.0 alpha 0.82

transform ui_mm_sweep_bg:
    xpos 0
    ypos 0
    xanchor 0.0
    yanchor 0.0
    xzoom 0.0
    alpha 0.0
    parallel:
        easeout_quint 0.28 xzoom 1.0
    parallel:
        easeout_cubic 0.12 alpha 0.96

transform ui_mm_sweep_bg_primary:
    xpos 0
    ypos 0
    xanchor 0.0
    yanchor 0.0
    xzoom 0.0
    alpha 0.0
    parallel:
        easeout_quint 0.22 xzoom 1.0
    parallel:
        easeout_cubic 0.10 alpha 0.98

transform ui_mm_left_bar_in:
    yanchor 0.5
    yalign 0.5
    yzoom 0.0
    alpha 0.0
    parallel:
        easeout_quint 0.18 yzoom 1.0
    parallel:
        linear 0.10 alpha 1.0

transform ui_mm_primary_shine:
    xpos 10
    alpha 0.0
    block:
        linear 0.10 alpha 0.55
        easeout_cubic 0.45 xpos 370 alpha 0.0
        pause 1.0
        xpos 10
        repeat

transform ui_mm_primary_glitch:
    xoffset 0
    yoffset 0
    block:
        linear 0.04 xoffset -2 yoffset 1
        linear 0.04 xoffset 2 yoffset -1
        linear 0.04 xoffset -2 yoffset 0
        linear 0.04 xoffset 1 yoffset 1
        linear 0.04 xoffset 0 yoffset 0
        pause 0.18
        linear 0.03 xoffset 3 yoffset -1
        linear 0.03 xoffset -3 yoffset 1
        linear 0.03 xoffset 1 yoffset 0
        linear 0.04 xoffset 0 yoffset 0
        pause 0.24
        repeat

transform ui_mm_primary_echo:
    xoffset 2
    yoffset -1
    alpha 0.45
    block:
        linear 0.04 xoffset 4 yoffset -1 alpha 0.60
        linear 0.04 xoffset -2 yoffset 1 alpha 0.35
        linear 0.05 xoffset 2 yoffset 0 alpha 0.45
        pause 0.18
        linear 0.03 xoffset -3 yoffset 1 alpha 0.65
        linear 0.04 xoffset 2 yoffset -1 alpha 0.40
        pause 0.24
        repeat


################################################################################
## Base Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")

style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5

style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")

style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"

style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)
