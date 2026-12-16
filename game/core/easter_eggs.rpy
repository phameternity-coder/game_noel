## ============================================================================
## EASTER EGGS & UNCANNY MICRO-DETAILS (OMORI x BLACK SPACE)
## ============================================================================
## Pure, deterministic helpers - safe both in live Ren'Py and unit tests.

init -1 python:

    def _ee_t(s):
        return __(s) if "__" in globals() else s

    def ee_main_menu_profile(achievements):
        ach = set(achievements or ())
        if "hidden_end" in ach:
            if len(ach) >= 9:
                return {
                    "tag": _ee_t("FILE 25.12 // HỒ SƠ KHÉP LẠI"),
                    "color": "#ff6b78",
                    "marginalia": _ee_t("Bàn tay không còn gõ cửa nữa. Toàn bộ 9 dấu mốc đã nằm gọn trong vở."),
                    "red_accent": True,
                }
            return {
                "tag": _ee_t("FILE 25.12 // NGƯỜI GÁC ĐÊM MỚI"),
                "color": "#ff6b78",
                "marginalia": _ee_t("Bạn đã chạm tay vào chân tướng - nhưng bóng đêm vẫn giữ riêng vài mảnh."),
                "red_accent": True,
            }
        if "true_end" in ach:
            return {
                "tag": _ee_t("FILE 25.12 // BÌNH MINH QUỐC HỌC"),
                "color": "#86efac",
                "marginalia": _ee_t("Cổng trường đã mở lúc hừng đông. Vẫn còn một ngôi sao bám bụi ở phòng STEM."),
                "red_accent": False,
            }
        if "h2so4_end" in ach:
            return {
                "tag": _ee_t("FILE 24.12 // PHÒNG THÍ NGHIỆM KHÓA KÍN"),
                "color": "#c4b5fd",
                "marginalia": _ee_t("Mùi axit nhạt dần sau cánh cửa phòng Hóa. Chẳng có chiếc chìa khóa nào trong lọ thủy tinh."),
                "red_accent": False,
            }
        if any(k in ach for k in ("bad_end", "stress_end", "hunger_end")):
            return {
                "tag": _ee_t("FILE 24.12 // TRỰC NHẬT CHƯA XONG"),
                "color": "#fca5a5",
                "marginalia": _ee_t("25/12 - Đừng đi một mình khi đồng hồ điểm quá nửa đêm."),
                "red_accent": False,
            }
        if "survival_end" in ach:
            return {
                "tag": _ee_t("FILE 25.12 // TRỐN KHỎI DÃY PHÒNG"),
                "color": "#fcd34d",
                "marginalia": _ee_t("Bạn thoát ra ngoài kịp lúc, nhưng lời giải của cổng 2512 vẫn chưa đủ nét."),
                "red_accent": False,
            }
        return {
            "tag": _ee_t("FILE 24.12 // THPT QUỐC HỌC QUY NHƠN"),
            "color": "#f2c96b",
            "marginalia": "",
            "red_accent": False,
        }

    def ee_ending_hint(ending_title, achievements, cleaned_star, hidden_count, mandatory_solved, elective_solved):
        ach = set(achievements or ())
        if ending_title == "HIDDEN ENDING":
            if "speedrunner" not in ach:
                return _ee_t("Ghi chú: Thử mở cổng trước 02:00 ở một lượt khác để chạm mốc tốc độ.")
            return _ee_t("Tất cả những mảnh rời đã khớp lại. Đèn phòng STEM tắt hẳn trước bình minh.")
        if ending_title == "TRUE ENDING":
            if "hidden_end" not in ach:
                if not cleaned_star:
                    return _ee_t("Gợi ý lề vở: Phía trên ngọn cây thông phòng STEM vẫn còn lớp bụi chưa được lau sạch.")
                if hidden_count < 3:
                    return _ee_t("Gợi ý lề vở: Khi ngôi sao đã sạch, vẫn còn những kỷ vật lặng lẽ nằm ở góc khuất trước bình minh.")
                return _ee_t("Gợi ý lề vở: Mọi mảnh ghép đều đã đủ - chỉ thiếu chút căng thẳng để cổng sự thật chịu hé mở.")
            return _ee_t("Lối về Quốc Học đã sáng. Cảm ơn bạn vì một đêm trực nhật không bỏ cuộc.")
        if ending_title == "SURVIVAL ENDING":
            if mandatory_solved >= 4 and elective_solved < 8:
                return _ee_t("Gợi ý lề vở: Cổng đã mở nhờ 4 môn chính, nhưng 8 dãy phòng phụ vẫn giữ nguyên mật ngữ.")
            return _ee_t("Gợi ý lề vở: Bạn đã thoát ra trước khi quá muộn - thử đi sâu hơn vào các phòng bị khóa ở lượt sau.")
        if ending_title == "BAD ENDING":
            return _ee_t("Gợi ý lề vở: Đồng hồ điểm 06:45 là giới hạn cuối. Hãy ưu tiên mở bản đồ và tìm 4 môn chính trước tiên.")
        if ending_title == "STRESS ENDING":
            return _ee_t("Gợi ý lề vở: Đừng quên nút Hít thở, nước suối và tránh đọc nhầm tài liệu khi tinh thần đã chạm ngưỡng 75%.")
        if ending_title == "HUNGER ENDING":
            return _ee_t("Gợi ý lề vở: Di chuyển qua nhiều dãy nhà tốn thể lực rất nhanh - hãy ghé tìm bánh kẹo ở các phòng mở.")
        if ending_title == "H2SO4 ENDING":
            return _ee_t("Gợi ý lề vở: Không phải thứ gì phát sáng trong phòng Hóa đều là vật phẩm cứu sinh.")
        return ""

    def ee_phone_carrier(phase, stress, game_minutes, cleaned_star, achievements):
        if phase != "horror":
            return (_ee_t("Quốc Học"), False)
        if game_minutes >= 810:
            return (_ee_t("06:45 // SẮP HẾT GIỜ"), True)
        if stress >= 85:
            return (_ee_t("ĐỪNG QUAY LẠI"), True)
        if cleaned_star and "hidden_end" not in set(achievements or ()):
            return (_ee_t("STEM // ĐANG GỌI..."), True)
        return (_ee_t("Không có tín hiệu"), False)

    def ee_map_room_whisper(room_id, phase, gate_unlocked, cleaned_star, hidden_items, stress):
        if phase != "horror":
            if room_id == "R57":
                return _ee_t("- Cây thông trong phòng STEM trông hơi nghiêng dưới ánh đèn. -")
            return ""
        hitems = set(hidden_items or ())
        if room_id == "R57":
            if gate_unlocked:
                return _ee_t("- 2512 · quay về gốc cây thông? -")
            if cleaned_star:
                return _ee_t("- Ngôi sao trên đỉnh đang phản chiếu một ánh nhìn khác. -")
            return _ee_t("- Dưới gốc cây thông vẫn còn dấu chân ai đó. -")
        if room_id == "R55":
            return _ee_t("- Mùi hắc nồng từ ngăn tủ Hóa - cẩn thận kẻo đụng nhầm bình thủy tinh. -")
        if room_id == "R59":
            if "key_exam_5" not in hitems:
                return _ee_t("- Tờ giấy nháp dưới gầm bàn không ghi ngày tháng. -")
            return _ee_t("- Khoảng trống dưới ngăn bàn đã trống không. -")
        if room_id == "R38":
            if "key_sedative" not in hitems:
                return _ee_t("- Ngăn tủ Phòng Bộ môn vẫn còn mùi thuốc đắng và tờ lịch gạch chéo. -")
            return _ee_t("- Ngăn tủ bật mở, gió khuya luồn qua khe cửa sổ. -")
        if room_id == "R40":
            return _ee_t("- Ấm trà nhài trong Phòng Truyền thống vẫn còn hơi ấm như vừa có người rời đi. -")
        if room_id == "R47":
            return _ee_t("- Dưới khe cửa Phòng Giáo vụ có một góc sổ điểm danh bị kẹt lại. -")
        if room_id == "PGATE":
            if gate_unlocked:
                return _ee_t("- Khóa cổng đã mở. Bóng sương ngoài sân đang chờ. -")
            return _ee_t("- Ổ khóa sắt 4 số lạnh ngắt giữa sương khuya. -")
        return ""

    def ee_about_peek_note(achievements):
        ach = set(achievements or ())
        uthreads = lore_unlocked_threads_set() if "lore_unlocked_threads_set" in globals() else set()
        if "th_empty_chair" in uthreads:
            return _ee_t("Hồ sơ 25/12 vẫn chưa khép - cánh cửa khu hành chính Dãy B vẫn đang đợi người mở.")
        if "hidden_end" in ach:
            return _ee_t("Bạn đã đọc đến tận dòng cuối cùng của đêm trực nhật 24/12.")
        if len(ach) > 0:
            return _ee_t("Ghi chú nhỏ bên lề: Đêm Giáng sinh ở Quốc Học không chỉ có một lối ra.")
        return _ee_t("Ghi chú nhỏ bên lề: Có những ngôi sao chỉ sáng lên khi bạn chịu lau sạch lớp bụi.")

    def ee_history_margin_note(achievements, phase, stress):
        ach = set(achievements or ())
        if phase == "horror" and stress >= 75:
            return _ee_t("Đừng ngoái lại xem ai vừa đứng sau hàng ghế cuối.")
        if len(ach) > 0:
            return _ee_t("25/12 - Đừng ngủ gật trong lớp nữa.")
        return _ee_t("Trang vở vẫn còn mới. Mọi lựa chọn đêm nay đều để lại dấu mực.")

    def ee_save_footer_note(phase, stress):
        if phase == "horror" and stress >= 75:
            return _ee_t("Tệp lưu lúc này có thể ghi lại cả nhịp thở gấp phía sau bạn...")
        return ""

    def ee_clock_display(base_time, phase, game_minutes, stress, reduce_motion, tick_val):
        if phase == "horror" and game_minutes >= 810 and not reduce_motion:
            t_i = int(tick_val)
            if t_i > 0 and (t_i % 9 == 0):
                return "06:45"
        return base_time

    def ee_gallery_extra_unlocked(phase, cleaned_star, hidden_items, achievements):
        ach = set(achievements or ())
        return bool({"true_end", "survival_end", "hidden_end"} & ach)

    def ee_credits_replay_mode(achievements):
        """Trả về chế độ xem lại Credit trên Main Menu ('hidden' thay thế 'true', hoặc None nếu chưa mở)."""
        ach = set(achievements or ())
        if "hidden_end" in ach:
            return "hidden"
        if "true_end" in ach:
            return "true"
        return None

    _EE_PEEK = {}

    def ee_toggle_peek(key):
        _EE_PEEK[key] = not bool(_EE_PEEK.get(key, False))

    def ee_is_peek(key):
        return bool(_EE_PEEK.get(key, False))

    def ee_reset_peek(key):
        _EE_PEEK[key] = False
