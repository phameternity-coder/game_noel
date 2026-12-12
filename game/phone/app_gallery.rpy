## ============================================================================
## ỨNG DỤNG ẢNH (GALLERY) — Dành cho team mở rộng tiếp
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
            "category": "Ảnh đẹp",
            "caption": "Khoảnh khắc yên bình trước giờ trực nhật.",
            "image": "gui/main_menu.jpg",
        },
        {
            "id": "demo_map_note",
            "title": "Ảnh chụp sơ đồ (Mẫu Hint)",
            "category": "Hint",
            "caption": "Thêm ảnh gợi ý hoặc ảnh hài hước vào danh sách PHONE_GALLERY_PHOTOS trong game/phone/app_gallery.rpy.",
            "image": "images/ui/school_map.webp",
        },
    ]


screen phone_app_gallery():
    default selected_photo_idx = None

    vbox:
        spacing 10
        xfill True
        yfill True

        ## Thanh tiêu đề App Ảnh
        hbox:
            xfill True
            ysize 38
            text "THƯ VIỆN ẢNH" font "fonts/Lora-Bold.ttf" size 23 color ("#ff8c99" if phase == "horror" else "#f3c969") bold True yalign 0.5 substitute False
            if selected_photo_idx is not None:
                textbutton "← Danh sách":
                    style "hud_btn_pill"
                    action SetScreenVariable("selected_photo_idx", None)
                    xalign 1.0
                    yalign 0.5
                    padding (12, 6)
                    text_size 17

        if selected_photo_idx is not None and 0 <= selected_photo_idx < len(PHONE_GALLERY_PHOTOS):
            ## Chế độ xem chi tiết 1 ảnh
            $ _p = PHONE_GALLERY_PHOTOS[selected_photo_idx]
            frame:
                background "#0f172ae6"
                xfill True
                yfill True
                padding (12, 12)

                vbox:
                    spacing 10
                    xfill True
                    text _p["title"] font FONT_HAND_FALLBACK size 22 color "#fef08a" bold True substitute False
                    text "Thể loại: {}".format(_p["category"]) font FONT_MONO_BOLD size 15 color "#38bdf8" substitute False

                    frame:
                        background "#020617"
                        xsize 408
                        ysize 404
                        padding (4, 4)
                        xalign 0.5
                        if renpy.loadable(_p["image"]):
                            add Transform(_p["image"], fit="contain", xysize=(400, 396)) xalign 0.5 yalign 0.5
                        else:
                            text "Chưa có file ảnh:\n{}".format(_p["image"]) font FONT_HAND_FALLBACK size 18 color "#94a3b8" xalign 0.5 yalign 0.5 text_align 0.5 substitute False

                    text _p["caption"] font FONT_HAND_FALLBACK size 19 color "#e2e8f0" substitute False

        else:
            ## Chế độ lưới thumbnail ảnh
            text "Bấm vào ảnh để xem phóng to (kỷ niệm & gợi ý):" font FONT_HAND_FALLBACK size 18 color "#cbd5e1" substitute False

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

                    for idx, item in enumerate(PHONE_GALLERY_PHOTOS):
                        button:
                            style "hud_btn_pill"
                            xysize (206, 186)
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
                                    if renpy.loadable(item["image"]):
                                        add Transform(item["image"], fit="cover", xysize=(186, 110)) xalign 0.5 yalign 0.5
                                    else:
                                        text "?" size 28 color "#64748b" xalign 0.5 yalign 0.5 substitute False
                                text item["title"] font FONT_HAND_FALLBACK size 16 color "#f8fafc" bold True substitute False
                                text item["category"] font FONT_MONO_FALLBACK size 14 color "#38bdf8" substitute False
