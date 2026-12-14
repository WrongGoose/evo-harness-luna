"""Cerulean City South Lane to Gym

From Cerulean City at (19,18), follow the verified lower-street route around the Gym block and enter the south-facing Gym doorway at (30,19). Stops if the starting location or coordinates do not match, or if movement does not follow the expected route.

effectiveness: high
"""
state = tools['get_game_state']()
loc = state.get('location')
pos = state.get('player_position')
if loc != 'CeruleanCity' or pos != [19, 18]:
    result = {'success': False, 'reason': 'Expected CeruleanCity at (19,18)', 'location': loc, 'player_position': pos}
else:
    route = [
        ('RIGHT', [20, 18]), ('RIGHT', [21, 18]),
        ('RIGHT', [22, 18]), ('DOWN', [22, 19]), ('DOWN', [22, 20]),
        ('RIGHT', [23, 20]), ('RIGHT', [24, 20]),
        ('RIGHT', [25, 20]), ('RIGHT', [26, 20]),
        ('RIGHT', [27, 20]), ('RIGHT', [28, 20]),
        ('RIGHT', [29, 20]), ('RIGHT', [30, 20]),
        ('UP', None)
    ]
    completed = 0
    stopped = None
    for direction, expected in route:
        tools['press_buttons'](buttons=[direction], reasoning='Follow the verified Cerulean City lower-street route to the Gym entrance; check progress after each step.')
        completed += 1
        state = tools['get_game_state']()
        if state.get('location') != 'CeruleanCity':
            break
        actual = state.get('player_position')
        if expected is not None and actual != expected:
            stopped = {'expected': expected, 'actual': actual}
            break
    final_state = tools['get_game_state']()
    result = {'success': final_state.get('location') == 'CeruleanGym', 'steps_completed': completed, 'location': final_state.get('location'), 'player_position': final_state.get('player_position'), 'stopped_on_mismatch': stopped}
