## ============================================================================
## ỨNG DỤNG ẢNH (GALLERY) - Thư viện ảnh trong điện thoại
## ============================================================================

default gallery_view_idx = None

init python:
    PHONE_GALLERY_PHOTOS = [
        {"id": "img_2791", "image": "images/phone_photos/IMG_2791.webp"},
        {"id": "img_8418", "image": "images/phone_photos/IMG_8418.webp"},
        {"id": "img_8422", "image": "images/phone_photos/IMG_8422.webp"},
        {"id": "img_8427", "image": "images/phone_photos/IMG_8427.webp"},
        {"id": "img_8444", "image": "images/phone_photos/IMG_8444.webp"},
        {"id": "img_8445", "image": "images/phone_photos/IMG_8445.webp"},
        {"id": "img_8446", "image": "images/phone_photos/IMG_8446.webp"},
        {"id": "img_8447", "image": "images/phone_photos/IMG_8447.webp"},
        {"id": "img_8448", "image": "images/phone_photos/IMG_8448.webp"},
        {"id": "img_8449", "image": "images/phone_photos/IMG_8449.webp"},
        {"id": "img_8450", "image": "images/phone_photos/IMG_8450.webp"},
        {"id": "img_8452", "image": "images/phone_photos/IMG_8452.webp"},
        {"id": "img_8460", "image": "images/phone_photos/IMG_8460.webp"},
        {"id": "img_8461", "image": "images/phone_photos/IMG_8461.webp"},
        {"id": "img_8463", "image": "images/phone_photos/IMG_8463.webp"},
        {"id": "img_8534", "image": "images/phone_photos/IMG_8534.webp"},
        {"id": "img_8578", "image": "images/phone_photos/IMG_8578.webp"},
        {"id": "img_8579", "image": "images/phone_photos/IMG_8579.webp"},
        {"id": "img_8588", "image": "images/phone_photos/IMG_8588.webp"},
        {"id": "fb_9441", "image": "images/phone_photos/944103353_1973425673648821_5092261052983128345_n.webp"},
        {"id": "fb_9506", "image": "images/phone_photos/950698098_1810411610209204_6544378196266598631_n.webp"},
        {"id": "fb_9582", "image": "images/phone_photos/958281313_1568775991675966_9203798453160665781_n.webp"},
        {"id": "tim_do_bi_mat", "image": "images/phone_photos/tim do bi mat.webp"},
    ]

    def _gallery_thumb_path(img_path):
        return img_path.replace("images/phone_photos/", "images/phone_photos/thumbs/", 1)


screen phone_app_gallery(selected_photo_idx=None):
    $ _total_photos = len(PHONE_GALLERY_PHOTOS)

    vbox:
        spacing 8
        xfill True
        yfill True

        ## Thanh tiêu đề App Ảnh
        hbox:
            xfill True
            ysize 36
            text "THƯ VIỆN ẢNH" font "fonts/Lora-Bold.ttf" size 21 color ("#ff8c99" if phase == "horror" else "#f3c969") bold True yalign 0.5 substitute False
            text "{} ảnh".format(_total_photos) size 13 color "#94a3b8" xalign 1.0 yalign 0.5 substitute False

        ## Lưới xem trước ảnh vuông 3 cột
        viewport:
            scrollbars "vertical"
            mousewheel True
            vscrollbar_unscrollable "hide"
            vscrollbar_xsize 6
            ysize 688
            xfill True

            vpgrid:
                cols 3
                spacing 8
                xpos 4
                ypos 4

                for idx, item in enumerate(PHONE_GALLERY_PHOTOS):
                    $ _thumb = _gallery_thumb_path(item["image"])
                    button:
                        xysize (132, 132)
                        padding (2, 2)
                        background Solid("#1e293b")
                        hover_background Solid("#f3c969")
                        hover_sound "audio/sfx/hover.ogg"
                        activate_sound "audio/sfx/click.ogg"
                        action [SetVariable("gallery_view_idx", idx), Show("phone_gallery_viewer")]

                        if renpy.loadable(_thumb):
                            add Transform(_thumb, xysize=(128, 128)) xalign 0.5 yalign 0.5
                        elif renpy.loadable(item["image"]):
                            add Transform(item["image"], xysize=(128, 128)) xalign 0.5 yalign 0.5
                        else:
                            text "?" size 24 color "#64748b" xalign 0.5 yalign 0.5 substitute False


screen phone_gallery_viewer():
    modal True
    zorder 120

    $ _total_photos = len(PHONE_GALLERY_PHOTOS)
    $ _idx = 0 if gallery_view_idx is None else (gallery_view_idx % _total_photos)
    $ _p = PHONE_GALLERY_PHOTOS[_idx] if _total_photos > 0 else None

    key "K_ESCAPE" action [SetVariable("gallery_view_idx", None), Hide("phone_gallery_viewer")]
    if _total_photos > 1:
        key "K_LEFT" action SetVariable("gallery_view_idx", (_idx - 1) % _total_photos)
        key "K_RIGHT" action SetVariable("gallery_view_idx", (_idx + 1) % _total_photos)

    add Solid("#05080fee")

    if _p is not None:
        ## Ảnh phóng to toàn màn hình
        if renpy.loadable(_p["image"]):
            add Transform(_p["image"], fit="contain", xysize=(1620, 880)) xalign 0.5 yalign 0.5
        else:
            text "Không tìm thấy ảnh:\n{}".format(_p["image"]) size 20 color "#94a3b8" xalign 0.5 yalign 0.5 text_align 0.5 substitute False

        ## Thanh trên: số thứ tự & nút đóng
        hbox:
            xsize 1848
            xalign 0.5
            ypos 24

            text "{} / {}".format(_idx + 1, _total_photos) font FONT_MONO_BOLD size 18 color "#f8fafc" yalign 0.5 substitute False

            textbutton "✕ Đóng":
                style "hud_btn_pill"
                action [SetVariable("gallery_view_idx", None), Hide("phone_gallery_viewer")]
                xalign 1.0
                yalign 0.5
                padding (18, 10)
                text_size 16

        ## Nút chuyển trái / phải giữa các ảnh kề nhau
        if _total_photos > 1:
            textbutton "‹":
                action SetVariable("gallery_view_idx", (_idx - 1) % _total_photos)
                xalign 0.0
                yalign 0.5
                xoffset 28
                xysize (68, 116)
                background Solid("#0f172ab3")
                hover_background Solid("#1e293be6")
                hover_sound "audio/sfx/hover.ogg"
                activate_sound "audio/sfx/click.ogg"
                text_size 44
                text_color "#f8fafc"
                text_xalign 0.5
                text_yalign 0.5

            textbutton "›":
                action SetVariable("gallery_view_idx", (_idx + 1) % _total_photos)
                xalign 1.0
                yalign 0.5
                xoffset -28
                xysize (68, 116)
                background Solid("#0f172ab3")
                hover_background Solid("#1e293be6")
                hover_sound "audio/sfx/hover.ogg"
                activate_sound "audio/sfx/click.ogg"
                text_size 44
                text_color "#f8fafc"
                text_xalign 0.5
                text_yalign 0.5

            hbox:
                spacing 16
                xalign 0.5
                yalign 1.0
                yoffset -26
                textbutton "← Ảnh trước":
                    style "hud_btn_pill"
                    action SetVariable("gallery_view_idx", (_idx - 1) % _total_photos)
                    padding (20, 10)
                    text_size 15
                textbutton "Ảnh sau →":
                    style "hud_btn_pill"
                    action SetVariable("gallery_view_idx", (_idx + 1) % _total_photos)
                    padding (20, 10)
                    text_size 15
