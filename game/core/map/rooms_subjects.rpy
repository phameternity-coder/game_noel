## School rooms (56) and 12+1 curse unlock tree

init -1 python:
    def _build_rooms():
        rooms = {}
        # R01..R12: Phòng 1 - 12 (Dãy A)
        a_left_y = [0.6761, 0.6103, 0.5445, 0.4772, 0.4100, 0.3427]
        for i in range(1, 7):
            rid = "R{:02d}".format(i)
            rooms[rid] = {
                "name": "Phòng {}".format(i),
                "zone": "Cổng & Dãy A",
                "access": "unlock_by_subject",
                "pos": (0.8090, a_left_y[i - 1]),
                "bg_fallback": "classroom_a",
            }
        a_right_y = [0.3427, 0.4100, 0.4772, 0.5445, 0.6103, 0.6761]
        for i in range(7, 13):
            rid = "R{:02d}".format(i)
            rooms[rid] = {
                "name": "Phòng {}".format(i),
                "zone": "Cổng & Dãy A",
                "access": "unlock_by_subject",
                "pos": (0.8755, a_right_y[i - 7]),
                "bg_fallback": None if i == 12 else "classroom_a",
            }

        # R13..R26: Phòng 13 - 26 (Dãy C: mở 17h-00h, phong ấn sau 00h)
        c_right_y = [0.7741, 0.7083, 0.6410, 0.5723, 0.4729, 0.4041, 0.3354, 0.2666]
        for i in range(13, 21):
            rid = "R{:02d}".format(i)
            rooms[rid] = {
                "name": "Phòng {}".format(i),
                "zone": "Dãy C",
                "access": "day_only",
                "pos": (0.2715, c_right_y[i - 13]),
                "bg_fallback": None if i == 13 else "classroom_c",
            }
        c_left_y = [0.2666, 0.3354, 0.4041, 0.4729, 0.5723, 0.6410]
        for i in range(21, 27):
            rid = "R{:02d}".format(i)
            rooms[rid] = {
                "name": "Phòng {}".format(i),
                "zone": "Dãy C",
                "access": "day_only",
                "pos": (0.2062, c_left_y[i - 21]),
                "bg_fallback": None if i == 24 else "classroom_c",
            }

        # R27..R31: Phòng 30 - 34 (Dãy D: luôn đóng, R32..R35 bỏ không nối đường)
        d_right_y = [0.7083, 0.6410, 0.5738, 0.4729, 0.4041]
        for idx, i in enumerate(range(27, 32)):
            rid = "R{:02d}".format(i)
            rooms[rid] = {
                "name": "Phòng {}".format(30 + idx),
                "zone": "Dãy D",
                "access": "locked_forever",
                "pos": (0.1217, d_right_y[idx]),
                "bg_fallback": "classroom_d",
            }

        # R36..R60: Các phòng chức năng & chuyên môn
        special_rooms = {
            "R36": ("Phòng Kho", "Cổng & Dãy A", "door_only", (0.8090, 0.2301), None),
            "R37": ("Phòng Tin Dãy A", "Cổng & Dãy A", "unlock_by_subject", (0.8755, 0.2345), None),
            "R38": ("Phòng Bộ môn", "Cổng & Dãy A", "unlock_by_subject", (0.8743, 0.7741), None),
            "R39": ("Nhà xe Dãy A", "Cổng & Dãy A", "day_only", (0.9566, 0.4831), None),
            "R40": ("Phòng Truyền thống", "Dãy B", "unlock_by_subject", (0.4259, 0.4041), None),
            "R41": ("Phòng Hội đồng", "Dãy B", "locked_forever", (0.4259, 0.4714), None),
            "R42": ("Phòng Y tế", "Dãy B", "locked_forever", (0.4259, 0.5913), None),
            "R43": ("Phòng Hiệu trưởng", "Dãy B", "locked_forever", (0.4259, 0.6264), None),
            "R44": ("Văn phòng Đảng ủy", "Dãy B", "locked_forever", (0.4259, 0.6615), None),
            "R45": ("Phòng Kế toán", "Dãy B", "locked_forever", (0.4259, 0.6937), None),
            "R46": ("Phòng Phó hiệu trưởng", "Dãy B", "locked_forever", (0.4259, 0.7273), None),
            "R47": ("Phòng Giáo vụ", "Dãy B", "locked_forever", (0.4259, 0.7741), None),
            "R48": ("Phòng Vi tính Dãy B", "Dãy B", "locked_forever", (0.3606, 0.7434), None),
            "R49": ("Thư viện Dãy B", "Dãy B", "locked_forever", (0.3606, 0.6206), None),
            "R50": ("Hội trường B", "Dãy B", "no_interior_curse", (0.3606, 0.4363), None),
            "R51": ("Khu vệ sinh Dãy C", "Dãy D", "always_open", (0.0552, 0.9409), "PD1"),
            "R52": ("Khu vệ sinh Dãy D", "Dãy D", "always_open", (0.0563, 0.0736), None),
            "R53": ("Đại Thính Đường", "Dãy trên", "unlock_by_subject", (0.2389, 0.0736), None),
            "R54": ("Cổng Phụ", "Dãy trên", "door_only", (0.3932, 0.0224), None),
            "R55": ("Phòng Thí nghiệm Hóa", "Dãy trên", "unlock_by_subject", (0.5183, 0.0911), None),
            "R56": ("Phòng Thí nghiệm Sinh", "Dãy trên", "unlock_by_subject", (0.5994, 0.0911), None),
            "R57": ("Phòng STEM", "Dãy trên", "always_open", (0.5972, 0.0590), "R57_1"),
            "R58": ("Phòng Thí nghiệm Lý", "Dãy trên", "unlock_by_subject", (0.5206, 0.0590), None),
            "R59": ("Thư viện", "Dãy trên", "unlock_by_subject", (0.7403, 0.0590), None),
            "R60": ("Khu vệ sinh Dãy A", "Cổng & Dãy A", "always_open", (0.9431, 0.0750), None),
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
            "name": "Bài kiểm tra nháp",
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
            "unlocks_subjects": ["anh"],
            "unlocks_rooms": ["R59"],
        },
        "anh": {
            "name": "Tiếng Anh",
            "room": "R12",
            "mandatory": True,
            "digit_idx": 1,
            "digit_char": "5",
            "unlocks_subjects": ["su", "tin"],
            "unlocks_rooms": ["R07", "R08", "R09", "R10", "R11", "R12"],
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
            "unlocks_subjects": ["dia", "hoa"],
            "unlocks_rooms": ["R53"],
        },
        "ly": {
            "name": "Vật Lý",
            "room": "R58",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["hoa", "tin"],
            "unlocks_rooms": ["R58"],
        },
        "hoa": {
            "name": "Hóa Học",
            "room": "R55",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["sinh", "cn_nn"],
            "unlocks_rooms": ["R55"],
        },
        "sinh": {
            "name": "Sinh Học",
            "room": "R56",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["cn_cn", "ktpl"],
            "unlocks_rooms": ["R56"],
        },
        "tin": {
            "name": "Tin Học",
            "room": "R37",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["dia", "cn_cn"],
            "unlocks_rooms": ["R01", "R02", "R03", "R04", "R05", "R06", "R37"],
        },
        "cn_cn": {
            "name": "Công nghệ - Lý",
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
            "unlocks_subjects": ["ktpl", "hoa"],
            "unlocks_rooms": ["R21", "R22", "R23", "R24", "R25", "R26"],
        },
        "ktpl": {
            "name": "Kinh tế & Pháp luật",
            "room": "R50",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["cn_nn", "dia"],
            "unlocks_rooms": [],
        },
        "cn_nn": {
            "name": "Công nghệ - Hóa",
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
        "R02", "R03", "R08", "R10", "R12", "R13", "R15", "R16", "R19",
        "R22", "R23", "R24", "R25", "R36", "R37", "R38", "R39", "R40",
        "R51", "R52", "R53", "R54", "R55", "R56", "R58", "R59", "R60",
    }
