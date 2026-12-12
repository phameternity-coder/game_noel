## ============================================================================
## ỨNG DỤNG ẢNH (GALLERY) — Kho ảnh trường Quốc Học & Kỷ niệm trực nhật
## ============================================================================

init python:
    GALLERY_CATEGORIES = ["Tất cả", "Ảnh đẹp", "Kỷ niệm", "Nhân vật", "Hint", "Bí ẩn"]

    PHONE_GALLERY_PHOTOS = [
        {
            "id": "demo_school",
            "title": "Sân trường Quốc Học",
            "category": "Ảnh đẹp",
            "caption": "Khoảnh khắc yên bình dưới cơn mưa nhẹ trước giờ trực nhật.",
            "image": "gui/main_menu.jpg",
        },
        {
            "id": "demo_map_note",
            "title": "Sơ đồ khuôn viên trường",
            "category": "Hint",
            "caption": "Bản đồ các dãy phòng A, B, C, D và sân trung tâm — hữu ích khi tìm đường ban đêm.",
            "image": "images/ui/school_map.webp",
        },
        {
            "id": "cg_gate_dawn",
            "title": "Cổng trường lúc bình minh",
            "category": "Ảnh đẹp",
            "caption": "Cổng chính Quốc Học Quy Nhơn trong ánh sáng sớm mai.",
            "image": "images/cg/gate_dawn.webp",
        },
        {
            "id": "cg_gate_noon",
            "title": "Cổng trường buổi trưa",
            "category": "Ảnh đẹp",
            "caption": "Nắng trưa chiếu qua hàng cây trước cổng trường.",
            "image": "images/cg/gate_noon.webp",
        },
        {
            "id": "cg_classroom_morning",
            "title": "Lớp học buổi sáng",
            "category": "Kỷ niệm",
            "caption": "Buổi học cuối cùng trước kỳ nghỉ Giáng sinh và kỳ thi học kỳ I.",
            "image": "images/cg/classroom_morning.webp",
        },
        {
            "id": "cg_pb3_morning",
            "title": "Hành lang dãy B sáng sớm",
            "category": "Ảnh đẹp",
            "caption": "Dãy phòng B yên ắng trước giờ vào lớp.",
            "image": "images/cg/PB3_morning.webp",
        },
        {
            "id": "bg_pt14_afternoon",
            "title": "Sân giữa buổi chiều",
            "category": "Ảnh đẹp",
            "caption": "Khuôn viên sân trung tâm khi học sinh đã ra về gần hết.",
            "image": "images/bg/afternoon/PT14.webp",
        },
        {
            "id": "bg_r57_afternoon",
            "title": "Phòng STEM (R57) buổi chiều",
            "category": "Kỷ niệm",
            "caption": "Căn phòng nơi cả nhóm chuẩn bị cây thông Noel cho sự kiện 25/12.",
            "image": "images/bg/afternoon/R57_1.webp",
        },
        {
            "id": "bg_r57_before",
            "title": "R57 trước giờ trang trí",
            "category": "Kỷ niệm",
            "caption": "Không gian phòng STEM khi màn đêm vừa buông xuống.",
            "image": "images/bg/night/R57_before.webp",
        },
        {
            "id": "bg_r57_after",
            "title": "Cây thông Noel trong R57",
            "category": "Kỷ niệm",
            "caption": "Thành quả trang trí lấp lánh của CLB STEM sau buổi trực nhật.",
            "image": "images/bg/night/R57_after.webp",
        },
        {
            "id": "sp_friend",
            "title": "Bạn cùng trực nhật",
            "category": "Nhân vật",
            "caption": "Người bạn đồng hành trong buổi chiều trực nhật ở phòng STEM.",
            "image": "images/sprites/friend_normal.webp",
        },
        {
            "id": "sp_new_student",
            "title": "Thành viên CLB STEM",
            "category": "Nhân vật",
            "caption": "Gương mặt quen thuộc luôn năng nổ trong các hoạt động của CLB.",
            "image": "images/sprites/new_student_vuon_vai.webp",
        },
        {
            "id": "sp_teacher",
            "title": "Cô giáo phụ trách",
            "category": "Nhân vật",
            "caption": "Người giao nhiệm vụ trực nhật và nhắc nhở giờ giấc trước khi về.",
            "image": "images/sprites/teacher_cross.webp",
        },
        {
            "id": "bg_pgate_night",
            "title": "Cổng trường về đêm",
            "category": "Hint",
            "caption": "Cánh cổng sắt đã khóa chặt — mật mã gắn liền với bốn môn học chính.",
            "image": "images/bg/night/PGATE.webp",
        },
        {
            "id": "bg_r57_horror",
            "title": "R57 lúc nửa đêm...",
            "category": "Bí ẩn",
            "caption": "Bức ảnh nhòe nhiễu lạ thường chụp lại phòng STEM sau 00:00.",
            "image": "images/bg/horror/R57_1.webp",
        },
        {
            "id": "sp_ghost",
            "title": "Bóng hình trong hành lang",
            "category": "Bí ẩn",
            "caption": "Một tấm ảnh không rõ ai đã chụp lại trong máy...",
            "image": "images/sprites/ghost_smile.webp",
        },
    ]

    def get_filtered_gallery_photos(cat):
        if not cat or cat == "Tất cả":
            return PHONE_GALLERY_PHOTOS
        return [p for p in PHONE_GALLERY_PHOTOS if p.get("category") == cat]


