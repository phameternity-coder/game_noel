## Redirect compatibility screen for phone_map_screen -> phone_screen (Map app)

screen phone_map_screen(allow_travel=False):
    on "show" action [Hide("phone_map_screen"), SetVariable("phone_open_app", "map"), Show("phone_screen")]
