"""BFS navigation

Navigate to a coordinate on the current map using live grid data and verified single-tile presses. Replan after every move; allow arrows and grass as traversable, and stop on battles, map transitions, repeated nonmovement, or an unreachable target instead of assuming a route.

effectiveness: low
"""
m = tools['get_map_data']()
s = tools['get_game_state']()
grid = m.get('grid', [])
pos = s.get('player_position', m.get('player'))
tx, ty = int(args['x']), int(args['y'])
loc = s.get('location')
if not grid or not pos or len(pos) < 2:
    result = {'success': False, 'reason': 'Map grid or player position unavailable', 'position': pos}
else:
    blocked = set('#XW|-%~█▓░╳')
    dirs = [(0, -1, 'UP'), (1, 0, 'RIGHT'), (0, 1, 'DOWN'), (-1, 0, 'LEFT')]
    limit = 160
    for step in range(limit + 1):
        s = tools['get_game_state']()
        cur = s.get('player_position', pos)
        cur_loc = s.get('location', loc)
        if not cur or len(cur) < 2:
            result = {'success': False, 'reason': 'Player position unavailable during navigation'}
            break
        x, y = int(cur[0]), int(cur[1])
        if x == tx and y == ty:
            result = {'success': True, 'position': [x, y], 'target': [tx, ty], 'reason': 'Reached target', 'steps': step}
            break
        text = str(s.get('state_text', '')).lower()
        if 'battle' in text or 'wild ' in text or 'appeared!' in text:
            result = {'success': False, 'reason': 'Battle interrupted navigation; resolve it before resuming', 'position': [x, y], 'target': [tx, ty]}
            break
        h = len(grid)
        w = max((len(row) for row in grid), default=0)
        if not (0 <= x < w and 0 <= y < h and 0 <= tx < w and 0 <= ty < h):
            result = {'success': False, 'reason': 'Coordinates are outside the current map grid', 'position': [x, y], 'target': [tx, ty]}
            break
        q = collections.deque([(x, y)])
        prev = {(x, y): None}
        while q and (tx, ty) not in prev:
            cx, cy = q.popleft()
            for dx, dy, name in dirs:
                nx, ny = cx + dx, cy + dy
                if (nx, ny) in prev or not (0 <= nx < w and 0 <= ny < h) or nx >= len(grid[ny]):
                    continue
                cell = str(grid[ny][nx])
                if cell in blocked:
                    continue
                prev[(nx, ny)] = ((cx, cy), name)
                q.append((nx, ny))
        if (tx, ty) not in prev:
            result = {'success': False, 'reason': 'No route found in current grid', 'position': [x, y], 'target': [tx, ty]}
            break
        node = (tx, ty)
        while prev[node][0] != (x, y):
            node = prev[node][0]
        direction = prev[node][1]
        tools['press_buttons'](buttons=[direction], reasoning='Take one BFS step, then verify the live position and replan from the updated state.')
        after = tools['get_game_state']()
        after_pos = after.get('player_position')
        after_loc = after.get('location', cur_loc)
        after_text = str(after.get('state_text', '')).lower()
        if 'battle' in after_text or 'wild ' in after_text or 'appeared!' in after_text:
            result = {'success': False, 'reason': 'Battle interrupted navigation; resolve it before resuming', 'position': after_pos, 'target': [tx, ty]}
            break
        if after_loc != cur_loc:
            result = {'success': False, 'reason': 'Map transition occurred; re-evaluate target on the new map', 'location': after_loc, 'position': after_pos, 'target': [tx, ty]}
            break
        if after_pos and list(after_pos) == [x, y]:
            result = {'success': False, 'reason': 'Expected step was blocked; stop and refresh map data', 'position': [x, y], 'target': [tx, ty]}
            break
        pos, loc = after_pos, after_loc
    else:
        result = {'success': False, 'reason': 'Navigation step limit reached', 'position': pos, 'target': [tx, ty]}
