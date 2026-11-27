## Sơ đồ 23 điểm trường Quốc Học (có thể mở rộng lên R44+) và cây mở khóa 12 môn học

init -1 python:
    from collections import deque

    ROOMS = {
        # --- Khu Dãy Phòng Bộ Môn ---
        "R01": {
            "name": "Phòng STEM",
            "zone": "Dãy Bộ Môn",
            "connections": ["R02"],
            "photo_note": "2 góc rộng bao quát bàn ghế, bảng đen và cây thông Noel.",
            "always_open": True,
        },
        "R02": {
            "name": "Hành lang Dãy Bộ Môn (Tầng 2)",
            "zone": "Dãy Bộ Môn",
            "connections": ["R01", "R03", "R04", "R05", "R06"],
            "photo_note": "Lấy hết cửa các phòng Lý-Hóa-Sinh-STEM và cầu thang xuống sân.",
            "always_open": True,
        },
        "R03": {
            "name": "Phòng Vật Lý",
            "zone": "Dãy Bộ Môn",
            "connections": ["R02"],
            "photo_note": "Đứng từ mép cửa mở rộng chụp vào bàn thí nghiệm Lý.",
            "always_open": False,
        },
        "R04": {
            "name": "Phòng Hóa Học",
            "zone": "Dãy Bộ Môn",
            "connections": ["R02"],
            "photo_note": "Chụp tủ hóa chất và dãy bàn thực hành Hóa.",
            "always_open": False,
        },
        "R05": {
            "name": "Phòng Sinh Học",
            "zone": "Dãy Bộ Môn",
            "connections": ["R02"],
            "photo_note": "Chụp mô hình giải phẫu và kính hiển vi.",
            "always_open": False,
        },
        "R06": {
            "name": "Sân trước Dãy Bộ Môn",
            "zone": "Dãy Bộ Môn",
            "connections": ["R02", "R08", "R16"],
            "photo_note": "Điểm nối giữa Dãy Bộ Môn, ngã tư Thư viện/WC và Sân trường.",
            "always_open": True,
        },

        # --- Khu Thư Viện & Dãy A ---
        "R07": {
            "name": "Thư Viện",
            "zone": "Thư Viện & Dãy A",
            "connections": ["R08"],
            "photo_note": "2 tấm: góc rộng giá sách và góc gầm tủ (chứa Bài 5đ).",
            "always_open": False,
        },
        "R08": {
            "name": "Ngã tư WC & Thư Viện Dãy A",
            "zone": "Thư Viện & Dãy A",
            "connections": ["R06", "R07", "R09", "R10", "R11", "R12"],
            "photo_note": "Điểm trung gian: thấy rõ cửa WC, lối Thư viện, Nhà xe và Dãy A.",
            "always_open": True,
        },
        "R09": {
            "name": "Nhà vệ sinh Dãy A",
            "zone": "Thư Viện & Dãy A",
            "connections": ["R08"],
            "photo_note": "Góc bồn rửa tay (nơi giặt giẻ lau bảng).",
            "always_open": True,
        },
        "R10": {
            "name": "Kho dưới cầu thang Dãy A",
            "zone": "Thư Viện & Dãy A",
            "connections": ["R08"],
            "photo_note": "Kho tối chứa đồ cũ và Lọ thuốc an thần.",
            "always_open": True,
        },
        "R11": {
            "name": "Nhà xe Dãy A",
            "zone": "Thư Viện & Dãy A",
            "connections": ["R08"],
            "photo_note": "Khu nhà xe dãy A (chứa lời nguyền Công nghệ - CN).",
            "always_open": False,
        },
        "R12": {
            "name": "Hành lang Dãy A (Tầng 1)",
            "zone": "Thư Viện & Dãy A",
            "connections": ["R08", "R13", "R14", "R15"],
            "photo_note": "Thấy cửa Phòng 12, Phòng 13 và cầu thang lên Tầng 2.",
            "always_open": True,
        },
        "R13": {
            "name": "Phòng 12 (Tiếng Anh)",
            "zone": "Thư Viện & Dãy A",
            "connections": ["R12"],
            "photo_note": "Đứng sát cửa chụp bao quát bục giảng Phòng 12.",
            "always_open": False,
        },
        "R14": {
            "name": "Phòng 13 (Công nghệ - NN)",
            "zone": "Thư Viện & Dãy A",
            "connections": ["R12"],
            "photo_note": "Đứng sát cửa chụp bao quát Phòng 13.",
            "always_open": False,
        },
        "R15": {
            "name": "Phòng Vi Tính (Dãy A Tầng 2)",
            "zone": "Thư Viện & Dãy A",
            "connections": ["R12"],
            "photo_note": "Dãy máy tính và bảng chiếu phòng Tin học.",
            "always_open": False,
        },

        # --- Khu Dãy C & Trung Tâm ---
        "R16": {
            "name": "Sân Trường Trung Tâm",
            "zone": "Dãy C & Trung Tâm",
            "connections": ["R06", "R17", "R21", "R22", "R23"],
            "photo_note": "Góc rộng sân trường thấy lối Dãy C, Đại Thính Đường, Thùng rác và Cổng.",
            "always_open": True,
        },
        "R17": {
            "name": "Hành lang Dãy C",
            "zone": "Dãy C & Trung Tâm",
            "connections": ["R16", "R18", "R19", "R20"],
            "photo_note": "Hành lang nối Phòng Truyền Thống, Phòng 24 và Hội trường B.",
            "always_open": True,
        },
        "R18": {
            "name": "Phòng Truyền Thống",
            "zone": "Dãy C & Trung Tâm",
            "connections": ["R17"],
            "photo_note": "Tủ kỷ vật và bảng vàng lịch sử trường Quốc Học.",
            "always_open": False,
        },
        "R19": {
            "name": "Phòng 24 (Địa Lý)",
            "zone": "Dãy C & Trung Tâm",
            "connections": ["R17"],
            "photo_note": "Bản đồ treo tường và bục giảng Phòng 24.",
            "always_open": False,
        },
        "R20": {
            "name": "Hội Trường B (KT-PL)",
            "zone": "Dãy C & Trung Tâm",
            "connections": ["R17"],
            "photo_note": "Khán phòng và sân khấu Hội trường B.",
            "always_open": False,
        },

        # --- Khu Đặc Biệt & Lối Thoát ---
        "R21": {
            "name": "Đại Thính Đường (Toán)",
            "zone": "Đặc Biệt & Cổng",
            "connections": ["R16"],
            "photo_note": "Không gian rộng lớn của Đại Thính Đường (lời nguyền Toán).",
            "always_open": False,
        },
        "R22": {
            "name": "Khu Thùng Rác Xa",
            "zone": "Đặc Biệt & Cổng",
            "connections": ["R16"],
            "photo_note": "Góc khuất chứa thùng rác (nơi nhặt Thẻ HS bị gạch tên).",
            "always_open": True,
        },
        "R23": {
            "name": "Cổng Chính Trường Quốc Học",
            "zone": "Đặc Biệt & Cổng",
            "connections": ["R16"],
            "photo_note": "Cổng chính trường nhìn ra đường, nơi nhập mã 4 số.",
            "always_open": False,
        },
    }

    SUBJECT_META = {
        "stem_tutorial": {
            "name": "Bài kiểm tra nháp (STEM)",
            "room": "R01",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["ly", "van"],
            "unlocks_rooms": ["R01"],
        },
        "van": {
            "name": "Ngữ Văn",
            "room": "R07",
            "mandatory": True,
            "digit_idx": 0,
            "digit_char": "2",
            "unlocks_subjects": ["tin", "anh"],
            "unlocks_rooms": ["R07"],
        },
        "anh": {
            "name": "Tiếng Anh",
            "room": "R13",
            "mandatory": True,
            "digit_idx": 1,
            "digit_char": "5",
            "unlocks_subjects": ["su"],
            "unlocks_rooms": ["R13"],
        },
        "su": {
            "name": "Lịch Sử",
            "room": "R18",
            "mandatory": True,
            "digit_idx": 2,
            "digit_char": "1",
            "unlocks_subjects": ["toan", "ktpl"],
            "unlocks_rooms": ["R18"],
        },
        "toan": {
            "name": "Toán Học",
            "room": "R21",
            "mandatory": True,
            "digit_idx": 3,
            "digit_char": "2",
            "unlocks_subjects": ["dia", "cn_nn"],
            "unlocks_rooms": ["R21", "R23"],
        },
        "ly": {
            "name": "Vật Lý",
            "room": "R03",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["hoa"],
            "unlocks_rooms": ["R03"],
        },
        "hoa": {
            "name": "Hóa Học",
            "room": "R04",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["sinh"],
            "unlocks_rooms": ["R04"],
        },
        "sinh": {
            "name": "Sinh Học",
            "room": "R05",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": [],
            "unlocks_rooms": ["R05"],
        },
        "tin": {
            "name": "Tin Học",
            "room": "R15",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["cn_cn"],
            "unlocks_rooms": ["R15"],
        },
        "cn_cn": {
            "name": "Công nghệ - Công nghiệp",
            "room": "R11",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": [],
            "unlocks_rooms": ["R11"],
        },
        "dia": {
            "name": "Địa Lý",
            "room": "R19",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["ktpl"],
            "unlocks_rooms": ["R19"],
        },
        "ktpl": {
            "name": "Kinh tế & Pháp luật",
            "room": "R20",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": [],
            "unlocks_rooms": ["R20"],
        },
        "cn_nn": {
            "name": "Công nghệ - Nông nghiệp",
            "room": "R14",
            "mandatory": False,
            "digit_idx": None,
            "digit_char": None,
            "unlocks_subjects": ["su"],
            "unlocks_rooms": ["R14"],
        },
    }

    ROOM_TO_SUBJECT = {meta["room"]: sid for sid, meta in SUBJECT_META.items()}

    ZONE_ORDER = [
        "Dãy Bộ Môn",
        "Thư Viện & Dãy A",
        "Dãy C & Trung Tâm",
        "Đặc Biệt & Cổng",
    ]

    def get_room_map_status(room_id):
        subj = ROOM_TO_SUBJECT.get(room_id)
        if subj and subj in store.known_subjects and subj not in store.solved_subjects:
            return "known_curse"
        if room_id == "R23":
            return "unlocked" if store.gate_unlocked else "locked"
        if room_id in store.unlocked_rooms or ROOMS.get(room_id, {}).get("always_open"):
            return "unlocked"
        if subj and subj in store.solved_subjects:
            return "unlocked"
        return "locked"

    def bfs_distance(start_id, end_id):
        if start_id == end_id:
            return 0
        visited = {start_id}
        q = deque([(start_id, 0)])
        while q:
            cur, dist = q.popleft()
            for nxt in ROOMS.get(cur, {}).get("connections", []):
                if nxt == end_id:
                    return dist + 1
                if nxt not in visited:
                    visited.add(nxt)
                    q.append((nxt, dist + 1))
        return 3
