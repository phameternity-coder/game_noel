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
            "q": "Tác phẩm 'Chí Phèo' của nhà văn Nam Cao thuộc thể loại nào?",
            "choices": ["A. Tiểu thuyết", "B. Kịch nói", "C. Bút ký", "D. Truyện ngắn"],
            "ans": 3,
            "level": "medium",
            "hint": "Đây là một trong những \"truyện không dài\" xuất sắc nhất của văn học hiện thực phê phán 1930-1945.",
        },
        {
            "q": "Câu thơ 'Sóng bắt đầu từ gió / Gió bắt đầu từ đâu?' là của tác giả nào?",
            "choices": ["A. Xuân Diệu", "B. Xuân Quỳnh", "C. Hàn Mặc Tử", "D. Huy Cận"],
            "ans": 1,
            "level": "hard",
            "hint": "Nữ thi sĩ nổi tiếng với tập thơ 'Hoa dọc chiến hào'.",
        },
        {
            "q": "Biện pháp tu từ nào sử dụng việc gọi tên sự vật này bằng tên sự vật khác có nét tương đồng?",
            "choices": ["A. Hoán dụ", "B. Ẩn dụ", "C. Nói quá", "D. Điệp ngữ"],
            "ans": 1,
            "level": "easy",
            "hint": "Khác với hoán dụ (quan hệ gần gũi), phép tu từ này dựa trên sự giống nhau.",
        },
        {
            "q": "Trong 'Truyện Kiều', Nguyễn Du đã viết bằng thể thơ nào?",
            "choices": ["A. Thất ngôn bát cú", "B. Song thất lục bát", "C. Lục bát", "D. Tự do"],
            "ans": 2,
            "level": "medium",
            "hint": "Thể thơ truyền thống dân tộc gồm cặp câu 6 chữ và 8 chữ.",
        },
        {
            "q": "Tuyên ngôn Độc lập (1945) được Chủ tịch Hồ Chí Minh đọc tại đâu?",
            "choices": ["A. Quảng trường Ba Đình", "B. Bến Nhà Rồng", "C. Pác Bó", "D. Tân Trào"],
            "ans": 0,
            "level": "easy",
            "hint": "Quảng trường lịch sử tại thủ đô Hà Nội ngày 02/09/1945.",
        },
        {
            "q": "Thể thơ nào có nguồn gốc từ Nhật Bản, cực kỳ ngắn gọn với chỉ 3 dòng (thường gồm 17 âm tiết theo cấu trúc 5 - 7 - 5)?",
            "choices": ["A. Thơ Đường luật", "B. Thơ Sonnet", "C. Thơ Haiku", "D. Thơ Tanka"],
            "ans": 2,
            "level": "medium",
            "hint": "Thơ Haiku nổi tiếng với sự cô đọng, thường gắn liền với quý ngữ (từ chỉ mùa).",
        },
        {
            "q": "Tác phẩm nào được xem là bản \"Tuyên ngôn độc lập\" lần thứ hai của dân tộc Việt Nam?",
            "choices": ["A. Nam quốc sơn hà", "B. Bình Ngô đại cáo", "C. Hịch tướng sĩ", "D. Chiếu dời đô"],
            "ans": 1,
            "level": "medium",
            "hint": "Do Nguyễn Trãi sáng tác vào năm 1428 sau khi cuộc kháng chiến chống quân Minh thắng lợi.",
        },
        {
            "q": "Trong truyện ngắn 'Vợ nhặt' của nhà văn Kim Lân, món 'chè khoán' mà bà cụ Tứ dọn ra ở cuối bữa cơm ngày đói thực chất được nấu từ:",
            "choices": ["A. Gạo nếp cũ", "B. Bột cám", "C. Khoai lang khô", "D. Hạt kê"],
            "ans": 1,
            "level": "hard",
            "hint": "Một loại bột thường dùng làm thức ăn cho gia súc trong nạn đói năm 1945, được bà cụ Tứ cố giấu đi nỗi xót xa để động viên con dâu mới.",
        },
        {
            "q": "Trong các tác phẩm sau, tác phẩm nào thuộc thể loại truyền thuyết?",
            "choices": ["A. Truyện Kiều", "B. Con Rồng Cháu Tiên", "C. Gió lạnh đầu mùa", "D. Người con gái Nam Xương"],
            "ans": 1,
            "level": "easy",
            "hint": "Câu chuyện giải thích nguồn gốc dân tộc Việt Nam gắn với nhân vật lịch sử (Hùng Vương, nước Văn Lang).",
        },
        {
            "q": "Phương thức biểu đạt chính của văn bản nghị luận là gì?",
            "choices": ["A. Tự sự", "B. Miêu tả", "C. Biểu cảm", "D. Nghị luận"],
            "ans": 3,
            "level": "easy",
            "hint": "Văn bản nghị luận trình bày quan điểm và dùng lí lẽ cùng dẫn chứng để thuyết phục người đọc, người nghe đồng tình.",
        },
    ]

    QUIZ_BANK["anh"] = [
        {
            "q": "Choose the correct form: 'If I _____ enough time, I would escape before dawn.'",
            "choices": ["A. had", "B. have", "C. will have", "D. am having"],
            "ans": 0,
            "level": "medium",
            "hint": "Câu điều kiện loại 2 (giả định không có thật ở hiện tại): If + S + V2/ed, S + would + V.",
        },
        {
            "q": "Which word is closest in meaning to 'terrified'?",
            "choices": ["A. Cheerful", "B. Exhausted", "C. Frightened", "D. Curious"],
            "ans": 2,
            "level": "easy",
            "hint": "Từ này có nghĩa là cực kỳ sợ hãi.",
        },
        {
            "q": "'The Christmas tree _____ by the student before midnight.'",
            "choices": ["A. decorated", "B. was decorated", "C. decorating", "D. has decorate"],
            "ans": 1,
            "level": "medium",
            "hint": "Cấu trúc bị động thì quá khứ đơn: was/were + V3/ed.",
        },
        {
            "q": "Choose the word whose underlined part is pronounced differently (chữ 'ed'):",
            "choices": ["A. locked", "B. watched", "C. escaped", "D. stayed"],
            "ans": 3,
            "level": "hard",
            "hint": "Âm cuối /k/, /tʃ/, /p/ đi với 'ed' đọc là /t/; nguyên âm + /d/ đọc khác.",
        },
        {
            "q": "'She suggested _____ the library to look for the old test paper.'",
            "choices": ["A. check", "B. to check", "C. checking", "D. checked"],
            "ans": 2,
            "level": "easy",
            "hint": "Sau động từ 'suggest' dùng danh động từ (V-ing).",
        },
        {
            "q": "\"The book _____ you lent me yesterday is really fascinating.\"",
            "choices": ["A. who", "B. whom", "C. which", "D. whose"],
            "ans": 2,
            "level": "easy",
            "hint": "Đại từ quan hệ which thay thế cho danh từ chỉ vật và làm tân ngữ trong mệnh đề quan hệ.",
        },
        {
            "q": "\"While my brother _____ video games, the power suddenly went out.\"",
            "choices": ["A. was playing", "B. played", "C. is playing", "D. has played"],
            "ans": 0,
            "level": "medium",
            "hint": "Một hành động đang diễn ra trong quá khứ thì có hành động khác xen vào.",
        },
        {
            "q": "She has lived in Quy Nhon ______ 2020.",
            "choices": ["A. for", "B. since", "C. in", "D. at"],
            "ans": 1,
            "level": "easy",
            "hint": "Câu này sử dụng thì Hiện tại hoàn thành (has lived) để diễn tả một hành động bắt đầu trong quá khứ và kéo dài đến hiện tại.",
        },
        {
            "q": "This book is ______ than the one I read last week.",
            "choices": ["A. interesting", "B. as interesting", "C. most interesting", "D. more interesting"],
            "ans": 3,
            "level": "medium",
            "hint": "Sau chỗ trống có từ \"than\" và câu đang so sánh hai đối tượng (\"this book\" và \"the one I read last week\" - quyển sách đọc tuần trước), nên ta dùng cấu trúc so sánh hơn.",
        },
        {
            "q": "What is the adjective form of replace?",
            "choices": ["A. replaceable/ irreplaceable", "B. replacement", "C. irreplaceably", "D. replaceability"],
            "ans": 0,
            "level": "hard",
            "hint": "Tính từ thường thêm đuôi -able.",
        },
    ]

    QUIZ_BANK["su"] = [
        {
            "q": "Trường Quốc Học Quy Nhơn được thành lập vào năm nào?",
            "choices": ["A. 1921", "B. 1896", "C. 1930", "D. 1945"],
            "ans": 0,
            "level": "hard",
            "hint": "Collège de Qui Nhơn đã được thành lập trên cơ sở trường Pháp - Việt Qui Nhơn (1921)",
        },
        {
            "q": "Chiến dịch Điện Biên Phủ giành thắng lợi hoàn toàn vào ngày tháng năm nào?",
            "choices": ["A. 19/05/1954", "B. 07/05/1954", "C. 30/04/1975", "D. 22/12/1944"],
            "ans": 1,
            "level": "easy",
            "hint": "Ngày 7 tháng 5 năm 1954 - 'Lừng lẫy năm châu, chấn động địa cầu'.",
        },
        {
            "q": "Phong trào Cần Vương cuối thế kỷ XIX do ai xuống chiếu kêu gọi?",
            "choices": ["A. Vua Duy Tân", "B. Nguyễn Trường Tộ", "C. Phan Bội Châu", "D. Vua Hàm Nghi"],
            "ans": 3,
            "level": "medium",
            "hint": "Vị vua trẻ cùng Tôn Thất Thuyết ra sơn phòng Tân Sở năm 1885.",
        },
        {
            "q": "Quốc hiệu đầu tiên của nước ta trong truyền thuyết là gì?",
            "choices": ["A. Âu Lạc", "B. Đại Cồ Việt", "C. Văn Lang", "D. Đại Việt"],
            "ans": 2,
            "level": "easy",
            "hint": "Nhà nước thời các Vua Hùng.",
        },
        {
            "q": "Cuộc Tổng tiến công và nổi dậy mùa Xuân năm 1975 kết thúc bằng chiến dịch nào?",
            "choices": ["A. Tây Nguyên", "B. Huế - Đà Nẵng", "C. Hồ Chí Minh", "D. Việt Bắc"],
            "ans": 2,
            "level": "medium",
            "hint": "Chiến dịch giải phóng Sài Gòn ngày 30/04/1975.",
        },
        {
            "q": "Cuộc cách mạng công nghiệp lần thứ nhất (cuối thế kỷ XVIII - đầu thế kỷ XIX) khởi đầu tại quốc gia nào và gắn liền với phát minh mang tính bước ngoặt nào?",
            "choices": ["A. Mỹ - Bóng đèn sợi đốt", "B. Pháp - Máy điện tín", "C. Anh - Động cơ đốt trong", "D. Anh - Máy hơi nước của James Watt"],
            "ans": 3,
            "level": "easy",
            "hint": "Nước Anh là cái nôi của Cách mạng công nghiệp lần 1, mở đầu kỷ nguyên cuộc cách mạng công nghiệp lần thứ nhất.",
        },
        {
            "q": "Hiệp hội các quốc gia Đông Nam Á (ASEAN) chính thức được thành lập vào năm 1967 tại thủ đô của quốc gia nào?",
            "choices": ["A. Jakarta (Indonesia)", "B. Kuala Lumpur (Malaysia)", "C. Bangkok (Thái Lan)", "D. Hà Nội (Việt Nam)"],
            "ans": 2,
            "level": "hard",
            "hint": "Ngày 8/8/1967, ASEAN ra đời tại thủ đô và cũng là thành phố đông dân nhất, nằm bên sông Chao Phraya.",
        },
        {
            "q": "Sau Chiến tranh thế giới thứ hai, trật tự thế giới hai cực Ianta được hình thành dựa trên sự đối đầu căng thẳng giữa hai siêu cường nào?",
            "choices": ["A. Anh và Pháp", "B. Mỹ và Nhật Bản", "C. Liên Xô và Đức", "D. Liên Xô và Mỹ"],
            "ans": 3,
            "level": "medium",
            "hint": "Trật tự hai cực Ianta (1945-1991) chia thế giới thành hai phe do Xã hội chủ nghĩa và Mỹ Tư bản chủ nghĩa đứng đầu.",
        },
        {
            "q": "Nền văn minh cổ đại nào ở phương Đông nổi tiếng với hệ thống chữ viết tượng hình khắc trên đá/giấy cói Papyrus?",
            "choices": ["A. Văn minh Lưỡng Hà", "B. Văn minh Ai Cập", "C. Văn minh Ấn Độ", "D. Văn minh Trung Hoa"],
            "ans": 1,
            "level": "medium",
            "hint": "Nền văn minh này tồn tại qua nhiều triều đại pharaoh, nổi tiếng với kĩ thuật ướp xác.",
        },
        {
            "q": "Ngày giải phóng tỉnh Bình Định cũ (sau này sáp nhập thành Gia Lai) là ngày mấy?",
            "choices": ["A. 31/03/1975", "B. 31/05/1965", "C. 30/04/1975", "D. 14/10/1954"],
            "ans": 0,
            "level": "easy",
            "hint": "Sau khi giải phóng Bình Định 1 tháng thì đất nước ta hoàn toàn giải phóng.",
        },
    ]

    QUIZ_BANK["toan"] = [
        {
            "q": "Đạo hàm của hàm số y = x^3 - 3x + 25 là:",
            "choices": ["A. 3x^2 - 3", "B. 3x^2 + 25", "C. x^2 - 3", "D. 3x - 3"],
            "ans": 0,
            "level": "hard",
            "hint": "Áp dụng công thức (x^n)' = n.x^(n-1) và đạo hàm hằng số bằng 0.",
        },
        {
            "q": "Phương trình 2^x = 16 có nghiệm là:",
            "choices": ["A. x = 2", "B. x = 3", "C. x = 4", "D. x = 8"],
            "ans": 2,
            "level": "easy",
            "hint": "16 = 2 x 2 x 2 x 2.",
        },
        {
            "q": "Trong tam giác vuông có hai cạnh góc vuông là 6 cm và 8 cm, độ dài cạnh huyền là:",
            "choices": ["A. 10 cm", "B. 12 cm", "C. 14 cm", "D. 48 cm"],
            "ans": 0,
            "level": "easy",
            "hint": "Định lý Pythagore: Bình phương cạnh huyền bằng tổng bình phương hai cạnh góc vuông.",
        },
        {
            "q": "Gieo ngẫu nhiên 1 đồng xu cân đối 1 lần. Xác suất xuất hiện mặt ngửa là:",
            "choices": ["A. 0.25", "B. 1", "C. 0.75", "D. 0.5"],
            "ans": 3,
            "level": "medium",
            "hint": "Đồng xu có 2 mặt đồng khả năng.",
        },
        {
            "q": "Số hạng tiếp theo của cấp số cộng 2, 5, 8, 11, ... là:",
            "choices": ["A. 13", "B. 14", "C. 15", "D. 16"],
            "ans": 1,
            "level": "easy",
            "hint": "Công sai d = 3, lấy 11 + 3.",
        },
        {
            "q": "Điểm nào thuộc miền nghiệm của bất phương trình 2x + 5y ≤ 10?",
            "choices": ["A. (8; -1)", "B. (4; 2)", "C. (3; 1)", "D. (5; 0)"],
            "ans": 3,
            "level": "hard",
            "hint": "Để tìm điểm thuộc miền nghiệm, ta thay lần lượt tọa độ (x; y) của từng điểm vào vế trái của bất phương trình 2x + 5y ≤ 10 và kiểm tra tính đúng sai.",
        },
        {
            "q": "Cho hai tập hợp A và B. Tập hợp A \\ B gồm các phần tử:",
            "choices": ["A. Thuộc cả A và B.", "B. Thuộc A nhưng không thuộc B.", "C. Thuộc B nhưng không thuộc A.", "D. Thuộc A hoặc thuộc B."],
            "ans": 1,
            "level": "easy",
            "hint": "Hiệu của A và B là các phần tử có trong A mà không có trong B.",
        },
        {
            "q": "Hai vectơ được gọi là bằng nhau khi nào?",
            "choices": ["A. Chúng cùng hướng.", "B. Chúng có cùng độ dài.", "C. Chúng cùng hướng và có cùng độ dài.", "D. Chúng cùng phương và có cùng độ dài."],
            "ans": 2,
            "level": "medium",
            "hint": "Hai vectơ được gọi là bằng nhau khi hai vectơ cùng phương, cùng hướng và cùng độ dài.",
        },
        {
            "q": "Cho 0° < α < 180°. Khẳng định nào sau đây đúng?",
            "choices": ["A. cos α = cos (180 - α)", "B. sin (180 - α) = sin α", "C. tan α = tan (90 - α)", "D. cot (180 - α) = cot (90 - α)"],
            "ans": 1,
            "level": "medium",
            "hint": "Hai góc bù nhau có sin góc này bằng sin góc kia; cos góc này bằng âm cos góc kia.",
        },
        {
            "q": "Cho m < n. Khẳng định nào sau đây luôn đúng?",
            "choices": ["A. -3m < -3n", "B. 3m > 3n", "C. -3m > -3n", "D. 3m = 3n"],
            "ans": 2,
            "level": "easy",
            "hint": "Nhân hai vế bất đẳng thức với cùng số dương thì giữ nguyên dấu bất đẳng thức; nhân cả hai vế với số âm thì phải đổi chiều bất đẳng thức.",
        },
    ]
