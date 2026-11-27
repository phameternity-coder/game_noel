"""Kiểu dữ liệu cho Core. KHÔNG import renpy. Dùng dataclass bất biến (frozen)
nên hợp với rollback của Ren'Py: mỗi lần đổi state là tạo state mới.
Thời gian: số phút nguyên tính từ 17:00 (0=17:00, 420=00:00, 810=06:30, 825=06:45)."""
from dataclasses import dataclass, field
from typing import Optional


@dataclass(frozen=True)
class StoryFlags:
    blamed_friend: bool = False     # LC3 đổ thừa buổi sáng -> mất 5 kẹo
    used_far_trash_bin: bool = False  # vứt rác thùng xa -> nhặt thẻ HS
    cleaned_star: bool = False      # lau ngôi sao -> điều kiện Hidden
    tree_decorated: bool = False    # xong cây thông (kiểm tra lúc 00:00)
    exam_missed: bool = False       # qua 06:45


@dataclass(frozen=True)
class GameState:
    game_minutes: int = 0
    phase: str = "MORNING_INTRO"
    stress: float = 0.0
    hunger: float = 100.0
    flags: StoryFlags = field(default_factory=StoryFlags)
    phase_checklist_done: bool = False  # đã xong việc của phase hiện tại chưa
    carry_over: bool = False            # có việc dồn từ phase trước không
    death_ending: Optional[str] = None  # "STRESS" | "HUNGER" | None


@dataclass(frozen=True)
class Event:
    """type: PHASE_CHANGED, DEADLINE_PENALTY, RESENTMENT, WARNING_SHAKE,
    EXAM_DEADLINE, DEATH"""
    type: str
    at: int
    stress: float = 0.0
    hunger: float = 0.0
    detail: str = ""
