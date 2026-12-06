## Điểm khởi đầu của trò chơi: Cây thông, kỳ thi và Giáng sinh

label start:
    $ reset_game_state()
    jump intro_morning

label check_vital_jump:
    if pending_ending == "stress":
        jump ending_stress
    elif pending_ending == "hunger":
        jump ending_hunger
    elif pending_ending == "bad":
        jump ending_bad
    elif pending_ending == "h2so4":
        jump ending_h2so4
    return
