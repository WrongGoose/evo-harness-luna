"""Verified Short Overworld Movement

Use for short overworld movement when each step can be checked against the live preview. Verify the resulting position after every move; do not assume a marked ledge tile is enterable or repeat a blocked move without new evidence.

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
