## ============================================================================
## ỨNG DỤNG ẢNH (GALLERY) - Thư viện ảnh trong điện thoại
## ============================================================================

default gallery_view_idx = None

init python:
    PHONE_GALLERY_PHOTOS = [
        {"id": ("tim_do_bi_mat" if _i == 28 else "photo_{:02d}".format(_i)), "image": "images/phone_photos/photo_{:02d}.webp".format(_i)}
        for _i in range(1, 29)
    ]

    PHONE_GALLERY_SECRET = {
        "id": "midnight_0000",
        "title": "Ảnh chụp lúc 00:00",
        "caption": "Bạn không nhớ mình đã bấm máy lúc nửa đêm. Ánh đèn trên cây trông khác hẳn - và ngoài cửa kính hành lang dường như có bóng người đứng nhìn vào.",
        "image": "images/bg/horror/R57_2.webp",
        "horror_tint": True,
    }

    def _gallery_thumb_path(img_path):
        return img_path.replace("images/phone_photos/", "images/phone_photos/thumbs/", 1)

    def _gallery_current_photos():
        photos = list(PHONE_GALLERY_PHOTOS)
        if ee_gallery_extra_unlocked(phase, cleaned_star, found_hidden_items, persistent.achievements):
            photos.append(PHONE_GALLERY_SECRET)
        return photos


screen phone_app_gallery(selected_photo_idx=None):
    $ _photos = _gallery_current_photos()
    $ _total_photos = len(_photos)

    vbox:
        spacing 8
        xfill True
        yfill True

        ## Thanh tiêu đề App Ảnh
        $ _gal_m = ux_is_phone_ui()
        hbox:
            xfill True
            ysize (42 if _gal_m else 36)
            text _("THƯ VIỆN ẢNH") font "fonts/Lora-Bold.ttf" size (24 if _gal_m else 21) color ("#ff8c99" if phase == "horror" else "#f3c969") bold True yalign 0.5
            text "{} {}".format(_total_photos, __("ảnh")) size (18 if _gal_m else 13) color "#94a3b8" xalign 1.0 yalign 0.5 substitute False

        ## Lưới xem trước ảnh vuông 3 cột (hỗ trợ lăn chuột trên PC & vuốt kéo mượt trên điện thoại)
        viewport:
            scrollbars "vertical"
            mousewheel True
            draggable True
            pagekeys True
            vscrollbar_unscrollable "hide"
            vscrollbar_xsize (10 if renpy.variant("touch") else 6)
            ysize 688
            xfill True

            vpgrid:
                cols 3
                spacing 8
                xpos 4
                ypos 4

                for idx, item in enumerate(_photos):
                    $ _thumb = _gallery_thumb_path(item["image"])
                    $ _is_secret = (item["id"] == "midnight_0000")
                    button:
                        xysize (132, 132)
                        padding (2, 2)
                        background Solid("#3b0d17" if _is_secret else "#1e293b")
                        hover_background Solid("#ff6b78" if _is_secret else "#f3c969")
                        hover_sound "audio/sfx/hover.ogg"
                        activate_sound "audio/sfx/click.ogg"
                        action [If(_is_secret, Function(unlock_lore_note, "n16_photo00")), SetVariable("gallery_view_idx", idx), Show("phone_gallery_viewer")]

                        fixed:
                            xysize (128, 128)
                            xalign 0.5
                            yalign 0.5
                            clipping True
                            if _is_secret and renpy.loadable(item["image"]):
                                add Transform(item["image"], fit="cover", xysize=(128, 128), matrixcolor=TintMatrix("#ff9aa6")) xalign 0.5 yalign 0.5
                            elif renpy.loadable(_thumb):
                                add Transform(_thumb, xysize=(128, 128)) xalign 0.5 yalign 0.5
                            elif renpy.loadable(item["image"]):
                                add Transform(item["image"], fit="cover", xysize=(128, 128)) xalign 0.5 yalign 0.5
                            else:
                                text "?" size 24 color "#64748b" xalign 0.5 yalign 0.5 substitute False


