## Ngân hàng câu hỏi Tutorial STEM & 4 môn bắt buộc (Văn, Anh, Sử, Toán)

init -2 python:
    if "QUIZ_BANK" not in globals():
        QUIZ_BANK = {}

    QUIZ_BANK["stem_tutorial"] = [
        {
            "q": "Bài nháp STEM 1/3: Trong đêm Giáng sinh 24/12, giá trị tuyệt đối của (-25) bằng bao nhiêu?",
            "choices": ["A. -25", "B. 25", "C. 0", "D. 12"],
            "ans": 1,
            "hint": "Giá trị tuyệt đối của một số âm luôn là số dương tương ứng.",
        },
        {
            "q": "Bài nháp STEM 2/3: Quy tắc an toàn khi trực nhật trong game: thanh nào đạt 100% sẽ dẫn đến kết cục xấu?",
            "choices": ["A. Hunger Bar", "B. Stress Meter", "C. Đồng hồ", "D. Mã cổng"],
            "ans": 1,
            "hint": "Thanh đo áp lực tâm lý tăng lên khi hoảng loạn hoặc quá giờ.",
        },
        {
            "q": "Bài nháp STEM 3/3: Ngày Giáng sinh chính thức là ngày nào trong năm?",
            "choices": ["A. 24/12", "B. 25/12", "C. 31/12", "D. 01/01"],
            "ans": 1,
            "hint": "Đêm 24 là đêm vọng, ngày chính thức là 25 tháng 12 (2-5-1-2).",
        },
    ]

    QUIZ_BANK["van"] = [
        {
            "q": "Ngữ Văn 1/5: Tác phẩm 'Chí Phèo' của nhà văn Nam Cao thuộc thể loại nào?",
            "choices": ["A. Tiểu thuyết", "B. Kịch nói", "C. Bút ký", "D. Truyện ngắn"],
            "ans": 3,
            "hint": "Đây là một trong những \"truyện không dài\" xuất sắc nhất của văn học hiện thực phê phán 1930-1945.",
        },
        {
            "q": "Ngữ Văn 2/5: Câu thơ 'Sóng bắt đầu từ gió / Gió bắt đầu từ đâu?' là của tác giả nào?",
            "choices": ["A. Xuân Diệu", "B. Xuân Quỳnh", "C. Hàn Mặc Tử", "D. Huy Cận"],
            "ans": 1,
            "hint": "Nữ thi sĩ nổi tiếng với tập thơ 'Hoa dọc chiến hào'.",
        },
        {
            "q": "Ngữ Văn 3/5: Biện pháp tu từ nào sử dụng việc gọi tên sự vật này bằng tên sự vật khác có nét tương đồng?",
            "choices": ["A. Hoán dụ", "B. Ẩn dụ", "C. Nói quá", "D. Điệp ngữ"],
            "ans": 1,
            "hint": "Khác với hoán dụ (quan hệ gần gũi), phép tu từ này dựa trên sự giống nhau.",
        },
        {
            "q": "Ngữ Văn 4/5: Trong 'Truyện Kiều', Nguyễn Du đã viết bằng thể thơ nào?",
            "choices": ["A. Thất ngôn bát cú", "B. Song thất lục bát", "C. Lục bát", "D. Tự do"],
            "ans": 2,
            "hint": "Thể thơ truyền thống dân tộc gồm cặp câu 6 chữ và 8 chữ.",
        },
        {
            "q": "Ngữ Văn 5/5: Tuyên ngôn Độc lập (1945) được Chủ tịch Hồ Chí Minh đọc tại đâu?",
            "choices": ["A. Quảng trường Ba Đình", "B. Bến Nhà Rồng", "C. Pác Bó", "D. Tân Trào"],
            "ans": 0,
            "hint": "Quảng trường lịch sử tại thủ đô Hà Nội ngày 02/09/1945.",
        },
    ]

    QUIZ_BANK["anh"] = [
        {
            "q": "Tiếng Anh 1/5: Choose the correct form: 'If I _____ enough time, I would escape before dawn.'",
            "choices": ["A. had", "B. have", "C. will have", "D. am having"],
            "ans": 0,
            "hint": "Câu điều kiện loại 2 (giả định không có thật ở hiện tại): If + S + V2/ed, S + would + V.",
        },
        {
            "q": "Tiếng Anh 2/5: Which word is closest in meaning to 'terrified'?",
            "choices": ["A. Cheerful", "B. Exhausted", "C. Frightened", "D. Curious"],
            "ans": 2,
            "hint": "Từ này có nghĩa là cực kỳ sợ hãi.",
        },
        {
            "q": "Tiếng Anh 3/5: 'The Christmas tree _____ by the student before midnight.'",
            "choices": ["A. decorated", "B. was decorated", "C. decorating", "D. has decorate"],
            "ans": 1,
            "hint": "Cấu trúc bị động thì quá khứ đơn: was/were + V3/ed.",
        },
        {
            "q": "Tiếng Anh 4/5: Choose the word whose underlined part is pronounced differently (chữ 'ed'):",
            "choices": ["A. locked", "B. watched", "C. escaped", "D. stayed"],
            "ans": 3,
            "hint": "Âm cuối /k/, /tʃ/, /p/ đi với 'ed' đọc là /t/; nguyên âm + /d/ đọc khác.",
        },
        {
            "q": "Tiếng Anh 5/5: 'She suggested _____ the library to look for the old test paper.'",
            "choices": ["A. check", "B. to check", "C. checking", "D. checked"],
            "ans": 2,
            "hint": "Sau động từ 'suggest' dùng danh động từ (V-ing).",
        },
    ]

    QUIZ_BANK["su"] = [
        {
            "q": "Lịch Sử 1/5: Trường Quốc Học Quy Nhơn được thành lập vào năm nào?",
            "choices": ["A. 1921", "B. 1896", "C. 1930", "D. 1945"],
            "ans": 0,
            "hint": "Collège de Qui Nhơn đã được thành lập trên cơ sở trường Pháp - Việt Qui Nhơn (1921)",
        },
        {
            "q": "Lịch Sử 2/5: Chiến dịch Điện Biên Phủ giành thắng lợi hoàn toàn vào ngày tháng năm nào?",
            "choices": ["A. 19/05/1954", "B. 07/05/1954", "C. 30/04/1975", "D. 22/12/1944"],
            "ans": 1,
            "hint": "Ngày 7 tháng 5 năm 1954 — 'Lừng lẫy năm châu, chấn động địa cầu'.",
        },
        {
            "q": "Lịch Sử 3/5: Phong trào Cần Vương cuối thế kỷ XIX do ai xuống chiếu kêu gọi?",
            "choices": ["A. Vua Duy Tân", "B. Nguyễn Trường Tộ", "C. Phan Bội Châu", "D. Vua Hàm Nghi"],
            "ans": 3,
            "hint": "Vị vua trẻ cùng Tôn Thất Thuyết ra sơn phòng Tân Sở năm 1885.",
        },
        {
            "q": "Lịch Sử 4/5: Quốc hiệu đầu tiên của nước ta trong truyền thuyết là gì?",
            "choices": ["A. Âu Lạc", "B. Đại Cồ Việt", "C. Văn Lang", "D. Đại Việt"],
            "ans": 2,
            "hint": "Nhà nước thời các Vua Hùng.",
        },
        {
            "q": "Lịch Sử 5/5: Cuộc Tổng tiến công và nổi dậy mùa Xuân năm 1975 kết thúc bằng chiến dịch nào?",
            "choices": ["A. Tây Nguyên", "B. Huế - Đà Nẵng", "C. Hồ Chí Minh", "D. Việt Bắc"],
            "ans": 2,
            "hint": "Chiến dịch giải phóng Sài Gòn ngày 30/04/1975.",
        },
    ]

    QUIZ_BANK["toan"] = [
        {
            "q": "Toán Học 1/5: Đạo hàm của hàm số y = x^3 - 3x + 25 là:",
            "choices": ["A. 3x^2 - 3", "B. 3x^2 + 25", "C. x^2 - 3", "D. 3x - 3"],
            "ans": 0,
            "hint": "Áp dụng công thức (x^n)' = n.x^(n-1) và đạo hàm hằng số bằng 0.",
        },
        {
            "q": "Toán Học 2/5: Phương trình 2^x = 16 có nghiệm là:",
            "choices": ["A. x = 2", "B. x = 3", "C. x = 4", "D. x = 8"],
            "ans": 2,
            "hint": "16 = 2 x 2 x 2 x 2.",
        },
        {
            "q": "Toán Học 3/5: Trong tam giác vuông có hai cạnh góc vuông là 6 cm và 8 cm, độ dài cạnh huyền là:",
            "choices": ["A. 10 cm", "B. 12 cm", "C. 14 cm", "D. 48 cm"],
            "ans": 0,
            "hint": "Định lý Pythagore: Bình phương cạnh huyền bằng tổng bình phương hai cạnh góc vuông.",
        },
        {
            "q": "Toán Học 4/5: Gieo ngẫu nhiên 1 đồng xu cân đối 1 lần. Xác suất xuất hiện mặt ngửa là:",
            "choices": ["A. 0.25", "B. 1", "C. 0.75", "D. 0.5"],
            "ans": 3,
            "hint": "Đồng xu có 2 mặt đồng khả năng.",
        },
        {
            "q": "Toán Học 5/5: Số hạng tiếp theo của cấp số cộng 2, 5, 8, 11, ... là:",
            "choices": ["A. 13", "B. 14", "C. 15", "D. 16"],
            "ans": 1,
            "hint": "Công sai d = 3, lấy 11 + 3.",
        },
    ]
