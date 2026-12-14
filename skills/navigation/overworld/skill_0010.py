"""Verified Directional Overworld Corridor Mover

Moves in a specified direction for up to a specified number of tiles, verifying each position and stopping on blockage or map transition. Use only for confirmed straight corridors; this skill has been updated to accept direction/steps, with x/y fallback encoding (x=1 means RIGHT, y is max steps).

effectiveness: medium
"""
direction = str(args.get('direction', 'RIGHT' if args.get('x', 1) == 1 else 'UP')).upper()
steps = max(1, min(int(args.get('steps', args.get('y', 1))), 10))
if direction not in {'UP','DOWN','LEFT','RIGHT'}:
    result = {'success': False, 'error': 'invalid direction'}
else:
    start = tools['get_game_state']()
    current = start
    moved = 0
    stop = None
    for _ in range(steps):
        before = current.get('player_position')
        loc = current.get('location')
        tools['press_buttons'](buttons=[direction], reasoning=f'Verified corridor movement {direction}; inspect after each step and stop at a transition or obstruction.')
        current = tools['get_game_state']()
        after = current.get('player_position')
        if after == before:
            stop = 'position unchanged'
            break
        moved += 1
        if current.get('location') != loc:
            stop = 'map transition'
            break
    result = {'success': moved > 0, 'start_position': start.get('player_position'), 'position': current.get('player_position'), 'location': current.get('location'), 'steps_completed': moved, 'stopped_reason': stop}
