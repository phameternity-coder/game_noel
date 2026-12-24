## WEB COOKIE CONSENT (< 1 KB) & MOBILE/TABLET ROTATE HINT (5s)

init -1 python:
    import builtins
    import json
    import urllib.parse

    WEB_COOKIE_NAME = "qhqn_noel_p"
    WEB_LS_PERSISTENT_KEY = "qhqn_noel_p_v1"
    WEB_COOKIE_MAX_BYTES = 1024
    _ROTATE_HINT_SHOWN_SESSION = False
    _WEB_COOKIE_DECLINED_SESSION = False
    _WEB_COOKIE_BOOTSTRAPPED = False
    _WEB_SAVE_HOOKED = False
    _UX_CACHE_MOBILE = None
    _UX_CACHE_CAN_FS = None

    def _ux_reset_runtime_caches():
        global _UX_CACHE_MOBILE, _UX_CACHE_CAN_FS
        _UX_CACHE_MOBILE = None
        _UX_CACHE_CAN_FS = None

    def ux_reset_session_flags():
        global _ROTATE_HINT_SHOWN_SESSION, _WEB_COOKIE_DECLINED_SESSION
        _ROTATE_HINT_SHOWN_SESSION = False
        _WEB_COOKIE_DECLINED_SESSION = False

    def _ux_persistent():
        return globals().get("persistent", None)

    def _ux_is_web():
        try:
            return bool(renpy.variant("web"))
        except Exception:
            return False

    def _ux_run_js_str(code, default=""):
        if not _ux_is_web():
            return default
        try:
            import emscripten
            res = emscripten.run_script_string(code)
            return res if isinstance(res, str) else default
        except Exception:
            return default

    def _ux_run_js_int(code, default=0):
        if not _ux_is_web():
            return default
        try:
            import emscripten
            return int(emscripten.run_script_int(code))
        except Exception:
            return default

    def _ux_run_js(code):
        if not _ux_is_web():
            return False
        try:
            import emscripten
            emscripten.run_script(code)
            return True
        except Exception:
            return False

    def ux_is_mobile_or_tablet():
        """Nhận diện điện thoại và máy tính bảng (Android APK, iOS, iPad, Android Web/Tablet). Cache 1 lần mỗi phiên."""
        global _UX_CACHE_MOBILE
        try:
            if getattr(renpy, "android", False) or getattr(renpy, "ios", False):
                return True
            for v in ("android", "ios", "mobile", "tablet", "touch"):
                if renpy.variant(v):
                    return True
        except Exception:
            pass
        if _ux_is_web():
            if _UX_CACHE_MOBILE is not None:
                return _UX_CACHE_MOBILE
            # Phát hiện cả iPadOS 13+ và các trình duyệt Android (Samsung, Firefox, Opera, UC, CocCoc, Miui...)
            js = (
                "(function(){"
                "try{"
                "var ua=navigator.userAgent||'';"
                "if(/Android|iPhone|iPad|iPod|Mobile|Tablet|Silk|SamsungBrowser|UCBrowser|MiuiBrowser|VivoBrowser|HeyTapBrowser|HuaweiBrowser|Quark/i.test(ua)) return 1;"
                "if((navigator.maxTouchPoints||0)>0 && window.matchMedia && window.matchMedia('(pointer: coarse)').matches) return 1;"
                "}catch(e){}"
                "return 0;"
                "})()"
            )
            _UX_CACHE_MOBILE = (_ux_run_js_int(js, 0) == 1)
            return _UX_CACHE_MOBILE
        return False

    def ux_is_mobile_web():
        return _ux_is_web() and ux_is_mobile_or_tablet()

    def ux_is_phone_ui():
        """True trên điện thoại/tablet (Android/iOS hoặc mobile web), không ảnh hưởng PC."""
        try:
            if renpy.variant("pc"):
                return False
            if renpy.variant("small") or renpy.variant("touch") or renpy.variant("mobile"):
                return True
        except Exception:
            pass
        return bool(ux_is_mobile_or_tablet())

    def ux_can_fullscreen():
        """Trả về False trên Safari iOS/iPadOS vì Apple chặn Fullscreen trong iframe."""
        global _UX_CACHE_CAN_FS
        try:
            if renpy.variant("pc"):
                return True
        except Exception:
            pass
        if not _ux_is_web():
            return False
        if _UX_CACHE_CAN_FS is not None:
            return _UX_CACHE_CAN_FS
        js = (
            "(function(){"
            "try{"
            "var ua=navigator.userAgent||'';"
            "if(/iPhone|iPod|iPad/i.test(ua)) return 0;"
            "if((navigator.maxTouchPoints||0)>0 && /Macintosh/i.test(ua)) return 0;"
            "if(document.fullscreenEnabled||document.webkitFullscreenEnabled) return 1;"
            "}catch(e){}"
            "return 0;"
            "})()"
        )
        _UX_CACHE_CAN_FS = (_ux_run_js_int(js, 0) == 1)
        return _UX_CACHE_CAN_FS

    def ux_should_show_rotate_hint():
        """Chỉ hiện 1 lần duy nhất (5s) trên APK và Web điện thoại/máy tính bảng."""
        global _ROTATE_HINT_SHOWN_SESSION
        if _ROTATE_HINT_SHOWN_SESSION:
            return False
        p = _ux_persistent()
        if p is not None and bool(getattr(p, "rotate_hint_seen", False)):
            return False
        return ux_is_mobile_or_tablet()

    def ux_dismiss_rotate_hint():
        global _ROTATE_HINT_SHOWN_SESSION
        _ROTATE_HINT_SHOWN_SESSION = True
        p = _ux_persistent()
        if p is not None:
            p.rotate_hint_seen = True
            if hasattr(renpy, "save_persistent"):
                try:
                    renpy.save_persistent()
                except Exception:
                    pass
        web_cookie_sync_if_allowed()
        if hasattr(renpy, "hide_screen"):
            try:
                renpy.hide_screen("rotate_landscape_hint_screen")
            except Exception:
                pass

    def web_cookie_build_payload():
        """Tạo JSON gọn (< 1 KB) lưu ngôn ngữ, cài đặt, thành tựu, ghi chú và Giveaway."""
        p = _ux_persistent()
        lang = "en" if (hasattr(store, "_preferences") and getattr(store._preferences, "language", None) == "english") else "vi"
        payload = {
            "c": 1,
            "l": lang,
            "r": 1 if (p is not None and bool(getattr(p, "rotate_hint_seen", False))) else 0,
            "rm": 1 if (p is not None and bool(getattr(p, "reduce_motion", False))) else 0,
        }
        lp = getattr(p, "low_perf_mode", "auto") if p is not None else "auto"
        if lp in ("on", "off"):
            payload["lp"] = lp
        if p is not None:
            ach = sorted(str(x) for x in (getattr(p, "achievements", None) or set()))
            if ach:
                payload["a"] = ach
            notes = sorted(str(x) for x in (getattr(p, "unlocked_notes", None) or set()))
            if notes:
                payload["n"] = notes
            gp = getattr(p, "giveaway_pending", None)
            if hasattr(gp, "get") and gp.get("run_code") and not gp.get("submitted"):
                payload["g"] = {
                    "rc": str(gp.get("run_code", ""))[:24],
                    "nm": str(gp.get("name", ""))[:32],
                    "cl": str(gp.get("student_class", ""))[:16],
                    "sc": str(gp.get("school", ""))[:40],
                }
        encoded = urllib.parse.quote(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), safe="")
        # Bảo vệ giới hạn cứng <= 1024 bytes, ưu tiên giữ consent, ngôn ngữ và Giveaway
        if len(encoded.encode("ascii")) > WEB_COOKIE_MAX_BYTES:
            payload.pop("n", None)
            encoded = urllib.parse.quote(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), safe="")
        if len(encoded.encode("ascii")) > WEB_COOKIE_MAX_BYTES:
            payload.pop("a", None)
            encoded = urllib.parse.quote(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), safe="")
        return encoded

    def web_cookie_parse_payload(raw_encoded):
        if not raw_encoded:
            return None
        try:
            text = urllib.parse.unquote(str(raw_encoded))
            data = json.loads(text)
            return data if hasattr(data, "get") else None
        except Exception:
            return None

    def web_cookie_read_raw():
        if not _ux_is_web():
            return ""
        ls_key = json.dumps(WEB_LS_PERSISTENT_KEY)
        js = (
            "(function(){"
            "try{"
            "var ls=window.localStorage.getItem(" + ls_key + ");"
            "if(ls) return ls;"
            "}catch(e){}"
            "try{"
            "var parts=(document.cookie||'').split(';');"
            "for(var i=0;i<parts.length;i++){"
            "var kv=parts[i].trim();"
            "if(kv.indexOf('" + WEB_COOKIE_NAME + "=')===0){return kv.slice(" + str(len(WEB_COOKIE_NAME) + 1) + ");}"
            "}"
            "}catch(e){}"
            "return '';"
            "})()"
        )
        return _ux_run_js_str(js, "")

    def web_cookie_write_raw(encoded_value):
        if not _ux_is_web():
            return False
        if len(encoded_value.encode("ascii")) > WEB_COOKIE_MAX_BYTES:
            return False
        val_js = json.dumps(encoded_value)
        ls_key = json.dumps(WEB_LS_PERSISTENT_KEY)
        js = (
            "(function(){"
            "try{window.localStorage.setItem(" + ls_key + "," + val_js + ");}catch(e){}"
            "try{"
            "var sec=(location.protocol==='https:')?'; SameSite=None; Secure':'; SameSite=Lax';"
            "document.cookie='" + WEB_COOKIE_NAME + "='+" + val_js + "+'; max-age=31536000; path=/'+sec;"
            "}catch(e){}"
            "})();"
        )
        return _ux_run_js(js)

    def web_cookie_clear():
        if not _ux_is_web():
            return False
        ls_key = json.dumps(WEB_LS_PERSISTENT_KEY)
        js = (
            "(function(){"
            "try{window.localStorage.removeItem(" + ls_key + ");}catch(e){}"
            "try{"
            "var sec=(location.protocol==='https:')?'; SameSite=None; Secure':'; SameSite=Lax';"
            "document.cookie='" + WEB_COOKIE_NAME + "=; max-age=0; path=/'+sec;"
            "document.cookie='" + WEB_COOKIE_NAME + "=; max-age=0; path=/; SameSite=Lax';"
            "}catch(e){}"
            "})();"
        )
        return _ux_run_js(js)

    def web_cookie_apply_payload(data):
        """Khôi phục dữ liệu nhẹ từ cookie khi bộ nhớ trình duyệt IDBFS bị xóa."""
        if not hasattr(data, "get"):
            return False
        p = _ux_persistent()
        if p is None:
            return False
        if data.get("c") == 1:
            p.web_cookie_consent = True
        if data.get("r") == 1:
            p.rotate_hint_seen = True
        if data.get("rm") == 1:
            p.reduce_motion = True
        lp = data.get("lp")
        if lp in ("auto", "on", "off"):
            p.low_perf_mode = lp
        ach = data.get("a")
        if isinstance(ach, builtins.list) and ach:
            cur_a = set(getattr(p, "achievements", None) or set())
            cur_a.update(str(x) for x in ach)
            p.achievements = cur_a
            if "hidden_end" in cur_a:
                if callable(globals().get("sync_main_menu_music")):
                    sync_main_menu_music()
                if callable(globals().get("play_main_menu_bgm_if_active")):
                    play_main_menu_bgm_if_active()
        notes = data.get("n")
        if isinstance(notes, builtins.list) and notes:
            cur_n = set(getattr(p, "unlocked_notes", None) or set())
            cur_n.update(str(x) for x in notes)
            p.unlocked_notes = cur_n
            if callable(globals().get("sync_lore_threads")):
                sync_lore_threads(silent=True)
        gp = data.get("g")
        if hasattr(gp, "get") and gp.get("rc") and not getattr(p, "giveaway_pending", None):
            p.giveaway_pending = {
                "run_code": str(gp.get("rc", "")),
                "name": str(gp.get("nm", "")),
                "student_class": str(gp.get("cl", "")),
                "school": str(gp.get("sc", "")),
                "game_time": "06:45",
                "submitted": False,
            }
        lang = data.get("l")
        if lang == "en" and hasattr(renpy, "change_language"):
            try:
                if getattr(store._preferences, "language", None) != "english":
                    renpy.change_language("english")
            except Exception:
                pass
        return True

    def web_cookie_sync_if_allowed():
        if not _ux_is_web():
            return False
        p = _ux_persistent()
        if p is None or getattr(p, "web_cookie_consent", None) is not True:
            return False
        return web_cookie_write_raw(web_cookie_build_payload())

    def web_cookie_should_prompt():
        if not _ux_is_web():
            return False
        if _WEB_COOKIE_DECLINED_SESSION:
            return False
        p = _ux_persistent()
        if p is not None and getattr(p, "web_cookie_consent", None) in (True, False):
            return False
        return True

    def web_cookie_accept():
        global _WEB_COOKIE_DECLINED_SESSION
        _WEB_COOKIE_DECLINED_SESSION = False
        p = _ux_persistent()
        if p is not None:
            p.web_cookie_consent = True
        web_cookie_sync_if_allowed()
        if hasattr(renpy, "save_persistent"):
            try:
                renpy.save_persistent()
            except Exception:
                pass
        if hasattr(renpy, "hide_screen"):
            renpy.hide_screen("web_cookie_consent_screen")
        renpy.notify(_t("Đã bật lưu tiến trình bằng Cookie."))

    def web_cookie_decline():
        global _WEB_COOKIE_DECLINED_SESSION
        _WEB_COOKIE_DECLINED_SESSION = True
        p = _ux_persistent()
        if p is not None:
            p.web_cookie_consent = False
        web_cookie_clear()
        if hasattr(renpy, "save_persistent"):
            try:
                renpy.save_persistent()
            except Exception:
                pass
        if hasattr(renpy, "hide_screen"):
            renpy.hide_screen("web_cookie_consent_screen")
        renpy.notify(_t("Không lưu Cookie. Bạn vẫn có thể chơi bình thường."))

    def web_cookie_toggle():
        p = _ux_persistent()
        if p is not None and getattr(p, "web_cookie_consent", None) is True:
            web_cookie_decline()
        else:
            web_cookie_accept()
        if hasattr(renpy, "restart_interaction"):
            renpy.restart_interaction()

    def _web_bootstrap_and_hook():
        global _WEB_COOKIE_BOOTSTRAPPED, _WEB_SAVE_HOOKED
        if not _ux_is_web():
            return
        if not _WEB_COOKIE_BOOTSTRAPPED:
            _WEB_COOKIE_BOOTSTRAPPED = True
            raw = web_cookie_read_raw()
            data = web_cookie_parse_payload(raw)
            if data is not None and web_cookie_apply_payload(data):
                if hasattr(renpy, "restart_interaction"):
                    renpy.restart_interaction()
        if not _WEB_SAVE_HOOKED and hasattr(renpy, "save_persistent"):
            _WEB_SAVE_HOOKED = True
            _orig_save_persistent = renpy.save_persistent

            def _wrapped_save_persistent(*args, **kwargs):
                rv = _orig_save_persistent(*args, **kwargs)
                web_cookie_sync_if_allowed()
                return rv

            renpy.save_persistent = _wrapped_save_persistent

    def ux_on_main_menu_show():
        """Gọi khi vào Màn hình chính: khôi phục cookie/localStorage nhẹ (Web), gợi ý xoay ngang & hộp cookie."""
        _web_bootstrap_and_hook()
        fn_restore = globals().get("ux_restore_web_save_if_needed", None)
        if callable(fn_restore):
            fn_restore()
        if ux_should_show_rotate_hint() and hasattr(renpy, "show_screen"):
            if not renpy.get_screen("rotate_landscape_hint_screen"):
                renpy.show_screen("rotate_landscape_hint_screen")
        if web_cookie_should_prompt() and hasattr(renpy, "show_screen"):
            if not renpy.get_screen("web_cookie_consent_screen"):
                renpy.show_screen("web_cookie_consent_screen")