screen phone_app_gallery():
    default selected_photo_idx = None
    default selected_category = "Tất cả"
    $ _filtered_photos = get_filtered_gallery_photos(selected_category)

    vbox:
        spacing 8
        xfill True
        yfill True

        ## Thanh tiêu đề App Ảnh
        hbox:
            xfill True
            ysize 36
            text "THƯ VIỆN ẢNH" font "fonts/Lora-Bold.ttf" size 21 color ("#ff8c99" if phase == "horror" else "#f3c969") bold True yalign 0.5 substitute False
            if selected_photo_idx is not None:
                textbutton "← Danh sách":
                    style "hud_btn_pill"
                    action SetScreenVariable("selected_photo_idx", None)
                    xalign 1.0
                    yalign 0.5
                    padding (12, 5)
                    text_size 14
            else:
                text "{} ảnh".format(len(_filtered_photos)) size 13 color "#94a3b8" xalign 1.0 yalign 0.5 substitute False

        if selected_photo_idx is not None and 0 <= selected_photo_idx < len(_filtered_photos):
            ## Chế độ xem chi tiết 1 ảnh
            $ _p = _filtered_photos[selected_photo_idx]
            frame:
                background "#0f172ae6"
                xfill True
                ysize 696
                padding (12, 12)

                vbox:
                    spacing 10
                    xfill True
                    yfill True
                    text _p["title"] size 18 color "#fef08a" bold True substitute False
                    text "Thể loại: {}".format(_p["category"]) size 13 color "#38bdf8" substitute False

                    frame:
                        background "#020617"
                        xsize 408
                        ysize 440
                        padding (4, 4)
                        clipping True
                        xalign 0.5
                        if renpy.loadable(_p["image"]):
                            add Transform(_p["image"], fit="contain", xysize=(400, 432)) xalign 0.5 yalign 0.5
                        else:
                            text "Chưa có file ảnh:\n{}".format(_p["image"]) size 15 color "#94a3b8" xalign 0.5 yalign 0.5 text_align 0.5 substitute False

                    text _p["caption"] size 15 color "#e2e8f0" substitute False

                    hbox:
                        spacing 10
                        xfill True
                        yalign 1.0
                        textbutton "← Ảnh trước":
                            style "hud_btn_pill"
                            action SetScreenVariable("selected_photo_idx", (selected_photo_idx - 1) % len(_filtered_photos))
                            xfill True
                            padding (10, 8)
                            text_size 14
                            text_xalign 0.5
                        textbutton "Ảnh sau →":
                            style "hud_btn_pill"
                            action SetScreenVariable("selected_photo_idx", (selected_photo_idx + 1) % len(_filtered_photos))
                            xfill True
                            padding (10, 8)
                            text_size 14
                            text_xalign 0.5

        else:
            ## Thanh lọc thể loại
            viewport:
                scrollbars None
                xfill True
                ysize 34
                hbox:
                    spacing 6
                    for cat in GALLERY_CATEGORIES:
                        $ _is_cat = (selected_category == cat)
                        textbutton cat:
                            action [SetScreenVariable("selected_category", cat), SetScreenVariable("selected_photo_idx", None)]
                            background Solid("#f3c969" if _is_cat else "#1e293b")
                            hover_background Solid("#fde047" if _is_cat else "#334155")
                            padding (10, 5)
                            text_size 12
                            text_bold _is_cat
                            text_color ("#0f172a" if _is_cat else "#e2e8f0")

            ## Chế độ lưới thumbnail ảnh
            viewport:
                scrollbars "vertical"
                mousewheel True
                vscrollbar_unscrollable "hide"
                vscrollbar_xsize 6
                ysize 652
                xfill True

                vpgrid:
                    cols 2
                    spacing 10
                    xfill True

                    for idx, item in enumerate(_filtered_photos):
                        button:
                            style "hud_btn_pill"
                            xysize (206, 178)
                            padding (8, 8)
                            action SetScreenVariable("selected_photo_idx", idx)

                            vbox:
                                spacing 6
                                xfill True
                                frame:
                                    background "#020617"
                                    xsize 190
                                    ysize 114
                                    padding (2, 2)
                                    clipping True
                                    if renpy.loadable(item["image"]):
                                        $ _thumb_fit = "contain" if item["image"].startswith("images/sprites/") else "cover"
                                        add Transform(item["image"], fit=_thumb_fit, xysize=(186, 110)) xalign 0.5 yalign 0.5
                                    else:
                                        text "?" size 28 color "#64748b" xalign 0.5 yalign 0.5 substitute False
                                text item["title"] size 13 color "#f8fafc" bold True substitute False
                                text item["category"] size 12 color "#38bdf8" substitute False
