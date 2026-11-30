"""Hàm trung tâm advance_time + sinh tồn + Time Dilation. Hàm thuần, không import renpy."""
from dataclasses import replace
from typing import List, Optional, Tuple

from logic import balance_config as C
from logic.models import Event, GameState, StoryFlags


def clamp(v: float, lo: float = 0.0, hi: float = 100.0) -> float:
    return min(hi, max(lo, v))


def create_initial_state() -> GameState:
    return GameState(stress=C.START_STRESS, hunger=C.START_HUNGER)


def phase_at(minutes: int) -> str:
    result = "CHORES_LIGHT"
    for phase, start in C.PHASE_STARTS:
        if minutes >= start:
            result = phase
    return result


def check_immediate_death(state: GameState, events: List[Event]) -> GameState:
    if state.death_ending:
        return state
    if state.stress >= 100:
        events.append(Event("DEATH", state.game_minutes, detail="STRESS"))
        return replace(state, death_ending="STRESS")
    if state.hunger <= 0:
        events.append(Event("DEATH", state.game_minutes, detail="HUNGER"))
        return replace(state, death_ending="HUNGER")
    return state


def apply_delta(state: GameState, stress: float = 0.0, hunger: float = 0.0,
                events: Optional[List[Event]] = None) -> GameState:
    """Đổi stress/hunger, clamp [0,100], kiểm tra chết ngay. Dùng cho mọi nguồn thay đổi."""
    if events is None:
        events = []
    s = replace(state, stress=clamp(state.stress + stress),
                hunger=clamp(state.hunger + hunger))
    return check_immediate_death(s, events)


def _apply_passive(state: GameState, start: int, end: int, events: List[Event]) -> GameState:
    """Tự tụt/tăng trong đoạn [start, end), chỉ tính phần giao với từng khung giờ."""
    hunger = 0.0
    stress = 0.0
    for w_from, w_to, h_per_hour, s_per_hour in C.PASSIVE_DRAIN_WINDOWS:
        overlap = max(0, min(end, w_to) - max(start, w_from))
        hunger -= overlap / 60 * h_per_hour
        stress += overlap / 60 * s_per_hour
    return apply_delta(replace(state, game_minutes=end), stress=stress, hunger=hunger, events=events)


def _handle_checkpoint(state: GameState, at: int, events: List[Event]) -> GameState:
    s = state
    if at in C.DEADLINE_CHECKPOINTS:
        if not s.phase_checklist_done:
            s = replace(s, carry_over=True)
            events.append(Event("DEADLINE_PENALTY", at, stress=C.DEADLINE_STRESS_PENALTY))
            s = apply_delta(s, stress=C.DEADLINE_STRESS_PENALTY, events=events)
        else:
            s = replace(s, carry_over=False)

    new_phase = phase_at(at)
    if new_phase != s.phase:
        events.append(Event("PHASE_CHANGED", at, detail=f"{s.phase}->{new_phase}"))
        s = replace(s, phase=new_phase, phase_checklist_done=False)

    if at == C.MIDNIGHT_MIN and not s.flags.tree_decorated:
        events.append(Event("RESENTMENT", at, stress=C.RESENTMENT_STRESS, hunger=C.RESENTMENT_HUNGER))
        s = apply_delta(s, stress=C.RESENTMENT_STRESS, hunger=C.RESENTMENT_HUNGER, events=events)
    if at == C.WARNING_SHAKE_MIN:
        events.append(Event("WARNING_SHAKE", at))
    if at == C.EXAM_DEADLINE_MIN:
        events.append(Event("EXAM_DEADLINE", at))
        s = replace(s, flags=replace(s.flags, exam_missed=True))
    return s


def advance_time(state: GameState, delta_mins: int) -> Tuple[GameState, List[Event]]:
    """Mọi hành động tốn thời gian đều đi qua đây. Trả về (state_mới, danh_sách_sự_kiện)."""
    events: List[Event] = []
    if state.death_ending or delta_mins <= 0:
        return state, events

    s = state
    if s.phase == "MORNING_INTRO":  # hành động đầu tiên sau intro -> vào phase theo giờ
        s = replace(s, phase=phase_at(s.game_minutes))
        events.append(Event("PHASE_CHANGED", s.game_minutes, detail=f"MORNING_INTRO->{s.phase}"))

    target = s.game_minutes + delta_mins
    stops = sorted(set([c for c in C.ALL_CHECKPOINTS if s.game_minutes < c <= target] + [target]))

    cursor = s.game_minutes
    for stop in stops:
        s = _apply_passive(s, cursor, stop, events)
        cursor = stop
        if s.death_ending:
            break
        if stop in C.ALL_CHECKPOINTS:
            s = _handle_checkpoint(s, stop, events)
        if s.death_ending:
            break
    return s, events


# ---- Time Dilation (đồng hồ thực khi giải lời nguyền) ----
def curse_real_seconds(stress: float) -> int:
    for max_stress, seconds in C.CURSE_REAL_SECONDS:
        if stress <= max_stress:
            return seconds
    return C.CURSE_REAL_SECONDS[-1][1]


def start_curse_timer(stress: float, now: float, is_tutorial: bool = False):
    """Trả (deadline_ts, tổng_giây). `now` truyền vào (vd time.time()) để test được."""
    if is_tutorial:
        return C.INF, C.INF
    total = curse_real_seconds(stress)
    return now + total, total


def remaining_seconds(deadline_ts: float, now: float) -> float:
    return max(0.0, deadline_ts - now)

def passive_delta(start, end):
    """(hunger_giảm, stress_tăng) dương trong đoạn [start, end), chính xác theo khung giờ."""
    hunger = stress = 0.0
    for w_from, w_to, h, s in C.PASSIVE_DRAIN_WINDOWS:
        overlap = max(0, min(end, w_to) - max(start, w_from))
        hunger += overlap / 60 * h
        stress += overlap / 60 * s
    return hunger, stress
