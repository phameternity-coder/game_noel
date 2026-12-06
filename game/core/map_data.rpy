## Sơ đồ 49 địa điểm (P) & 56 phòng (R01..R31, R36..R60) + Cây mở khóa 12+1 môn học

init -1 python:
    from collections import deque

    PLACES = {
        # --- Cổng chính & Dãy A ---
        "PGATE": {
            "name": "Cổng Chính Trường Quốc Học",
            "zone": "Cổng & Dãy A",
            "connections": ["PA1", "PB3"],
            "rooms": [],
            "pos": (0.6053, 0.6196),
            "ghost_rate": 0.0,
            "note": "Trước cổng chính trường nhìn ra đường lớn.",
        },
        "PA1": {
            "name": "Đầu dưới Dãy A",
            "zone": "Cổng & Dãy A",
            "connections": ["PGATE", "PA2", "PA7", "PA8"],
            "rooms": [],
            "pos": (0.7457, 0.6320),
            "ghost_rate": 0.15,
            "note": "Chân cầu thang đầu dưới Dãy A, gần cổng chính.",
        },
        "PA2": {
            "name": "Hành lang Trệt Dãy A (P.01–P.06)",
            "zone": "Cổng & Dãy A",
            "connections": ["PA1", "PA3"],
            "rooms": ["R01", "R02", "R03", "R04", "R05", "R06"],
            "pos": (0.7453, 0.5408),
            "ghost_rate": 0.15,
            "note": "Dọc hành lang tầng trệt Dãy A trước dãy phòng 12A1–12A7.",
        },
        "PA3": {
            "name": "Đầu trên Trệt Dãy A",
            "zone": "Cổng & Dãy A",
            "connections": ["PA2", "PA4", "PT4", "PT6"],
            "rooms": ["R36"],
            "pos": (0.7453, 0.3292),
            "ghost_rate": 0.15,
            "note": "Góc cầu thang trên Dãy A, trước Phòng Kho và lối ra sân bóng.",
        },
        "PA4": {
            "name": "Chiếu nghỉ Lầu trên Dãy A",
            "zone": "Cổng & Dãy A",
            "connections": ["PA3", "PA5"],
            "rooms": [],
            "pos": (0.8037, 0.3305),
            "ghost_rate": 0.15,
            "note": "Khu vực cầu thang lên tầng lầu Dãy A.",
        },
        "PA5": {
            "name": "Trước Phòng Tin Dãy A",
            "zone": "Cổng & Dãy A",
            "connections": ["PA4", "PA6"],
            "rooms": ["R37"],
            "pos": (0.8037, 0.3647),
            "ghost_rate": 0.15,
            "note": "Đầu hành lang lầu Dãy A ngay cửa Phòng Vi Tính.",
        },
        "PA6": {
            "name": "Hành lang Lầu Dãy A (P.07–P.12)",
            "zone": "Cổng & Dãy A",
            "connections": ["PA5", "PA7"],
            "rooms": ["R07", "R08", "R09", "R10", "R11", "R12"],
            "pos": (0.8054, 0.5763),
            "ghost_rate": 0.15,
            "note": "Hành lang tầng lầu Dãy A trước các phòng 12A6–12A12.",
        },
        "PA7": {
            "name": "Đầu dưới Lầu Dãy A",
            "zone": "Cổng & Dãy A",
            "connections": ["PA1", "PA6"],
            "rooms": ["R38"],
            "pos": (0.8048, 0.6671),
            "ghost_rate": 0.15,
            "note": "Cuối hành lang lầu Dãy A, trước Phòng Bộ môn.",
        },
        "PA8": {
            "name": "Lối vào Nhà xe Dãy A (Phía dưới)",
            "zone": "Cổng & Dãy A",
            "connections": ["PA1", "PA9"],
            "rooms": ["R39"],
            "pos": (0.8618, 0.6324),
            "ghost_rate": 0.15,
            "note": "Lối đi bên hông phải Dãy A hướng vào nhà xe học sinh.",
        },
        "PA9": {
            "name": "Lối bên Nhà xe Dãy A (Phía trên)",
            "zone": "Cổng & Dãy A",
            "connections": ["PA8", "PA10"],
            "rooms": ["R39"],
            "pos": (0.8736, 0.3255),
            "ghost_rate": 0.15,
            "note": "Đoạn hông phía trên cạnh Nhà xe Dãy A.",
        },
        "PA10": {
            "name": "Góc Khu vệ sinh Dãy A",
            "zone": "Cổng & Dãy A",
            "connections": ["PA9", "PT6"],
            "rooms": ["R60"],
            "pos": (0.8965, 0.2511),
            "ghost_rate": 0.15,
            "note": "Góc trên bên phải sân trường, trước Khu vệ sinh Dãy A.",
        },

        # --- Dãy B ---
        "PB1": {
            "name": "Đầu dưới Trệt Dãy B",
            "zone": "Dãy B",
            "connections": ["PB2"],
            "rooms": ["R45", "R46", "R47"],
            "pos": (0.4777, 0.5957),
            "ghost_rate": 0.30,
            "note": "Khu hành chính tầng trệt Dãy B (Phòng KT, PHT, Giáo vụ).",
        },
        "PB2": {
            "name": "Giữa Trệt Dãy B",
            "zone": "Dãy B",
            "connections": ["PB1", "PB3"],
            "rooms": ["R42", "R43", "R44"],
            "pos": (0.4798, 0.5291),
            "ghost_rate": 0.30,
            "note": "Trước khu Phòng Y tế, Phòng Hiệu trưởng và VP Đảng ủy.",
        },
        "PB3": {
            "name": "Ngã tư Cầu thang Dãy B",
            "zone": "Dãy B",
            "connections": ["PGATE", "PB2", "PB4", "PB5", "PC3"],
            "rooms": [],
            "pos": (0.4768, 0.4953),
            "ghost_rate": 0.30,
            "note": "Ngã tư trung tâm trước cầu thang Dãy B, nối cổng chính và Dãy C.",
        },
        "PB4": {
            "name": "Đầu trên Trệt Dãy B",
            "zone": "Dãy B",
            "connections": ["PB3"],
            "rooms": ["R40", "R41"],
            "pos": (0.4783, 0.3897),
            "ghost_rate": 0.30,
            "note": "Trước Phòng Truyền thống và Phòng Hội đồng.",
        },
        "PB5": {
            "name": "Hành lang Lầu trên Dãy B",
            "zone": "Dãy B",
            "connections": ["PB3", "PB6"],
            "rooms": ["R50"],
            "pos": (0.4037, 0.4938),
            "ghost_rate": 0.30,
            "note": "Khu vực tầng lầu Dãy B ngay trước cửa Hội trường.",
        },
        "PB6": {
            "name": "Hành lang Lầu dưới Dãy B",
            "zone": "Dãy B",
            "connections": ["PB5"],
            "rooms": ["R48", "R49"],
            "pos": (0.4035, 0.6651),
            "ghost_rate": 0.30,
            "note": "Trước Thư viện Dãy B và Phòng Vi tính Dãy B.",
        },

        # --- Dãy C ---
        "PC1": {
            "name": "Lối dưới Dãy C",
            "zone": "Dãy C",
            "connections": ["PC2", "PD1"],
            "rooms": [],
            "pos": (0.3363, 0.7241),
            "ghost_rate": 0.15,
            "note": "Đoạn đường phía dưới nối Dãy C với Dãy D.",
        },
        "PC2": {
            "name": "Hành lang Dưới Trệt Dãy C (P.13–P.15)",
            "zone": "Dãy C",
            "connections": ["PC1", "PC3"],
            "rooms": ["R15", "R14", "R13"],
            "pos": (0.3363, 0.5531),
            "ghost_rate": 0.15,
            "note": "Trước các phòng 10A1–10A3 tầng trệt Dãy C.",
        },
        "PC3": {
            "name": "Cầu thang Giữa Dãy C",
            "zone": "Dãy C",
            "connections": ["PC2", "PC4", "PB3", "PC6", "PD2"],
            "rooms": ["R16"],
            "pos": (0.3369, 0.4945),
            "ghost_rate": 0.15,
            "note": "Điểm giao cầu thang Dãy C nối sang Dãy B và Dãy D.",
        },
        "PC4": {
            "name": "Hành lang Trên Dãy C (P.17–P.20)",
            "zone": "Dãy C",
            "connections": ["PC3", "PC5", "PT2"],
            "rooms": ["R20", "R19", "R18", "R17"],
            "pos": (0.3376, 0.2821),
            "ghost_rate": 0.15,
            "note": "Góc trên Dãy C (khu tập kết rác), trước dãy phòng 10A5–10A8.",
        },
        "PC5": {
            "name": "Hành lang Lầu trên Dãy C (P.21–P.23)",
            "zone": "Dãy C",
            "connections": ["PC4", "PC6"],
            "rooms": ["R23", "R22", "R21"],
            "pos": (0.2691, 0.4392),
            "ghost_rate": 0.15,
            "note": "Hành lang tầng lầu phía trên Dãy C.",
        },
        "PC6": {
            "name": "Chiếu nghỉ Lầu giữa Dãy C",
            "zone": "Dãy C",
            "connections": ["PC3", "PC5", "PC7"],
            "rooms": ["R24"],
            "pos": (0.2684, 0.4967),
            "ghost_rate": 0.15,
            "note": "Cầu thang lầu Dãy C ngay trước cửa Phòng 24.",
        },
        "PC7": {
            "name": "Hành lang Lầu dưới Dãy C (P.25–P.26)",
            "zone": "Dãy C",
            "connections": ["PC6"],
            "rooms": ["R26", "R25"],
            "pos": (0.2683, 0.5832),
            "ghost_rate": 0.15,
            "note": "Cuối hành lang tầng lầu Dãy C.",
        },

        # --- Dãy D ---
        "PD1": {
            "name": "Góc Khu vệ sinh Dãy C",
            "zone": "Dãy D",
            "connections": ["PD2", "PC1"],
            "rooms": ["R51"],
            "pos": (0.1565, 0.7393),
            "ghost_rate": 0.10,
            "note": "Góc dưới bên trái sân trường gần Khu vệ sinh Dãy C.",
        },
        "PD2": {
            "name": "Hành lang Dưới Dãy D (P.30–P.32)",
            "zone": "Dãy D",
            "connections": ["PD1", "PD3", "PC3"],
            "rooms": ["R29", "R28", "R27"],
            "pos": (0.2023, 0.4935),
            "ghost_rate": 0.10,
            "note": "Hành lang phía dưới Dãy D.",
        },
        "PD3": {
            "name": "Hành lang Trên Dãy D (P.33–P.34)",
            "zone": "Dãy D",
            "connections": ["PD2", "PD6", "PD4"],
            "rooms": ["R31", "R30"],
            "pos": (0.2023, 0.3855),
            "ghost_rate": 0.10,
            "note": "Hành lang phía trên Dãy D.",
        },
        "PD4": {
            "name": "Ngã ba Phía trên Dãy D",
            "zone": "Dãy D",
            "connections": ["PD3", "PD6", "PT2"],
            "rooms": [],
            "pos": (0.2029, 0.2409),
            "ghost_rate": 0.10,
            "note": "Góc nối đầu trên Dãy D hướng về Đại thính đường.",
        },
        "PD5": {
            "name": "Trước Khu vệ sinh Dãy D",
            "zone": "Dãy D",
            "connections": ["PD6"],
            "rooms": ["R52"],
            "pos": (0.1377, 0.2490),
            "ghost_rate": 0.10,
            "note": "Góc trên bên trái trường, ngay trước Khu vệ sinh Dãy D.",
        },
        "PD6": {
            "name": "Ngã ba Góc trên Trái",
            "zone": "Dãy D",
            "connections": ["PD3", "PD4", "PD5"],
            "rooms": [],
            "pos": (0.1369, 0.2939),
            "ghost_rate": 0.10,
            "note": "Khoảng sân nối giữa Dãy D và Khu vệ sinh Dãy D.",
        },

        # --- Dãy trên ---
        "PT1": {
            "name": "Trước Đại Thính Đường & Cổng Phụ",
            "zone": "Dãy trên",
            "connections": ["PT2", "PT11", "PT19"],
            "rooms": ["R53", "R54"],
            "pos": (0.4015, 0.2104),
            "ghost_rate": 0.15,
            "note": "Khoảng sân trước Đại Thính Đường và Cổng phụ.",
        },
        "PT2": {
            "name": "Ngã tư Phía Tây Dãy trên",
            "zone": "Dãy trên",
            "connections": ["PT1", "PT3", "PC4", "PD4"],
            "rooms": [],
            "pos": (0.4495, 0.2455),
            "ghost_rate": 0.15,
            "note": "Ngã tư nối Dãy C, Dãy D với khu vực Dãy trên.",
        },
        "PT3": {
            "name": "Đầu trái Sân Bóng Chuyền",
            "zone": "Dãy trên",
            "connections": ["PT2", "PT4", "PT10"],
            "rooms": [],
            "pos": (0.4798, 0.2421),
            "ghost_rate": 0.15,
            "note": "Góc trái sân bóng chuyền trước khu phòng thí nghiệm.",
        },
        "PT4": {
            "name": "Giữa Sân Bóng Chuyền",
            "zone": "Dãy trên",
            "connections": ["PT3", "PT5", "PT8", "PT10", "PA3"],
            "rooms": [],
            "pos": (0.6239, 0.2430),
            "ghost_rate": 0.15,
            "note": "Giữa sân bóng chuyền, có lối lên cầu thang Dãy trên và sang Dãy A.",
        },
        "PT5": {
            "name": "Đầu phải Sân Bóng Chuyền",
            "zone": "Dãy trên",
            "connections": ["PT4", "PT6", "PT7"],
            "rooms": [],
            "pos": (0.8028, 0.2409),
            "ghost_rate": 0.15,
            "note": "Góc phải sân bóng chuyền phía dưới Thư viện Dãy trên.",
        },
        "PT6": {
            "name": "Ngã ba Giữa Dãy A & Dãy trên",
            "zone": "Dãy trên",
            "connections": ["PT5", "PT17", "PA3", "PA10"],
            "rooms": ["R60"],
            "pos": (0.8516, 0.2298),
            "ghost_rate": 0.15,
            "note": "Điểm nối giữa Dãy trên, Dãy A và Khu vệ sinh Dãy A.",
        },
        "PT7": {
            "name": "Lối phải Thư viện Dãy trên",
            "zone": "Dãy trên",
            "connections": ["PT5", "PT8", "PT16"],
            "rooms": [],
            "pos": (0.8034, 0.2206),
            "ghost_rate": 0.15,
            "note": "Đoạn đường bên phải khu Thư viện / Phòng đa chức năng.",
        },
        "PT8": {
            "name": "Cầu thang Giữa Dãy trên",
            "zone": "Dãy trên",
            "connections": ["PT4", "PT7", "PT9", "PT15", "PT18"],
            "rooms": [],
            "pos": (0.6245, 0.2205),
            "ghost_rate": 0.15,
            "note": "Nút giao giữa khu Phòng Thí Nghiệm và Thư viện Dãy trên.",
        },
        "PT9": {
            "name": "Trước Phòng Thí Nghiệm Sinh",
            "zone": "Dãy trên",
            "connections": ["PT8", "PT10"],
            "rooms": ["R56"],
            "pos": (0.5876, 0.2114),
            "ghost_rate": 0.15,
            "note": "Hành lang trệt trước cửa Phòng Thí nghiệm Sinh.",
        },
        "PT10": {
            "name": "Giữa Hành lang Trệt Thí Nghiệm",
            "zone": "Dãy trên",
            "connections": ["PT3", "PT4", "PT9", "PT11", "PT13"],
            "rooms": [],
            "pos": (0.5533, 0.2115),
            "ghost_rate": 0.15,
            "note": "Chân cầu thang khu Phòng Thí Nghiệm — STEM.",
        },
        "PT11": {
            "name": "Trước Phòng Thí Nghiệm Hóa",
            "zone": "Dãy trên",
            "connections": ["PT1", "PT10"],
            "rooms": ["R55"],
            "pos": (0.5195, 0.2114),
            "ghost_rate": 0.15,
            "note": "Hành lang trệt trước cửa Phòng Thí nghiệm Hóa.",
        },
        "PT12": {
            "name": "Trước Phòng Thí Nghiệm Lý",
            "zone": "Dãy trên",
            "connections": ["PT13"],
            "rooms": ["R58"],
            "pos": (0.5202, 0.1890),
            "ghost_rate": 0.15,
            "note": "Hành lang lầu bên trái khu Thí nghiệm, trước Phòng TN Lý.",
        },
        "PT13": {
            "name": "Hành lang Lầu Giữa (Lý – STEM)",
            "zone": "Dãy trên",
            "connections": ["PT10", "PT12", "PT14"],
            "rooms": [],
            "pos": (0.5526, 0.1899),
            "ghost_rate": 0.15,
            "note": "Chiếu nghỉ tầng lầu nối Phòng TN Lý và Phòng STEM.",
        },
        "PT14": {
            "name": "Trước Phòng STEM",
            "zone": "Dãy trên",
            "connections": ["PT13"],
            "rooms": ["R57"],
            "pos": (0.5876, 0.1890),
            "ghost_rate": 0.15,
            "note": "Hành lang tầng lầu ngay trước cửa Phòng STEM.",
        },
        "PT15": {
            "name": "Đầu trái Thư viện Dãy trên",
            "zone": "Dãy trên",
            "connections": ["PT8", "PT16"],
            "rooms": ["R59"],
            "pos": (0.6240, 0.1892),
            "ghost_rate": 0.15,
            "note": "Hành lang tầng lầu đầu trái Thư viện Dãy trên.",
        },
        "PT16": {
            "name": "Đầu phải Thư viện Dãy trên",
            "zone": "Dãy trên",
            "connections": ["PT7", "PT15"],
            "rooms": ["R59"],
            "pos": (0.8041, 0.1888),
            "ghost_rate": 0.15,
            "note": "Hành lang tầng lầu đầu phải Thư viện Dãy trên.",
        },
        "PT17": {
            "name": "Lối sau Góc Phải Dãy trên",
            "zone": "Dãy trên",
            "connections": ["PT6", "PT18"],
            "rooms": [],
            "pos": (0.8106, 0.1514),
            "ghost_rate": 0.15,
            "note": "Hành lang phía sau khu Thư viện Dãy trên.",
        },
        "PT18": {
            "name": "Lối sau Giữa Dãy trên",
            "zone": "Dãy trên",
            "connections": ["PT8", "PT17", "PT19"],
            "rooms": [],
            "pos": (0.6237, 0.1520),
            "ghost_rate": 0.15,
            "note": "Lối đi phía sau nối thẳng ra dãy Thí nghiệm và Cổng phụ.",
        },
        "PT19": {
            "name": "Lối sau Phía Tây Dãy trên",
            "zone": "Dãy trên",
            "connections": ["PT1", "PT18"],
            "rooms": [],
            "pos": (0.4827, 0.1514),
            "ghost_rate": 0.15,
            "note": "Đoạn cuối lối sau dẫn ra khu Cổng phụ.",
        },
    }

    def _build_rooms():
        rooms = {}
        # R01..R12: Phòng 1 - 12 (Dãy A)
        a_left_y = [0.600, 0.555, 0.510, 0.464, 0.418, 0.372]
        for i in range(1, 7):
            rid = "R{:02d}".format(i)
            rooms[rid] = {
                "name": "Phòng {} (Dãy A Trệt)".format(i),
                "zone": "Cổng & Dãy A",
                "access": "unlock_by_subject",
                "pos": (0.774, a_left_y[i - 1]),
                "bg_fallback": "classroom_a",
            }
        a_right_y = [0.372, 0.418, 0.464, 0.510, 0.555, 0.600]
        for i in range(7, 13):
            rid = "R{:02d}".format(i)
            rooms[rid] = {
                "name": "Phòng {} (Dãy A Lầu)".format(i) if i != 12 else "Phòng 12 (Tiếng Anh)",
                "zone": "Cổng & Dãy A",
                "access": "unlock_by_subject",
                "pos": (0.833, a_right_y[i - 7]),
                "bg_fallback": None if i == 12 else "classroom_a",
            }

        # R13..R26: Phòng 13 - 26 (Dãy C: mở 17h-00h, phong ấn sau 00h)
        c_right_y = [0.667, 0.622, 0.576, 0.529, 0.461, 0.414, 0.367, 0.320]
        for i in range(13, 21):
            rid = "R{:02d}".format(i)
            rooms[rid] = {
                "name": "Phòng {} (Dãy C Trệt)".format(i) if i != 13 else "Phòng 13 (Công nghệ - NN)",
                "zone": "Dãy C",
                "access": "day_only",
                "pos": (0.297, c_right_y[i - 13]),
                "bg_fallback": None if i == 13 else "classroom_c",
            }
        c_left_y = [0.320, 0.367, 0.414, 0.461, 0.529, 0.576]
        for i in range(21, 27):
            rid = "R{:02d}".format(i)
            rooms[rid] = {
                "name": "Phòng {} (Dãy C Lầu)".format(i) if i != 24 else "Phòng 24 (Địa Lý)",
                "zone": "Dãy C",
                "access": "day_only",
                "pos": (0.239, c_left_y[i - 21]),
                "bg_fallback": None if i == 24 else "classroom_c",
            }

        # R27..R31: Phòng 30 - 34 (Dãy D: luôn đóng, R32..R35 bỏ không nối đường)
        d_right_y = [0.622, 0.576, 0.530, 0.461, 0.414]
        for idx, i in enumerate(range(27, 32)):
            rid = "R{:02d}".format(i)
            rooms[rid] = {
                "name": "Phòng {} (Dãy D)".format(30 + idx),
                "zone": "Dãy D",
                "access": "locked_forever",
                "pos": (0.164, d_right_y[idx]),
                "bg_fallback": "classroom_d",
            }

        # R36..R60: Các phòng chức năng & chuyên môn
        special_rooms = {
            "R36": ("Phòng Kho", "Cổng & Dãy A", "door_only", (0.774, 0.295), None),
            "R37": ("Phòng Tin Dãy A", "Cổng & Dãy A", "unlock_by_subject", (0.833, 0.298), None),
            "R38": ("Phòng Bộ môn", "Cổng & Dãy A", "unlock_by_subject", (0.832, 0.667), None),
            "R39": ("Nhà xe Dãy A (CN-CN)", "Cổng & Dãy A", "day_only", (0.905, 0.468), None),
            "R40": ("Phòng Truyền thống (Lịch Sử)", "Dãy B", "unlock_by_subject", (0.434, 0.414), None),
            "R41": ("Phòng Hội đồng", "Dãy B", "locked_forever", (0.434, 0.460), None),
            "R42": ("Phòng Y tế", "Dãy B", "locked_forever", (0.434, 0.542), None),
            "R43": ("Phòng Hiệu trưởng", "Dãy B", "locked_forever", (0.434, 0.566), None),
            "R44": ("Văn phòng Đảng ủy", "Dãy B", "locked_forever", (0.434, 0.590), None),
            "R45": ("Phòng Kế toán", "Dãy B", "locked_forever", (0.434, 0.612), None),
            "R46": ("Phòng Phó hiệu trưởng", "Dãy B", "locked_forever", (0.434, 0.635), None),
            "R47": ("Phòng Giáo vụ", "Dãy B", "locked_forever", (0.434, 0.667), None),
            "R48": ("Phòng Vi tính Dãy B", "Dãy B", "locked_forever", (0.376, 0.646), None),
            "R49": ("Thư viện Dãy B", "Dãy B", "locked_forever", (0.376, 0.562), None),
            "R50": ("Hội trường B (KT-PL)", "Dãy B", "no_interior_curse", (0.376, 0.436), None),
            "R51": ("Khu vệ sinh Dãy C", "Dãy D", "always_open", (0.105, 0.781), "wc_common"),
            "R52": ("Khu vệ sinh Dãy D", "Dãy D", "always_open", (0.106, 0.188), "wc_common"),
            "R53": ("Đại Thính Đường (Toán)", "Dãy trên", "unlock_by_subject", (0.268, 0.188), None),
            "R54": ("Cổng Phụ", "Dãy trên", "door_only", (0.405, 0.153), None),
            "R55": ("Phòng Thí nghiệm Hóa", "Dãy trên", "unlock_by_subject", (0.516, 0.200), None),
            "R56": ("Phòng Thí nghiệm Sinh", "Dãy trên", "unlock_by_subject", (0.588, 0.200), None),
            "R57": ("Phòng STEM", "Dãy trên", "always_open", (0.586, 0.178), "R57_1"),
            "R58": ("Phòng Thí nghiệm Lý", "Dãy trên", "unlock_by_subject", (0.518, 0.178), None),
            "R59": ("Thư viện Dãy trên (Ngữ Văn)", "Dãy trên", "unlock_by_subject", (0.713, 0.178), None),
            "R60": ("Khu vệ sinh Dãy A", "Cổng & Dãy A", "always_open", (0.893, 0.189), "wc_common"),
        }
        for rid, (rname, rzone, raccess, rpos, rfb) in special_rooms.items():
            rooms[rid] = {
                "name": rname,
                "zone": rzone,
                "access": raccess,
                "pos": rpos,
                "bg_fallback": rfb,
            }

        for rid in rooms:
            rooms[rid]["exits"] = [pid for pid, pdata in PLACES.items() if rid in pdata["rooms"]]
        return rooms

    ROOMS = _build_rooms()

    SUBJECT_META = {
        "stem_tutorial": {
            "name": "Bài kiểm tra nháp (STEM)",
            "room": "R57",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["ly", "van"],
            "unlocks_rooms": ["R57"],
        },
        "van": {
            "name": "Ngữ Văn",
            "room": "R59",
            "mandatory": True,
            "digit_idx": 0,
            "digit_char": "2",
            "unlocks_subjects": ["tin", "anh"],
            "unlocks_rooms": ["R59"],
        },
        "anh": {
            "name": "Tiếng Anh",
            "room": "R12",
            "mandatory": True,
            "digit_idx": 1,
            "digit_char": "5",
            "unlocks_subjects": ["su"],
            "unlocks_rooms": ["R07", "R08", "R09", "R10", "R11", "R12", "R38"],
        },
        "su": {
            "name": "Lịch Sử",
            "room": "R40",
            "mandatory": True,
            "digit_idx": 2,
            "digit_char": "1",
            "unlocks_subjects": ["toan", "ktpl"],
            "unlocks_rooms": ["R40"],
        },
        "toan": {
            "name": "Toán Học",
            "room": "R53",
            "mandatory": True,
            "digit_idx": 3,
            "digit_char": "2",
            "unlocks_subjects": ["dia", "cn_nn"],
            "unlocks_rooms": ["R53"],
        },
        "ly": {
            "name": "Vật Lý",
            "room": "R58",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["hoa"],
            "unlocks_rooms": ["R58"],
        },
        "hoa": {
            "name": "Hóa Học",
            "room": "R55",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["sinh"],
            "unlocks_rooms": ["R55"],
        },
        "sinh": {
            "name": "Sinh Học",
            "room": "R56",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": [],
            "unlocks_rooms": ["R56"],
        },
        "tin": {
            "name": "Tin Học",
            "room": "R37",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["cn_cn"],
            "unlocks_rooms": ["R01", "R02", "R03", "R04", "R05", "R06", "R37"],
        },
        "cn_cn": {
            "name": "Công nghệ - Công nghiệp",
            "room": "R39",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": [],
            "unlocks_rooms": ["R39"],
        },
        "dia": {
            "name": "Địa Lý",
            "room": "R24",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["ktpl"],
            "unlocks_rooms": ["R21", "R22", "R23", "R24", "R25", "R26"],
        },
        "ktpl": {
            "name": "Kinh tế & Pháp luật",
            "room": "R50",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": [],
            "unlocks_rooms": [],
        },
        "cn_nn": {
            "name": "Công nghệ - Nông nghiệp",
            "room": "R13",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": [],
            "unlocks_rooms": ["R13", "R14", "R15", "R16", "R17", "R18", "R19", "R20"],
        },
    }

    ROOM_TO_SUBJECT = {meta["room"]: sid for sid, meta in SUBJECT_META.items()}

    LOOTABLE_ROOMS = {
        "R03", "R08", "R12", "R15", "R16", "R22", "R24", "R25",
        "R36", "R37", "R38", "R39", "R40", "R51", "R52", "R54",
        "R55", "R56", "R58", "R59", "R60",
    }

    def get_loc_name(loc_id):
        if loc_id in ROOMS:
            return ROOMS[loc_id]["name"]
        if loc_id in PLACES:
            return PLACES[loc_id]["name"]
        return loc_id

    def get_loc_pos(loc_id):
        if loc_id in ROOMS:
            return ROOMS[loc_id]["pos"]
        if loc_id in PLACES:
            return PLACES[loc_id]["pos"]
        return (0.5, 0.5)

    def get_room_access_state(room_id):
        """Trả về: 'curse', 'unlocked', 'door_only', 'locked_forever', 'locked_no_interior', 'locked'."""
        rdata = ROOMS.get(room_id)
        if not rdata:
            return "locked_forever"

        acc = rdata["access"]
        subj = ROOM_TO_SUBJECT.get(room_id)

        if acc == "locked_forever":
            return "locked_forever"
        if acc == "always_open":
            return "unlocked"
        if acc == "door_only":
            return "door_only"

        if subj and subj in store.known_subjects and subj not in store.solved_subjects:
            if acc == "day_only" and store.phase != "horror":
                return "unlocked"
            return "curse"

        if acc == "no_interior_curse":
            if subj and subj in store.solved_subjects:
                return "locked_no_interior"
            return "locked"

        if acc == "day_only":
            if store.phase != "horror":
                return "unlocked"
            if room_id in store.unlocked_rooms or (subj and subj in store.solved_subjects):
                return "unlocked"
            return "locked"

        if room_id in store.unlocked_rooms or (subj and subj in store.solved_subjects):
            return "unlocked"
        return "locked"

    def get_room_map_status(room_id):
        st = get_room_access_state(room_id)
        if st == "curse":
            return "known_curse"
        if st in ("unlocked", "door_only"):
            return "unlocked"
        return "locked"

    def bfs_path(start_p, end_p):
        if start_p == end_p:
            return [start_p]
        if start_p not in PLACES or end_p not in PLACES:
            return [start_p]
        visited = {start_p}
        q = deque([[start_p]])
        while q:
            path = q.popleft()
            cur = path[-1]
            for nxt in PLACES.get(cur, {}).get("connections", []):
                if nxt == end_p:
                    return path + [nxt]
                if nxt not in visited:
                    visited.add(nxt)
                    q.append(path + [nxt])
        return [start_p]

    def bfs_distance(start_p, end_p):
        p = bfs_path(start_p, end_p)
        return max(0, len(p) - 1)
