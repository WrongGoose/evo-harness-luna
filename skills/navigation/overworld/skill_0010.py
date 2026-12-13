"""Verified Short Overworld Movement

Make a short overworld move in one-tile increments, checking position and location after every press. Stop on no movement, a warp, or a battle/dialogue state instead of continuing blindly.

effectiveness: medium
"""
direction = str(args.get('direction', 'UP')).upper()
if direction not in {'UP', 'DOWN', 'LEFT', 'RIGHT'}:
    result = {'success': False, 'error': 'direction must be UP, DOWN, LEFT, or RIGHT'}
else:
    steps = max(1, min(int(args.get('steps', 1)), 10))
    start = tools['get_game_state']()
    start_pos = start.get('player_position')
    start_location = start.get('location')
    completed = 0
    stopped_reason = None
    current = start
    for _ in range(steps):
        text = str(current.get('state_text', '')).lower()
        if 'battle' in text or 'dialogue' in text:
            stopped_reason = 'Battle or dialogue state detected'
            break
        before_pos = current.get('player_position')
        before_location = current.get('location')
        tools['press_buttons'](buttons=[direction], reasoning='Move one tile, then verify the fresh game state before continuing.')
        current = tools['get_game_state']()
        after_pos = current.get('player_position')
        after_location = current.get('location')
        if before_pos is not None and after_pos == before_pos:
            stopped_reason = 'Position unchanged; movement may be blocked or interrupted'
            break
        completed += 1
        if after_location != before_location:
            stopped_reason = 'Location changed; stopped after transition'
            break
    result = {'success': completed > 0, 'start_position': start_pos, 'position': current.get('player_position'), 'start_location': start_location, 'location': current.get('location'), 'steps_completed': completed, 'stopped_reason': stopped_reason}
