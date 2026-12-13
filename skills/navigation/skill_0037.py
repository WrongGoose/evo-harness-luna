"""Live-Grid Waypoint Navigation with Replanning

Live-grid waypoint navigation with replanning. Use only for a waypoint reachable in the player's current connected component; an unreachable-target result is a valid stop, not a reason to retry that same target. The observed behavior advances one tile and requests verification/replanning, so repeated calls may be needed for longer routes.

effectiveness: medium
"""
state = tools['get_game_state']()
context = str(state.get('context', '')).lower()
text = str(state.get('state_text', '')).lower()
active_battle = context == 'battle' or 'wild pokemon appeared' in text or 'what will' in text and all(word in text for word in ('fight', 'pokemon', 'item', 'run'))
if active_battle:
    result = {'success': False, 'stopped_reason': 'active battle; resolve it before navigating'}
else:
    md = tools['get_map_data']()
    grid = md.get('grid') or []
    p = state.get('player_position') or md.get('player')
    if isinstance(p, dict):
        sx, sy = p.get('x'), p.get('y')
    elif isinstance(p, (list, tuple)) and len(p) >= 2:
        sx, sy = p[0], p[1]
    else:
        sx = sy = None
    tx, ty = args.get('x'), args.get('y')
    if sx is None or sy is None or tx is None or ty is None or not grid:
        result = {'success': False, 'stopped_reason': 'missing player position, target, or live grid'}
    elif (sx, sy) == (tx, ty):
        result = {'success': True, 'position': [sx, sy], 'steps_completed': 0, 'stopped_reason': 'already at target'}
    else:
        from collections import deque
        h = len(grid)
        w = max((len(row) for row in grid), default=0)
        def passable(x, y):
            if (x, y) == (sx, sy) or (x, y) == (tx, ty):
                return 0 <= y < h and 0 <= x < len(grid[y])
            if not (0 <= y < h and 0 <= x < len(grid[y])):
                return False
            return grid[y][x] in '.I@P '
        q = deque([(sx, sy)])
        prev = {(sx, sy): None}
        dirs = [(0, -1, 'UP'), (1, 0, 'RIGHT'), (0, 1, 'DOWN'), (-1, 0, 'LEFT')]
        while q and (tx, ty) not in prev:
            x, y = q.popleft()
            for dx, dy, button in dirs:
                nx, ny = x + dx, y + dy
                if (nx, ny) not in prev and passable(nx, ny):
                    prev[(nx, ny)] = ((x, y), button)
                    q.append((nx, ny))
        if (tx, ty) not in prev:
            result = {'success': False, 'start': [sx, sy], 'target': [tx, ty], 'stopped_reason': 'target is not reachable on the current live grid'}
        else:
            node = (tx, ty)
            while prev[node][0] != (sx, sy):
                node = prev[node][0]
            button = prev[node][1]
            tools['press_buttons'](buttons=[button], reasoning='Take the first step on the current live-grid shortest path, then recheck position and replan.')
            after = tools['get_game_state']()
            ap = after.get('player_position') or after.get('player')
            if isinstance(ap, dict):
                observed = (ap.get('x'), ap.get('y'))
            elif isinstance(ap, (list, tuple)) and len(ap) >= 2:
                observed = (ap[0], ap[1])
            else:
                observed = None
            result = {'success': observed is not None and observed != (sx, sy), 'start': [sx, sy], 'target': [tx, ty], 'button': button, 'observed_position': list(observed) if observed else None, 'steps_completed': 1 if observed is not None and observed != (sx, sy) else 0, 'stopped_reason': 'verify position and replan' if observed is not None and observed != (sx, sy) else 'position did not change; inspect live state'}
