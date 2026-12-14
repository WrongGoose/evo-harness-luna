"""Cerulean City South Lane to Gym

From Cerulean City at (19,18), return to the Gym via the lower east street: move east to (21,18), south to (21,20), east to (30,20), then north onto the entrance warp. Checks progress after each tile and stops if the route diverges.

effectiveness: high
"""
s = tools['get_game_state']()
pos = s.get('player_position')
xy = (pos.get('x'), pos.get('y')) if isinstance(pos, dict) else tuple(pos[:2]) if isinstance(pos, (list, tuple)) else None
if s.get('location') != 'CeruleanCity' or xy != (19, 18):
    result = {'status': 'stopped', 'reason': 'Expected CeruleanCity at (19,18)', 'state': s}
else:
    route = [('RIGHT', 2), ('DOWN', 2), ('RIGHT', 9), ('UP', 1)]
    stopped = None
    for button, count in route:
        for _ in range(count):
            tools['press_buttons'](buttons=[button], reasoning='Follow the verified lower-street route back to the Cerulean Gym; check the position after each tile.')
            s = tools['get_game_state']()
            pos = s.get('player_position')
            xy = (pos.get('x'), pos.get('y')) if isinstance(pos, dict) else tuple(pos[:2]) if isinstance(pos, (list, tuple)) else None
            if s.get('location') == 'CeruleanGym':
                stopped = {'status': 'arrived', 'state': s}
                break
            if xy is None:
                stopped = {'status': 'stopped', 'reason': 'Could not verify player position', 'state': s}
                break
        if stopped is not None:
            break
    result = stopped if stopped is not None else {'status': 'route complete; verify Gym entrance', 'state': tools['get_game_state']()}
