"""Viridian City North Exit via Sign and Ledge Bypass

From Viridian City’s south entrance at (21,35), bypass the sign and south-facing ledge by routing through the gap at (19,27), then continue north to the Route 2 exit. Verify position after every one-tile move and stop on a blocked move or map transition.

effectiveness: high
"""
state = tools['get_game_state']()
p = state.get('player_position')
if isinstance(p, dict):
    x, y = p.get('x'), p.get('y')
elif isinstance(p, (list, tuple)) and len(p) >= 2:
    x, y = p[0], p[1]
else:
    x = y = None
location = str(state.get('location', ''))
if x != 21 or y != 35 or 'Viridian' not in location:
    result = {'success': False, 'reason': 'Expected start at Viridian City (21,35)', 'position': p, 'location': location}
else:
    segments = [('UP', 4), ('UP', 1), ('LEFT', 1), ('UP', 2), ('LEFT', 1)]
    success = True
    reason = 'Reached the ledge-gap approach at (19,28)'
    for button, count in segments:
        for _ in range(count):
            before = tools['get_game_state']()
            bp = before.get('player_position')
            if isinstance(bp, dict):
                bx, by = bp.get('x'), bp.get('y')
            elif isinstance(bp, (list, tuple)) and len(bp) >= 2:
                bx, by = bp[0], bp[1]
            else:
                bx = by = None
            old_location = str(before.get('location', ''))
            tools['press_buttons'](buttons=[button], reasoning='Follow the verified Viridian City north-exit route one tile at a time; check the fresh position before continuing.')
            after = tools['get_game_state']()
            ap = after.get('player_position')
            if isinstance(ap, dict):
                ax, ay = ap.get('x'), ap.get('y')
            elif isinstance(ap, (list, tuple)) and len(ap) >= 2:
                ax, ay = ap[0], ap[1]
            else:
                ax = ay = None
            new_location = str(after.get('location', ''))
            if new_location != old_location:
                result = {'success': True, 'reason': 'Map transition confirmed', 'location': new_location, 'position': ap}
                success = False
                break
            if (ax, ay) == (bx, by):
                result = {'success': False, 'reason': 'Movement did not change position; stop and re-evaluate the live map', 'position': ap, 'location': new_location}
                success = False
                break
        if not success:
            break
    if success:
        state = tools['get_game_state']()
        p = state.get('player_position')
        if isinstance(p, dict):
            x, y = p.get('x'), p.get('y')
        elif isinstance(p, (list, tuple)) and len(p) >= 2:
            x, y = p[0], p[1]
        else:
            x = y = None
        if (x, y) != (19, 28):
            result = {'success': False, 'reason': 'Did not reach the verified ledge-gap approach', 'position': p, 'location': state.get('location')}
        else:
            start_location = str(state.get('location', ''))
            transitioned = False
            for _ in range(40):
                before = tools['get_game_state']()
                old_location = str(before.get('location', ''))
                tools['press_buttons'](buttons=['UP'], reasoning='From the verified Viridian City ledge gap at x=19, continue north one tile at a time toward the Route 2 exit.')
                after = tools['get_game_state']()
                new_location = str(after.get('location', ''))
                if new_location != old_location:
                    result = {'success': True, 'reason': 'North exit transition confirmed', 'location': new_location, 'position': after.get('player_position')}
                    transitioned = True
                    break
                ap = after.get('player_position')
                bp = before.get('player_position')
                if ap == bp:
                    result = {'success': False, 'reason': 'Northward movement failed; stop and re-evaluate the live map', 'position': ap, 'location': new_location}
                    transitioned = True
                    break
            if not transitioned:
                result = {'success': False, 'reason': 'Exit not reached within the bounded northward search', 'location': start_location}
