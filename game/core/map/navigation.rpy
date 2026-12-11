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
