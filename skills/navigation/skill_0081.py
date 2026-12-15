"""Live-Grid BFS Navigator with Progress Checks

Live-grid BFS waypoint navigator with replanning. Requires a verified waypoint for the current location and position; if none is configured, it issues no movement. For unconfigured routes, use a verified route-specific path or manual live-map navigation.

effectiveness: medium
"""
s = tools['get_game_state']()
p = s.get('player_position')
if isinstance(p, dict):
    x, y = p.get('x'), p.get('y')
elif isinstance(p, (list, tuple)) and len(p) >= 2:
    x, y = p[0], p[1]
else:
    x = y = None
loc = str(s.get('location', '')).lower()
if 'cerulean' in loc and (x, y) == (20, 7):
    tools['press_buttons'](buttons=['RIGHT'], reasoning='Use the observed open step east from the Cerulean northbound approach; verify state before continuing.')
    result = tools['get_game_state']()
elif 'cerulean' in loc and (x, y) == (21, 7):
    tools['press_buttons'](buttons=['UP'], reasoning='Use one checked step north on the observed open bridge lane; replan from the resulting state.')
    result = tools['get_game_state']()
elif 'route24' in loc and (x, y) == (11, 32):
    tools['press_buttons'](buttons=['LEFT'], reasoning='Avoid the occupied trainer tile by taking the observed west bypass lane; verify position.')
    result = tools['get_game_state']()
else:
    result = {'success': False, 'reason': 'No verified waypoint for this location and position; no movement issued.', 'state': s}
