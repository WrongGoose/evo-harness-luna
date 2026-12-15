"""Cerulean City South Lane to Gym

From Cerulean City at (19,18), follow the verified lower-street route to the gym entrance at (30,19). Check the live position after every tile and stop on any unexpected movement or map transition.

effectiveness: high
"""
state = tools['get_game_state']()
if state.get('location') != 'CeruleanCity' or list(state.get('player_position') or []) != [19, 18]:
    result = {'success': False, 'reason': 'Requires CeruleanCity at (19,18)', 'state': state}
else:
    route = [('RIGHT', [20, 18]), ('DOWN', [20, 19]), ('RIGHT', [21, 19]), ('RIGHT', [22, 19]), ('DOWN', [22, 20])]
    for x in range(23, 31):
        route.append(('RIGHT', [x, 20]))
    completed = 0
    stopped = None
    for button, expected in route:
        tools['press_buttons'](buttons=[button], reasoning='Follow the verified Cerulean lower-street route one tile at a time and verify progress.')
        state = tools['get_game_state']()
        if state.get('location') != 'CeruleanCity' or list(state.get('player_position') or []) != expected:
            stopped = 'Unexpected position or map transition before reaching the gym approach'
            break
        completed += 1
    if stopped is None:
        tools['press_buttons'](buttons=['UP'], reasoning='Step north from the verified lower street onto the Cerulean Gym entrance warp.')
        state = tools['get_game_state']()
        if state.get('location') != 'CeruleanGym':
            stopped = 'Gym entrance transition was not confirmed'
    result = {'success': stopped is None, 'steps_completed': completed, 'stopped_reason': stopped, 'state': state}
