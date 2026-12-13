"""BFS navigation

Navigate to a reachable walkable coordinate using live map data. A no-path result means the target is not reachable in the current grid component; choose a reachable waypoint instead. If navigation is interrupted by a wild battle, resolve the battle, verify the live position and mode, then replan rather than repeating the stale route unchanged.

effectiveness: medium
"""
md = tools['get_map_data']()
state = tools['get_game_state']()
target = args.get('target')
if isinstance(target, dict):
    tx, ty = int(target['x']), int(target['y'])
elif isinstance(target, (list, tuple)) and len(target) >= 2:
    tx, ty = int(target[0]), int(target[1])
else:
    tx, ty = int(args.get('x', -1)), int(args.get('y', -1))
def coord(value):
    if isinstance(value, dict) and 'x' in value and 'y' in value:
        return (int(value['x']), int(value['y']))
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        return (int(value[0]), int(value[1]))
    return None
pos = coord(state.get('player_position')) or coord(md.get('player'))
location = state.get('location')
if pos is None or tx < 0 or ty < 0:
    result = {'success': False, 'position': pos, 'target': [tx, ty], 'stopped_reason': 'Missing live position or valid target'}
else:
    start = pos
    completed = 0
    stopped = None
    max_steps = int(args.get('max_steps', 100))
    directions = [(0, -1, 'UP'), (1, 0, 'RIGHT'), (0, 1, 'DOWN'), (-1, 0, 'LEFT')]
    while pos != (tx, ty) and completed < max_steps:
        md = tools['get_map_data']()
        state = tools['get_game_state']()
        livepos = coord(state.get('player_position')) or coord(md.get('player'))
        if livepos is None:
            stopped = 'Missing live position during navigation'
            break
        pos = livepos
        grid = md.get('grid') or []
        height = len(grid)
        width = max((len(row) for row in grid), default=0)
        if not grid or pos[0] < 0 or pos[1] < 0 or pos[1] >= height or tx >= width or ty >= height:
            stopped = 'Missing grid or target outside current grid'
            break
        def cell(x, y):
            row = grid[y]
            return row[x] if x < len(row) else None
        blocked = {'#', 'X', 'x', 'W', 'w', '█', '■', ' ', None}
        queue = [pos]
        parent = {pos: None}
        found = False
        for current in queue:
            if current == (tx, ty):
                found = True
                break
            for dx, dy, _ in directions:
                nxt = (current[0] + dx, current[1] + dy)
                if nxt in parent or nxt[0] < 0 or nxt[1] < 0 or nxt[1] >= height or nxt[0] >= len(grid[nxt[1]]):
                    continue
                value = cell(nxt[0], nxt[1])
                token = str(value).strip()
                if token in blocked:
                    continue
                parent[nxt] = current
                queue.append(nxt)
        if not found:
            stopped = 'No path found on current grid; verify map encoding and choose a reachable waypoint'
            break
        step = (tx, ty)
        while parent[step] != pos:
            step = parent[step]
        delta = (step[0] - pos[0], step[1] - pos[1])
        direction = next(name for dx, dy, name in directions if (dx, dy) == delta)
        old_location = state.get('location')
        tools['press_buttons'](buttons=[direction], reasoning='Take one BFS step, then verify live position and replan.')
        after = tools['get_game_state']()
        text = str(after.get('state_text', '')).lower()
        if any(term in text for term in ['wild ', 'battle', 'fight', 'got away']):
            stopped = 'Battle interrupted navigation; resolve it and replan from the live position'
            break
        new_location = after.get('location')
        newpos = coord(after.get('player_position'))
        if new_location != old_location:
            stopped = 'Map transition observed'
            break
        if newpos is None:
            stopped = 'Missing live position after movement'
            break
        if newpos == pos:
            stopped = 'Movement did not change position; inspect the live map and grid encoding'
            break
        pos = newpos
        completed += 1
    final_state = tools['get_game_state']()
    final_pos = coord(final_state.get('player_position'))
    result = {'success': final_pos == (tx, ty), 'start': list(start), 'target': [tx, ty], 'position': list(final_pos) if final_pos else None, 'steps_completed': completed, 'stopped_reason': stopped or ('Target reached' if final_pos == (tx, ty) else 'Step limit reached')}
