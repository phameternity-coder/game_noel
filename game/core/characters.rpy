## Khai báo nhân vật, phím tắt VN và ảnh CG/Sprite động

define mc = Character("Bạn", color="#90e0ef")
define gv = Character("Thầy giáo", color="#ffb703")
define ban = Character("Bạn Cùng Bàn", color="#8ecae6")
define ai_do = Character("???", color="#e63946", what_italic=True)
define hs_moi = Character("Học sinh nào đó", color="#a8dadc")
define sys = Character("Hệ Thống", color="#ffd166")

init python:
    if "K_z" not in config.keymap["dismiss"]:
        config.keymap["dismiss"].append("K_z")
    if "K_x" not in config.keymap["dismiss"]:
        config.keymap["dismiss"].append("K_x")

## Sprites người thật (CLB đóng) — tự động lấy ảnh thật nếu có
image teacher angry = DynamicDisplayable(_dyn_sprite, "teacher", "angry", "Thầy Giám Thị", "#ffb703")
image teacher cross = DynamicDisplayable(_dyn_sprite, "teacher", "cross", "Thầy Giám Thị (Khoanh tay)", "#ffb703")
image friend normal = DynamicDisplayable(_dyn_sprite, "friend", "normal", "Bạn Cùng Bàn", "#8ecae6")
image friend mad = DynamicDisplayable(_dyn_sprite, "friend", "mad", "Bạn Cùng Bàn (Cay cú)", "#f77f00")
image friend serious = DynamicDisplayable(_dyn_sprite, "friend", "serious", "Bạn Cùng Bàn (Nghiêm túc)", "#a8dadc")
image ghost crying = DynamicDisplayable(_dyn_sprite, "ghost", "crying", "??? (Linh hồn năm xưa)", "#e63946")
image ghost jumpscare = DynamicDisplayable(_dyn_sprite, "ghost", "jumpscare", "??? (Hù dọa)", "#e63946")
image ghost smile = DynamicDisplayable(_dyn_sprite, "ghost", "smile", "??? (Mỉm cười tan biến)", "#cbd5e1")
image new_student normal = DynamicDisplayable(_dyn_sprite, "new_student", "normal", "Học Sinh Mới", "#a8dadc")

## Event CGs & Ending CGs
image cg morning_desk = DynamicDisplayable(_dyn_cg, "morning_desk", "Cảnh 1: Mơ màng tỉnh giấc", "Mặt bàn học mờ ảo lúc ngủ gật trong giờ ôn thi.", "morning")
image cg morning_teacher = DynamicDisplayable(_dyn_cg, "morning_teacher", "Cảnh 2: Thầy giáo gọi dậy", "Ngước lên bục giảng kín công thức, thầy đang chỉ tay cau có.", "morning")
image cg noon_gate = DynamicDisplayable(_dyn_cg, "noon_gate", "Cảnh 3: Ra về lúc giữa trưa", "Cổng trường nắng gắt, học sinh đeo balo ra về.", "morning")
image cg stem_zoom = DynamicDisplayable(_dyn_cg, "stem_zoom", "Chiều 17h: Bước vào phòng STEM", "Chuỗi tiến vào phòng STEM lộn xộn trước khi trang trí.", "afternoon")
image cg ending_true = DynamicDisplayable(_dyn_cg, "ending_true", "TRUE ENDING — Ánh sáng phòng thi", "Thoát khỏi trường trước 6h45, vượt qua cả đề thi lẫn lời nguyền.", "morning")
image cg ending_survival = DynamicDisplayable(_dyn_cg, "ending_survival", "SURVIVAL ENDING — Sống sót qua đêm", "Kịp ra khỏi trường, vượt qua các môn chính nhưng còn vài môn bỏ lỡ.", "morning")
image cg ending_bad = DynamicDisplayable(_dyn_cg, "ending_bad", "BAD ENDING — Mắc kẹt vĩnh viễn", "06h45 trong làn sương đỏ sẫm. Bàn tay lạnh ngắt đặt lên vai...", "horror")
image cg ending_hidden = DynamicDisplayable(_dyn_cg, "ending_hidden", "HIDDEN ENDING — Người gác đêm mới", "Linh hồn năm xưa tan thành tuyết. Đôi mắt bạn ánh lên sắc đỏ...", "horror")
