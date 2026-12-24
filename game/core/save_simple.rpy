## SIMPLE SAVE/LOAD & 3-LAYER WEB PERSISTENCE (IDBFS + localStorage + cookie)
## O(1) cached metadata - zero per-frame FS scans & zero autosave stalls.

init -1 python:
    import base64
    import datetime
    import json
    import os

    WEB_SAVE_MIRROR_KEY = "qhqn_noel_save_v1"
    WEB_SAVE_MIRROR_MAX_BYTES = 524288
    SIMPLE_MANUAL_SLOTS = (1, 2, 3, 4)
    _SIMPLE_TRACKED_SLOTS = ("1-1", "1-2", "1-3", "1-4", "quick-1", "auto-1")
    _UX_SAVE_RESTORED = False
    _UX_SAVE_WRAPPED = False
    _UX_SAVE_CACHE = {"dirty": True, "latest": None, "slots": {}}

    def _ux_save_is_web():
        try:
            return bool(renpy.variant("web"))
        except Exception:
            return False

    def _ux_savedir():
        cfg = globals().get("config", None)
        return getattr(cfg, "savedir", None) if cfg is not None else None

    def _ux_save_file_path(slot_id):
        sdir = _ux_savedir()
        if not sdir or not slot_id:
            return None
        return os.path.join(sdir, "{}-LT1.save".format(slot_id))

    def ux_invalidate_save_cache():
        _UX_SAVE_CACHE["dirty"] = True

    def ux_build_save_summary():
        """Tóm tắt ngắn gọn tiến trình hiện tại để hiển thị trên ô lưu."""
        parts = []
        fn_time = globals().get("format_game_time", None)
        fn_phase = globals().get("get_phase_label", None)
        fn_loc = globals().get("get_loc_name", None)
        tr = globals().get("_t", lambda s: s)
        if callable(fn_time):
            try:
                t_txt = str(fn_time()).strip()
                if t_txt:
                    parts.append(t_txt)
            except Exception:
                pass
        if callable(fn_phase):
            try:
                p_txt = str(tr(fn_phase())).strip()
                if p_txt:
                    parts.append(p_txt)
            except Exception:
                pass
        cur_room = getattr(store, "current_room", None)
        if callable(fn_loc) and cur_room:
            try:
                r_txt = str(fn_loc(cur_room)).strip()
                if r_txt:
                    parts.append(r_txt)
            except Exception:
                pass
        return " - ".join(parts) if parts else tr("Đang chơi")

    def _ux_read_slot_raw(slot_id):
        tr = globals().get("_t", lambda s: s)
        exists = False
        try:
            if hasattr(renpy, "can_load"):
                exists = bool(renpy.can_load(slot_id))
        except Exception:
            exists = False
        if not exists:
            return {"exists": False, "mtime": 0, "time_text": tr("Ô trống"), "desc_text": tr("Chưa có dữ liệu")}
        mt = 0
        time_txt = tr("Đã lưu")
        try:
            if hasattr(renpy, "slot_mtime"):
                mt = renpy.slot_mtime(slot_id) or 0
                if mt:
                    time_txt = datetime.datetime.fromtimestamp(mt).strftime("%d/%m/%Y %H:%M")
        except Exception:
            pass
        desc_txt = tr("Đã lưu")
        try:
            if hasattr(renpy, "slot_json"):
                info = renpy.slot_json(slot_id) or {}
                nm = str(info.get("_save_name", "") or "").strip()
                if nm:
                    desc_txt = nm
        except Exception:
            pass
        if desc_txt == tr("Đã lưu"):
            try:
                if hasattr(renpy, "slot_name"):
                    nm = str(renpy.slot_name(slot_id) or "").strip()
                    if nm:
                        desc_txt = nm
            except Exception:
                pass
        return {"exists": True, "mtime": mt, "time_text": time_txt, "desc_text": desc_txt}

    def ux_refresh_save_cache(force=False):
        """Quét 6 ô lưu chính đúng 1 lần khi dirty hoặc mở màn hình Lưu/Tải."""
        if not force and not _UX_SAVE_CACHE["dirty"]:
            return
        slots = {}
        for sid in _SIMPLE_TRACKED_SLOTS:
            slots[sid] = _ux_read_slot_raw(sid)
        latest = None
        if hasattr(renpy, "newest_slot"):
            try:
                s = renpy.newest_slot(r"^(1-[1-4]|quick-1|auto-1)$")
                if s and slots.get(s, {}).get("exists"):
                    latest = s
                elif s:
                    extra = _ux_read_slot_raw(s)
                    if extra["exists"]:
                        slots[s] = extra
                        latest = s
                if not latest:
                    s2 = renpy.newest_slot()
                    if s2:
                        extra2 = slots.get(s2) or _ux_read_slot_raw(s2)
                        if extra2["exists"]:
                            slots[s2] = extra2
                            latest = s2
            except Exception:
                pass
        _UX_SAVE_CACHE["slots"] = slots
        _UX_SAVE_CACHE["latest"] = latest
        _UX_SAVE_CACHE["dirty"] = False

    def _ux_slot_entry(slot_id):
        if not slot_id:
            return {"exists": False, "mtime": 0, "time_text": "", "desc_text": ""}
        if _UX_SAVE_CACHE["dirty"]:
            ux_refresh_save_cache(False)
        entry = _UX_SAVE_CACHE["slots"].get(slot_id)
        if entry is None:
            entry = _ux_read_slot_raw(slot_id)
            _UX_SAVE_CACHE["slots"][slot_id] = entry
        return entry

    def ux_slot_exists(slot_id):
        return bool(_ux_slot_entry(slot_id).get("exists", False))

    def ux_slot_time_text(slot_id):
        tr = globals().get("_t", lambda s: s)
        return _ux_slot_entry(slot_id).get("time_text", tr("Ô trống"))

    def ux_slot_desc_text(slot_id):
        tr = globals().get("_t", lambda s: s)
        return _ux_slot_entry(slot_id).get("desc_text", tr("Chưa có dữ liệu"))

    def ux_latest_save_slot():
        if _UX_SAVE_CACHE["dirty"]:
            ux_refresh_save_cache(False)
        return _UX_SAVE_CACHE["latest"]

    def ux_has_any_save():
        return bool(ux_latest_save_slot())

    def _ux_mirror_slot_to_localstorage(slot_id):
        if not _ux_save_is_web() or not slot_id:
            return False
        path = _ux_save_file_path(slot_id)
        if not path or not os.path.exists(path):
            return False
        fn_js = globals().get("_ux_run_js", None)
        if not callable(fn_js):
            return False
        # Ưu tiên hàm JS bất đồng bộ (__qhqnMirrorSave) để không làm khựng khung hình
        has_native = False
        fn_int = globals().get("_ux_run_js_int", None)
        if callable(fn_int):
            try:
                has_native = (fn_int("(typeof window.__qhqnMirrorSave==='function')?1:0", 0) == 1)
            except Exception:
                has_native = False
        if has_native:
            p_js = json.dumps(str(path).replace("\\", "/"))
            s_js = json.dumps(str(slot_id))
            fn_js("window.__qhqnMirrorSave(" + p_js + "," + s_js + ");")
            return "native"
        # Fallback cho môi trường kiểm thử giả lập không có JS runtime thật
        try:
            sz = os.path.getsize(path)
            if sz <= 0 or sz > WEB_SAVE_MIRROR_MAX_BYTES:
                return False
            with open(path, "rb") as f:
                raw = f.read()
            payload = json.dumps({
                "slot": str(slot_id),
                "b64": base64.b64encode(raw).decode("ascii"),
            }, separators=(",", ":"))
            val_js = json.dumps(payload)
            key_js = json.dumps(WEB_SAVE_MIRROR_KEY)
            fn_js("(function(){try{window.localStorage.setItem(" + key_js + "," + val_js + ");}catch(e){}})();")
            return True
        except Exception:
            return False

    def _ux_clear_localstorage_mirror_if_matches(slot_id):
        if not _ux_save_is_web() or not slot_id:
            return False
        fn_js = globals().get("_ux_run_js", None)
        if not callable(fn_js):
            return False
        key_js = json.dumps(WEB_SAVE_MIRROR_KEY)
        slot_js = json.dumps(str(slot_id))
        return fn_js(
            "(function(){try{"
            "var raw=window.localStorage.getItem(" + key_js + ");"
            "if(raw){var d=JSON.parse(raw);if(d&&d.slot===" + slot_js + "){window.localStorage.removeItem(" + key_js + ");}}"
            "}catch(e){}})();"
        )

    def ux_clear_all_web_save_mirrors():
        """Xóa mirror save trên localStorage, làm mới cache và đồng bộ IDBFS."""
        ux_invalidate_save_cache()
        if not _ux_save_is_web():
            return False
        fn_js = globals().get("_ux_run_js", None)
        if callable(fn_js):
            key_js = json.dumps(WEB_SAVE_MIRROR_KEY)
            fn_js("(function(){try{window.localStorage.removeItem(" + key_js + ");}catch(e){}})();")
        ux_flush_web_storage(None)
        return True

    def ux_flush_web_storage(mirror_slot=None):
        """Đồng bộ IDBFS + localStorage/cookie chỉ khi người chơi chủ động Lưu/Xóa."""
        if not _ux_save_is_web():
            return False
        fn_ck = globals().get("web_cookie_sync_if_allowed", None)
        if callable(fn_ck):
            try:
                fn_ck()
            except Exception:
                pass
        native_synced = False
        if mirror_slot:
            native_synced = (_ux_mirror_slot_to_localstorage(mirror_slot) == "native")
        if not native_synced:
            fn_js = globals().get("_ux_run_js", None)
            if callable(fn_js):
                fn_js("(function(){try{if(window.__qhqnSyncFs){window.__qhqnSyncFs(true);}}catch(e){}})();")
        return True

    def ux_restore_web_save_if_needed():
        """Khôi phục bản lưu từ localStorage đúng 1 lần lúc khởi động nếu mất IDBFS."""
        global _UX_SAVE_RESTORED
        if _UX_SAVE_RESTORED or not _ux_save_is_web():
            return False
        _UX_SAVE_RESTORED = True
        fn_int = globals().get("_ux_run_js_int", None)
        sdir = _ux_savedir()
        if sdir:
            try:
                os.makedirs(sdir, exist_ok=True)
            except Exception:
                pass
        if callable(fn_int) and sdir:
            try:
                if fn_int("(typeof window.__qhqnRestoreSave==='function')?1:0", 0) == 1:
                    d_js = json.dumps(str(sdir).replace("\\", "/"))
                    restored = fn_int("window.__qhqnRestoreSave(" + d_js + ")", 0)
                    if restored == 1:
                        if hasattr(renpy, "scan_saved_games"):
                            renpy.scan_saved_games()
                        ux_refresh_save_cache(force=True)
                        return True
            except Exception:
                pass
        fn_str = globals().get("_ux_run_js_str", None)
        if not callable(fn_str):
            return False
        key_js = json.dumps(WEB_SAVE_MIRROR_KEY)
        raw = fn_str("(function(){try{return window.localStorage.getItem(" + key_js + ")||'';}catch(e){return '';}})()", "")
        if not raw:
            return False
        try:
            data = json.loads(raw)
            slot_id = str(data.get("slot", "") or "").strip()
            b64 = data.get("b64", "")
            if not slot_id or not b64:
                return False
            path = _ux_save_file_path(slot_id)
            if not path or os.path.exists(path):
                return False
            blob = base64.b64decode(b64)
            if not blob or len(blob) > WEB_SAVE_MIRROR_MAX_BYTES:
                return False
            parent = os.path.dirname(path)
            if parent and not os.path.isdir(parent):
                os.makedirs(parent, exist_ok=True)
            with open(path, "wb") as f:
                f.write(blob)
            if hasattr(renpy, "scan_saved_games"):
                renpy.scan_saved_games()
            ux_refresh_save_cache(force=True)
            ux_flush_web_storage(None)
            return True
        except Exception:
            return False

    def ux_quick_save_now():
        """Lưu nhanh 1 chạm vào quick-1 kèm tóm tắt và mirror bất đồng bộ trên Web."""
        tr = globals().get("_t", lambda s: s)
        summary = ux_build_save_summary()
        store.save_name = summary
        if hasattr(renpy, "take_screenshot"):
            in_menu = False
            try:
                in_menu = bool(getattr(renpy.context(), "_menu", False)) or bool(renpy.get_screen("save"))
            except Exception:
                in_menu = False
            if not in_menu:
                try:
                    renpy.take_screenshot()
                except Exception:
                    pass
        try:
            renpy.save("quick-1", extra_info=summary)
        except TypeError:
            renpy.save("quick-1")
        except Exception:
            if hasattr(renpy, "notify"):
                renpy.notify(tr("Không thể lưu tiến trình (bộ nhớ đầy hoặc bị chặn)."))
            return
        if hasattr(renpy, "scan_saved_games"):
            try:
                renpy.scan_saved_games()
            except Exception:
                pass
        ux_refresh_save_cache(force=True)
        ux_flush_web_storage("quick-1")
        if hasattr(renpy, "restart_interaction"):
            renpy.restart_interaction()
        if hasattr(renpy, "notify"):
            renpy.notify(tr("Đã lưu nhanh tiến trình!"))

    def ux_save_manual_slot(slot_num):
        """Lưu thủ công vào Ô 1..4 với tên tiến trình tự động."""
        tr = globals().get("_t", lambda s: s)
        slot_id = "1-{}".format(int(slot_num))
        summary = ux_build_save_summary()
        store.save_name = summary
        try:
            renpy.save(slot_id, extra_info=summary)
        except TypeError:
            renpy.save(slot_id)
        except Exception:
            if hasattr(renpy, "notify"):
                renpy.notify(tr("Không thể lưu tiến trình (bộ nhớ đầy hoặc bị chặn)."))
            return
        if hasattr(renpy, "scan_saved_games"):
            try:
                renpy.scan_saved_games()
            except Exception:
                pass
        ux_refresh_save_cache(force=True)
        ux_flush_web_storage(slot_id)
        if hasattr(renpy, "restart_interaction"):
            renpy.restart_interaction()
        if hasattr(renpy, "notify"):
            renpy.notify(tr("Đã lưu vào Ô {}!").format(int(slot_num)))

    def ux_delete_save_slot(slot_id):
        """Xóa một bản lưu và đồng bộ ngay trên PC/APK/Web."""
        tr = globals().get("_t", lambda s: s)
        if not slot_id:
            return
        try:
            if hasattr(renpy, "unlink_save"):
                renpy.unlink_save(slot_id)
        except Exception:
            pass
        _ux_clear_localstorage_mirror_if_matches(slot_id)
        ux_flush_web_storage(None)
        if hasattr(renpy, "scan_saved_games"):
            try:
                renpy.scan_saved_games()
            except Exception:
                pass
        ux_refresh_save_cache(force=True)
        if hasattr(renpy, "restart_interaction"):
            renpy.restart_interaction()
        if hasattr(renpy, "notify"):
            renpy.notify(tr("Đã xóa bản lưu."))

    def ux_continue_latest_action():
        slot_id = ux_latest_save_slot()
        if not slot_id:
            return NullAction()
        in_mm = bool(globals().get("main_menu", False))
        return FileLoad(slot_id, confirm=(not in_mm), slot=True)

    def _ux_install_save_hook():
        global _UX_SAVE_WRAPPED
        if _UX_SAVE_WRAPPED or not hasattr(renpy, "save"):
            return
        _UX_SAVE_WRAPPED = True
        _orig_save = renpy.save

        def _wrapped_save(filename, extra_info="", *args, **kwargs):
            if not extra_info:
                try:
                    extra_info = ux_build_save_summary()
                except Exception:
                    extra_info = ""
            rv = _orig_save(filename, extra_info, *args, **kwargs)
            ux_invalidate_save_cache()
            return rv

        renpy.save = _wrapped_save

    _ux_install_save_hook()
