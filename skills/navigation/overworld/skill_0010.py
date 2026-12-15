"""Verified Short Overworld Movement

Verified short straight-line overworld movement. Uses fresh position and location checks after each press; stops on blocked movement or a map transition. Does not infer battle/dialogue from incidental state text.

effectiveness: medium
"""
direction = str(args.get('direction', 'RIGHT')).upper()
steps = int(args.get('steps', 1))
valid = {'UP', 'DOWN', 'LEFT', 'RIGHT'}
s = tools['get_game_state']()
p = s.get('player_position')
if isinstance(p, dict):
    pos = (p.get('x'), p.get('y'))
elif isinstance(p, (list, tuple)) and len(p) >= 2:
    pos = (p[0], p[1])
else:
    pos = (None, None)
loc = s.get('location')
completed = 0
stopped = None
if direction not in valid or steps < 0:
    stopped = 'Invalid direction or step count'
else:
    for _ in range(steps):
        before_pos, before_loc = pos, loc
        tools['press_buttons'](buttons=[direction], reasoning='Take one verified overworld step, then inspect the fresh position and location.')
        s2 = tools['get_game_state']()
        p2 = s2.get('player_position')
        if isinstance(p2, dict):
            pos2 = (p2.get('x'), p2.get('y'))
        elif isinstance(p2, (list, tuple)) and len(p2) >= 2:
            pos2 = (p2[0], p2[1])
        else:
            pos2 = (None, None)
        loc2 = s2.get('location')
        if loc2 != before_loc:
            loc, pos = loc2, pos2
            stopped = 'Map or location transition'
            break
        if pos2 == before_pos:
            loc, pos = loc2, pos2
            stopped = 'Position unchanged; movement may be blocked or interrupted'
            break
        loc, pos = loc2, pos2
        completed += 1
result = {'start_location': s.get('location'), 'start_position': (p.get('x'), p.get('y')) if isinstance(p, dict) else tuple(p[:2]) if isinstance(p, (list, tuple)) and len(p) >= 2 else None, 'location': loc, 'position': pos, 'steps_completed': completed, 'stopped_reason': stopped}
