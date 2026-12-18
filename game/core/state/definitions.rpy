## Static item, subject, achievement & dialog definitions

init -2 python:
    MANDATORY_SUBJECTS = ["van", "anh", "su", "toan"]
    ELECTIVE_SUBJECTS = ["ly", "hoa", "sinh", "dia", "tin", "ktpl", "cn_cn", "cn_nn"]

    INV_MAX_SLOTS = 12

    ITEM_DEFS = {
        "water": {
            "name": "Chai nước lọc",
            "desc": "Chai nước 2 ngụm (1 ô/chai). Uống mỗi ngụm: -15% Căng thẳng (0 phút). Nhặt thêm nửa chai sẽ tự gộp vào chai đang uống dở.",
            "time": 0,
            "stress": -15,
            "hunger": 0,
            "consumable": True,
            "max_uses": 2,
        },
        "snack": {
            "name": "Bì snack",
            "desc": "Bì snack chia làm 2 phần (1 ô/bì). Mỗi lần ăn 1 phần: +10% Độ no (tốn 5 phút).",
            "time": 5,
            "stress": 0,
            "hunger": 10,
            "consumable": True,
            "max_uses": 2,
        },
        "bread": {
            "name": "Ổ bánh mì",
            "desc": "Ổ bánh mì chia làm 4 phần (1 ô/ổ). Mỗi lần ăn 1 phần: +20% Độ no (tốn 10 phút).",
            "time": 10,
            "stress": 0,
            "hunger": 20,
            "consumable": True,
            "max_uses": 4,
        },
        "candy": {
            "name": "Viên kẹo",
            "desc": "Xếp tối đa 5 viên/ô. Ăn 1 viên: -5% Căng thẳng, +5% Độ no (0 phút). Bấm Vứt đi sẽ bỏ từng viên.",
            "time": 0,
            "stress": -5,
            "hunger": 5,
            "consumable": True,
            "stack_max": 5,
        },
        "half_water": {
            "name": "Nửa chai nước",
            "desc": "Chai nước uống dở còn 1 ngụm: -15% Căng thẳng (0 phút). Tự động gộp với nửa chai đang có thành 1 chai đầy.",
            "time": 0,
            "stress": -15,
            "hunger": 0,
            "consumable": True,
            "max_uses": 2,
        },
        "tea": {
            "name": "Bình trà ấm",
            "desc": "Nhâm nhi một chén (1 ô/món): -20% Căng thẳng, -5% Độ no (tốn 5 phút).",
            "time": 5,
            "stress": -20,
            "hunger": -5,
            "consumable": True,
            "stack_max": 1,
        },
        "milk": {
            "name": "Hộp sữa tươi",
            "desc": "Uống nhanh (1 ô/hộp): -10% Căng thẳng, +10% Độ no (0 phút).",
            "time": 0,
            "stress": -10,
            "hunger": 10,
            "consumable": True,
            "stack_max": 1,
        },
        "spoiled_milk": {
            "name": "Hộp sữa ôi thiu",
            "desc": "Sữa đã quá hạn (1 ô/hộp), uống vào dễ đau bụng: -30% Độ no, +15% Căng thẳng.",
            "time": 0,
            "stress": 15,
            "hunger": -30,
            "consumable": True,
            "stack_max": 1,
        },
        "mushroom": {
            "name": "Nấm lạ phát sáng",
            "desc": "Hên xui khó lường (1 ô/cây): -50% đến +50% Căng thẳng, -10% đến +10% Độ no.",
            "time": 0,
            "stress": 0,
            "hunger": 0,
            "consumable": True,
            "random_effect": True,
            "stack_max": 1,
        },
        "cheat_sheet": {
            "name": "Phao cứu sinh",
            "desc": "Mảnh đề cương viết tay nhỏ gọn (xếp tối đa 5 phao/ô). Dùng lúc giải lời nguyền để bỏ 2 đáp án sai và xem gợi ý. Bấm Vứt đi sẽ bỏ từng tờ.",
            "desc_day": "Mảnh phao thi viết tay nhỏ gọn (xếp tối đa 5 phao/ô), giấu kỹ để gian lận khi vào phòng kiểm tra. Bấm Vứt đi sẽ bỏ từng tờ.",
            "time": 0,
            "stress": 0,
            "hunger": 0,
            "consumable": False,
            "show_in_inventory": True,
            "stack_max": 5,
        },
        "h2so4": {
            "name": "Lọ hóa chất mất nhãn",
            "desc": "Chất lỏng không màu, sánh như dầu và nặng hơn nước (1 ô/lọ). Vài giọt rò rỉ làm mặt gỗ sủi bọt, cháy đen.",
            "time": 0,
            "stress": 100,
            "hunger": -100,
            "consumable": True,
            "ending": "h2so4",
            "stack_max": 1,
        },
        "mystery_bear": {
            "name": "Gấu bông bí ẩn",
            "desc": "Chú gấu bông cũ kỹ nhặt sau dãy Phòng Thí nghiệm, trên đỉnh đầu có gắn một chiếc nút nhỏ. Có vẻ vô hại... hoặc không (1 ô/món).",
            "time": 0,
            "stress": 0,
            "hunger": 0,
            "consumable": False,
            "show_in_inventory": True,
            "stack_max": 1,
            "image": "images/items/mistery.webp",
        },
    }

    def get_item_image_path(item_id):
        idef = ITEM_DEFS.get(item_id, {})
        return idef.get("image") or "images/items/{}.png".format(item_id)

    HIDDEN_ITEM_LABELS = {
        "key_id_card": "Thẻ học sinh bị gạch tên",
        "key_exam_5": "Bài kiểm tra 5 điểm",
        "key_sedative": "Lọ thuốc an thần cũ",
    }

    ACHIEVEMENTS = {
        "true_end": (
            "Học sinh xuất sắc",
            "Ánh bình minh chỉ thực sự mỉm cười với kẻ không bỏ dở kiến thức của chính mình.",
            "Thoát trước 06:45 sau khi giải 4 môn chính và ít nhất 4 môn phụ (True Ending).",
        ),
        "survival_end": (
            "Học sinh khá",
            "Đôi khi biết đủ để mở cánh cổng sắt trước lúc trời sáng đã là may mắn rồi.",
            "Thoát trước 06:45 với đủ 4 môn chính (Survival Ending).",
        ),
        "bad_end": (
            "Học sinh lưu ban",
            "Có những tiếng chuông điểm lên khi cánh cổng trường đã khép lại từ phía bên kia...",
            "Mắc kẹt quá 06:45 sáng hoặc bị \"Ai đó\" bắt lại (Bad Ending).",
        ),
        "stress_end": (
            "Quá tải tinh thần",
            "Khi tiếng bước chân trong đầu vang to hơn cả nhịp tim của chính bạn...",
            "Để Căng thẳng chạm ngưỡng 100% (Stress Ending).",
        ),
        "hunger_end": (
            "Kiệt sức giữa đêm",
            "Đêm trường rất dài, và đôi chân rỗng tuếch chẳng thể bước mãi trong cái lạnh.",
            "Để Độ no tụt xuống 0% (Hunger Ending).",
        ),
        "hidden_end": (
            "Vòng lặp đêm Giáng sinh",
            "Một ánh sao sạch bụi, vài mảnh ký ức bị gạch tên và tiếng nấc khe khẽ bên lối thoát...",
            "Lau ngôi sao, giữ 3 kỷ vật, Stress > 65%, giải hết 12 môn rồi quay về STEM sau khi mở cổng (Hidden Ending).",
        ),
        "h2so4_end": (
            "Đừng dại với hóa chất lạ",
            "Không phải thứ chất lỏng trong suốt nào trên bàn thí nghiệm cũng dùng để giải khát.",
            "Uống nhầm lọ hóa chất không nhãn trong Phòng thí nghiệm Hóa (H2SO4 Ending).",
        ),
        "scholar": (
            "Bác học tương lai",
            "Mỗi cánh cửa bị niêm phong đều giấu một bài kiểm tra đang chờ lời giải trọn vẹn.",
            "Giải thành công toàn bộ 12/12 lời nguyền môn học.",
        ),
        "speedrunner": (
            "Về đích thần tốc",
            "Cơn gió lạnh nhất chưa kịp thổi qua sân trường thì bóng ai đó đã khuất sau cổng chính.",
            "Mở Cổng Chính và thoát khỏi trường trước 02:00 sáng.",
        ),
        "pipe_virtuoso": (
            "Nhạc công đường ống",
            "Những ống nhựa cũ trong phòng STEM dường như vẫn còn nhớ vài giai điệu Giáng sinh...",
            "Chơi hoàn chỉnh cả 3 bản nhạc mẫu trên Đàn ống nhựa (Jingle Bells, Rickroll PVC, Coffin Dance).",
        ),
        "steady_heart": (
            "Trái tim thép",
            "Giữa hành lang tối đen, chỉ một nhịp thở đều đặn mới giúp bạn lướt qua cái bóng ấy.",
            "Vượt qua một lần chạm mặt \"Ai đó\" ở minigame giữ nhịp tim với 0 lỗi.",
        ),
        "mystery_companion": (
            "Bạn đồng hành lúc nửa đêm",
            "Sau dãy phòng thí nghiệm lạnh lẽo có ai đó bỏ quên một món đồ chơi cũ... Liệu nó có chịu rời trường cùng bạn?",
            "Thoát khỏi trường (True hoặc Survival Ending) khi vẫn giữ Gấu bông bí ẩn trong túi đồ.",
        ),
    }

    def get_cheat_sheet_desc(cur_phase=None):
        """Trước 00:00 chỉ mô tả phao dùng để gian lận thi; từ 00:00 trở đi hiện mô tả giải lời nguyền."""
        if cur_phase is None:
            cur_phase = globals().get("phase", "morning")
        idef = ITEM_DEFS["cheat_sheet"]
        return idef["desc"] if cur_phase == "horror" else idef.get("desc_day", idef["desc"])

    CHEAT_SHEET_DAY_DIALOG_LINES = [
        "Đây là phao thi bí mật của mình... Phải giấu kỹ để dùng lúc gian lận trong phòng kiểm tra, không thể lôi ra bừa lúc này được!",
        "Mình liếc nhanh qua mảnh phao viết tay... Chữ nhỏ li ti toàn công thức tủ để xoay xở lúc thi cử, nhưng giờ chưa tới giờ kiểm tra.",
        "Gấp gọn tờ phao lại thôi. Lôi tài liệu gian lận ra giữa lúc chưa thi thế này chẳng có tác dụng gì cả.",
    ]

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
