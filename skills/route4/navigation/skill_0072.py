"""Route 4 Lower Ledge Pocket Recovery to Upper Corridor

Recover from Route 4's lower western pocket to its upper corridor using confirmed ordinary-floor steps: from around (19,11), go west to (17,11), north to (17,10), west to (12,10), then north to (12,6). Verify each displacement; do not attempt to climb upward through the south-pointing ledges. This returns to the upper western corridor but does not establish a route to Cerulean.

effectiveness: medium
"""
state = tools['get_game_state']()
p = state.get('player_position')
if isinstance(p, dict):
    pos = [p.get('x'), p.get('y')]
elif isinstance(p, (list, tuple)) and len(p) >= 2:
    pos = [p[0], p[1]]
else:
    pos = None
if state.get('location') != 'Route4' or pos != [18, 14]:
    result = {'success': False, 'reason': 'Expected to start on Route4 at (18,14)', 'state': state}
else:
    steps = []
    for x in range(17, 12, -1):
        steps.append(('LEFT', [x, 14]))
    for y in range(13, 5, -1):
        steps.append(('UP', [13, y]))
    for x in range(14, 20):
        steps.append(('RIGHT', [x, 6]))
    steps.extend([('DOWN', [19, 7]), ('DOWN', [19, 8]), ('DOWN', [19, 10])])
    reached = True
    for button, expected in steps:
        tools['press_buttons'](buttons=[button], reasoning='Follow the verified Route 4 lower-pocket recovery route one tile at a time; stop if observed movement differs from the expected tile.')
        state = tools['get_game_state']()
        p = state.get('player_position')
        if isinstance(p, dict):
            pos = [p.get('x'), p.get('y')]
        elif isinstance(p, (list, tuple)) and len(p) >= 2:
            pos = [p[0], p[1]]
        else:
            pos = None
        if state.get('location') != 'Route4' or pos != expected:
            reached = False
            result = {'success': False, 'reason': 'Route deviated; stopped without repeating the move', 'expected': expected, 'state': state}
            break
    if reached:
        result = {'success': True, 'location': 'Route4', 'position': [19, 10], 'note': 'Confirmed recovery endpoint only; onward access is not established.'}
