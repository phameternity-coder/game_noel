## Static item, subject, achievement & dialog definitions

init -2 python:
    MANDATORY_SUBJECTS = ["van", "anh", "su", "toan"]
    ELECTIVE_SUBJECTS = ["ly", "hoa", "sinh", "dia", "tin", "ktpl", "cn_cn", "cn_nn"]

    ITEM_DEFS = {
        "water": {
            "name": "Chai nước lọc",
            "desc": "Uống 1 ngụm: -15% Stress (0 phút)",
            "time": 0,
            "stress": -15,
            "hunger": 0,
            "consumable": True,
        },
        "snack": {
            "name": "Bì snack",
            "desc": "Ăn 1 phần: +10% Hunger (5 phút)",
            "time": 5,
            "stress": 0,
            "hunger": 10,
            "consumable": True,
        },
        "bread": {
            "name": "Ổ bánh mì",
            "desc": "Ăn 1 miếng: +20% Hunger (10 phút)",
            "time": 10,
            "stress": 0,
            "hunger": 20,
            "consumable": True,
        },
        "candy": {
            "name": "Viên kẹo",
            "desc": "Ăn 1 viên: -5% Stress, +5% Hunger (0 phút)",
            "time": 0,
            "stress": -5,
            "hunger": 5,
            "consumable": True,
        },
        "half_water": {
            "name": "Nước uống dở",
            "desc": "Uống tạm: -10% Stress (0 phút)",
            "time": 0,
            "stress": -10,
            "hunger": 0,
            "consumable": True,
        },
        "tea": {
            "name": "Bình trà ấm",
            "desc": "Nhâm nhi 1 chén: -20% Stress, -5% Hunger (5 phút)",
            "time": 5,
            "stress": -20,
            "hunger": -5,
            "consumable": True,
        },
        "milk": {
            "name": "Hộp sữa tươi",
            "desc": "Uống nhanh: -10% Stress, +10% Hunger (0 phút)",
            "time": 0,
            "stress": -10,
            "hunger": 10,
            "consumable": True,
        },
        "spoiled_milk": {
            "name": "Hộp sữa ôi thiu",
            "desc": "Sữa hết hạn uống vào bị đau bụng: -30% Hunger, +15% Stress (0 phút)",
            "time": 0,
            "stress": 15,
            "hunger": -30,
            "consumable": True,
        },
        "mushroom": {
            "name": "Nấm lạ phát sáng",
            "desc": "Hên xui cực mạnh: -50%..+50% Stress, -10%..+10% Hunger (0 phút)",
            "time": 0,
            "stress": 0,
            "hunger": 0,
            "consumable": True,
            "random_effect": True,
        },
        "cheat_sheet": {
            "name": "Phao cứu sinh / Đề cương sót",
            "desc": "Tài liệu ôn tập viết tay nhỏ xíu. Dùng trong lúc giải lời nguyền môn học để loại 2 đáp án sai và xem gợi ý.",
            "time": 0,
            "stress": 0,
            "hunger": 0,
            "consumable": False,
            "show_in_inventory": True,
        },
        "h2so4": {
            "name": "Lọ hóa chất mất nhãn",
            "desc": "Dung dịch lạ không màu, sánh như dầu và nặng hơn nước. Vài giọt rò rỉ ra ngoài đã làm mặt gỗ bên dưới sủi bọt và cháy đen thành than.",
            "time": 0,
            "stress": 100,
            "hunger": -100,
            "consumable": True,
            "ending": "h2so4",
        },
    }

    HIDDEN_ITEM_LABELS = {
        "key_id_card": "Thẻ học sinh bị gạch tên",
        "key_exam_5": "Bài kiểm tra 5 điểm",
        "key_sedative": "Lọ thuốc an thần cũ",
    }

    ACHIEVEMENTS = {
        "true_end": (
            "Học sinh xuất sắc",
            "Thoát khỏi trường trước giờ thi, sau khi đã chinh phục cả những môn bắt buộc lẫn phần lớn các môn khác.",
            "Đạt True Ending (4 môn chính + ít nhất 4 môn phụ, thoát trước 06:45).",
        ),
        "survival_end": (
            "Học sinh khá",
            "Chỉ cần giải được 4 mật mã để mở cổng trước bình minh — dù vẫn còn vài môn bạn đành bỏ ngỏ.",
            "Đạt Survival Ending (4 môn chính, thoát trước 06:45).",
        ),
        "bad_end": (
            "Học sinh lưu ban",
            "Chần chừ quá mốc 06:45 sáng khi vẫn còn mắc kẹt trong trường...",
            "Đạt Bad Ending (không thoát kịp trước 06:45).",
        ),
        "stress_end": (
            "Thư giãn nào",
            "Căng thẳng dồn nén đến mức không thể chịu nổi thêm nữa.",
            "Đạt Stress Ending (Stress đạt 100%).",
        ),
        "hunger_end": (
            "Đói quá",
            "Chạy đua suốt đêm mà quên lót dạ cho cái bụng đang cồn cào.",
            "Đạt Hunger Ending (Hunger tụt về 0%).",
        ),
        "hidden_end": (
            "Vòng lặp đêm Giáng sinh",
            "Chiếc gương bụi trên đỉnh cây thông, 3 kỷ vật bị bỏ quên và tâm trí bất ổn có thể mở ra một ngã rẽ khác ngay trước cánh cổng...",
            "Mở khóa và hoàn thành Hidden Ending — quay lưng với lối thoát để trở thành người gác đêm mới.",
        ),
        "h2so4_end": (
            "Đừng nhờn với hoá chất mất nhãn",
            "Trong phòng thí nghiệm Hóa có một lọ chất lỏng không màu, sánh như dầu... Đừng dại mà thử xem nó có vị gì.",
            "Đạt H2SO4 Ending (uống nhầm lọ H2SO4 mất nhãn trong Phòng thí nghiệm Hóa).",
        ),
        "scholar": (
            "Bác học tương lai",
            "Không để sót bất kỳ lời nguyền môn học nào trong toàn bộ ngôi trường.",
            "Phá giải thành công toàn bộ 12/12 lời nguyền môn học.",
        ),
        "speedrunner": (
            "Speedrunner",
            "Thoát ra giữa đêm khuya vắng lặng trước 02:00 sáng.",
            "Thoát khỏi trường trước 02:00 sáng.",
        ),
    }

    CHEAT_SHEET_DIALOG_LINES = [
        "Đây là phao cứu sinh quý giá của mình... Phải giữ kỹ để dùng lúc giải lời nguyền môn học, không thể dùng bừa lúc này được!",
        "Mình liếc nhanh qua tờ đề cương viết tay... Chữ nhỏ li ti nhưng đủ để cứu nguy khi gặp câu hỏi khó trong phòng bị nguyền.",
        "Gấp gọn tờ phao cứu sinh lại thôi. Chỉ khi chạm vào đề cương bị nguyền rủa thì nó mới phát huy tác dụng.",
    ]

    BREATHE_DIALOG_LINES = [
        "Hít thật sâu... thở ra chậm rãi... Đầu óc dịu lại một chút nhưng đồng hồ đã trôi qua 10 phút rồi.",
        "Cố bình tĩnh nào... Hít một hơi thật dài giữa hành lang lạnh buốt, mất 10 phút mới lấy lại nhịp thở.",
        "Hít vào... thở ra... Đứng trấn tĩnh lại mất hẳn 10 phút, mà cảm giác căng thẳng chỉ đỡ đi đôi chút.",
    ]
