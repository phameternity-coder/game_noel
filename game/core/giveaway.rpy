## GIVEAWAY GOOGLE SHEET SUBMISSION (HIDDEN ENDING - EXE / APK / WEB / OFFLINE)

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

    ## URL Web App deploy tu tools/giveaway_apps_script.js:
    GIVEAWAY_WEBHOOK_URL = "https://script.google.com/macros/s/AKfycbyhdF_cI7JHsx3PHtiOfXJEOLmYj9m1V4OIizfD2-_mwZDe6hUIegudevLEr7DOfCuFlw/exec"
    GIVEAWAY_APP_TOKEN = "qh-noel-2026-hidden"

    def _giveaway_persistent():
        return globals().get("persistent", None)

    def _giveaway_save_pending(submitted=None):
        p = _giveaway_persistent()
        if p is None:
            return
        cur = getattr(p, "giveaway_pending", None)
        if not isinstance(cur, dict):
            cur = {}
        if not store.giveaway_run_code:
            return
        rec = {
            "run_code": str(store.giveaway_run_code),
            "name": str(getattr(store, "giveaway_name", "") or "").strip(),
            "student_class": str(getattr(store, "giveaway_class", "") or "").strip(),
            "school": str(getattr(store, "giveaway_school", "") or "").strip(),
            "game_time": str(cur.get("game_time") or format_game_time()),
            "submitted": bool(store.giveaway_submitted if submitted is None else submitted),
        }
        p.giveaway_pending = rec
        if hasattr(renpy, "save_persistent"):
            try:
                renpy.save_persistent()
            except Exception:
                pass

    def giveaway_has_pending_unsent():
        p = _giveaway_persistent()
        if p is None:
            return False
        rec = getattr(p, "giveaway_pending", None)
        return isinstance(rec, dict) and bool(rec.get("run_code")) and not bool(rec.get("submitted"))

    def giveaway_load_pending_for_retry():
        p = _giveaway_persistent()
        if p is None:
            return
        rec = getattr(p, "giveaway_pending", None)
        if isinstance(rec, dict) and rec.get("run_code"):
            store.giveaway_run_code = str(rec.get("run_code", ""))
            store.giveaway_name = str(rec.get("name", ""))
            store.giveaway_class = str(rec.get("student_class", ""))
            store.giveaway_school = str(rec.get("school", ""))
            store.giveaway_submitted = bool(rec.get("submitted", False))
            store.giveaway_sending = False
            store.giveaway_error = ""
            store.giveaway_status = _t("Đã khôi phục mã xác nhận chưa gửi. Kiểm tra mạng và bấm Gửi lại.")

    def giveaway_make_run_code(seed_text=""):
        raw = "{}-{}-{}".format(time.time(), random.randint(100000, 999999), seed_text)
        digest = hashlib.sha256(raw.encode("utf-8")).hexdigest().upper()
        return "QH-{}-{}".format(digest[:4], digest[4:8])

    def giveaway_prepare_run():
        if not store.giveaway_run_code:
            store.giveaway_run_code = giveaway_make_run_code(getattr(store, "player_name", "A"))
        store.giveaway_sending = False
        store.giveaway_error = ""
        if not store.giveaway_submitted and not store.giveaway_status:
            store.giveaway_status = ""
        _giveaway_save_pending()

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

    def giveaway_format_receipt_text():
        p = _giveaway_persistent()
        rec = getattr(p, "giveaway_pending", None) if p is not None else None
        gtime = (rec.get("game_time") if isinstance(rec, dict) and rec.get("game_time") else format_game_time())
        return "HIDDEN ENDING | Ma: {} | Ten: {} | Lop: {} | Truong: {} | Gio: {}".format(
            str(store.giveaway_run_code or "").strip(),
            str(store.giveaway_name or "").strip() or "-",
            str(store.giveaway_class or "").strip() or "-",
            str(store.giveaway_school or "").strip() or "-",
            gtime,
        )

    def _win_set_clipboard_unicode(text):
        """Ghi chuỗi Unicode (tiếng Việt) trực tiếp vào Clipboard Windows qua Win32 API."""
        import ctypes
        CF_UNICODETEXT = 13
        GMEM_MOVEABLE = 0x0002
        u32 = ctypes.windll.user32
        k32 = ctypes.windll.kernel32
        k32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
        k32.GlobalAlloc.restype = ctypes.c_void_p
        k32.GlobalLock.argtypes = [ctypes.c_void_p]
        k32.GlobalLock.restype = ctypes.c_void_p
        k32.GlobalUnlock.argtypes = [ctypes.c_void_p]
        k32.GlobalFree.argtypes = [ctypes.c_void_p]
        u32.OpenClipboard.argtypes = [ctypes.c_void_p]
        u32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]
        u32.SetClipboardData.restype = ctypes.c_void_p

        data = (str(text) + "\x00").encode("utf-16-le")
        if not u32.OpenClipboard(None):
            return False
        hmem = None
        try:
            u32.EmptyClipboard()
            hmem = k32.GlobalAlloc(GMEM_MOVEABLE, len(data))
            if not hmem:
                return False
            ptr = k32.GlobalLock(hmem)
            if not ptr:
                k32.GlobalFree(hmem)
                hmem = None
                return False
            ctypes.memmove(ptr, data, len(data))
            k32.GlobalUnlock(hmem)
            if not u32.SetClipboardData(CF_UNICODETEXT, hmem):
                k32.GlobalFree(hmem)
                hmem = None
                return False
            hmem = None  # Windows đã sở hữu bộ nhớ này
            return True
        finally:
            if hmem:
                k32.GlobalFree(hmem)
            u32.CloseClipboard()

    def giveaway_copy_receipt():
        text = giveaway_format_receipt_text()
        copied = False
        if hasattr(renpy, "variant") and renpy.variant("web"):
            try:
                import emscripten
                js_str = json.dumps(text)
                copied = bool(emscripten.run_script_int(
                    "((function(t){"
                    "try{var ta=document.createElement('textarea');ta.value=t;ta.style.position='fixed';ta.style.opacity='0';"
                    "document.body.appendChild(ta);ta.focus();ta.select();var ok=document.execCommand('copy');document.body.removeChild(ta);"
                    "if(ok)return 1;}catch(e){}"
                    "try{if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).catch(function(){});}}catch(e){}"
                    "return 0;"
                    "})(" + js_str + "))"
                ) == 1)
            except Exception:
                copied = False
        else:
            import sys
            if sys.platform == "win32":
                try:
                    copied = _win_set_clipboard_unicode(text)
                except Exception:
                    copied = False
            if not copied:
                try:
                    import pygame
                    if not pygame.scrap.get_init():
                        pygame.scrap.init()
                    pygame.scrap.put(pygame.SCRAP_TEXT, text.encode("utf-8"))
                    copied = True
                except Exception:
                    copied = False
        store.giveaway_error = ""
        if copied:
            store.giveaway_status = _t("Đã sao chép Mã xác nhận & thông tin vào bộ nhớ tạm!")
        else:
            store.giveaway_status = _t("Hãy chụp ảnh màn hình kèm Mã xác nhận bên trên để gửi BTC.")
        renpy.restart_interaction()
        return copied

    def giveaway_copy_receipt_ui():
        """Wrapper cho nút bấm Ren'Py: luôn trả None để không đóng màn hình Giveaway sớm."""
        giveaway_copy_receipt()
        return None

    def giveaway_web_prompt_field(attr_name, prompt_label):
        if not (hasattr(renpy, "variant") and renpy.variant("web")):
            return
        try:
            import emscripten
            cur_val = str(getattr(store, attr_name, "") or "")
            js = "((function(){var v=window.prompt(" + json.dumps(_t(prompt_label)) + "," + json.dumps(cur_val) + ");return v===null?'__CANCEL__':String(v);})())"
            res = emscripten.run_script_string(js)
            if res != "__CANCEL__":
                setattr(store, attr_name, res.strip()[:80])
                _giveaway_save_pending()
                renpy.restart_interaction()
        except Exception:
            pass

    def _giveaway_parse_response(raw_text):
        txt = str(raw_text or "").strip()
        if not txt:
            return {"ok": True}
        return json.loads(txt)

    def _giveaway_post_http(url, payload, timeout=12):
        # Dung text/plain; charset=utf-8 de tranh CORS preflight OPTIONS bi chan tren Web/iOS khi goi Google Apps Script
        body = json.dumps(payload).encode("utf-8")
        if hasattr(renpy, "fetch"):
            raw = renpy.fetch(
                url,
                method="POST",
                data=body,
                content_type="text/plain; charset=utf-8",
                timeout=timeout,
                result="text",
            )
            return _giveaway_parse_response(raw)

        req = urllib.request.Request(
            url,
            data=body,
            headers={"Content-Type": "text/plain; charset=utf-8"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
        return _giveaway_parse_response(raw)

    def _giveaway_apply_result(data=None, failed=False):
        if not failed and hasattr(data, "get") and data.get("ok"):
            store.giveaway_submitted = True
            store.giveaway_status = _t("Đã gửi thông tin thành công! Chúc mừng bạn nhận vé Giveaway.")
            store.giveaway_error = ""
            _giveaway_save_pending(submitted=True)
        elif not failed:
            store.giveaway_error = _t("Máy chủ chưa ghi nhận được. Mã đã lưu tạm - bạn có thể sao chép hoặc thử gửi lại.")
            _giveaway_save_pending(submitted=False)
        else:
            store.giveaway_error = _t("Không có kết nối mạng hoặc lỗi gửi. Mã đã lưu tạm - bạn có thể sao chép hoặc gửi lại khi có mạng!")
            _giveaway_save_pending(submitted=False)
        store.giveaway_sending = False
        renpy.restart_interaction()

    def _giveaway_post_worker(url, payload):
        try:
            data = _giveaway_post_http(url, payload, timeout=12)
            _giveaway_apply_result(data=data, failed=False)
        except Exception:
            _giveaway_apply_result(failed=True)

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
        _giveaway_save_pending(submitted=False)

        p = _giveaway_persistent()
        rec = getattr(p, "giveaway_pending", None) if p is not None else None
        gtime = (rec.get("game_time") if isinstance(rec, dict) and rec.get("game_time") else format_game_time())
        payload = giveaway_build_payload(
            store.giveaway_name,
            store.giveaway_class,
            store.giveaway_school,
            gtime,
            store.giveaway_run_code,
        )

        # Tren Ren'Py 8.3 (PC/Android/Web): renpy.fetch da tu xu ly bat dong bo (requests thread / Emscripten fetchFile)
        if hasattr(renpy, "fetch"):
            _giveaway_post_worker(GIVEAWAY_WEBHOOK_URL.strip(), payload)
            return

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
    key "K_ESCAPE" action If(renpy.get_screen("ending_summary_screen") or main_menu, Hide("giveaway_form_screen"), Return())
    key "game_menu" action If(renpy.get_screen("ending_summary_screen") or main_menu, Hide("giveaway_form_screen"), Return())

    add Solid("#04070ee6")

    frame at (ui_modal_pop if not persistent.reduce_motion else ui_no_motion):
        style "hud_panel_horror"
        background Frame(ui_panel_bg("horror", persistent.reduce_motion), Borders(28, 28, 28, 28))
        xalign 0.5
        yalign (0.12 if (renpy.variant("small") or renpy.variant("touch") or ux_is_mobile_or_tablet()) else 0.5)
        xsize 820
        padding (38, 28)

        vbox:
            spacing 12
            xfill True

            hbox:
                xfill True
                text _("PHIẾU NHẬN QUÀ GIVEAWAY") font FONT_DISPLAY_FALLBACK size 32 color "#ffe49e" yalign 0.5
                textbutton _("Đóng"):
                    style "hud_btn_pill"
                    action If(renpy.get_screen("ending_summary_screen") or main_menu, Hide("giveaway_form_screen"), Return())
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

            text _("Lưu ý: Hãy chụp màn hình hoặc bấm \"Sao chép mã\" để giữ lại mã xác nhận nhé!") font FONT_HAND_FALLBACK size 19 color "#ffe49e"

            vbox:
                spacing 8
                xfill True

                hbox:
                    xfill True
                    text _("Họ và tên (vd: Nguyễn Văn A - bấm vào ô để nhập)") font FONT_MONO_BOLD size 15 color "#f2c96b" yalign 0.5
                    if renpy.variant("web"):
                        textbutton _("Nhập nhanh"):
                            style "hud_btn_pill"
                            action Function(giveaway_web_prompt_field, "giveaway_name", "Nhập Họ và tên của bạn:")
                            xalign 1.0
                            padding (12, 4)
                            text_size 15
                button:
                    style "hud_card"
                    xfill True
                    padding (14, 10)
                    action _inp_name.Enable()
                    input:
                        value _inp_name
                        length 60
                        pixel_width 700
                        font FONT_HAND_FALLBACK
                        size 24
                        color "#ffffff"

                hbox:
                    xfill True
                    text _("Lớp (vd: 11A4 - bấm vào ô để nhập)") font FONT_MONO_BOLD size 15 color "#f2c96b" yalign 0.5
                    if renpy.variant("web"):
                        textbutton _("Nhập nhanh"):
                            style "hud_btn_pill"
                            action Function(giveaway_web_prompt_field, "giveaway_class", "Nhập Lớp của bạn (vd: 11A4):")
                            xalign 1.0
                            padding (12, 4)
                            text_size 15
                button:
                    style "hud_card"
                    xfill True
                    padding (14, 10)
                    action _inp_class.Enable()
                    input:
                        value _inp_class
                        length 24
                        pixel_width 700
                        font FONT_HAND_FALLBACK
                        size 24
                        color "#ffffff"

                hbox:
                    xfill True
                    text _("Trường (vd: THPT Quốc Học Quy Nhơn - bấm vào ô để nhập)") font FONT_MONO_BOLD size 15 color "#f2c96b" yalign 0.5
                    if renpy.variant("web"):
                        textbutton _("Nhập nhanh"):
                            style "hud_btn_pill"
                            action Function(giveaway_web_prompt_field, "giveaway_school", "Nhập tên Trường của bạn:")
                            xalign 1.0
                            padding (12, 4)
                            text_size 15
                button:
                    style "hud_card"
                    xfill True
                    padding (14, 10)
                    action _inp_school.Enable()
                    input:
                        value _inp_school
                        length 80
                        pixel_width 700
                        font FONT_HAND_FALLBACK
                        size 24
                        color "#ffffff"

            if giveaway_error:
                text giveaway_error font FONT_HAND_FALLBACK size 19 color "#fca5a5" substitute False
            elif giveaway_status:
                text giveaway_status font FONT_HAND_FALLBACK size 19 color "#86efac" substitute False

            hbox:
                spacing 14
                xalign 0.5
                textbutton (_("Đã gửi thành công") if giveaway_submitted else (_("Đang gửi...") if giveaway_sending else _("Gửi thông tin Giveaway"))):
                    action Function(giveaway_submit)
                    sensitive (not giveaway_sending and not giveaway_submitted)
                    xsize 340
                    ysize 58
                    idle_background Frame("gui/custom/btn_sharp_hover.png", Borders(14, 10, 14, 10))
                    hover_background Frame("gui/custom/btn_sharp_idle.png", Borders(14, 10, 14, 10))
                    insensitive_background Frame("gui/custom/btn_sharp_idle.png", Borders(14, 10, 14, 10))
                    hover_sound "audio/sfx/hover.ogg"
                    activate_sound "audio/sfx/click.ogg"
                    text_font FONT_HAND_FALLBACK
                    text_size 24
                    text_color ("#86efac" if giveaway_submitted else "#ffe49e")
                    text_hover_color "#ffffff"
                    text_insensitive_color "#94a3b8"
                    text_xalign 0.5
                    text_yalign 0.5

                textbutton _("Sao chép mã"):
                    style "hud_btn_pill"
                    action Function(giveaway_copy_receipt_ui)
                    xsize 190
                    ysize 58
                    text_size 22
