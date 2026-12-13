"""Viridian Forest South Gate Upper Corridor to Route 2

From ViridianForestSouthGate at (5,1), walk south to (5,7), then press DOWN once more to warp to Route 2. Verifies each step and stops if the position does not change.

effectiveness: high
"""
state = tools['get_game_state']()
location = str(state.get('location', ''))
pos = state.get('player_position')
if isinstance(pos, dict):
    current = (int(pos.get('x', 0)), int(pos.get('y', 0)))
elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
    current = (int(pos[0]), int(pos[1]))
else:
    current = None

if 'SouthGate' not in location or current is None:
    result = {'success': False, 'reason': 'Expected ViridianForestSouthGate and a readable player position', 'location': location}
elif current not in [(4, 1), (5, 1)]:
    result = {'success': False, 'reason': 'Unexpected starting position; use a nearby waypoint first', 'position': list(current)}
else:
    if current == (4, 1):
        tools['press_buttons'](buttons=['RIGHT'], reasoning='Align with the verified South Gate corridor at x=5.')
        state = tools['get_game_state']()
        pos = state.get('player_position')
        current = (int(pos.get('x', 0)), int(pos.get('y', 0))) if isinstance(pos, dict) else (int(pos[0]), int(pos[1]))
    completed = 0
    stopped = None
    while current[1] < 7 and current[0] == 5:
        before = current
        tools['press_buttons'](buttons=['DOWN'], reasoning='Follow the verified South Gate corridor toward the Route 2 exit.')
        state = tools['get_game_state']()
        pos = state.get('player_position')
        if isinstance(pos, dict):
            current = (int(pos.get('x', 0)), int(pos.get('y', 0)))
        elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
            current = (int(pos[0]), int(pos[1]))
        else:
            stopped = 'Position could not be verified'
            break
        if current == before:
            stopped = 'Movement blocked or position unchanged'
            break
        completed += 1
    if current == (5, 7):
        tools['press_buttons'](buttons=['DOWN'], reasoning='Trigger the verified south exit warp from the South Gate edge tile.')
        final_state = tools['get_game_state']()
        result = {'success': 'Route2' in str(final_state.get('location', '')), 'location': final_state.get('location'), 'position': final_state.get('player_position'), 'corridor_steps': completed}
    else:
        result = {'success': False, 'position': list(current), 'corridor_steps': completed, 'stopped_reason': stopped}
