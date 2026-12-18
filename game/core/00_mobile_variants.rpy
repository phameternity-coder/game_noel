## ============================================================================
## EARLY MOBILE VARIANT NORMALIZATION (runs before gui.rpy init -2)
## Ensures 6.1"-6.9" Android phones (APK) and non-Chrome Android/iOS browsers
## (Web) always receive "touch", "small", and "mobile" variants cleanly.
## ============================================================================

init -999 python:
    import math

    MOBILE_UA_REGEX = (
        r"Android|iPhone|iPad|iPod|Mobile|Tablet|Silk|"
        r"SamsungBrowser|OPR/|Opera|UCBrowser|CocCoc|MiuiBrowser|"
        r"VivoBrowser|HeyTapBrowser|HuaweiBrowser|Quark"
    )

    def _insert_variant_once(variants, name):
        if name not in variants:
            variants.insert(0, name)

    def _normalize_mobile_variants(
        variants,
        is_android=False,
        is_ios=False,
        is_web=False,
        diag_inches=None,
        min_side_inches=None,
        web_is_mobile=False,
        web_is_touch=False,
        web_min_css_side=None,
    ):
        """Pure helper normalizing config.variants without breaking desktop PC."""
        v = list(variants)
        if "tv" in v or "firetv" in v or "chromeos" in v:
            return v

        if is_android or is_ios:
            _insert_variant_once(v, "mobile")
            _insert_variant_once(v, "touch")
            # Most modern Android phones are 6.1"-6.9" (Ren'Py SDK sets diag>=6 as tablet).
            is_phone_size = (
                (diag_inches is not None and diag_inches < 7.6)
                or (min_side_inches is not None and min_side_inches < 3.7)
            )
            if is_phone_size or (is_ios and "phone" in v):
                _insert_variant_once(v, "phone")
                _insert_variant_once(v, "small")
            return v

        if is_web:
            if web_is_mobile or (web_is_touch and web_min_css_side is not None and web_min_css_side <= 1024):
                _insert_variant_once(v, "mobile")
                _insert_variant_once(v, "touch")
                if web_min_css_side is None or web_min_css_side <= 900:
                    _insert_variant_once(v, "phone")
                    _insert_variant_once(v, "small")
                elif "medium" not in v:
                    _insert_variant_once(v, "tablet")
                    _insert_variant_once(v, "medium")
            return v

        return v

    def _apply_early_mobile_variants():
        variants = getattr(config, "variants", None)
        if not isinstance(variants, list):
            return

        is_android = bool(getattr(renpy, "android", False))
        is_ios = bool(getattr(renpy, "ios", False))
        is_web = bool(getattr(renpy, "emscripten", False)) or ("web" in variants)

        diag_in = None
        min_side_in = None
        if is_android:
            try:
                import android
                info = renpy.display.get_info()
                dpi = float(android.get_dpi() or 0)
                if dpi > 0 and info is not None:
                    w = float(getattr(info, "current_w", 0) or 0)
                    h = float(getattr(info, "current_h", 0) or 0)
                    if w > 0 and h > 0:
                        diag_in = math.hypot(w, h) / dpi
                        min_side_in = min(w, h) / dpi
            except Exception:
                pass

        web_mobile = False
        web_touch = False
        web_min_side = None
        if is_web:
            try:
                import emscripten
                js_mob = (
                    "(function(){try{"
                    "var ua=navigator.userAgent||'';"
                    "if(/Android|iPhone|iPad|iPod|Mobile|Tablet|Silk|SamsungBrowser|OPR\\/|Opera|UCBrowser|CocCoc|MiuiBrowser|VivoBrowser|HeyTapBrowser|HuaweiBrowser|Quark/i.test(ua)) return 1;"
                    "if((navigator.maxTouchPoints||0)>0 && window.matchMedia && window.matchMedia('(pointer: coarse)').matches) return 1;"
                    "}catch(e){} return 0;})()"
                )
                js_touch = (
                    "(function(){try{"
                    "if(('ontouchstart' in window)||(navigator.maxTouchPoints||0)>0) return 1;"
                    "}catch(e){} return 0;})()"
                )
                js_min_side = (
                    "(function(){try{"
                    "var sw=Math.min(window.screen.width||9999, window.screen.height||9999);"
                    "var iw=Math.min(window.innerWidth||9999, window.innerHeight||9999);"
                    "return Math.min(sw, iw);"
                    "}catch(e){} return 9999;})()"
                )
                web_mobile = int(emscripten.run_script_int(js_mob)) == 1
                web_touch = int(emscripten.run_script_int(js_touch)) == 1
                raw_min = int(emscripten.run_script_int(js_min_side))
                if 0 < raw_min < 9999:
                    web_min_side = raw_min
            except Exception:
                pass

        new_variants = _normalize_mobile_variants(
            variants,
            is_android=is_android,
            is_ios=is_ios,
            is_web=is_web,
            diag_inches=diag_in,
            min_side_inches=min_side_in,
            web_is_mobile=web_mobile,
            web_is_touch=web_touch,
            web_min_css_side=web_min_side,
        )
        variants[:] = new_variants

    _apply_early_mobile_variants()

    ## ========================================================================
    ## SHARED DEVICE & PERFORMANCE PROFILE CONTRACT (used by all isolated modules)
    ## ========================================================================
    _UX_CACHE_LOW_PERF_HW = None

    def _ux_reset_device_profile_cache():
        global _UX_CACHE_LOW_PERF_HW
        _UX_CACHE_LOW_PERF_HW = None

    def ux_safe_inset_x():
        """Lề ngang an toàn cho máy tai thỏ / nốt ruồi / bo góc (19.5:9 - 21:9)."""
        fn = globals().get("ux_is_phone_ui", None)
        is_phone = fn() if callable(fn) else (renpy.variant("small") or renpy.variant("touch"))
        return 38 if is_phone else 22

    def _ux_detect_low_perf_hw():
        """Nhận diện Web Mobile, iPhone/Android cũ hoặc trình duyệt không phải Chrome."""
        global _UX_CACHE_LOW_PERF_HW
        if _UX_CACHE_LOW_PERF_HW is not None:
            return _UX_CACHE_LOW_PERF_HW
        is_web = False
        try:
            is_web = bool(renpy.variant("web"))
        except Exception:
            is_web = False
        if is_web:
            fn_mob = globals().get("ux_is_mobile_or_tablet", None)
            if callable(fn_mob) and fn_mob():
                _UX_CACHE_LOW_PERF_HW = True
                return True
            try:
                import emscripten
                js = (
                    "(function(){"
                    "try{"
                    "var ua=navigator.userAgent||'';"
                    "var mem=Number(navigator.deviceMemory||0);"
                    "var cores=Number(navigator.hardwareConcurrency||0);"
                    "if(/Android|iPhone|iPad|iPod|Mobile|Tablet|Silk|SamsungBrowser|OPR\\/|Opera|UCBrowser|CocCoc|MiuiBrowser|VivoBrowser|HeyTapBrowser|HuaweiBrowser|Quark/i.test(ua)) return 1;"
                    "if(mem>0 && mem<=4) return 1;"
                    "if(cores>0 && cores<=4) return 1;"
                    "if(/Firefox|iPhone OS 1[0-5]/i.test(ua)) return 1;"
                    "}catch(e){}"
                    "return 0;"
                    "})()"
                )
                _UX_CACHE_LOW_PERF_HW = (int(emscripten.run_script_int(js)) == 1)
                return _UX_CACHE_LOW_PERF_HW
            except Exception:
                _UX_CACHE_LOW_PERF_HW = False
                return False
        if getattr(renpy, "android", False) or getattr(renpy, "ios", False):
            low_ram = False
            try:
                with open("/proc/meminfo", "r") as f:
                    for line in f:
                        if line.startswith("MemTotal:"):
                            kb = int(line.split()[1])
                            low_ram = (kb <= 3600000)
                            break
            except Exception:
                pass
            _UX_CACHE_LOW_PERF_HW = low_ram
            return low_ram
        _UX_CACHE_LOW_PERF_HW = False
        return False

    def ux_is_low_perf_device():
        """True khi cần bật chế độ mượt (tắt boil 3-frame, hạ hiệu ứng nặng)."""
        p = globals().get("persistent", None)
        mode = getattr(p, "low_perf_mode", "auto") if p is not None else "auto"
        if mode == "on":
            return True
        if mode == "off":
            return False
        return _ux_detect_low_perf_hw()

    def ux_low_perf_label():
        tr = globals().get("_t", lambda s: s)
        p = globals().get("persistent", None)
        mode = getattr(p, "low_perf_mode", "auto") if p is not None else "auto"
        if mode == "on":
            return tr("Luôn bật")
        if mode == "off":
            return tr("Tắt")
        return tr("Tự động (Đang bật)") if _ux_detect_low_perf_hw() else tr("Tự động (Chuẩn)")

    def ux_cycle_low_perf_mode():
        p = globals().get("persistent", None)
        if p is None:
            return
        cur = getattr(p, "low_perf_mode", "auto")
        p.low_perf_mode = {"auto": "on", "on": "off", "off": "auto"}.get(cur, "auto")
        if hasattr(renpy, "save_persistent"):
            try:
                renpy.save_persistent()
            except Exception:
                pass
        sync_fn = globals().get("web_cookie_sync_if_allowed", None)
        if callable(sync_fn):
            sync_fn()
        if hasattr(renpy, "restart_interaction"):
            renpy.restart_interaction()

