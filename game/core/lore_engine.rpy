## ============================================================================
## LORE FRAGMENT ENGINE (Persistent Unlock, Synthesis & Unread State)
## ============================================================================
## Pure deterministic logic - safe both in live Ren'Py and pure-Python pytest.

init -1 python:

    def _lore_t(s):
        return __(s) if "__" in globals() else s

    def _lore_persistent_set(attr_name):
        pers = globals().get("persistent")
        if pers is None and "store" in globals():
            pers = getattr(store, "persistent", None)
        if pers is None:
            return set()
        val = getattr(pers, attr_name, None)
        if not isinstance(val, set):
            val = set(val or ())
            setattr(pers, attr_name, val)
        return val

    def lore_unlocked_notes_set():
        return _lore_persistent_set("unlocked_notes")

    def lore_seen_notes_set():
        return _lore_persistent_set("seen_notes")

    def lore_unlocked_threads_set():
        return _lore_persistent_set("unlocked_threads")

    def lore_seen_threads_set():
        return _lore_persistent_set("seen_threads")

    def _lore_notify(msg):
        if "renpy" in globals() and hasattr(renpy, "notify"):
            renpy.notify(msg)

    def get_thread_progress(thread_def, unlocked_notes=None, unlocked_threads=None):
        unotes = set(unlocked_notes) if unlocked_notes is not None else lore_unlocked_notes_set()
        uthreads = set(unlocked_threads) if unlocked_threads is not None else lore_unlocked_threads_set()

        if "required_threads" in thread_def:
            req_t = thread_def["required_threads"]
            any_n = thread_def.get("required_any_notes", ())
            have_t = sum(1 for tid in req_t if tid in uthreads)
            have_any = 1 if (not any_n or any(nid in unotes for nid in any_n)) else 0
            total = len(req_t) + (1 if any_n else 0)
            have = have_t + have_any
            return have, total, (have >= total)

        req_n = thread_def.get("required_notes", ())
        min_c = int(thread_def.get("min_count", len(req_n)))
        have = sum(1 for nid in req_n if nid in unotes)
        return min(have, min_c), min_c, (have >= min_c)

    def sync_lore_threads(silent=False):
        unotes = lore_unlocked_notes_set()
        uthreads = lore_unlocked_threads_set()
        newly = []
        # Two passes ensure dependent meta-threads (e.g. Mạch IV) unlock right after I-III
        for _ in range(2):
            for tdef in LORE_THREADS:
                tid = tdef["id"]
                if tid in uthreads:
                    continue
                _, _, ready = get_thread_progress(tdef, unotes, uthreads)
                if ready:
                    uthreads.add(tid)
                    newly.append(tid)
        if newly and not silent:
            tname = _lore_t(LORE_THREAD_BY_ID[newly[-1]]["title"])
            _lore_notify("{}: {}".format(_lore_t("Hồ sơ đã khớp"), tname))
        return newly

    def unlock_lore_note(note_id, silent=False):
        if note_id not in LORE_NOTE_BY_ID:
            return False
        ndef = LORE_NOTE_BY_ID[note_id]
        ntitle = _lore_t(ndef["title"])
        unotes = lore_unlocked_notes_set()
        if note_id in unotes:
            newly = sync_lore_threads(silent=True)
            if not silent:
                _lore_notify("{}: {}".format(_lore_t("Đã có trong Ghi chú"), ntitle))
            return False
        unotes.add(note_id)
        newly = sync_lore_threads(silent=True)
        if not silent:
            if newly:
                tname = _lore_t(LORE_THREAD_BY_ID[newly[-1]]["title"])
                _lore_notify("{}: {}  |  {}: {}".format(_lore_t("Ghi chú mới"), ntitle, _lore_t("Hồ sơ đã khớp"), tname))
            else:
                _lore_notify("{}: {}".format(_lore_t("Ghi chú mới"), ntitle))
        return True

    def lore_mark_note_seen(note_id):
        if note_id in lore_unlocked_notes_set():
            lore_seen_notes_set().add(note_id)

    def lore_mark_thread_seen(thread_id):
        if thread_id in lore_unlocked_threads_set():
            lore_seen_threads_set().add(thread_id)

    def lore_unread_count():
        unotes = lore_unlocked_notes_set()
        snotes = lore_seen_notes_set()
        uthreads = lore_unlocked_threads_set()
        sthreads = lore_seen_threads_set()
        return len(unotes - snotes) + len(uthreads - sthreads)

    def lore_has_unread():
        return lore_unread_count() > 0

    def lore_progress_stats():
        unotes = lore_unlocked_notes_set()
        uthreads = lore_unlocked_threads_set()
        return (len(unotes), len(LORE_NOTES), len(uthreads), len(LORE_THREADS))

    def lore_filtered_notes(category="all"):
        if category == "all":
            return list(LORE_NOTES)
        return [n for n in LORE_NOTES if n["category"] == category]
