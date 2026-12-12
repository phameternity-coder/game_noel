## Location lookup, room access state & BFS pathfinding

init -1 python:
    from collections import deque

    def get_loc_name(loc_id):
        if loc_id in ROOMS:
            return ROOMS[loc_id]["name"]
        if loc_id in PLACES:
            return PLACES[loc_id]["name"]
        return loc_id

    def get_loc_pos(loc_id):
        if loc_id in ROOMS:
            return ROOMS[loc_id]["pos"]
        if loc_id in PLACES:
            return PLACES[loc_id]["pos"]
        return (0.5, 0.5)

    def get_room_access_state(room_id):
        """Trả về: 'curse', 'unlocked', 'door_only', 'locked_forever', 'locked_no_interior', 'locked'."""
        rdata = ROOMS.get(room_id)
        if not rdata:
            return "locked_forever"

        acc = rdata["access"]
        subj = ROOM_TO_SUBJECT.get(room_id)

        if acc == "locked_forever":
            return "locked_forever"
        if acc == "always_open":
            return "unlocked"
        if acc == "door_only":
            return "door_only"

        if subj and subj in store.known_subjects and subj not in store.solved_subjects:
            if acc == "day_only" and store.phase != "horror":
                return "unlocked"
            return "curse"

        if acc == "no_interior_curse":
            if subj and subj in store.solved_subjects:
                return "locked_no_interior"
            return "locked"

        if acc == "day_only":
            if store.phase != "horror":
                return "unlocked"
            if room_id in store.unlocked_rooms or (subj and subj in store.solved_subjects):
                return "unlocked"
            return "locked"

        if room_id in store.unlocked_rooms or (subj and subj in store.solved_subjects):
            return "unlocked"
        return "locked"

    def get_room_map_status(room_id):
        st = get_room_access_state(room_id)
        if st == "curse":
            subj = ROOM_TO_SUBJECT.get(room_id)
            if subj in MANDATORY_SUBJECTS:
                return "main_curse"
            return "known_curse"
        if st in ("unlocked", "door_only"):
            return "unlocked"
        return "locked"

    def bfs_path(start_p, end_p):
        if start_p == end_p:
            return [start_p]
        if start_p not in PLACES or end_p not in PLACES:
            return [start_p]
        visited = {start_p}
        q = deque([[start_p]])
        while q:
            path = q.popleft()
            cur = path[-1]
            for nxt in PLACES.get(cur, {}).get("connections", []):
                if nxt == end_p:
                    return path + [nxt]
                if nxt not in visited:
                    visited.add(nxt)
                    q.append(path + [nxt])
        return [start_p]

    def bfs_distance(start_p, end_p):
        p = bfs_path(start_p, end_p)
        return max(0, len(p) - 1)

    def get_nav_guidance(loc_id, target_id):
        """Tính lộ trình ngắn nhất từ loc_id (P hoặc R) đến target_id (R hoặc PGATE)."""
        if not target_id or (target_id not in ROOMS and target_id not in PLACES):
            return None
        if loc_id == target_id:
            return {
                "target": target_id,
                "target_name": get_loc_name(target_id),
                "reached": True,
                "next_place": None,
                "next_exit": None,
                "highlight_room": None,
                "path": [],
                "steps": 0,
            }

        end_places = [target_id] if target_id in PLACES else list(ROOMS.get(target_id, {}).get("exits", []))
        if not end_places:
            return None

        if loc_id in PLACES:
            if loc_id in end_places:
                return {
                    "target": target_id,
                    "target_name": get_loc_name(target_id),
                    "reached": False,
                    "next_place": None,
                    "next_exit": None,
                    "highlight_room": target_id,
                    "path": [loc_id],
                    "steps": 0,
                }
            best_path = None
            for ep in end_places:
                p = bfs_path(loc_id, ep)
                if p and p[-1] == ep:
                    if best_path is None or len(p) < len(best_path):
                        best_path = p
            if not best_path or len(best_path) < 2:
                return None
            return {
                "target": target_id,
                "target_name": get_loc_name(target_id),
                "reached": False,
                "next_place": best_path[1],
                "next_exit": None,
                "highlight_room": None,
                "path": best_path,
                "steps": len(best_path) - 1,
            }

        cur_exits = ROOMS.get(loc_id, {}).get("exits", [])
        best_exit = None
        best_path = None
        for eid in cur_exits:
            for ep in end_places:
                p = bfs_path(eid, ep)
                if p and p[-1] == ep:
                    if best_path is None or len(p) < len(best_path):
                        best_path = p
                        best_exit = eid
        if not best_exit:
            return None
        return {
            "target": target_id,
            "target_name": get_loc_name(target_id),
            "reached": False,
            "next_place": None,
            "next_exit": best_exit,
            "highlight_room": None,
            "path": best_path,
            "steps": len(best_path) - 1,
        }

    def compute_path_dots(path_places, map_w, map_h, target_id=None, step_px=14):
        """Sinh danh sách tọa độ (x, y) các chấm dọc đường đi ngắn nhất trên ảnh bản đồ."""
        pts = [get_loc_pos(pid) for pid in path_places if pid in PLACES]
        if target_id and target_id in ROOMS and pts:
            pts.append(get_loc_pos(target_id))
        if len(pts) < 2:
            return []
        dots = []
        for idx in range(len(pts) - 1):
            x1, y1 = pts[idx][0] * map_w, pts[idx][1] * map_h
            x2, y2 = pts[idx + 1][0] * map_w, pts[idx + 1][1] * map_h
            dist = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
            n = max(1, int(dist // step_px))
            for k in range(n + 1):
                t = k / float(n)
                dots.append((int(x1 + (x2 - x1) * t), int(y1 + (y2 - y1) * t)))
        return dots
