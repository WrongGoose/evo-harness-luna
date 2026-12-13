"""Route 4 Lower Ledge Pocket Recovery to Upper Corridor

From Route 4 (18,14), recover from the lower pocket by going west to (13,14), north to (13,6), east to (19,6), then south across the ledge to (19,10). Verify every step and stop at the confirmed endpoint; onward access to Cerulean is not established.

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
