## ============================================================================
## GIVEAWAY GOOGLE SHEET SUBMISSION (HIDDEN ENDING)
## ============================================================================

default giveaway_run_code = ""
default giveaway_submitted = False
default giveaway_sending = False
default giveaway_status = ""
default giveaway_error = ""
default giveaway_name = ""
default giveaway_class = ""
default giveaway_school = ""

init -1 python:
    import hashlib
    import json
    import random
    import threading
    import time
    import urllib.request

    ## Dan URL Web App sau khi deploy tools/giveaway_apps_script.js vao day:
    GIVEAWAY_WEBHOOK_URL = "https://script.google.com/macros/s/AKfycbyhdF_cI7JHsx3PHtiOfXJEOLmYj9m1V4OIizfD2-_mwZDe6hUIegudevLEr7DOfCuFlw/exec"
    GIVEAWAY_APP_TOKEN = "qh-noel-2026-hidden"

    def giveaway_make_run_code(seed_text=""):
        raw = "{}-{}-{}".format(time.time(), random.randint(100000, 999999), seed_text)
        digest = hashlib.sha256(raw.encode("utf-8")).hexdigest().upper()
        return "QH-{}-{}".format(digest[:4], digest[4:8])

    def giveaway_prepare_run():
        if not store.giveaway_run_code:
            store.giveaway_run_code = giveaway_make_run_code(getattr(store, "player_name", "A"))
        store.giveaway_sending = False
        store.giveaway_error = ""
        if not store.giveaway_submitted:
            store.giveaway_status = ""

    def giveaway_validate_fields(name, student_class, school):
        if not str(name or "").strip():
            return (False, _t("Vui lòng nhập Họ và tên."))
        if not str(student_class or "").strip():
            return (False, _t("Vui lòng nhập Lớp."))
        if not str(school or "").strip():
            return (False, _t("Vui lòng nhập Tên trường."))
        return (True, "")

    def giveaway_build_payload(name, student_class, school, game_time, run_code):
        return {
            "token": GIVEAWAY_APP_TOKEN,
            "name": str(name).strip(),
            "student_class": str(student_class).strip(),
            "school": str(school).strip(),
            "ending": "HIDDEN ENDING",
            "game_time": str(game_time),
            "run_code": str(run_code),
        }

    def _giveaway_post_worker(url, payload):
        try:
            body = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                url,
                data=body,
                headers={"Content-Type": "application/json; charset=utf-8"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=8) as resp:
                raw = resp.read().decode("utf-8", errors="replace")
                data = json.loads(raw) if raw.strip() else {"ok": True}
            if data.get("ok"):
                store.giveaway_submitted = True
                store.giveaway_status = _t("Đã gửi thông tin thành công! Chúc mừng bạn nhận vé Giveaway.")
                store.giveaway_error = ""
            else:
                store.giveaway_error = _t("Máy chủ chưa ghi nhận được. Hãy chụp ảnh màn hình kèm Mã xác nhận gửi BTC.")
        except Exception:
            store.giveaway_error = _t("Không có kết nối mạng hoặc lỗi gửi. Hãy chụp ảnh màn hình kèm Mã xác nhận gửi BTC.")
        finally:
            store.giveaway_sending = False
            renpy.restart_interaction()

    def giveaway_submit():
        if store.giveaway_sending or store.giveaway_submitted:
            return
        giveaway_prepare_run()
        ok, err_msg = giveaway_validate_fields(store.giveaway_name, store.giveaway_class, store.giveaway_school)
        if not ok:
            store.giveaway_error = err_msg
            renpy.restart_interaction()
            return

        if not GIVEAWAY_WEBHOOK_URL.strip():
            store.giveaway_error = _t("Chưa gắn link Google Apps Script. Hãy chụp ảnh màn hình kèm Mã xác nhận gửi BTC.")
            renpy.restart_interaction()
            return

        store.giveaway_sending = True
        store.giveaway_error = ""
        store.giveaway_status = _t("Đang gửi thông tin lên hệ thống...")
        payload = giveaway_build_payload(
            store.giveaway_name,
            store.giveaway_class,
            store.giveaway_school,
            format_game_time(),
            store.giveaway_run_code,
        )
        t = threading.Thread(target=_giveaway_post_worker, args=(GIVEAWAY_WEBHOOK_URL.strip(), payload), daemon=True)
        t.start()
        renpy.restart_interaction()


