"""Live-Grid Waypoint Navigation with Replanning

Live-grid waypoint navigation with replanning. Useful for short, verified waypoint segments, as shown by successful movement through Cerulean City's lower lane and the gym's west-side pool bypass. Some attempts toward blocked tiles made no progress; treat a no-progress result as a cue to inspect fresh position/map data and choose a different waypoint, not to repeat the same route.

effectiveness: medium
"""
target = (int(args['x']), int(args['y']))
max_steps = int(args.get('max_steps', 8))
coord = lambda v: ((int(v.get('x')), int(v.get('y'))) if isinstance(v, dict) and v.get('x') is not None and v.get('y') is not None else ((int(v[0]), int(v[1])) if isinstance(v, (list, tuple)) and len(v) >= 2 else None))
result = {'success': False, 'target': list(target), 'steps_completed': 0, 'stopped_reason': 'no route'}
for _ in range(max_steps):
    gs = tools['get_game_state']()
    md = tools['get_map_data']()
    loc = gs.get('location')
    start = coord(gs.get('player_position')) or coord(md.get('player'))
    raw_grid = md.get('grid')
    if not start or not isinstance(raw_grid, list) or not raw_grid:
        result['stopped_reason'] = 'missing position or grid'
        break
    grid = [row if isinstance(row, str) else ''.join(str(c) for c in row) for row in raw_grid]
    h = len(grid)
    w = max((len(row) for row in grid), default=0)
    sx, sy = start
    tx, ty = target
    if not (0 <= sx < w and 0 <= sy < h and 0 <= tx < w and 0 <= ty < h):
        result['stopped_reason'] = 'coordinates outside grid'
        break
    blocked = set('#X█▓▒ ')
    def_placeholder = None
    q = collections.deque([start])
    prev = {start: None}
    dirs = [((0, -1), 'UP'), ((1, 0), 'RIGHT'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT')]
    while q and target not in prev:
        x, y = q.popleft()
        for (dx, dy), button in dirs:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < w and 0 <= ny < h) or nx >= len(grid[ny]) or (nx, ny) in prev:
                continue
            if grid[ny][nx] in blocked:
                continue
            prev[(nx, ny)] = ((x, y), button)
            q.append((nx, ny))
    if start == target:
        result.update({'success': True, 'observed_position': list(start), 'stopped_reason': 'target reached'})
        break
    if target not in prev:
        result.update({'observed_position': list(start), 'stopped_reason': 'target unreachable on live grid'})
        break
    node = target
    while prev[node][0] != start:
        node = prev[node][0]
    button = prev[node][1]
    tools['press_buttons'](buttons=[button], reasoning='Follow one live-grid BFS step toward the waypoint, then verify position and replan.')
    after = tools['get_game_state']()
    newpos = coord(after.get('player_position'))
    result['steps_completed'] += 1
    result['button'] = button
    result['observed_position'] = list(newpos) if newpos else None
    if after.get('location') != loc:
        result['stopped_reason'] = 'map transition; verify destination'
        break
    context = str(after.get('context', '')).lower()
    if context == 'battle':
        result['stopped_reason'] = 'battle started'
        break
    if not newpos or newpos == start:
        result['stopped_reason'] = 'no verified movement; replan before retrying'
        break
    if newpos == target:
        result.update({'success': True, 'stopped_reason': 'target reached'})
        break
else:
    result['stopped_reason'] = 'step limit reached; replan on next call'
