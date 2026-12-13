## Static item, subject, achievement & dialog definitions

init -2 python:
    MANDATORY_SUBJECTS = ["van", "anh", "su", "toan"]
    ELECTIVE_SUBJECTS = ["ly", "hoa", "sinh", "dia", "tin", "ktpl", "cn_cn", "cn_nn"]

    ITEM_DEFS = {
        "water": {
            "name": "Chai nước lọc",
            "desc": "Uống một ngụm: -15% Căng thẳng (không tốn giờ)",
            "time": 0,
            "stress": -15,
            "hunger": 0,
            "consumable": True,
        },
        "snack": {
            "name": "Bì snack",
            "desc": "Ăn một phần: +10% Độ no (tốn 5 phút)",
            "time": 5,
            "stress": 0,
            "hunger": 10,
            "consumable": True,
        },
        "bread": {
            "name": "Ổ bánh mì",
            "desc": "Ăn một miếng: +20% Độ no (tốn 10 phút)",
            "time": 10,
            "stress": 0,
            "hunger": 20,
            "consumable": True,
        },
        "candy": {
            "name": "Viên kẹo",
            "desc": "Ăn một viên: -5% Căng thẳng, +5% Độ no (không tốn giờ)",
            "time": 0,
            "stress": -5,
            "hunger": 5,
            "consumable": True,
        },
        "half_water": {
            "name": "Nước uống dở",
            "desc": "Uống tạm: -10% Căng thẳng (không tốn giờ)",
            "time": 0,
            "stress": -10,
            "hunger": 0,
            "consumable": True,
        },
        "tea": {
            "name": "Bình trà ấm",
            "desc": "Nhâm nhi một chén: -20% Căng thẳng, -5% Độ no (tốn 5 phút)",
            "time": 5,
            "stress": -20,
            "hunger": -5,
            "consumable": True,
        },
        "milk": {
            "name": "Hộp sữa tươi",
            "desc": "Uống nhanh: -10% Căng thẳng, +10% Độ no (không tốn giờ)",
            "time": 0,
            "stress": -10,
            "hunger": 10,
            "consumable": True,
        },
        "spoiled_milk": {
            "name": "Hộp sữa ôi thiu",
            "desc": "Sữa đã quá hạn, uống vào dễ đau bụng: -30% Độ no, +15% Căng thẳng",
            "time": 0,
            "stress": 15,
            "hunger": -30,
            "consumable": True,
        },
        "mushroom": {
            "name": "Nấm lạ phát sáng",
            "desc": "Hên xui khó lường: -50% đến +50% Căng thẳng, -10% đến +10% Độ no",
            "time": 0,
            "stress": 0,
            "hunger": 0,
            "consumable": True,
            "random_effect": True,
        },
        "cheat_sheet": {
            "name": "Phao cứu sinh",
            "desc": "Mảnh đề cương viết tay nhỏ xíu. Dùng lúc giải lời nguyền để bỏ 2 đáp án sai và xem gợi ý.",
            "time": 0,
            "stress": 0,
            "hunger": 0,
            "consumable": False,
            "show_in_inventory": True,
        },
        "h2so4": {
            "name": "Lọ hóa chất mất nhãn",
            "desc": "Chất lỏng không màu, sánh như dầu và nặng hơn nước. Vài giọt rò rỉ làm mặt gỗ sủi bọt, cháy đen.",
            "time": 0,
            "stress": 100,
            "hunger": -100,
            "consumable": True,
            "ending": "h2so4",
        },
        "gingerbread": {
            "name": "Bánh quy gừng Noel",
            "desc": "Thơm mùi quế ấm: -15% Căng thẳng, +15% Độ no (không tốn giờ).",
            "time": 0,
            "stress": -15,
            "hunger": 15,
            "consumable": True,
        },
        "coffee_candy": {
            "name": "Kẹo cà phê đắng",
            "desc": "Tỉnh táo tức thì: -20% Căng thẳng, +10% Độ no (không tốn giờ).",
            "time": 0,
            "stress": -20,
            "hunger": 10,
            "consumable": True,
        },
        "earplugs": {
            "name": "Tai nghe chống ồn",
            "desc": "Đeo ngay (-30% Căng thẳng), hoặc giữ trong balo để tự động giảm 50% hoảng loạn khi chạm mặt bóng ma.",
            "time": 0,
            "stress": -30,
            "hunger": 0,
            "consumable": True,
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
            "Thoát khỏi trường trước giờ thi khi đã giải cả 4 môn bắt buộc lẫn phần lớn môn phụ.",
            "Đạt Kết cục Xuất sắc (4 môn chính + ít nhất 4 môn phụ, thoát trước 06:45).",
        ),
        "survival_end": (
            "Học sinh khá",
            "Mở được cổng trước bình minh nhờ 4 mật mã chính, dù vẫn còn vài cánh cửa chưa kịp giải.",
            "Đạt Kết cục Sống sót (4 môn chính, thoát trước 06:45).",
        ),
        "bad_end": (
            "Học sinh lưu ban",
            "Nán lại quá mốc 06:45 sáng khi cổng trường đã khép chặt...",
            "Đạt Kết cục Mắc kẹt (không thoát kịp trước 06:45).",
        ),
        "stress_end": (
            "Quá tải tinh thần",
            "Để nỗi sợ và áp lực chất chồng đến giới hạn cuối cùng.",
            "Đạt Kết cục Suy sụp (Căng thẳng chạm 100%).",
        ),
        "hunger_end": (
            "Kiệt sức giữa đêm",
            "Bôn ba suốt đêm mà quên lót dạ cho cái bụng đang cồn cào.",
            "Đạt Kết cục Đói lả (Độ no tụt về 0%).",
        ),
        "hidden_end": (
            "Vòng lặp đêm Giáng sinh",
            "Mặt sao sạch bụi trên đỉnh cây thông, 3 kỷ vật bỏ quên và tâm trí bất ổn có thể mở ra một ngã rẽ khác...",
            "Đạt Kết cục Ẩn - quay lưng với lối thoát để trở thành người gác đêm mới.",
        ),
        "h2so4_end": (
            "Đừng dại với hóa chất lạ",
            "Trong phòng Hóa có một lọ dung dịch sánh như dầu không dán nhãn... Tuyệt đối đừng thử xem nó có vị gì.",
            "Đạt Kết cục H2SO4 (uống nhầm axit không nhãn trong Phòng thí nghiệm Hóa).",
        ),
        "scholar": (
            "Bác học tương lai",
            "Không bỏ sót bất kỳ lời nguyền môn học nào trong toàn bộ ngôi trường.",
            "Giải thành công toàn bộ 12/12 lời nguyền môn học.",
        ),
        "speedrunner": (
            "Về đích thần tốc",
            "Thoát ra giữa đêm khuya vắng lặng trước 02:00 sáng.",
            "Thoát khỏi trường trước 02:00 sáng.",
        ),
        "pipe_virtuoso": (
            "Nhạc công đường ống",
            "Chơi trọn cả 3 bản nhạc mẫu trên Đàn ống nhựa phòng STEM.",
            "Hoàn thành 3 bản nhạc mẫu trên Đàn ống nhựa (Jingle Bells, Rickroll PVC, Coffin Dance).",
        ),
        "steel_nerves": (
            "Thần kinh thép",
            "Giữ nhịp thở vững vàng vượt qua bóng tối hành lang Dãy B.",
            "Vượt qua thử thách Nín Thở Vượt Bóng Tối tại Cầu thang Dãy B (PB3).",
        ),
        "campus_tinkerer": (
            "Cao thủ sân trường",
            "Chinh phục đủ 4 thử thách khắp Dãy A, Dãy B, Dãy C và Sân trường.",
            "Hoàn thành đủ 4 minigame mới tại R37, PT4, PC3 và PB3.",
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
