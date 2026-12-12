## ============================================================================
## ỨNG DỤNG ẢNH (GALLERY) - Dành cho team mở rộng tiếp
## ============================================================================
## Hướng dẫn nhanh:
## - Screen này được nhúng bên trong khung điện thoại dọc (vùng hiển thị: 432 x 742 px).
## - Người dùng có thể xem ảnh chụp đẹp, ảnh buồn cười, hint (manh mối) hoặc easter egg.
## - Bạn có thể mở rộng danh sách `PHONE_GALLERY_PHOTOS` hoặc thêm điều kiện mở khóa
##   dựa trên biến global như `phase`, `known_subjects`, `solved_subjects`, `found_hidden_items`.
## - Quay về màn hình chính điện thoại bằng: SetVariable("phone_open_app", "home")

init python:
    ## Mẫu dữ liệu danh sách ảnh. Thay đường dẫn `"image"` thành ảnh thật trong game/images/...
    ## "category": "all" / "meme" / "hint" / "easter_egg"
    ## "unlocked_if": hàm hoặc biểu thức kiểm tra điều kiện mở (None = luôn mở)
    PHONE_GALLERY_PHOTOS = [
        {
            "id": "demo_school",
            "title": "Sân trường Quốc Học",
            "category": "Kỷ niệm",
            "caption": "Khoảnh khắc yên bình trước giờ trực nhật.",
            "image": "gui/main_menu.jpg",
        },
        {
            "id": "demo_map_note",
            "title": "Sơ đồ trường học",
            "category": "Ghi chú",
            "caption": "Sơ đồ các dãy phòng. Ký hiệu (!) đánh dấu nơi đang bị phong ấn.",
            "image": "images/ui/school_map.webp",
        },
        {
            "id": "noon_gate",
            "title": "Cổng trường ban trưa",
            "category": "Kỷ niệm",
            "caption": "Nắng trưa gay gắt trước cổng trường - thật khác hẳn màn đêm lạnh lẽo.",
            "image": "images/cg/gate_noon.webp",
        },
        {
            "id": "stem_tree",
            "title": "Cây thông phòng STEM",
            "category": "Trực nhật",
            "caption": "Đèn LED và ngôi sao trên đỉnh cây. Phía trên có thứ gì đó phản chiếu ánh sáng.",
            "image": "images/bg/night/R57_after.webp",
        },
    ]

    PHONE_GALLERY_SECRET = {
        "id": "midnight_0000",
        "title": "Ảnh chụp lúc 00:00",
        "category": "Bí mật",
        "caption": "Bạn không nhớ mình đã bấm máy lúc nửa đêm. Ánh đèn trên cây trông khác hẳn.",
        "image": "images/bg/horror/R57_2.webp",
        "horror_tint": True,
    }


screen phone_app_gallery(selected_photo_idx=None):
    $ _photos = list(PHONE_GALLERY_PHOTOS)
    if ee_gallery_extra_unlocked(phase, cleaned_star, found_hidden_items, persistent.achievements):
        $ _photos.append(PHONE_GALLERY_SECRET)

    vbox:
        spacing 10
        xfill True
        yfill True

        ## Thanh tiêu đề App Ảnh
        hbox:
            xfill True
            ysize 38
            text _("THƯ VIỆN ẢNH") font "fonts/Lora-Bold.ttf" size 23 color ("#ff8c99" if phase == "horror" else "#f3c969") bold True yalign 0.5
            if selected_photo_idx is not None:
                textbutton _("← Danh sách"):
                    style "hud_btn_pill"
                    action SetScreenVariable("selected_photo_idx", None)
                    xalign 1.0
                    yalign 0.5
                    padding (12, 6)
                    text_size 17

        if selected_photo_idx is not None and 0 <= selected_photo_idx < len(_photos):
            ## Chế độ xem chi tiết 1 ảnh
            $ _p = _photos[selected_photo_idx]
            frame:
                background "#0f172ae6"
                xfill True
                yfill True
                padding (12, 12)

                vbox:
                    spacing 10
                    xfill True
                    text __(_p["title"]) font FONT_HAND_FALLBACK size 22 color "#fef08a" bold True substitute False
                    text "{}: {}".format(__("Thể loại"), __(_p["category"])) font FONT_MONO_BOLD size 15 color "#38bdf8" substitute False

                    fixed:
                        xsize 404
                        ysize 336
                        xalign 0.5
                        frame:
                            background "#020617"
                            xsize 404
                            ysize 336
                            padding (4, 4)
                            if renpy.loadable(_p["image"]):
                                if _p.get("horror_tint"):
                                    add Transform(_p["image"], fit="contain", xysize=(396, 328), matrixcolor=TintMatrix("#ff9aa6")) xalign 0.5 yalign 0.5
                                else:
                                    add Transform(_p["image"], fit="contain", xysize=(396, 328)) xalign 0.5 yalign 0.5
                            else:
                                text "?" font FONT_HAND_FALLBACK size 24 color "#94a3b8" xalign 0.5 yalign 0.5 substitute False
                        add Transform("gui/custom/tape_strip.png", xysize=(78, 18)) xalign 0.5 ypos -6

                    text __(_p["caption"]) font FONT_HAND_FALLBACK size 19 color "#e2e8f0" substitute False

        else:
            ## Chế độ lưới thumbnail ảnh
            text _("Bấm vào ảnh để xem phóng to (kỷ niệm & gợi ý):") font FONT_HAND_FALLBACK size 18 color "#cbd5e1"

            viewport:
                scrollbars "vertical"
                mousewheel True
                draggable True
                vscrollbar_unscrollable "hide"
                vscrollbar_xsize 10
                yfill True
                xfill True

                vpgrid:
                    cols 2
                    spacing 10
                    xfill True

                    for idx, item in enumerate(_photos):
                        button:
                            style "hud_btn_pill"
                            alt __(item["title"])
                            xysize (206, 186)
                            padding (8, 8)
                            action SetScreenVariable("selected_photo_idx", idx)

                            vbox:
                                spacing 6
                                xfill True
                                fixed:
                                    xsize 190
                                    ysize 114
                                    frame:
                                        background "#020617"
                                        xsize 190
                                        ysize 114
                                        padding (2, 2)
                                        if renpy.loadable(item["image"]):
                                            if item.get("horror_tint"):
                                                add Transform(item["image"], fit="cover", xysize=(186, 110), matrixcolor=TintMatrix("#ff9aa6")) xalign 0.5 yalign 0.5
                                            else:
                                                add Transform(item["image"], fit="cover", xysize=(186, 110)) xalign 0.5 yalign 0.5
                                        else:
                                            text "?" size 28 color "#64748b" xalign 0.5 yalign 0.5 substitute False
                                    add Transform("gui/custom/tape_strip.png", xysize=(58, 14)) xalign 0.5 ypos -4
                                text __(item["title"]) font FONT_HAND_FALLBACK size 16 color "#f8fafc" bold True substitute False
                                text __(item["category"]) font FONT_MONO_FALLBACK size 14 color "#38bdf8" substitute False
