## Ngân hàng câu hỏi 8 môn lựa chọn (Lý, Hóa, Sinh, Địa, Tin, KT-PL, CN-CN, CN-NN)

init -2 python:
    if "QUIZ_BANK" not in globals():
        QUIZ_BANK = {}

    QUIZ_BANK["ly"] = [
        {
            "q": "Vật Lý 1/5: Định luật Ôm cho đoạn mạch chỉ có điện trở R là:",
            "choices": ["A. I = U / R", "B. I = U . R", "C. U = I / R", "D. R = I . U"],
            "ans": 0,
            "hint": "Cường độ dòng điện tỉ lệ thuận với hiệu điện thế và tỉ lệ nghịch với điện trở.",
        },
        {
            "q": "Vật Lý 2/5: Đơn vị của công cơ học trong hệ SI là:",
            "choices": ["A. Watt (W)", "B. Newton (N)", "C. Joule (J)", "D. Pascal (Pa)"],
            "ans": 2,
            "hint": "Watt là công suất, Newton là lực, còn công/năng lượng là...",
        },
        {
            "q": "Vật Lý 3/5: Tốc độ truyền ánh sáng trong chân không xấp xỉ:",
            "choices": ["A. 340 m/s", "B. 3 x 10^8 m/s", "C. 3 x 10^5 m/s", "D. 1500 m/s"],
            "ans": 1,
            "hint": "Khoảng 300.000 km/s, đổi ra m/s là nhân thêm 1000.",
        },
        {
            "q": "Vật Lý 4/5: Sóng âm không truyền được trong môi trường nào?",
            "choices": ["A. Chất rắn", "B. Chất lỏng", "C. Không khí", "D. Chân không"],
            "ans": 3,
            "hint": "Âm thanh là sóng cơ học cần các hạt vật chất để lan truyền.",
        },
        {
            "q": "Vật Lý 5/5: Dòng điện xoay chiều ở Việt Nam có tần số tiêu chuẩn là:",
            "choices": ["A. 50 Hz", "B. 60 Hz", "C. 100 Hz", "D. 220 Hz"],
            "ans": 0,
            "hint": "Điện áp 220V - tần số 50...",
        },
    ]

    QUIZ_BANK["hoa"] = [
        {
            "q": "Hóa Học 1/5: Công thức hóa học của nước là:",
            "choices": ["A. CO2", "B. H2O", "C. NaCl", "D. H2SO4"],
            "ans": 1,
            "hint": "Gồm 2 nguyên tử Hydro và 1 nguyên tử Oxy.",
        },
        {
            "q": "Hóa Học 2/5: Kim loại nào dẫn điện tốt nhất trong số các kim loại sau?",
            "choices": ["A. Sắt (Fe)", "B. Nhôm (Al)", "C. Bạc (Ag)", "D. Chì (Pb)"],
            "ans": 2,
            "hint": "Thứ tự dẫn điện tốt nhất: Ag > Cu > Au > Al > Fe.",
        },
        {
            "q": "Hóa Học 3/5: Dung dịch làm quỳ tím chuyển sang màu đỏ có tính chất gì?",
            "choices": ["A. Axit", "B. Bazơ", "C. Muối trung tính", "D. Nước cất"],
            "ans": 0,
            "hint": "Axit làm quỳ hóa đỏ, Bazơ làm quỳ hóa xanh.",
        },
        {
            "q": "Hóa Học 4/5: Khí nào chiếm tỉ lệ thể tích lớn nhất (~78%) trong không khí?",
            "choices": ["A. Oxy (O2)", "B. Nitơ (N2)", "C. Cacbonic (CO2)", "D. Argon (Ar)"],
            "ans": 1,
            "hint": "Oxy chỉ chiếm khoảng 21%, phần lớn còn lại là khí trơ tương đối này.",
        },
        {
            "q": "Hóa Học 5/5: Khối lượng mol của nguyên tử Cacbon (C) là:",
            "choices": ["A. 1 g/mol", "B. 12 g/mol", "C. 14 g/mol", "D. 16 g/mol"],
            "ans": 1,
            "hint": "H=1, C=..., N=14, O=16.",
        },
    ]

    QUIZ_BANK["sinh"] = [
        {
            "q": "Sinh Học 1/5: Bào quan nào được mệnh danh là 'nhà máy năng lượng' của tế bào nhân thực?",
            "choices": ["A. Ti thể", "B. Ribosome", "C. Bộ máy Golgi", "D. Không bào"],
            "ans": 0,
            "hint": "Nơi diễn ra hô hấp tế bào tạo ra phần lớn ATP.",
        },
        {
            "q": "Sinh Học 2/5: Quá trình quang hợp ở cây xanh giải phóng ra khí nào?",
            "choices": ["A. CO2", "B. N2", "C. O2", "D. H2"],
            "ans": 2,
            "hint": "Khí cần thiết cho sự hô hấp của con người.",
        },
        {
            "q": "Sinh Học 3/5: Trong cấu trúc ADN, các đơn phân nuclêôtit liên kết bổ sung theo nguyên tắc nào?",
            "choices": ["A. A-G, T-X", "B. A-T, G-X", "C. A-U, G-X", "D. A-X, T-G"],
            "ans": 1,
            "hint": "Ađênin liên kết Timin, Guanin liên kết Xitozin.",
        },
        {
            "q": "Sinh Học 4/5: Bộ nhiễm sắc thể lưỡng bội (2n) ở người bình thường có bao nhiêu chiếc?",
            "choices": ["A. 23", "B. 44", "C. 46", "D. 48"],
            "ans": 2,
            "hint": "Gồm 23 cặp nhiễm sắc thể.",
        },
        {
            "q": "Sinh Học 5/5: Nhóm máu nào được gọi là 'nhóm máu chuyên cho' hồng cầu trong truyền máu?",
            "choices": ["A. Nhóm O", "B. Nhóm AB", "C. Nhóm A", "D. Nhóm B"],
            "ans": 0,
            "hint": "Trên màng hồng cầu không có kháng nguyên A và B.",
        },
    ]

    QUIZ_BANK["dia"] = [
        {
            "q": "Địa Lý 1/5: Đỉnh núi cao nhất Việt Nam (và Đông Dương) là:",
            "choices": ["A. Ngọc Linh", "B. Fansipan", "C. Bạch Mã", "D. Bà Đen"],
            "ans": 1,
            "hint": "Thuộc dãy Hoàng Liên Sơn ở Lào Cai (cao 3.147m).",
        },
        {
            "q": "Địa Lý 2/5: Kinh tuyến gốc 0 độ đi qua đài thiên văn nào?",
            "choices": ["A. Paris", "B. Greenwich", "C. Tokyo", "D. Rome"],
            "ans": 1,
            "hint": "Nằm ở thủ đô London, nước Anh.",
        },
        {
            "q": "Địa Lý 3/5: Vùng đồng bằng nào là vựa lúa lớn nhất Việt Nam?",
            "choices": ["A. Đồng bằng sông Hồng", "B. Đồng bằng sông Cửu Long", "C. Duyên hải miền Trung", "D. Tây Nguyên"],
            "ans": 1,
            "hint": "Nằm ở cực Nam Tổ quốc.",
        },
        {
            "q": "Địa Lý 4/5: Gió mùa Đông Bắc thổi vào nước ta vào mùa đông gây ra kiểu thời tiết nào ở miền Bắc?",
            "choices": ["A. Nóng ẩm", "B. Lạnh khô đầu mùa, lạnh ẩm cuối mùa", "C. Khô nóng (gió Lào)", "D. Bão tuyết quanh năm"],
            "ans": 1,
            "hint": "Chịu ảnh hưởng khối khí lạnh từ áp cao Siberia.",
        },
        {
            "q": "Địa Lý 5/5: Thành phố Huế nằm bên bờ con sông nổi tiếng nào?",
            "choices": ["A. Sông Hồng", "B. Sông Hàn", "C. Sông Hương", "D. Sông Tiền"],
            "ans": 2,
            "hint": "Ngôi trường Quốc Học cũng soi bóng xuống dòng sông thơ mộng này.",
        },
    ]

    QUIZ_BANK["tin"] = [
        {
            "q": "Tin Học 1/5: Trong hệ nhị phân, số thập phân 10 được biểu diễn là:",
            "choices": ["A. 1001", "B. 1010", "C. 1100", "D. 1110"],
            "ans": 1,
            "hint": "8 + 2 = 2^3 + 2^1.",
        },
        {
            "q": "Tin Học 2/5: Trong ngôn ngữ Python, từ khóa nào dùng để khai báo một hàm?",
            "choices": ["A. func", "B. function", "C. def", "D. define"],
            "ans": 2,
            "hint": "Viết tắt của 'define' gồm 3 chữ cái.",
        },
        {
            "q": "Tin Học 3/5: 1 Byte bằng bao nhiêu Bit?",
            "choices": ["A. 4 bit", "B. 8 bit", "C. 16 bit", "D. 1024 bit"],
            "ans": 1,
            "hint": "2 mũ 3 bit.",
        },
        {
            "q": "Tin Học 4/5: Giao thức nào dùng để truyền tải trang web có mã hóa bảo mật?",
            "choices": ["A. FTP", "B. HTTP", "C. HTTPS", "D. SMTP"],
            "ans": 2,
            "hint": "Thêm chữ 'S' (Secure) ở cuối.",
        },
        {
            "q": "Tin Học 5/5: Cấu trúc dữ liệu nào hoạt động theo nguyên tắc FIFO (Vào trước - Ra trước)?",
            "choices": ["A. Stack (Ngăn xếp)", "B. Queue (Hàng đợi)", "C. Tree (Cây)", "D. Graph (Đồ thị)"],
            "ans": 1,
            "hint": "Giống như xếp hàng mua vé.",
        },
    ]

    QUIZ_BANK["ktpl"] = [
        {
            "q": "KT-PL 1/5: Quy luật cơ bản nào của thị trường thể hiện mối quan hệ giữa người bán và người mua?",
            "choices": ["A. Quy luật cung - cầu", "B. Quy luật bảo toàn", "C. Quy luật hấp dẫn", "D. Quy luật tuần hoàn"],
            "ans": 0,
            "hint": "Cung là lượng hàng bán ra, Cầu là nhu cầu có khả năng thanh toán.",
        },
        {
            "q": "KT-PL 2/5: Theo Hiến pháp Việt Nam, công dân đủ bao nhiêu tuổi trở lên có quyền bầu cử?",
            "choices": ["A. 16 tuổi", "B. 18 tuổi", "C. 20 tuổi", "D. 21 tuổi"],
            "ans": 1,
            "hint": "Độ tuổi trưởng thành công dân; ứng cử là 21 tuổi.",
        },
        {
            "q": "KT-PL 3/5: Lạm phát xảy ra khi:",
            "choices": ["A. Mức giá chung tăng lên liên tục trong thời gian dài", "B. Hàng hóa ế ẩm giảm giá mạnh", "C. Tỉ lệ thất nghiệp bằng 0", "D. Đồng tiền tăng giá"],
            "ans": 0,
            "hint": "Sức mua của đồng tiền bị giảm sút.",
        },
        {
            "q": "KT-PL 4/5: Mọi công dân đều bình đẳng trước pháp luật nghĩa là:",
            "choices": ["A. Không phân biệt đối xử về quyền và nghĩa vụ", "B. Ai cũng làm cùng một nghề", "C. Ai cũng có thu nhập như nhau", "D. Chỉ người lớn mới phải tuân thủ"],
            "ans": 0,
            "hint": "Không phân biệt dân tộc, giới tính, tôn giáo, địa vị.",
        },
        {
            "q": "KT-PL 5/5: Nguồn thu chủ yếu của ngân sách nhà nước đến từ:",
            "choices": ["A. Tiền phạt giao thông", "B. Thuế", "C. Xổ số", "D. Viện trợ"],
            "ans": 1,
            "hint": "Khoản đóng góp bắt buộc theo luật định của tổ chức và cá nhân.",
        },
    ]

    QUIZ_BANK["cn_cn"] = [
        {
            "q": "Công nghệ CN 1/5: Vật liệu nào thuộc nhóm kim loại đen?",
            "choices": ["A. Đồng và Nhôm", "B. Gang và Thép", "C. Vàng và Bạc", "D. Nhựa PVC"],
            "ans": 1,
            "hint": "Hợp kim có thành phần chính là Sắt (Fe) và Cacbon (C).",
        },
        {
            "q": "Công nghệ CN 2/5: Hình chiếu vuông góc từ phía trên nhìn xuống gọi là:",
            "choices": ["A. Hình chiếu đứng", "B. Hình chiếu bằng", "C. Hình chiếu cạnh", "D. Hình chiếu phối cảnh"],
            "ans": 1,
            "hint": "Đứng: từ trước; Cạnh: từ trái; ...: từ trên xuống.",
        },
        {
            "q": "Công nghệ CN 3/5: Linh kiện điện tử nào cho dòng điện đi qua theo một chiều nhất định?",
            "choices": ["A. Điện trở", "B. Tụ điện", "C. Điốt (Diode)", "D. Cuộn cảm"],
            "ans": 2,
            "hint": "Thường dùng để chỉnh lưu dòng điện xoay chiều thành một chiều.",
        },
        {
            "q": "Công nghệ CN 4/5: Khối động cơ đốt trong chuyển hóa năng lượng nào thành cơ năng?",
            "choices": ["A. Quang năng", "B. Nhiệt năng (đốt nhiên liệu)", "C. Thủy năng", "D. Gió"],
            "ans": 1,
            "hint": "Đốt cháy xăng/dầu trong xi-lanh sinh nhiệt và áp suất.",
        },
        {
            "q": "Công nghệ CN 5/5: Trong vẽ kỹ thuật, nét đứt mảnh thường dùng để biểu diễn:",
            "choices": ["A. Đường bao thấy", "B. Đường tâm", "C. Đường bao khuất / cạnh khuất", "D. Đường kích thước"],
            "ans": 2,
            "hint": "Những cạnh bị che khuất không nhìn thấy trực tiếp.",
        },
    ]

    QUIZ_BANK["cn_nn"] = [
        {
            "q": "Công nghệ NN 1/5: Ba nguyên tố dinh dưỡng đa lượng chính (NPK) trong phân bón là:",
            "choices": ["A. Đạm - Lân - Kali", "B. Sắt - Đồng - Kẽm", "C. Canxi - Magie - Lưu huỳnh", "D. Vàng - Bạc - Chì"],
            "ans": 0,
            "hint": "N = Đạm, P = Lân, K = Kali.",
        },
        {
            "q": "Công nghệ NN 2/5: Độ pH của đất trung tính nằm ở khoảng giá trị nào?",
            "choices": ["A. pH < 4.5", "B. pH 6.6 - 7.5", "C. pH > 9.0", "D. pH = 1.0"],
            "ans": 1,
            "hint": "pH = 7 là ngưỡng trung tính.",
        },
        {
            "q": "Công nghệ NN 3/5: Phương pháp nhân giống vô tính nào giữ nguyên được đặc tính tốt của cây mẹ?",
            "choices": ["A. Gieo hạt", "B. Chiết cành / Giâm cành", "C. Thụ phấn chéo", "D. Chọn lọc tự nhiên"],
            "ans": 1,
            "hint": "Tách một bộ phận sinh dưỡng từ cây mẹ.",
        },
        {
            "q": "Công nghệ NN 4/5: Biện pháp phòng trừ sâu bệnh tổng hợp viết tắt là:",
            "choices": ["A. GPS", "B. IPM", "C. IoT", "D. DNA"],
            "ans": 1,
            "hint": "Integrated Pest Management.",
        },
        {
            "q": "Công nghệ NN 5/5: Tưới nhỏ giọt trong nông nghiệp công nghệ cao giúp:",
            "choices": ["A. Tiết kiệm nước và phân bón tối đa", "B. Gây xói mòn đất", "C. Tăng cỏ dại", "D. Tốn nhiều nhân công"],
            "ans": 0,
            "hint": "Cấp nước chính xác trực tiếp vào vùng rễ cây.",
        },
    ]
