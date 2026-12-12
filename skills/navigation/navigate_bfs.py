"""BFS navigation

Navigate to a coordinate with short, verified steps. Recompute the route after every move; treat failed transitions and one-way ledges as directional obstacles, and stop to handle battle interruptions instead of continuing a stale path.

effectiveness: medium
"""
target = args.get('target')
if target is None and 'x' in args and 'y' in args:
    target = [args['x'], args['y']]
if not isinstance(target, (list, tuple)) or len(target) != 2:
    result = {'success': False, 'reason': 'Pass target=[x,y] or x and y'}
else:
    tx, ty = int(target[0]), int(target[1])
    blocked_edges = set()
    arrows = {'↑': (0, -1), '↓': (0, 1), '←': (-1, 0), '→': (1, 0)}
    moves = [((0, -1), 'UP'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT'), ((1, 0), 'RIGHT')]
    def _pos(st):
        p = st.get('player_position')
        if p is None:
            p = tools['get_map_data']().get('player')
        if isinstance(p, dict):
            return (int(p.get('x', 0)), int(p.get('y', 0)))
        return (int(p[0]), int(p[1]))
    steps = 0
    stopped = None
    while steps < 200:
        state = tools['get_game_state']()
        loc = state.get('location')
        text = str(state.get('state_text', '')).lower()
        if 'battle' in text or 'wild ' in text:
            stopped = 'Battle interruption; resolve it and invoke navigation again'
            break
        x, y = _pos(state)
        if (x, y) == (tx, ty):
            break
        md = tools['get_map_data']()
        grid = md.get('grid', [])
        h = len(grid)
        w = max((len(row) for row in grid), default=0)
        if not grid or not (0 <= x < w and 0 <= y < h and 0 <= tx < w and 0 <= ty < h):
            stopped = 'Map grid or coordinates unavailable/incompatible'
            break
        def _tile(cx, cy):
            row = grid[cy]
            return row[cx] if cx < len(row) else ' '
        def _open(cx, cy):
            c = _tile(cx, cy)
            return c not in (' ', '#', 'X', 'x', '█', '▓')
        from collections import deque
        q = deque([(x, y)])
        prev = {(x, y): None}
        while q and (tx, ty) not in prev:
            cx, cy = q.popleft()
            for (dx, dy), button in moves:
                nx, ny = cx + dx, cy + dy
                if not (0 <= nx < w and 0 <= ny < h) or not _open(nx, ny):
                    continue
                if ((cx, cy), (nx, ny)) in blocked_edges:
                    continue
                tile = _tile(nx, ny)
                if tile in arrows and arrows[tile] != (dx, dy):
                    continue
                if (nx, ny) not in prev:
                    prev[(nx, ny)] = ((cx, cy), button)
                    q.append((nx, ny))
        if (tx, ty) not in prev:
            stopped = 'No route found on current map; choose a reachable waypoint'
            break
        node = (tx, ty)
        while prev[node] is not None and prev[node][0] != (x, y):
            node = prev[node][0]
        parent, button = prev[node]
        tools['press_buttons'](buttons=[button], reasoning='Take one route step, then recheck position and replan around ledges, blockers, or interruptions.')
        after = tools['get_game_state']()
        nx, ny = _pos(after)
        steps += 1
        if after.get('location') != loc:
            stopped = 'Map transition occurred; inspect new location and replan'
            break
        if (nx, ny) == (x, y):
            blocked_edges.add(((x, y), node))
    final_state = tools['get_game_state']()
    final_pos = _pos(final_state)
    result = {'success': final_pos == (tx, ty), 'target': [tx, ty], 'final': list(final_pos), 'steps': steps, 'stopped_reason': stopped}
