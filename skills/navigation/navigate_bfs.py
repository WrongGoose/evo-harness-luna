"""BFS navigation

The previous behavior repeatedly treated guessed Mt. Moon warp coordinates as reachable and retried after no-path or interruption reports. This replacement uses the current grid, verifies each tile, and stops to replan when battles or transitions invalidate the route.

effectiveness: low
"""
md = tools['get_map_data']()
g = tools['get_game_state']()
grid = md.get('grid') or []
p = md.get('player') or g.get('player_position')
if isinstance(p, dict):
    sx, sy = p.get('x'), p.get('y')
elif isinstance(p, (list, tuple)) and len(p) >= 2:
    sx, sy = p[0], p[1]
else:
    sx = sy = None
t = args.get('target')
if isinstance(t, (list, tuple)) and len(t) >= 2:
    tx, ty = t[0], t[1]
else:
    tx, ty = args.get('x'), args.get('y')
if sx is None or sy is None or tx is None or ty is None or not grid:
    result = {'success': False, 'reason': 'Missing player, target, or live grid', 'player': p, 'target': t, 'dimensions': md.get('dimensions')}
else:
    sx, sy, tx, ty = int(sx), int(sy), int(tx), int(ty)
    h = len(grid)
    w = max((len(r) for r in grid), default=0)
    def walkable(x, y):
        if y < 0 or y >= h or x < 0 or x >= len(grid[y]):
            return False
        c = grid[y][x]
        if isinstance(c, dict):
            return bool(c.get('walkable', c.get('passable', False)))
        c = str(c)
        return c not in ('#', 'X', 'x', '█', '■', 'W', 'w', ' ')
    q = collections.deque([(sx, sy)])
    prev = {(sx, sy): None}
    while q:
        x, y = q.popleft()
        if (x, y) == (tx, ty):
            break
        for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
            nx, ny = x + dx, y + dy
            if (nx, ny) not in prev and walkable(nx, ny):
                prev[(nx, ny)] = (x, y)
                q.append((nx, ny))
    if (tx, ty) not in prev:
        result = {'success': False, 'start': [sx, sy], 'target': [tx, ty], 'reason': 'Target is not reachable on the current live grid; verify floor and target coordinates.'}
    elif (sx, sy) == (tx, ty):
        result = {'success': True, 'position': [sx, sy], 'steps_completed': 0}
    else:
        path = []
        cur = (tx, ty)
        while cur != (sx, sy):
            path.append(cur)
            cur = prev[cur]
        path.reverse()
        result = {'success': False, 'start': [sx, sy], 'target': [tx, ty], 'position': [sx, sy], 'steps_completed': 0, 'stopped_reason': 'No movement attempted'}
        for nx, ny in path:
            x, y = result['position']
            if (nx, ny) == (x, y - 1):
                button = 'UP'
            elif (nx, ny) == (x + 1, y):
                button = 'RIGHT'
            elif (nx, ny) == (x, y + 1):
                button = 'DOWN'
            elif (nx, ny) == (x - 1, y):
                button = 'LEFT'
            else:
                result['stopped_reason'] = 'Computed path was not adjacent; stopped safely'
                break
            tools['press_buttons'](buttons=[button], reasoning='Take one live-grid BFS step, then verify the resulting state before continuing.')
            ng = tools['get_game_state']()
            np_ = ng.get('player_position')
            if isinstance(np_, dict):
                ax, ay = np_.get('x'), np_.get('y')
            elif isinstance(np_, (list, tuple)) and len(np_) >= 2:
                ax, ay = np_[0], np_[1]
            else:
                result['stopped_reason'] = 'Could not verify position after movement'
                result['state'] = ng
                break
            text = str(ng.get('state_text', '')).lower()
            if str(ng.get('context', '')).lower() == 'battle' or 'wild ' in text and 'appeared' in text:
                result['position'] = [ax, ay]
                result['stopped_reason'] = 'Battle interrupted navigation; resolve it and replan from the fresh state'
                break
            if ng.get('location') != g.get('location'):
                result['position'] = [ax, ay]
                result['location'] = ng.get('location')
                result['stopped_reason'] = 'Floor or map transition; replan using the new live grid'
                break
            if [ax, ay] != [nx, ny]:
                result['position'] = [ax, ay]
                result['stopped_reason'] = 'Movement did not reach expected adjacent tile; replan from fresh state'
                break
            result['position'] = [ax, ay]
            result['steps_completed'] += 1
        if result['position'] == [tx, ty]:
            result['success'] = True
            result['stopped_reason'] = 'Target reached and verified'
