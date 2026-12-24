## Phần 4: 7 Kết cục (True, Survival, Bad, Stress, Hunger, Hidden + Epilogue, H2SO4)

screen ending_summary_screen(end_title, end_subtitle, end_color):
    modal True
    zorder 120
    $ _is_good_end = end_color in ("#4ade80", "#38bdf8")

    add Solid("#04070ee6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style ("hud_panel" if _is_good_end else "hud_panel_horror")
        background ui_panel_bg("morning" if _is_good_end else "horror", ui_effective_reduce_motion(persistent.reduce_motion))
        xalign 0.5
        yalign 0.5
        xsize 1020
        padding (46, 38)

        vbox:
            spacing 16
            xalign 0.5

            $ _stamp_bg = "gui/custom/stamp_seal_green.png" if end_color == "#4ade80" else ("gui/custom/stamp_seal_gold.png" if end_color == "#38bdf8" else "gui/custom/stamp_seal_red.png")
            $ _stamp_txt = __("XUẤT SẮC") if end_color == "#4ade80" else (__("HOÀN THÀNH") if end_color == "#38bdf8" else __("LƯU HỒ SƠ"))
            hbox:
                spacing 18
                xalign 0.5
                add ui_chalk_rule(not _is_good_end, persistent.reduce_motion) xsize 220 ysize 8 yalign 0.5
                frame:
                    background Frame(_stamp_bg, Borders(10, 8, 10, 8))
                    padding (18, 6)
                    yalign 0.5
                    text _stamp_txt font FONT_MONO_BOLD size 16 kerning 1 color end_color substitute False
                add ui_chalk_rule(not _is_good_end, persistent.reduce_motion) xsize 220 ysize 8 yalign 0.5

            text end_title font FONT_DISPLAY_FALLBACK size 46 color end_color xalign 0.5 substitute False
            text end_subtitle font FONT_HAND_FALLBACK size 31 color "#e6e1d6" xalign 0.5 text_align 0.5 substitute False

            grid 2 2:
                spacing 14
                xalign 0.5

                frame:
                    style "hud_card"
                    xsize 450
                    padding (24, 18)
                    vbox:
                        spacing 5
                        text _("THỜI GIAN KẾT THÚC") font FONT_MONO_BOLD size 16 kerning 1 color "#a8b2bd"
                        text format_game_time() font FONT_MONO_BOLD size 26 color "#f2c96b" substitute False

                frame:
                    style "hud_card"
                    xsize 450
                    padding (24, 18)
                    vbox:
                        spacing 5
                        text _("CHỈ SỐ CUỐI CÙNG") font FONT_MONO_BOLD size 16 kerning 1 color "#a8b2bd"
                        text "{}: {}%  ·  {}: {}%".format(__("Căng thẳng"), stress, __("Độ no"), hunger) font FONT_MONO_BOLD size 20 color "#93c5fd" substitute False

                frame:
                    style "hud_card"
                    xsize 450
                    padding (24, 18)
                    vbox:
                        spacing 5
                        text _("LỜI NGUYỀN ĐÃ GIẢI") font FONT_MONO_BOLD size 16 kerning 1 color "#a8b2bd"
                        text "{}/4 {}  ·  {}/8 {}".format(count_mandatory_solved(), __("môn chính"), count_electives_solved(), __("môn phụ")) font FONT_MONO_BOLD size 20 color "#86efac" substitute False

                frame:
                    style "hud_card"
                    xsize 450
                    padding (24, 18)
                    vbox:
                        spacing 5
                        text _("VẬT PHẨM & THÀNH TỰU") font FONT_MONO_BOLD size 16 kerning 1 color "#a8b2bd"
                        text "{} {}/3  ·  {} {}/{}".format(__("Kỷ vật"), len(found_hidden_items), __("Thành tựu"), len(persistent.achievements), len(ACHIEVEMENTS)) font FONT_MONO_BOLD size 19 color "#f7f4ee" substitute False

            $ _end_hint = ee_ending_hint(end_title, persistent.achievements, cleaned_star, len(found_hidden_items), count_mandatory_solved(), count_electives_solved())
            if _end_hint:
                text _end_hint font FONT_HAND_FALLBACK size 21 color "#cbd5e1" text_align 0.5 xalign 0.5 substitute False

            null height 4

            hbox:
                spacing 18
                xalign 0.5
                if end_title == "HIDDEN ENDING":
                    textbutton (_("Đã gửi Giveaway") if giveaway_submitted else _("Nhận quà Giveaway")):
                        action Show("giveaway_form_screen")
                        xsize 360
                        ysize 68
                        idle_background Frame("gui/custom/btn_choice_folded_hover.png", Borders(14, 10, 14, 10))
                        hover_background Frame("gui/custom/btn_choice_folded_idle.png", Borders(14, 10, 14, 10))
                        hover_sound "audio/sfx/hover.ogg"
                        activate_sound "audio/sfx/click.ogg"
                        text_font FONT_HAND_FALLBACK
                        text_size 29
                        text_color ("#86efac" if giveaway_submitted else "#ffe49e")
                        text_hover_color "#ffffff"
                        text_xalign 0.5
                        text_yalign 0.5

                textbutton _("Quay về Menu Chính"):
                    action Return()
                    xsize 360
                    ysize 68
                    idle_background Frame("gui/custom/btn_sharp_hover.png", Borders(14, 10, 14, 10))
                    hover_background Frame("gui/custom/btn_sharp_idle.png", Borders(14, 10, 14, 10))
                    hover_sound "audio/sfx/hover.ogg"
                    activate_sound "audio/sfx/click.ogg"
                    text_font FONT_HAND_FALLBACK
                    text_size 29
                    text_color "#ffe49e"
                    text_hover_color "#ffffff"
                    text_xalign 0.5
                    text_yalign 0.5


label ending_true:
    $ hud_visible = False
    hide screen survival_hud
    $ play_bgm_safe("birdchirping_noise")
    $ unlock_achievement("true_end")
    $ check_mystery_companion_achievement()
    if game_minutes < 540:
        $ unlock_achievement("speedrunner")

    scene cg gate_dawn with dissolve
    "Bạn bấm đúng mật mã 2-5-1-2. Cánh cổng sắt trường Quốc Học bật mở!"
    "Chỉ trong chớp mắt, màn sương đêm tan biến, ánh bình minh rực rỡ ùa vào cùng tiếng nói cười của học sinh đến trường."

    scene cg classroom_morning with dissolve
    "Bạn chạy vội vào phòng thi cuối kỳ I. Khi lật tờ đề thi lên, bạn sững người - từng câu hỏi trong đề giống hệt những lời nguyền bạn vừa phá giải suốt đêm qua!"
    "Một thời gian sau, bảng điểm được công bố với kết quả rực rỡ. Bạn mỉm cười mãn nguyện, tự nhủ từ nay sẽ không bao giờ lười biếng trước kỳ thi nữa."
    "Chỉ là mỗi lần ngước lên ô cửa Phòng STEM tầng trên, bạn vẫn có cảm giác trên ấy còn ai đó chưa kịp tan học."
    $ unlock_lore_note("n17_dawn")
    call play_credits("true") from _call_play_credits

    $ _end_sub = __("Học sinh xuất sắc - Vượt qua cả lời nguyền lẫn kỳ thi!")
    call screen ending_summary_screen("TRUE ENDING", _end_sub, "#4ade80")
    $ renpy.full_restart()


label ending_survival:
    $ hud_visible = False
    hide screen survival_hud
    $ play_bgm_safe("birdchirping_noise")
    $ unlock_achievement("survival_end")
    $ check_mystery_companion_achievement()
    if game_minutes < 540:
        $ unlock_achievement("speedrunner")

    scene cg gate_dawn with dissolve
    "Bạn nhập mã 2-5-1-2 và lao qua cổng trường ngay trước giờ thi."

    scene cg classroom_morning with dissolve
    "Vào phòng thi, 4 môn chính bạn làm trôi chảy nhờ những lời nguyền đã phá giải trong đêm. Nhưng ở những môn lựa chọn chưa kịp giải, bạn đành cắn bút suy đoán."
    "Khi có điểm, ai cũng ngạc nhiên vì mấy môn chính cao chót vót còn mấy môn kia lại lè tè. Chỉ mình bạn ngước nhìn bầu trời Giáng sinh, khẽ mỉm cười vì vẫn còn sống sót trở về."
    $ unlock_lore_note("n17_dawn")

    $ _end_sub = __("Sống sót trở về kịp giờ thi, nhưng vẫn còn vài môn phụ bỏ ngỏ.")
    call screen ending_summary_screen("SURVIVAL ENDING", _end_sub, "#38bdf8")
    $ renpy.full_restart()


label ending_bad:
    $ hud_visible = False
    hide screen survival_hud
    $ stop_bgm_safe(0.5)
    $ stop_sfx_safe(0.1, channel="sfx_loop")
    $ sync_hud_stress_sfx(False)
    $ unlock_achievement("bad_end")

    if bad_end_cause in ("ghost_stress", "ghost_hunger", "ghost_bear"):
        $ play_sfx_safe("bell_midnight")
        scene black with vpunch
        if bad_end_cause == "ghost_hunger":
            mc "\"Đói lả rồi... Hai chân không nhấc nổi thêm bước nào nữa...\""
            "Cơn kiệt sức khiến bạn khuỵu xuống ngay giữa hành lang lạnh buốt. Chưa kịp gượng dậy, một bàn tay lạnh ngắt đã đặt lên vai bạn từ phía sau..."
            ai_do "Không chạy nổi nữa à? Kẻ gục ngã sẽ phải ở lại đây... {shk}CÙNG TÔI... MÃI MÃI.{/shk}"
        else:
            mc "\"Đầu mình... nổ tung mất... Không thể thở nổi nữa rồi...\""
            "Nhịp tim dồn dập đến nghẹt thở khiến bạn gục xuống ngay trước mặt bóng người ấy. Bóng tối lập tức nuốt chửng mọi thứ..."
            ai_do "Nghe rõ nhịp tim của cậu rồi... Kẻ bị bắt sẽ phải ở lại đây... {shk}CÙNG TÔI... MÃI MÃI.{/shk}"
        "Sau đêm Giáng sinh năm ấy, ngôi trường Quốc Học lại có thêm một lời đồn về học sinh mất tích."
        $ _end_sub = __("Bị \"Ai đó\" bắt lại giữa đêm - kiệt quệ và không thể thoát ra.")
    else:
        $ play_sfx_safe("school_bell")
        $ current_room = "PGATE"
        scene expression get_room_bg("PGATE") with vpunch
        "06:45 - Tiếng chuông trường réo lên. Bạn hốt hoảng chạy thục mạng ra phía Cổng Chính, nhưng cánh cổng sắt đã khóa chặt từ lúc nào..."
        show ghost jumpscare at center with vpunch
        "Bất thình lình, một bàn tay lạnh ngắt, nhơm nhớp nước đặt lên vai bạn từ phía sau..."
        ai_do "Cậu giải bài chậm quá... Kẻ thất bại sẽ phải ở lại đây học phụ đạo... {shk}CÙNG TÔI... MÃI MÃI.{/shk}"
        "Sau đêm Giáng sinh năm ấy, ngôi trường Quốc Học lại có thêm một lời đồn về học sinh mất tích."
        hide ghost jumpscare with dissolve
        $ _end_sub = __("Không thoát kịp trước 06:45 - bị bắt lại ngay trước Cổng Chính.")

    $ play_sfx_safe("scream_noise_high")
    call screen ending_summary_screen("BAD ENDING", _end_sub, "#ef4444")
    $ renpy.full_restart()


label ending_stress:
    $ hud_visible = False
    hide screen survival_hud
    $ stop_bgm_safe(0.5)
    $ stop_sfx_safe(0.1, channel="sfx_loop")
    $ sync_hud_stress_sfx(False)
    $ play_sfx_safe("scream_noise_high")
    $ unlock_achievement("stress_end")

    python:
        import random
        _stress_quotes = [
            "\"Đầu mình... như muốn nổ tung rồi... Không thể đọc nổi chữ nào nữa...\"",
            "\"Áp lực quá... Giá như mình đã ôn bài sớm hơn...\"",
            "\"Tiếng bước chân ngay trong đầu mình... Dừng lại đi...\"",
        ]
        _quote = random.choice(_stress_quotes)

    scene black with vpunch
    mc "[_quote]"
    "Nhịp tim dồn dập đến nghẹt thở. Màn hình trước mắt nhiễu loạn rồi tối sầm lại - bạn gục ngã vì căng thẳng tột độ (Căng thẳng đạt 100%%)."
    $ _sys_tip = __("Mẹo: Hãy uống nước, bình trà, ăn kẹo hoặc bấm Hít thở ở góc phải để hạ Căng thẳng kịp lúc!")
    sys "[_sys_tip]"

    $ _end_sub = __("Căng thẳng chạm mức 100% - Quá tải tinh thần giữa đêm thi.")
    call screen ending_summary_screen("STRESS ENDING", _end_sub, "#f97316")
    $ renpy.full_restart()


label ending_hunger:
    $ hud_visible = False
    hide screen survival_hud
    $ stop_bgm_safe(0.5)
    $ stop_sfx_safe(0.1, channel="sfx_loop")
    $ sync_hud_stress_sfx(False)
    $ unlock_achievement("hunger_end")

    python:
        import random
        _hunger_quotes = [
            "\"Đói lả rồi... Chân không bước nổi thêm một bước nào nữa...\"",
            "\"Chóng mặt quá... Giá mà lúc nãy ăn hết ổ bánh mì trong cặp...\"",
            "\"Mọi thứ trước mắt nhòe đi... Lạnh quá...\"",
        ]
        _quote = random.choice(_hunger_quotes)

    scene black with dissolve
    mc "[_quote]"
    "Cơn đói kéo dài rút cạn chút sức lực cuối cùng. Bạn ngã quỵ xuống nền gạch lạnh buốt và chìm vào màn đêm (Độ no tụt về 0%%)."
    $ _sys_tip = __("Mẹo: Mở Balo ăn bánh mì, snack, kẹo hoặc tìm sữa trong các lớp học để giữ Độ no!")
    sys "[_sys_tip]"

    $ _end_sub = __("Độ no tụt về 0% - Kiệt sức vì đói giữa đêm Giáng sinh.")
    call screen ending_summary_screen("HUNGER ENDING", _end_sub, "#eab308")
    $ renpy.full_restart()


label ending_hidden:
    $ hud_visible = False
    hide screen survival_hud
    $ unlock_achievement("hidden_end")
    $ current_room = "R57"
    $ stem_view = "R57_2"

    scene expression get_room_bg("R57_2") with dissolve
    show ghost crying at center with dissolve
    "Đẩy cửa bước vào phòng STEM, ở góc tối dưới gốc cây thông, \"Ai đó\" đang thu mình run rẩy ôm chặt xấp đề cương."
    ai_do "...Hức... Chưa xong... Nếu không giải hết, tên mình sẽ mất luôn mất... Mình chỉ muốn gắn xong cây thông thôi mà..."
    mc "Đủ rồi... Không ai gạch tên cậu nữa đâu. Cậu làm tốt lắm rồi. Nghỉ đi, phần còn lại... để tôi trông cho."

    $ ai_do_name = "???"
    show ghost smile at center with dissolve
    ai_do "Cảm ơn cậu... Cuối cùng cũng có người nhìn thấy mình."
    "Bóng ma sững sờ ngước lên. Cơ thể \"Ai đó\" dần tan biến thành những hạt tuyết lấp lánh, cuốn bay ra ngoài cửa sổ đón ánh bình minh."
    hide ghost with dissolve

    "Căn phòng sáng bừng lên trong vài giây rồi dần chìm vào bóng tối tĩnh mịch. Bạn ngồi xuống chiếc ghế trống dưới gốc cây thông, khóe miệng khẽ cong lên đầy mãn nguyện..."
    mc "Từ nay... đến lượt mình trông coi ngôi trường này rồi."

    ## Epilogue - Nhiều năm sau
    scene black with dissolve
    $ phase = "morning"
    $ epilogue_calm_text = True
    $ play_bgm_safe("school_noise1")
    sys "Giáng Sinh năm {redacted}20##{/redacted}..."

    scene cg PB3_morning with dissolve
    show teacher angry at epilogue_left with dissolve
    show new_student sad at epilogue_right with dissolve
    gv "Này trò kia! Cậu lại ngủ gật trong giờ của tôi lần thứ 7749 rồi đấy hả?!"
    hs_moi "Dạ em xin lỗi thầy... tối qua em thức khuya ôn bài nên lỡ thiếp đi..."
    show teacher cross at epilogue_left with dissolve
    gv "Lần nào cũng lấy lý do đó! Chiều nay cậu ở lại trực nhật và trang trí cây thông Noel ở phòng STEM cho tôi!"
    "Quay lưng đi rồi, thầy chợt dừng lại nửa nhịp, tay vô thức chạm vào cây bút chì cũ cài trên túi áo."
    hide teacher with dissolve
    hide new_student with dissolve

    $ phase = "afternoon"
    $ play_bgm_safe("aternoon")
    scene expression get_room_bg("PT10") with dissolve
    show new_student look at center with dissolve
    "Buổi chiều muộn trước lối lên dãy phòng STEM, ánh hoàng hôn phủ vàng cả sân trường vắng lặng."
    hs_moi "Haizz... nhìn đống việc trực nhật này ngán ngẫm thật sự..."
    show new_student vuon_vai at center with dissolve
    "Cậu học sinh mới vươn vai một cái thật dài."
    hs_moi "Thôi, bắt đầu dọn dẹp nhanh cho xong. Xong sớm nghỉ sớm!"
    "Phía trên dãy phòng STEM khép hờ trong bóng tối, một bóng người quen thuộc khẽ nở nụ cười đáng sợ..."
    $ unlock_lore_note("n18_watch")
    call play_credits("hidden") from _call_play_credits_1

    $ giveaway_prepare_run()
    call screen giveaway_form_screen
    $ _end_sub = __("Vòng lặp đêm Giáng sinh - Bạn đã trở thành người gác đêm mới.")
    call screen ending_summary_screen("HIDDEN ENDING", _end_sub, "#e63946")
    $ renpy.full_restart()


label ending_h2so4:
    $ hud_visible = False
    hide screen survival_hud
    $ stop_bgm_safe(0.5)
    $ stop_sfx_safe(0.1, channel="sfx_loop")
    $ sync_hud_stress_sfx(False)
    $ play_sfx_safe("scream")
    $ unlock_achievement("h2so4_end")

    scene expression get_room_bg(current_room) with vpunch
    "Bạn mở nắp lọ hóa chất mất nhãn và uống thử một ngụm... Ngay lập tức, cổ họng và thực quản như bị lửa thiêu đốt dữ dội!"
    "Chất lỏng sánh nặng đó là axit sunfuric (H2SO4) đậm đặc! Bạn ngã quỵ xuống sàn, không thể thở nổi khi màn đêm nuốt chửng mọi thứ..."
    $ _sys_tip = __("Mẹo: Đừng bao giờ đụng hay nếm thử hóa chất không nhãn mác trong phòng thí nghiệm!")
    sys "[_sys_tip]"

    $ _end_sub = __("Đừng dại với hóa chất mất nhãn - Ngộ độc axit sunfuric đậm đặc.")
    call screen ending_summary_screen("H2SO4 ENDING", _end_sub, "#ef4444")
    $ renpy.full_restart()
