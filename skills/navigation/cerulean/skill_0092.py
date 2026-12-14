"""Cerulean City South Lane to Gym

From the verified lower east-west lane in Cerulean City (row 20, at or west of x=30), move east one tile at a time to (30,20), then enter the gym with UP. Checks every landing and stops if the starting lane or expected movement does not match.

effectiveness: medium
"""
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
if loc != 'CeruleanCity' or pos[1] != 20 or not isinstance(pos[0], int) or pos[0] > 30:
    stopped = 'Expected CeruleanCity lower lane at y=20, x<=30'
else:
    while pos[0] < 30:
        expected = (pos[0] + 1, 20)
        tools['press_buttons'](buttons=['RIGHT'], reasoning='Follow the verified Cerulean City row-20 lane toward the gym; verify each landing.')
        s2 = tools['get_game_state']()
        p2 = s2.get('player_position')
        if isinstance(p2, dict):
            pos2 = (p2.get('x'), p2.get('y'))
        elif isinstance(p2, (list, tuple)) and len(p2) >= 2:
            pos2 = (p2[0], p2[1])
        else:
            pos2 = (None, None)
        loc2 = s2.get('location')
        if loc2 != 'CeruleanCity' or pos2 != expected:
            stopped = 'Unexpected landing on eastbound approach'
            loc, pos = loc2, pos2
            break
        loc, pos = loc2, pos2
        completed += 1
    if stopped is None and pos == (30,20):
        tools['press_buttons'](buttons=['UP'], reasoning='Enter the Cerulean Gym from the verified adjacent doorway tile.')
        s2 = tools['get_game_state']()
        p2 = s2.get('player_position')
        if isinstance(p2, dict):
            pos2 = (p2.get('x'), p2.get('y'))
        elif isinstance(p2, (list, tuple)) and len(p2) >= 2:
            pos2 = (p2[0], p2[1])
        else:
            pos2 = (None, None)
        loc, pos = s2.get('location'), pos2
        if loc == 'CeruleanGym':
            completed += 1
        else:
            stopped = 'Gym entrance transition not confirmed'
result = {'location': loc, 'position': pos, 'steps_completed': completed, 'stopped_reason': stopped}
