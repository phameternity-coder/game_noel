## Phần 1: Giới thiệu buổi sáng, ra về lúc trưa và chuyển cảnh 17h00 phòng STEM

label intro_morning:
    $ phase = "morning"
    $ hud_visible = False
    $ stop_bgm_safe(0.4)

    scene cg classroom_morning with dissolve
    $ player_name = renpy.input(__("Tên của bạn là gì?"), length=20, exclude="{}[]")
    $ player_name = player_name.strip()
    if player_name == "":
        $ player_name = "A"

    $ play_bgm_safe("school_noise1")
    "Xin chào, tôi là [player_name!q]"
    "Hôm nay là ngày 24 tháng 12. Ngoài cửa sổ, trời se lạnh và lất phất vài hạt mưa phùn."
    "Ngày mai đã là ngày kiểm tra cuối kỳ I, nhưng đêm qua thức khuya ôn bài khiến mí mắt tôi nặng trĩu..."
    "Không gian ồn ào xung quanh bỗng mờ dần đi..."

    scene black with Dissolve(1.8)
    $ renpy.pause(0.4, hard=False)

    $ stop_bgm_safe()
    scene cg classroom_morning
    show teacher angry at center
    with vpunch
    gv "Này! Trò [player_name!q]! Đứng dậy ngay cho tôi!"

    mc "Á...! Dạ... có em ạ!"
    gv "Mai thi học kỳ đến nơi rồi mà còn ngủ trong giờ của tôi à?!"

    menu:
        gv "Cậu định giải thích thế nào đây?"

        "Thành thật nhận lỗi":
            $ morning_choice = 1
            $ change_stress(10)
            show teacher cross at center with dissolve
            mc "Dạ em xin lỗi thầy, tối qua em ôn bài khuya quá nên lỡ thiếp đi..."
            gv "Thái độ nhận lỗi được, nhưng kỷ luật vẫn là kỷ luật. Chiều nay ở lại trực nhật và trang trí cây thông Noel ở phòng STEM cho tôi!"

        "Cố gắng cãi lời thầy":
            $ morning_choice = 2
            $ change_stress(5)
            show teacher cross at center with dissolve
            mc "Dạ không phải ngủ đâu thầy, em đang nhắm mắt để tập trung suy nghĩ bài toán thôi ạ!"
            gv "Lý sự giỏi lắm! Vậy chiều nay ở lại phòng STEM vừa trực nhật vừa trang trí cây thông mà suy nghĩ tiếp nhé!"

        "Đổ thừa cho bạn ngồi cạnh":
            $ morning_choice = 3
            show teacher cross at center with dissolve
            mc "Dạ tại bạn bên cạnh nói nhiều quá nên em bị nhức đầu, gục xuống một lát thôi ạ..."
            gv "Giỏi quá? Vậy chiều nay hai bạn ở lại phòng STEM trực nhật đi."
            
    hide teacher with dissolve

    ## Cảnh ra về lúc trưa tại cổng/sân trường
    scene cg gate_noon with dissolve
    "Tiếng trống tan học vang lên giữa cái nắng gắt buổi trưa. Bạn vác balo ra tới cổng trường, đi bộ cùng bạn cùng bàn."

    if morning_choice == 3:
        show friend mad at center with dissolve
        ban "Này... ban nãy mày đổ thừa cho tao hay lắm nhỉ?"
        mc "À ừ... lúc đó tao hoảng quá..."
        ban "Thôi, chiều nay mày ở lại trực phòng STEM một mình nha." 
        ban "À mà nhắc trước, người ta đồn nhiều năm trước có học sinh từng mất tích ở trường mình đó. Tự lo thân đi nhé."
        hide friend mad with dissolve
    else:
        show friend normal at center with dissolve
        ban "Khổ thân mày quá, mai thi rồi mà còn bị phạt trực phòng STEM."
        show friend serious at center
        ban "À mà coi chừng nha... Nghe đồn trường mình hồi xưa từng có người mất tích ở đây đó."
        mc "Xời, chuyện đồn nhảm thôi mà. Tao làm nhanh rồi ngủ một giấc là sáng mai thi luôn."
        ban "Cầm mấy viên kẹo đi, lát đói thì ăn tạm."
        python:
            renpy.notify(__("Bạn nhận được 5 viên kẹo từ bạn cùng bàn!"))
        hide friend serious with dissolve

    ## Chuyển cảnh sang 17h00 chiều tại PT10 rồi tự đi bộ lên R57
    scene black with dissolve
    $ phase = "afternoon"
    $ game_minutes = 0
    $ current_room = "PT10"
    $ last_place = "PT10"
    $ stem_view = "R57_2"
    $ init_afternoon_supplies()
    $ hud_visible = True
    show screen survival_hud
    $ play_bgm_safe("aternoon")

    scene expression get_room_bg("PT10") with dissolve
    "17:00 - Cả ngôi trường đã vắng lặng không một bóng người. Hoàng hôn cam vàng rọi qua dãy sân bóng chuyền dẫn lên Dãy Phòng Thí nghiệm."
    mc "Thôi, tranh thủ đi thẳng lên Phòng STEM dọn dẹp sớm cho xong vậy."

    menu:
        "Bạn có muốn xem hướng dẫn giao diện và cách chơi nhanh không?"
        "Có, xem hướng dẫn (4 bước)":
            call screen hud_tutorial_screen
            if _return:
                $ _tut_tip = __("Bạn có thể xem thêm hướng dẫn chi tiết (bao gồm cách Lưu & Tải game) bất cứ lúc nào tại mục Hướng dẫn trong Menu hoặc Điện thoại.")
                sys "[_tut_tip]"
        "Bỏ qua, mình đã biết cách chơi":
            pass

    ## Tự động đi lần lượt PT10 -> PT15 -> PT14 -> R57 như đang bước thật
    $ play_sfx_safe("foot_step")
    $ renpy.pause(0.5, hard=False)
    $ current_room = "PT13"
    scene expression get_room_bg("PT13") with Dissolve(0.6)
    $ renpy.pause(0.85, hard=False)
    $ play_sfx_safe("foot_step")
    $ current_room = "PT14"
    scene expression get_room_bg("PT14") with Dissolve(0.6)
    $ renpy.pause(0.85, hard=False)
    $ current_room = "R57"
    $ last_place = "PT14"
    $ sync_location_bgm()
    scene expression get_room_bg("R57") with dissolve
    "Bạn đẩy cửa bước vào Phòng STEM - nơi ngổn ngang bàn ghế và đồ đạc."
    if "n01_chalk" not in lore_unlocked_notes_set():
        "Vừa mở cặp ra, một mẩu giấy nháp gấp tư rơi xuống sàn - trên giấy có vài dòng viết vội bằng bút chì gỗ đã cùn."
        $ unlock_lore_note("n01_chalk")

    jump afternoon_duty_start
