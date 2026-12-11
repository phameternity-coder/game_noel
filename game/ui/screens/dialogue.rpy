## Dialogue, Input, Choice & Quick Menu screens
init offset = -1

################################################################################
## In-game screens
################################################################################


## Say screen ##################################################################
##
## The say screen is used to display dialogue to the player. It takes two
## parameters, who and what, which are the name of the speaking character and
## the text to be displayed, respectively. (The who parameter can be None if no
## name is given.)

screen say(who, what):

    $ _is_horror = (phase == "horror")

    window:
        id "window"
        background Frame("gui/custom/textbox_horror.png" if _is_horror else "gui/custom/textbox_normal.png", Borders(28, 28, 28, 28))

        if who is not None:

            window:
                id "namebox"
                style "namebox"
                background Frame("gui/custom/namebox_horror.png" if _is_horror else "gui/custom/namebox_normal.png", Borders(20, 12, 20, 12))
                text who id "who"

        if (stress >= 75 or hunger <= 25) and not persistent.reduce_motion and not epilogue_calm_text:
            text what id "what" at vital_text_distort
        else:
            text what id "what"


    ## If there's a side image, display it above the text. Do not display on the
    ## phone variant - there's no room.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0

    key "c" action ShowMenu("history")

    if not renpy.variant("touch"):
        frame:
            background Frame("gui/custom/btn_nav_idle.png", Borders(14, 10, 14, 10))
            xpos 1824
            xanchor 1.0
            ypos 1026
            padding (16, 6)
            text _("[Z] Tiếp  ·  [X] Hiện ngay") font gui.interface_text_font size 17 color "#9aa6b5" substitute False yalign 0.5


## Make the namebox available for styling through the Character object.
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
    ypos 794
    yanchor 0.0
    ysize 222

    background Frame("gui/custom/textbox_normal.png", Borders(28, 28, 28, 28))

style namebox:
    xpos 34
    xanchor 0.0
    xsize gui.namebox_width
    ypos 0
    yanchor 0.5
    ysize gui.namebox_height

    background Frame("gui/custom/namebox_normal.png", Borders(20, 12, 20, 12))
    padding (26, 8, 24, 8)

style say_label:
    properties gui.text_properties("name", accent=True)
    bold True
    xalign 0.0
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize 1644
    ypos gui.dialogue_ypos
    line_spacing 6

    adjust_spacing False

## Input screen ################################################################

screen input(prompt):
    style_prefix "input"
    $ _is_horror = (phase == "horror")

    window:
        background Frame("gui/custom/textbox_horror.png" if _is_horror else "gui/custom/textbox_normal.png", Borders(28, 28, 28, 28))

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize 1644
            ypos gui.dialogue_ypos
            spacing 10

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum 1644


## Choice screen ###############################################################

screen choice(items):
    style_prefix "choice"
    $ _is_horror = (phase == "horror")

    add Solid("#07030678" if _is_horror else "#05090f55")

    vbox at (ui_choice_fade if not persistent.reduce_motion else ui_no_motion):
        for i in items:
            textbutton i.caption:
                action i.action
                idle_background Frame("gui/custom/btn_choice_horror_idle.png" if _is_horror else "gui/custom/btn_choice_idle.png", Borders(24, 16, 24, 16))
                hover_background Frame("gui/custom/btn_choice_horror_hover.png" if _is_horror else "gui/custom/btn_choice_hover.png", Borders(24, 16, 24, 16))
                text_hover_color ("#ffd2d7" if _is_horror else "#ffe5a3")


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing 22

style choice_button is default:
    properties gui.button_properties("choice_button")
    xsize 1060
    padding (42, 18)
    idle_background Frame("gui/custom/btn_choice_idle.png", Borders(24, 16, 24, 16))
    hover_background Frame("gui/custom/btn_choice_hover.png", Borders(24, 16, 24, 16))
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style choice_button_text is default:
    properties gui.text_properties("choice_button")
    font gui.text_font
    size 27
    color "#f5f1e8"
    hover_color "#ffe5a3"
    xalign 0.5


## Quick Menu screen ###########################################################

screen quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

    if quick_menu:

        frame:
            style "quick_menu_bar"
            hbox:
                style_prefix "quick"
                style "quick_menu"

                textbutton _("Lùi") action Rollback()
                textbutton _("Lịch sử") action ShowMenu('history')
                textbutton _("Tua") action Skip() alternate Skip(fast=True, confirm=True)
                textbutton _("Tự động") action Preference("auto-forward", "toggle")
                textbutton _("Lưu") action ShowMenu('save')
                textbutton _("Lưu nhanh") action QuickSave()
                textbutton _("Tải nhanh") action QuickLoad()
                textbutton _("Cài đặt") action ShowMenu('preferences')


## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
define config.overlay_screens += [ "quick_menu" ]

default quick_menu = True

style quick_menu_bar is empty
style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu_bar:
    xpos 96
    ypos 1026
    background Frame("gui/custom/btn_nav_idle.png", Borders(14, 10, 14, 10))
    padding (16, 5)

style quick_menu:
    spacing 12

style quick_button:
    properties gui.button_properties("quick_button")
    padding (8, 2)
    hover_sound "audio/sfx/hover.ogg"
    activate_sound "audio/sfx/click.ogg"

style quick_button_text:
    properties gui.text_properties("quick_button")
    font gui.interface_text_font
    size 17
    color "#9aa6b5"
    hover_color "#ffe5a3"
    selected_color "#f3c969"