screen web_cookie_consent_screen():
    zorder 240
    $ _ck_mob = ux_is_phone_ui()

    frame:
        background Frame("gui/custom/card_surface.png", Borders(14, 14, 14, 14))
        xpos (36 if _ck_mob else 490)
        ypos (16 if _ck_mob else 22)
        xsize (1440 if _ck_mob else 940)
        padding ((28, 20) if _ck_mob else (20, 12))

        hbox:
            spacing (24 if _ck_mob else 16)
            xfill True
            yalign 0.5

            vbox:
                spacing (6 if _ck_mob else 2)
                xmaximum (920 if _ck_mob else 630)
                yalign 0.5
                text _("Cho phép dùng Cookie để lưu tiến trình game?") font FONT_MONO_BOLD size (32 if _ck_mob else 18) color "#f2c96b"
                text _("Giúp giữ lại cài đặt, thành tựu, ghi chú và mã Giveaway khi đóng trình duyệt.") font FONT_HAND_FALLBACK size (30 if _ck_mob else 19) color "#e6e1d6"

            hbox:
                spacing (14 if _ck_mob else 10)
                xalign 1.0
                yalign 0.5

                button:
                    style "main_menu_sfx_button"
                    background Solid("#f2c96b")
                    hover_background Solid("#ffe49e")
                    padding ((30, 16) if _ck_mob else (18, 9))
                    yminimum (74 if _ck_mob else 0)
                    action Function(web_cookie_accept)
                    text _("Đồng ý") font FONT_MONO_BOLD size (28 if _ck_mob else 17) color "#0b111c"

                button:
                    style "main_menu_sfx_button"
                    background Frame("gui/custom/btn_sharp_idle.png", Borders(10, 8, 10, 8))
                    hover_background Frame("gui/custom/btn_sharp_hover.png", Borders(10, 8, 10, 8))
                    padding ((26, 16) if _ck_mob else (16, 9))
                    yminimum (74 if _ck_mob else 0)
                    action Function(web_cookie_decline)
                    text _("Không lưu") font FONT_MONO_BOLD size (28 if _ck_mob else 17) color "#e6e1d6"


