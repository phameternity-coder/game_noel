## Phần 1: Giới thiệu buổi sáng, ra về lúc trưa và chuyển cảnh 17h00 phòng STEM

label intro_morning:
    $ phase = "morning"
    $ hud_visible = False

    scene cg classroom_morning with dissolve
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

    scene black with Dissolve(1.8)
    $ renpy.pause(0.4, hard=False)

    $ stop_bgm_safe()
    scene cg classroom_morning
    show teacher angry at center
    with vpunch
    gv "Này! Trò [player_name]! Đứng dậy ngay cho tôi!"
    "Bàn giáo viên thoảng mùi trà nhài quen thuộc. Túi áo sơ mi thầy gài một cây bút chì gỗ đã gọt ngắn."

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

    gv "À... nhớ làm xong trước nửa đêm. Đừng để ngôi sao trên đỉnh cây thông bám bụi."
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
        ban "Khổ thân bạn tao quá, mai thi rồi mà còn bị phạt trực phòng STEM."
        show friend serious at center
        ban "À mà nhớ cẩn thận đấy... Trường mình từng có lời đồn về một học sinh biến mất bí ẩn nhiều năm trước á nha."
        mc "Xời, chuyện đồn nhảm thôi mà. Tao làm nhanh rồi ngủ một giấc là sáng mai thi luôn."
        ban "Ừ, giữ sức đấy. Cầm lấy mấy viên kẹo này ăn cho đỡ tụt đường huyết."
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
    "17:00 - Cả ngôi trường đã vắng lặng không một bóng người. Hoàng hôn cam vàng rọi qua dãy sân bóng chuyền dẫn lên Khu Phòng Bộ Môn."
    mc "Thôi, tranh thủ đi thẳng lên Phòng STEM dọn dẹp sớm cho xong vậy."

    $ _sys_tip0 = __("HƯỚNG DẪN NHANH:")
    $ _sys_tip1 = __("• Đọc tiếp: Bấm chuột trái (hoặc Z / Enter). Nhấn C mở lịch sử thoại, Esc mở Menu.")
    $ _sys_tip2 = __("• Giữ Căng thẳng dưới 100% và Độ no trên 0% để không gục ngã giữa đêm.")
    $ _sys_tip3 = __("• Mở Balo ở góc phải để dùng đồ ăn thức uống, hoặc bấm Hít thở khi cần bình tĩnh lại (tốn 10 phút).")
    $ _sys_tip4 = __("• Cố gắng hoàn thành mọi việc trực nhật trước 00:00!")
    sys "[_sys_tip0]"
    sys "[_sys_tip1]"
    sys "[_sys_tip2]"
    sys "[_sys_tip3]"
    sys "[_sys_tip4]"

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
    scene expression get_room_bg("R57") with dissolve
    "Bạn đẩy cửa bước vào Phòng STEM - nơi ngổn ngang bàn ghế và đồ đạc."
    "Khi mở cặp lấy khăn lau, một mẩu giấy nháp gấp nhỏ rơi ra từ mép vở - chắc bị kẹp lẫn từ bàn giáo viên sáng nay."
    $ unlock_lore_note("n01_chalk")

    jump afternoon_duty_start
