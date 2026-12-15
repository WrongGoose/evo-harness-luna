"""Cerulean Gym Entrance to Misty Approach

Executable, checked route from Cerulean Gym entrance (4,13) to the tile directly south of Misty (4,3). Stops on unexpected movement, location changes, or dialogue/battle state; does not interact with Misty.

effectiveness: high
"""
state = tools['get_game_state']()
xy = lambda p: (p.get('x'), p.get('y')) if isinstance(p, dict) else (p[0], p[1]) if isinstance(p, (list, tuple)) and len(p) >= 2 else None
pos = xy(state.get('player_position'))
if pos is None:
    map_data = tools['get_map_data']()
    pos = xy(map_data.get('player'))
location = str(state.get('location', ''))
if 'CeruleanGym' not in location or pos != (4, 13):
    result = {'stopped': True, 'reason': 'Expected CeruleanGym entrance at (4,13).', 'state': state, 'position': pos}
else:
    route = [('UP', (4,12)), ('UP', (4,11)), ('UP', (4,10)), ('UP', (4,9)), ('RIGHT', (5,9)), ('UP', (5,8)), ('UP', (5,7)), ('UP', (5,6)), ('UP', (5,5)), ('RIGHT', (6,5)), ('RIGHT', (7,5)), ('UP', (7,4)), ('UP', (7,3)), ('LEFT', (6,3)), ('LEFT', (5,3)), ('LEFT', (4,3))]
    stopped = None
    for direction, expected in route:
        tools['press_buttons'](buttons=[direction], reasoning='Follow the verified Cerulean Gym corridor one tile at a time; stop if movement or game state differs from the known route.')
        state = tools['get_game_state']()
        text = str(state.get('state_text', '')).lower()
        location = str(state.get('location', ''))
        pos = xy(state.get('player_position'))
        if pos is None:
            map_data = tools['get_map_data']()
            pos = xy(map_data.get('player'))
        if 'CeruleanGym' not in location or 'battle' in text or 'dialogue' in text:
            stopped = {'reason': 'Location or game phase changed; stopped without further movement.', 'state': state, 'position': pos}
            break
        if pos != expected:
            stopped = {'reason': 'Unexpected position; stopped rather than continuing on a stale route.', 'expected': expected, 'state': state, 'position': pos}
            break
    result = stopped if stopped is not None else {'reached': (4,3), 'state': state, 'note': 'Directly south of Misty; interact separately if appropriate.'}
