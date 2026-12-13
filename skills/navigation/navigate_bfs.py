"""BFS navigation

Navigate to a coordinate using the current live grid, replanning and verifying after every tile. Stop on blocked movement, battle interruption, or floor/location transition; do not treat a partial route as arrival.

effectiveness: medium
"""
state = tools['get_game_state']()
map_data = tools['get_map_data']()
grid = map_data.get('grid', [])
target = args.get('target')
if target is not None:
    tx, ty = int(target[0]), int(target[1])
else:
    tx, ty = int(args['x']), int(args['y'])

def coord(value):
    if isinstance(value, dict):
        return (int(value.get('x', value.get('X'))), int(value.get('y', value.get('Y'))))
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        return (int(value[0]), int(value[1]))
    return None

pos = coord(state.get('player_position')) or coord(map_data.get('player'))
if pos is None or not grid:
    result = {'success': False, 'reason': 'Missing live player position or map grid', 'position': pos}
else:
    start = pos
    start_location = state.get('location')
    steps = 0
    stopped = None
    max_steps = int(args.get('max_steps', 150))
    blocked = {'#', '█', '▓', '■', '1'}
    while pos != (tx, ty) and steps < max_steps:
        fresh_state = tools['get_game_state']()
        fresh_map = tools['get_map_data']()
        fresh_grid = fresh_map.get('grid', [])
        fresh_pos = coord(fresh_state.get('player_position')) or coord(fresh_map.get('player'))
        if fresh_pos is None or not fresh_grid:
            stopped = 'Missing live position or grid during navigation'
            break
        pos = fresh_pos
        if fresh_state.get('location') != start_location:
            stopped = 'Location or floor changed; replan from the new map'
            break
        text = str(fresh_state.get('state_text', '')).lower()
        if 'battle' in text or 'wild ' in text or 'trainer' in text:
            stopped = 'Battle interrupted navigation'
            break
        height = len(fresh_grid)
        width = max((len(row) for row in fresh_grid), default=0)
        def open_tile(x, y):
            if y < 0 or y >= height or x < 0 or x >= len(fresh_grid[y]):
                return False
            row = fresh_grid[y]
            tile = row[x] if isinstance(row, (list, tuple)) else row[x]
            tile = str(tile).strip()
            return tile not in blocked
        if not (0 <= tx < width and 0 <= ty < height) or not open_tile(tx, ty):
            stopped = 'Target is outside the grid or marked blocked'
            break
        queue = collections.deque([pos])
        parent = {pos: None}
        directions = [((0, -1), 'UP'), ((1, 0), 'RIGHT'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT')]
        while queue and (tx, ty) not in parent:
            x, y = queue.popleft()
            for (dx, dy), button in directions:
                nxt = (x + dx, y + dy)
                if nxt not in parent and open_tile(*nxt):
                    parent[nxt] = ((x, y), button)
                    queue.append(nxt)
        if (tx, ty) not in parent:
            stopped = 'No path found on current grid; verify map encoding and choose a reachable waypoint'
            break
        cursor = (tx, ty)
        while parent[cursor] is not None and parent[cursor][0] != pos:
            cursor = parent[cursor][0]
        if parent[cursor] is None:
            stopped = 'Already at target'
            break
        button = parent[cursor][1]
        before = pos
        tools['press_buttons'](buttons=[button], reasoning='Move one BFS-planned tile, then verify live position and replan.')
        steps += 1
        after_state = tools['get_game_state']()
        after_map = tools['get_map_data']()
        after = coord(after_state.get('player_position')) or coord(after_map.get('player'))
        if after is None:
            stopped = 'Could not verify position after movement'
            break
        pos = after
        if after_state.get('location') != start_location:
            stopped = 'Location or floor changed; stop and replan'
            break
        if pos == before:
            stopped = 'Movement blocked or interrupted; replan from verified state'
            break
    if pos == (tx, ty):
        stopped = None
    elif stopped is None:
        stopped = 'Step limit reached'
    result = {'success': pos == (tx, ty), 'start': list(start), 'target': [tx, ty], 'position': list(pos), 'steps_completed': steps, 'stopped_reason': stopped}
