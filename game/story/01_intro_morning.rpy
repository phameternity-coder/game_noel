## Phần 1: Giới thiệu buổi sáng, ra về lúc trưa và chuyển cảnh 17h00 phòng STEM

label intro_morning:
    $ phase = "morning"
    $ hud_visible = False
    $ play_bgm_safe("morning_lofi")

    scene cg morning_desk with dissolve
    $ player_name = renpy.input("Tên của bạn là gì?", length=20)
    $ player_name = player_name.strip()
    if player_name == "":
        $ player_name = "A"
    "Xin chào, tôi là [player_name]"
    "Hôm nay là ngày 24 tháng 12. Tuyết rơi lất phất bên ngoài khung cửa sổ lớp học trường Quốc Học."
    "Ngày mai đã là kỳ kiểm tra cuối kỳ I, nhưng đêm qua thức khuya khiến mí mắt tôi nặng trĩu..."
    "Không gian ồn ào xung quanh bỗng mờ dần đi..."

    gv "Này! Trò kia! Đứng dậy ngay cho tôi!"

    scene cg morning_teacher with vpunch
    show teacher angry at center with dissolve

    mc "Á...! Dạ... em có mặt ạ!"
    gv "Mai thi học kỳ đến nơi rồi mà còn gục mặt xuống bàn ngủ trong giờ của tôi à?!"

    menu:
        gv "Cậu định giải thích thế nào đây?"

        "Thành thật nhận lỗi (Em xin lỗi thầy, tối qua em thức khuya...)":
            $ morning_choice = 1
            $ change_stress(10)
            mc "Dạ em xin lỗi thầy, tối qua em ôn bài khuya quá nên lỡ thiếp đi..."
            gv "Thái độ nhận lỗi được, nhưng kỷ luật vẫn là kỷ luật. Chiều nay ở lại trực nhật và trang trí cây thông Noel ở phòng STEM cho tôi!"

        "Ráng cãi cho được (Dạ em đang nhắm mắt nhẩm lại công thức thôi ạ!)":
            $ morning_choice = 2
            $ change_stress(5)
            mc "Dạ không phải ngủ đâu thầy, em đang nhắm mắt để tập trung suy nghĩ bài toán thôi ạ!"
            gv "Lý sự giỏi lắm! Vậy chiều nay ở lại phòng STEM vừa trực nhật vừa trang trí cây thông mà suy nghĩ tiếp nhé!"

        "Đổ thừa cho bạn ngồi cạnh (Tại bạn ấy nói chuyện nhiều nên em mất tập trung...)":
            $ morning_choice = 3
            mc "Dạ tại bạn bên cạnh nói nhiều quá nên em bị nhức đầu, gục xuống một lát thôi ạ..."
            gv "Thế à? Vậy chiều nay ở lại phòng STEM trực nhật đi. Còn cậu bạn bên cạnh thì tự lo phần mình!"

    hide teacher angry with dissolve

    ## Cảnh ra về lúc trưa tại cổng/sân trường
    scene cg noon_gate with dissolve
    "Tiếng trống tan trường vang lên giữa cái nắng gắt buổi trưa. Bạn vác balo ra tới sân, trên tay ôm tập đề cương, đồ ăn vặt và bình nước chuẩn bị ở lại trực."

    if morning_choice == 3:
        show friend mad at center with dissolve
        ban "Này... ban nãy mày đổ thừa cho tao hay lắm nhỉ?"
        mc "À ừ... lúc đó tao hoảng quá..."
        ban "Thôi, chiều nay mày tự mà ở lại trực phòng STEM một mình đi." 
        ban "À mà nhắc trước, người ta đồn năm xưa có học sinh từng mất tích sau đêm Giáng sinh ở trường này đấy. Tự lo thân đi nhé."
        hide friend mad with dissolve
    else:
        show friend normal at center with dissolve
        ban "Khổ thân thằng em tao quá, mai thi rồi mà còn bị phạt trực phòng STEM."
        show friend serious at center
        ban "À mà nhớ cẩn thận đấy... Trường mình từng có lời đồn về một học sinh vì áp lực thi cử mà biến mất sau đêm Giáng sinh nhiều năm trước."
        mc "Xời, chuyện đồn nhảm thôi mà. Tao làm nhanh rồi ngủ một giấc là sáng mai thi luôn."
        ban "Ừ, giữ sức đấy. Cầm lấy mấy viên kẹo này ăn cho đỡ tụt đường huyết."
        python:
            renpy.notify("Bạn nhận được 5 viên kẹo từ bạn cùng bàn!")
        hide friend serious with dissolve

    ## Chuyển cảnh sang 17h00 chiều
    scene black with dissolve
    $ phase = "afternoon"
    $ game_minutes = 0
    $ current_room = "R01"
    $ init_afternoon_supplies()
    $ hud_visible = True
    show screen survival_hud
    $ play_bgm_safe("xmas_duty")

    scene cg stem_zoom with dissolve
    "17:00 — Cả ngôi trường đã vắng lặng không một bóng người. Ánh hoàng hôn cam vàng rọi qua hành lang dẫn lên Dãy Phòng Bộ Môn."
    "Bạn đẩy cửa bước vào Phòng STEM — nơi ngổn ngang bàn ghế và thùng đồ nghề."

    sys "HƯỚNG DẪN NHANH:"
    sys "• Phím tắt thoại: [[Z] hoặc Click để đọc tiếp | [[Tab] tua nhanh | [[C] xem lịch sử thoại | [[Esc] Mở menu"
    sys "• Stress Meter là độ stress của bạn, hãy cố giữ nó dưới 100%%"
    sys "• Hunger Meter là độ no của bạn, hãy cố giữ nó trên 0%%"
    sys "• Bạn có thể mở Túi đồ để xem vật phẩm hiện có hoặc bấm Hít thở ở thanh trên bất cứ lúc nào (mỗi lần hít thở tương ứng 5p)."
    sys "• Cố gắng hoàn thành các việc trực nhật trước 00:00!"

    jump afternoon_duty_start
