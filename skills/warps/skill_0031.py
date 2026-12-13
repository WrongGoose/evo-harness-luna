"""Viridian Forest South Gate Upper Corridor to Route 2

From ViridianForestSouthGate at (5,1), walk DOWN to (5,7), then press DOWN once more to exit to Route2. Verify the position after every step and confirm the destination after crossing.

effectiveness: high
"""
state = tools['get_game_state']()
pos = state.get('player_position')
loc = str(state.get('location', ''))
if isinstance(pos, dict):
    x, y = pos.get('x'), pos.get('y')
elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
    x, y = pos[0], pos[1]
else:
    x, y = None, None
if 'ViridianForestSouthGate' not in loc or (x, y) != (5, 1):
    result = {'success': False, 'reason': 'Expected ViridianForestSouthGate at (5,1); no movement attempted.', 'location': loc, 'player_position': pos}
else:
    ok = True
    for expected_y in range(2, 8):
        tools['press_buttons'](buttons=['DOWN'], reasoning='Follow the verified south-gate aisle one tile at a time; stop if the observed position differs.')
        state = tools['get_game_state']()
        pos = state.get('player_position')
        loc = str(state.get('location', ''))
        if isinstance(pos, dict):
            x, y = pos.get('x'), pos.get('y')
        elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
            x, y = pos[0], pos[1]
        else:
            x, y = None, None
        text = str(state.get('state_text', '')).lower()
        if 'battle' in text or 'dialogue' in text or 'ViridianForestSouthGate' not in loc or (x, y) != (5, expected_y):
            ok = False
            break
    if ok:
        tools['press_buttons'](buttons=['DOWN'], reasoning='At the verified south exit tile (5,7); cross once into Route2.')
        state = tools['get_game_state']()
        loc = str(state.get('location', ''))
        pos = state.get('player_position')
        result = {'success': 'Route2' in loc, 'location': loc, 'player_position': pos}
    else:
        result = {'success': False, 'reason': 'Stopped after an unexpected state; re-check before continuing.', 'location': loc, 'player_position': pos}
