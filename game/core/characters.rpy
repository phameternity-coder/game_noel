## Khai báo nhân vật, âm thanh chạy chữ, phím tắt VN và ảnh CG/Sprite động

init -1 python:
    renpy.music.register_channel("textbleep", mixer="sfx", loop=True)

    def _make_bleep_cb(bleep_name):
        def _cb(event, interact=True, **kwargs):
            if event in ("slow_done", "end"):
                renpy.music.stop(channel="textbleep")
                return
            if not interact or event != "show":
                return
            if preferences.text_cps > 0 and not renpy.is_skipping():
                path = resolve_asset("audio/sfx/textbleep/{}".format(bleep_name), AUDIO_EXTS)
                if path:
                    renpy.music.play(path, channel="textbleep", loop=True)
        return _cb

define mc = Character("Bạn", color="#90e0ef", callback=_make_bleep_cb("main_say"))
define gv = Character("Thầy giáo", color="#ffb703", callback=_make_bleep_cb("teacher"))
define ban = Character("Bạn Cùng Bàn", color="#8ecae6", callback=_make_bleep_cb("friend"))
define ai_do = Character("???", color="#e63946", what_italic=True, callback=_make_bleep_cb("ghost"))
define hs_moi = Character("Học sinh nào đó", color="#a8dadc", callback=_make_bleep_cb("new_student"))
define sys = Character("Hệ Thống", color="#ffd166", callback=_make_bleep_cb("chung"))
define narrator = Character(kind=_narrator, callback=_make_bleep_cb("main_think"))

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
image new_student sad = DynamicDisplayable(_dyn_sprite, "new_student", "sad", "Học Sinh Mới (Bị la)", "#a8dadc")
image new_student look = DynamicDisplayable(_dyn_sprite, "new_student", "look", "Học Sinh Mới (Ngán ngẩm)", "#a8dadc")
image new_student vuon_vai = DynamicDisplayable(_dyn_sprite, "new_student", "vuon_vai", "Học Sinh Mới (Vươn vai)", "#a8dadc")

## Event CGs & Ending CGs
image cg morning_desk = DynamicDisplayable(_dyn_cg, "morning_desk", "Cảnh 1: Mơ màng tỉnh giấc", "Mặt bàn học mờ ảo lúc ngủ gật trong giờ ôn thi.", "morning")
image cg morning_teacher = DynamicDisplayable(_dyn_cg, "morning_teacher", "Cảnh 2: Thầy giáo gọi dậy", "Ngước lên bục giảng kín công thức, thầy đang chỉ tay cau có.", "morning")
image cg noon_gate = DynamicDisplayable(_dyn_cg, "noon_gate", "Cảnh 3: Ra về lúc giữa trưa", "Cổng trường nắng gắt, học sinh đeo balo ra về.", "morning")
image cg stem_zoom = DynamicDisplayable(_dyn_cg, "stem_zoom", "Chiều 17h: Bước vào phòng STEM", "Chuỗi tiến vào phòng STEM lộn xộn trước khi trang trí.", "afternoon")
image cg ending_true = DynamicDisplayable(_dyn_cg, "ending_true", "TRUE ENDING — Ánh sáng phòng thi", "Thoát khỏi trường trước 6h45, vượt qua cả đề thi lẫn lời nguyền.", "morning")
image cg ending_survival = DynamicDisplayable(_dyn_cg, "ending_survival", "SURVIVAL ENDING — Sống sót qua đêm", "Kịp ra khỏi trường, vượt qua các môn chính nhưng còn vài môn bỏ lỡ.", "morning")
image cg ending_bad = DynamicDisplayable(_dyn_cg, "ending_bad", "BAD ENDING — Mắc kẹt vĩnh viễn", "06h45 trong làn sương đỏ sẫm. Bàn tay lạnh ngắt đặt lên vai...", "horror")
image cg ending_hidden = DynamicDisplayable(_dyn_cg, "ending_hidden", "HIDDEN ENDING — Người gác đêm mới", "Linh hồn năm xưa tan thành tuyết. Đôi mắt bạn ánh lên sắc đỏ...", "horror")
image cg ending_h2so4 = DynamicDisplayable(_dyn_cg, "ending_h2so4", "H2SO4 ENDING — Hóa chất mất nhãn", "Đừng bao giờ uống thử dung dịch không nhãn trong phòng thí nghiệm Hóa...", "horror")
image cg epilogue_stairs_b = DynamicDisplayable(_dyn_cg, "epilogue_stairs_b", "Epilogue: Trước cầu thang Dãy B", "Khung cảnh buổi sáng trước cầu thang Dãy B.", "morning")
image cg epilogue_stem_front = DynamicDisplayable(_dyn_cg, "epilogue_stem_front", "Epilogue: Trước dãy phòng STEM", "Buổi chiều muộn trước dãy phòng STEM.", "afternoon")

transform epilogue_left:
    xpos 0.25 xanchor 0.5 ypos 1.0 yanchor 1.0

transform epilogue_right:
    xpos 0.75 xanchor 0.5 ypos 1.0 yanchor 1.0
