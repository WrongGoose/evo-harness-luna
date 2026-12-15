"""Live-Grid BFS Navigator with Progress Checks

Replace the failed Route 25 navigator with a checked, partial corridor route from (23,8) to (35,5). It uses the observed row-6 bypass around the blocked tile at (25,5), then approaches the NPC lane on row 5. It stops on unexpected movement or location changes; it does not claim to reach Bill’s House.

effectiveness: low
"""
state = tools['get_game_state']()
p = state.get('player_position')
if isinstance(p, dict):
    x, y = p.get('x'), p.get('y')
elif isinstance(p, (list, tuple)) and len(p) >= 2:
    x, y = p[0], p[1]
else:
    result = {'success': False, 'reason': 'unknown_position', 'state': state}

if 'result' not in globals():
    loc = str(state.get('location', '')).lower()
    if 'route25' not in loc and 'route 25' not in loc:
        result = {'success': False, 'reason': 'wrong_location', 'location': state.get('location')}
    elif (x, y) != (23, 8):
        result = {'success': False, 'reason': 'not_started', 'position': [x, y]}
    else:
        checkpoints = [(25, 8), (25, 7), (25, 6), (35, 6), (35, 4), (35, 5)]
        directions = {'right': 'RIGHT', 'left': 'LEFT', 'up': 'UP', 'down': 'DOWN'}
        ok = True
        reason = 'completed_checked_corridor'
        for tx, ty in checkpoints:
            while (x, y) != (tx, ty):
                if x < tx:
                    button = directions['right']
                elif x > tx:
                    button = directions['left']
                elif y < ty:
                    button = directions['down']
                else:
                    button = directions['up']
                tools['press_buttons'](buttons=[button], reasoning='Follow the confirmed Route 25 corridor one tile at a time; stop and recheck state if movement is unexpected.')
                state = tools['get_game_state']()
                p = state.get('player_position')
                if isinstance(p, dict):
                    nx, ny = p.get('x'), p.get('y')
                elif isinstance(p, (list, tuple)) and len(p) >= 2:
                    nx, ny = p[0], p[1]
                else:
                    ok, reason = False, 'position_unavailable'
                    break
                loc = str(state.get('location', '')).lower()
                if ('route25' not in loc and 'route 25' not in loc) or (nx, ny) == (x, y):
                    ok = False
                    reason = 'location_changed_or_step_blocked'
                    break
                x, y = nx, ny
            if not ok:
                break
        result = {'success': ok, 'reason': reason, 'position': [x, y]}
