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
##
## This screen must create a text displayable with id "what", as Ren'Py uses
## this to manage text display. It can also create displayables with id "who"
## and id "window" to apply style properties.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "namebox"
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

    hbox:
        xpos 1820
        xanchor 1.0
        ypos 1032
        spacing 16

        text "[Z] Tiếp" size 19 color "#9fb0bd" substitute False yalign 0.5
        text "[X] Hiện ngay" size 19 color "#9fb0bd" substitute False yalign 0.5
        button:
            action Skip()
            padding (6, 2)
            text "[Tab] Tua" size 19 color "#c7d3dc" hover_color "#ffe094" substitute False
        button:
            action ShowMenu("history")
            padding (6, 2)
            text "[C] Lịch sử" size 19 color "#c7d3dc" hover_color "#ffe094" substitute False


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
    xsize 1720
    ypos 802
    yanchor 0.0
    ysize 216

    background "gui/custom/textbox_glass.png"

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    yanchor 0.5
    ysize gui.namebox_height

    background Frame("gui/custom/namebox_glass.png", Borders(18, 12, 18, 12))
    padding (24, 8, 24, 8)

style say_label:
    properties gui.text_properties("name", accent=True)
    bold True
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Input screen ################################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")
    xsize 1060
    padding (36, 18)
    idle_background Frame("gui/custom/btn_choice_idle.png", Borders(18, 14, 18, 14))
    hover_background Frame("gui/custom/btn_choice_hover.png", Borders(18, 14, 18, 14))

style choice_button_text is default:
    properties gui.text_properties("choice_button")
    size 28
    color "#f3efe6"
    hover_color "#ffe094"
    xalign 0.5


## Quick Menu screen ###########################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

screen quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

    if quick_menu:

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

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xpos 100
    xalign 0.0
    ypos 1028
    yalign 0.0
    spacing 6

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.text_properties("quick_button")
