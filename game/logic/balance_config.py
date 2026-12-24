"""Mọi số cân bằng nằm ở đây. Phút tính từ 17:00."""
INF = float("inf")

# (từ_phút, đến_phút, hunger_tụt_mỗi_giờ, stress_tăng_mỗi_giờ)
PASSIVE_DRAIN_WINDOWS = [
    (0,   120, 0,  0),   # 17:00-19:00
    (120, 240, 20, 0),   # 19:00-21:00 (10%/30p = -40%)
    (240, 405, 5,  5),   # 21:00-23:45
    (405, 420, 0,  0),   # 23:45-00:00 (CHƯA CHỐT)
    (420, INF, 5,  0),   # 00:00-hết   (CHƯA CHỐT)
]

# (phase, bắt_đầu_từ_phút). MORNING_INTRO chưa có thời gian game.
PHASE_STARTS = [
    ("CHORES_LIGHT", 0),
    ("DECOR_HEAVY", 120),     # 19:00
    ("TREE_BUILD", 240),      # 21:00
    ("MIDNIGHT_CURSE", 405),  # 23:45
    ("ESCAPE_HUNT", 420),     # 00:00
]

# Vượt mốc mà chưa xong checklist -> dồn việc + phạt
DEADLINE_CHECKPOINTS = [120, 240, 405]
DEADLINE_STRESS_PENALTY = 20

MIDNIGHT_MIN = 420
RESENTMENT_STRESS = 50
RESENTMENT_HUNGER = -25

WARNING_SHAKE_MIN = 810   # 06:30
EXAM_DEADLINE_MIN = 825   # 06:45
BAD_DEADLINE_MIN = 825    # TẠM 07:15, chờ chốt (chốt rồi)

# Time Dilation: 30p in-game = ? giây thực, theo stress (stress_tối_đa, giây)
CURSE_INGAME_MINUTES = 30
CURSE_REAL_SECONDS = [(25, 300), (50, 180), (75, 120), (100, 60)]

START_STRESS = 0.0
START_HUNGER = 100.0

ALL_CHECKPOINTS = sorted(set(DEADLINE_CHECKPOINTS + [
    MIDNIGHT_MIN, WARNING_SHAKE_MIN, EXAM_DEADLINE_MIN]))