screen giveaway_form_screen():
    modal True
    zorder 130

    default _inp_name = VariableInputValue("giveaway_name", returnable=False)
    default _inp_class = VariableInputValue("giveaway_class", returnable=False)
    default _inp_school = VariableInputValue("giveaway_school", returnable=False)

    on "show" action Function(giveaway_prepare_run)
    key "K_ESCAPE" action If(renpy.get_screen("ending_summary_screen"), Hide("giveaway_form_screen"), Return())

    add Solid("#04070ee6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel_horror"
        background Frame(ui_panel_bg("horror", persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign 0.5
        xsize 780
        padding (40, 34)

        vbox:
            spacing 14
            xfill True

            hbox:
                xfill True
                text _("PHIẾU NHẬN QUÀ GIVEAWAY") font FONT_DISPLAY_FALLBACK size 32 color "#ffe49e" yalign 0.5
                textbutton _("Đóng"):
                    style "hud_btn_pill"
                    action If(renpy.get_screen("ending_summary_screen"), Hide("giveaway_form_screen"), Return())
                    xalign 1.0
                    yalign 0.5
                    padding (16, 8)
                    text_size 18

            text _("Chúc mừng bạn đã chinh phục HIDDEN ENDING! Điền thông tin để lưu danh sách quay thưởng:") font FONT_HAND_FALLBACK size 22 color "#e6e1d6"

            frame:
                style "hud_card"
                xfill True
                padding (16, 10)
                hbox:
                    xfill True
                    text _("MÃ XÁC NHẬN LƯỢT CHƠI:") font FONT_MONO_BOLD size 15 color "#a8b2bd" yalign 0.5
                    text giveaway_run_code font FONT_MONO_BOLD size 20 color "#86efac" xalign 1.0 yalign 0.5 substitute False

            vbox:
                spacing 10
                xfill True

                text _("Họ và tên (vd: Nguyễn Văn A - bấm vào ô để nhập)") font FONT_MONO_BOLD size 15 color "#f2c96b"
                button:
                    style "hud_card"
                    xfill True
                    padding (14, 10)
                    action _inp_name.Toggle()
                    input:
                        value _inp_name
                        length 60
                        font FONT_HAND_FALLBACK
                        size 24
                        color "#ffffff"

                text _("Lớp (vd: 11A4 - bấm vào ô để nhập)") font FONT_MONO_BOLD size 15 color "#f2c96b"
                button:
                    style "hud_card"
                    xfill True
                    padding (14, 10)
                    action _inp_class.Toggle()
                    input:
                        value _inp_class
                        length 24
                        font FONT_HAND_FALLBACK
                        size 24
                        color "#ffffff"

                text _("Trường (vd: THPT Quốc Học Quy Nhơn - bấm vào ô để nhập)") font FONT_MONO_BOLD size 15 color "#f2c96b"
                button:
                    style "hud_card"
                    xfill True
                    padding (14, 10)
                    action _inp_school.Toggle()
                    input:
                        value _inp_school
                        length 80
                        font FONT_HAND_FALLBACK
                        size 24
                        color "#ffffff"

            if giveaway_error:
                text giveaway_error font FONT_HAND_FALLBACK size 20 color "#fca5a5" substitute False
            elif giveaway_status:
                text giveaway_status font FONT_HAND_FALLBACK size 20 color "#86efac" substitute False

            hbox:
                spacing 14
                xalign 0.5
                textbutton (_("Đã gửi thành công") if giveaway_submitted else (_("Đang gửi...") if giveaway_sending else _("Gửi thông tin Giveaway"))):
                    action Function(giveaway_submit)
                    sensitive (not giveaway_sending and not giveaway_submitted)
                    xsize 360
                    ysize 60
                    idle_background Frame("gui/custom/btn_sharp_hover.png", Borders(14, 10, 14, 10))
                    hover_background Frame("gui/custom/btn_sharp_idle.png", Borders(14, 10, 14, 10))
                    insensitive_background Frame("gui/custom/btn_sharp_idle.png", Borders(14, 10, 14, 10))
                    hover_sound "audio/sfx/hover.ogg"
                    activate_sound "audio/sfx/click.ogg"
                    text_font FONT_HAND_FALLBACK
                    text_size 26
                    text_color ("#86efac" if giveaway_submitted else "#ffe49e")
                    text_hover_color "#ffffff"
                    text_insensitive_color "#94a3b8"
                    text_xalign 0.5
                    text_yalign 0.5
