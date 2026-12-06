## Phần 1: Giới thiệu buổi sáng, ra về lúc trưa và chuyển cảnh 17h00 phòng STEM

label intro_morning:
    $ phase = "morning"
    $ hud_visible = False

    scene cg morning_desk with dissolve
    $ stop_bgm_safe()
    $ player_name = renpy.input("Tên của bạn là gì?", length=20)
    $ player_name = player_name.strip()
    if player_name == "":
        $ player_name = "A"

    $ play_bgm_safe("school_noise1")
    "Xin chào, tôi là [player_name]"
    "Hôm nay là ngày 24 tháng 12. Tuyết rơi lất phất bên ngoài khung cửa sổ lớp học trường Quốc Học."
    "Ngày mai đã là ngày kiểm tra cuối kỳ I, nhưng đêm qua thức khuya ôn bài khiến mí mắt tôi nặng trĩu..."
    "Không gian ồn ào xung quanh bỗng mờ dần đi..."

    gv "Này! Trò kia! Đứng dậy ngay cho tôi!"

    $ stop_bgm_safe()
    scene cg morning_teacher with vpunch
    show teacher angry at center with dissolve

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

        "Cố cãi ráng giữ sĩ diện":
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
    scene cg noon_gate with dissolve
    "Tiếng trống tan học vang lên giữa cái nắng gắt buổi trưa. Bạn vác balo ra tới sân, đi bộ với bạn cùng bạn."

    if morning_choice == 3:
        show friend mad at center with dissolve
        ban "Này... ban nãy mày đổ thừa cho tao hay lắm nhỉ?"
        mc "À ừ... lúc đó tao hoảng quá..."
        ban "Thôi, chiều nay mày ở lại trực phòng STEM một mình nha." 
        ban "À mà nhắc trước, người ta đồn nhiều năm trước có học sinh từng mất tích sau đêm Giáng sinh ở trường mình. Tự lo thân đi nhé."
        hide friend mad with dissolve
    else:
        show friend normal at center with dissolve
        ban "Khổ thân bạn tao quá, mai thi rồi mà còn bị phạt trực phòng STEM."
        show friend serious at center
        ban "À mà nhớ cẩn thận đấy... Trường mình từng có lời đồn về một học sinh biến mất bí ẩn sau đêm Giáng sinh nhiều năm trước."
        mc "Xời, chuyện đồn nhảm thôi mà. Tao làm nhanh rồi ngủ một giấc là sáng mai thi luôn."
        ban "Ừ, giữ sức đấy. Cầm lấy mấy viên kẹo này ăn cho đỡ tụt đường huyết."
        python:
            renpy.notify("Bạn nhận được 5 viên kẹo từ bạn cùng bàn!")
        hide friend serious with dissolve

    ## Chuyển cảnh sang 17h00 chiều
    scene black with dissolve
    $ phase = "afternoon"
    $ game_minutes = 0
    $ current_room = "R57"
    $ last_place = "PT14"
    $ stem_view = "R57_1"
    $ init_afternoon_supplies()
    $ hud_visible = True
    show screen survival_hud
    $ play_bgm_safe("aternoon")

    scene cg stem_zoom with dissolve
    "17:00 — Cả ngôi trường đã vắng lặng không một bóng người. Hoàng hôn cam vàng rọi qua hành lang dẫn lên Dãy Phòng Bộ Môn."
    "Bạn đẩy cửa bước vào Phòng STEM — nơi ngổn ngang bàn ghế và đồ đạc."

    sys "HƯỚNG DẪN NHANH:"
    sys "• Phím tắt thoại: [[Z] hoặc Click để đọc tiếp | [[Tab] tua nhanh | [[C] xem lịch sử thoại | [[Esc] Mở menu"
    sys "• Stress Meter là độ stress của bạn, hãy cố giữ nó dưới 100%%"
    sys "• Hunger Meter là độ no của bạn, hãy cố giữ nó trên 0%%"
    sys "• Bạn có thể mở Túi đồ để xem vật phẩm hiện có hoặc bấm Hít thở ở thanh trên bất cứ lúc nào (mỗi lần hít thở tương ứng 10p)."
    sys "• Cố gắng hoàn thành các việc trực nhật trước 00:00!"

    jump afternoon_duty_start
