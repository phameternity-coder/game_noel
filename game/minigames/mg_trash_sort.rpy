## Minigame Phân loại rác (việc vứt rác, chỉ khi vứt ở thùng rác xa Dãy C)
##  - 6 món rác: 3 vô cơ, 1 hữu cơ, 2 tái chế. Chọn món rồi bấm vào thùng đúng loại.
##  - Phân loại đúng hết => minigame trả về True (story cho sự kiện "thấy gì đó trong thùng rác").
##  - Sai bất kỳ món nào => trả về False (không có sự kiện).
## Muốn đổi món rác, chỉ sửa danh sách TRASH_ITEMS bên dưới (giữ đúng 3 vô cơ, 1 hữu cơ, 2 tái chế).

init python:
    import random

    # (tên hiển thị, loại). Loại: "organic" = hữu cơ, "recycle" = tái chế, "inorganic" = vô cơ
    TRASH_ITEMS = [
        ("Vỏ chuối", "organic"),
        ("Chai nhựa", "recycle"),
        ("Giấy nháp cũ", "recycle"),
        ("Vỏ gói snack", "inorganic"),
        ("Khăn giấy bẩn", "inorganic"),
        ("Cục tẩy mòn", "inorganic"),
    ]

    # (loại, tiêu đề, mô tả gợi ý, màu thường, màu khi rê chuột)
    TRASH_BINS = [
        ("organic", "HỮU CƠ", "Thức ăn thừa, vỏ trái cây", "#166534", "#15803d"),
        ("recycle", "TÁI CHẾ", "Giấy, nhựa, kim loại sạch", "#1e40af", "#2563eb"),
        ("inorganic", "VÔ CƠ", "Rác còn lại, không tái chế được", "#3f3f46", "#52525b"),
    ]

    class TrashSortState(object):
        """Trạng thái minigame. Thuần Python, không dính Ren'Py."""
        def __init__(self):
            self.items = list(TRASH_ITEMS)
            random.shuffle(self.items)
            self.choice = [None] * len(self.items)   # choice[i] = loại thùng người chơi đã bỏ vào
            self.selected = None                      # món đang được chọn (chỉ số)

        def select(self, idx):
            # Bấm lại món đang chọn thì bỏ chọn
            if self.choice[idx] is None:
                self.selected = None if self.selected == idx else idx

        def place(self, kind):
            if self.selected is None:
                return
            self.choice[self.selected] = kind
            self.selected = None

        def placed_count(self):
            return len([c for c in self.choice if c is not None])

        def bin_count(self, kind):
            return len([c for c in self.choice if c == kind])

        def done(self):
            return self.placed_count() == len(self.items)

        def correct_count(self):
            n = 0
            for i, item in enumerate(self.items):
                if self.choice[i] == item[1]:
                    n += 1
            return n

        def perfect(self):
            return self.done() and self.correct_count() == len(self.items)

    def trash_select(st, idx):
        st.select(idx)

    def trash_place(st, kind):
        st.place(kind)


screen trash_sort_screen():
    modal True
    zorder 95
    default st = TrashSortState()

    add Solid("#05080fd6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel"
        background Frame(ui_panel_bg(getattr(store, "phase", "morning"), persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 1200
        padding (44, 34)

        vbox:
            spacing 20
            xalign 0.5

            text _("Phân loại rác") font FONT_DISPLAY_FALLBACK size 34 color "#f2c96b" xalign 0.5
            text _("Bấm chọn một món rác, rồi bấm vào đúng thùng để bỏ vào.") font FONT_HAND_FALLBACK size 25 color "#86efac" xalign 0.5

            frame:
                style "hud_card"
                padding (20, 8)
                xalign 0.5
                text "{}: {}/{}".format(__("Đã phân loại"), st.placed_count(), len(st.items)) font FONT_MONO_BOLD size 22 color "#f7f4ee" substitute False

            if st.done():
                ## Kết quả: chỉ báo số món đúng, không tiết lộ món nào sai
                vbox:
                    spacing 18
                    xalign 0.5
                    if st.perfect():
                        text _("Hoàn hảo! Món nào cũng vào đúng thùng.") font FONT_HAND_FALLBACK size 28 color "#86efac" xalign 0.5
                    else:
                        text _("Có món bị bỏ nhầm thùng...") font FONT_HAND_FALLBACK size 28 color "#fca5a5" xalign 0.5
                    text "{}: {}/{}".format(__("Đúng"), st.correct_count(), len(st.items)) font FONT_MONO_BOLD size 24 color "#f7f4ee" xalign 0.5 substitute False
                    textbutton _("TIẾP TỤC"):
                        style "hud_btn_success"
                        action Return(st.perfect())
                        xalign 0.5
                        padding (60, 18)
                        yminimum 64
                        text_font FONT_MONO_BOLD
                        text_size 27
                        text_color "#ffffff"
            else:
                ## Hàng các món rác chưa phân loại
                hbox:
                    spacing 14
                    xalign 0.5
                    for i, item in enumerate(st.items):
                        if st.choice[i] is None:
                            button:
                                xsize 170
                                ysize 96
                                background Solid("#f2c96b66" if st.selected == i else "#0b111a")
                                hover_background Solid("#f2c96b44")
                                action Function(trash_select, st, i)
                                text __(item[0]) font FONT_MONO_BOLD size 22 color "#f7f4ee" xalign 0.5 yalign 0.5 text_align 0.5 xmaximum 150 substitute False
                        else:
                            null width 170 height 96

                ## Ba thùng rác
                hbox:
                    spacing 24
                    xalign 0.5
                    for kind, title, desc, c1, c2 in TRASH_BINS:
                        button:
                            xsize 340
                            ysize 140
                            background Solid(c1)
                            hover_background Solid(c2)
                            insensitive_background Solid("#1f2937")
                            sensitive st.selected is not None
                            action Function(trash_place, st, kind)
                            vbox:
                                xalign 0.5
                                yalign 0.5
                                spacing 6
                                text __(title) font FONT_MONO_BOLD size 28 color "#ffffff" xalign 0.5 substitute False
                                text __(desc) font FONT_HAND_FALLBACK size 20 color "#e5e7eb" xalign 0.5 text_align 0.5 xmaximum 300 substitute False
                                text "{}: {}".format(__("Đã bỏ"), st.bin_count(kind)) font FONT_MONO_BOLD size 20 color "#f2c96b" xalign 0.5 substitute False


## Trả về True nếu phân loại đúng hết, False nếu có sai. Story đọc kết quả qua _return.
label run_trash_sort_minigame:
    $ _trash_ok = renpy.call_screen("trash_sort_screen")
    return _trash_ok