screen phone_gallery_viewer():
    modal True
    zorder 120

    $ _photos = _gallery_current_photos()
    $ _total_photos = len(_photos)
    $ _idx = 0 if gallery_view_idx is None else (gallery_view_idx % _total_photos)
    $ _p = _photos[_idx] if _total_photos > 0 else None
    $ _prev_idx = (_idx - 1) % _total_photos if _total_photos > 0 else 0
    $ _next_idx = (_idx + 1) % _total_photos if _total_photos > 0 else 0

    key "K_ESCAPE" action [SetVariable("gallery_view_idx", None), Hide("phone_gallery_viewer")]
    if _total_photos > 1:
        key "K_LEFT" action [If(_photos[_prev_idx]["id"] == "midnight_0000", Function(unlock_lore_note, "n16_photo00")), SetVariable("gallery_view_idx", _prev_idx)]
        key "K_RIGHT" action [If(_photos[_next_idx]["id"] == "midnight_0000", Function(unlock_lore_note, "n16_photo00")), SetVariable("gallery_view_idx", _next_idx)]

    add Solid("#05080fee")

    if _p is not None:
        ## Ảnh phóng to toàn màn hình
        if renpy.loadable(_p["image"]):
            if _p.get("horror_tint"):
                add Transform(_p["image"], fit="contain", xysize=(1620, 820), matrixcolor=TintMatrix("#ff9aa6")) xalign 0.5 yalign 0.46
            else:
                add Transform(_p["image"], fit="contain", xysize=(1620, 880)) xalign 0.5 yalign 0.5
        else:
            text "Không tìm thấy ảnh:\n{}".format(_p["image"]) size 20 color "#94a3b8" xalign 0.5 yalign 0.5 text_align 0.5 substitute False

        ## Ghi chú bí mật cho ảnh 00:00
        if _p.get("caption"):
            frame:
                background Solid("#09040ae0")
                padding (22, 10)
                xalign 0.5
                yalign 1.0
                yoffset -88
                text __(_p["caption"]) font FONT_HAND_FALLBACK size 21 color "#ffcbd1" text_align 0.5 substitute False

        ## Thanh trên: số thứ tự & nút đóng
        $ _gv_m = ux_is_phone_ui()
        hbox:
            xsize (1816 if _gv_m else 1848)
            xalign 0.5
            ypos 24

            text "{} / {}".format(_idx + 1, _total_photos) font FONT_MONO_BOLD size (28 if _gv_m else 18) color "#f8fafc" yalign 0.5 substitute False

            textbutton _("✕ Đóng"):
                style "hud_btn_pill"
                action [SetVariable("gallery_view_idx", None), Hide("phone_gallery_viewer")]
                xalign 1.0
                yalign 0.5
                padding ((30, 14) if _gv_m else (18, 10))
                yminimum (68 if _gv_m else 0)
                text_size (28 if _gv_m else 16)

        ## Nút chuyển trái / phải giữa các ảnh kề nhau
        if _total_photos > 1:
            $ _nav_arrow_sz = (116, 176) if _gv_m else (68, 116)
            textbutton "‹":
                action [If(_photos[_prev_idx]["id"] == "midnight_0000", Function(unlock_lore_note, "n16_photo00")), SetVariable("gallery_view_idx", _prev_idx)]
                xalign 0.0
                yalign 0.5
                xoffset (38 if _gv_m else 28)
                xysize _nav_arrow_sz
                background Solid("#0f172ab3")
                hover_background Solid("#1e293be6")
                hover_sound "audio/sfx/hover.ogg"
                activate_sound "audio/sfx/click.ogg"
                text_size (56 if _gv_m else 44)
                text_color "#f8fafc"
                text_xalign 0.5
                text_yalign 0.5

            textbutton "›":
                action [If(_photos[_next_idx]["id"] == "midnight_0000", Function(unlock_lore_note, "n16_photo00")), SetVariable("gallery_view_idx", _next_idx)]
                xalign 1.0
                yalign 0.5
                xoffset (-38 if _gv_m else -28)
                xysize _nav_arrow_sz
                background Solid("#0f172ab3")
                hover_background Solid("#1e293be6")
                hover_sound "audio/sfx/hover.ogg"
                activate_sound "audio/sfx/click.ogg"
                text_size (56 if _gv_m else 44)
                text_color "#f8fafc"
                text_xalign 0.5
                text_yalign 0.5

            hbox:
                spacing 20
                xalign 0.5
                yalign 1.0
                yoffset -26
                textbutton _("← Ảnh trước"):
                    style "hud_btn_pill"
                    action [If(_photos[_prev_idx]["id"] == "midnight_0000", Function(unlock_lore_note, "n16_photo00")), SetVariable("gallery_view_idx", _prev_idx)]
                    padding ((32, 14) if _gv_m else (20, 10))
                    yminimum (66 if _gv_m else 0)
                    text_size (26 if _gv_m else 15)
                textbutton _("Ảnh sau →"):
                    style "hud_btn_pill"
                    action [If(_photos[_next_idx]["id"] == "midnight_0000", Function(unlock_lore_note, "n16_photo00")), SetVariable("gallery_view_idx", _next_idx)]
                    padding ((32, 14) if _gv_m else (20, 10))
                    yminimum (66 if _gv_m else 0)
                    text_size (26 if _gv_m else 15)