screen web_preferences_notice():
    $ _wp_mob = ux_is_phone_ui()
    frame background Solid("#94a3b828") xfill True ysize 1 padding (0, 0)
    if ux_is_mobile_web():
        text _("Mobile (iOS / Android): Chạm màn hình để bật âm thanh và xoay ngang điện thoại. Trên Safari iPhone, bạn có thể ẩn thanh địa chỉ hoặc Thêm vào MH chính để xem rộng hơn.") font FONT_HAND_FALLBACK size (25 if _wp_mob else 19) color "#86efac" xmaximum (1268 if _wp_mob else 564)
    else:
        text _("Trên Web: Bấm vào màn hình để bật âm thanh, hoặc bật Toàn màn hình để chơi thoải mái hơn.") font FONT_HAND_FALLBACK size (25 if _wp_mob else 19) color "#86efac" xmaximum (1268 if _wp_mob else 564)
    hbox:
        spacing 12
        xfill True
        yalign 0.5
        text _("Cookie lưu tiến trình:") font FONT_MONO_BOLD size (23 if _wp_mob else 15) color "#f2c96b" yalign 0.5
        textbutton (_("Đang bật") if persistent.web_cookie_consent is True else _("Đang tắt")):
            style "pref_preset_button"
            xalign 1.0
            yminimum (56 if _wp_mob else 0)
            text_size (24 if _wp_mob else 16)
            action Function(web_cookie_toggle)
