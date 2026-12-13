"""BFS navigation

Replan from the live map after each verified step. Stop and report when the target is unreachable, map data is unavailable, movement fails, a battle begins, or the player changes locations; do not continue using stale coordinates.

effectiveness: medium
"""
def parse_coord(value):
    if isinstance(value, dict):
        if 'x' in value and 'y' in value:
            return (int(value['x']), int(value['y']))
        if 'X' in value and 'Y' in value:
            return (int(value['X']), int(value['Y']))
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        try:
            return (int(value[0]), int(value[1]))
        except (TypeError, ValueError):
            return None
    return None

target = parse_coord(args.get('target'))
if target is None and 'x' in args and 'y' in args:
    target = (int(args['x']), int(args['y']))
if target is None:
    result = {'success': False, 'stopped_reason': 'Provide target=[x,y] or x and y'}
else:
    directions = [((0, -1), 'UP'), ((1, 0), 'RIGHT'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT')]
    blocked = set('#Xx█▓■')
    max_steps = int(args.get('max_steps', 200))
    steps = 0
    stopped_reason = 'Target reached'
    success = False
    initial_state = tools['get_game_state']()
    initial_location = initial_state.get('location')
    while steps <= max_steps:
        state = tools['get_game_state']()
        state_text = str(state.get('state_text', '')).lower()
        if any(token in state_text for token in ('battle', 'wild appeared', 'trainer wants to fight')):
            stopped_reason = 'Battle detected; escape or resolve it before navigating'
            break
        location = state.get('location')
        if initial_location is not None and location != initial_location:
            stopped_reason = 'Location changed; inspect the new map before continuing'
            break
        map_data = tools['get_map_data']()
        grid = map_data.get('grid') if isinstance(map_data, dict) else None
        if not grid or not isinstance(grid, (list, tuple)):
            stopped_reason = 'Live map grid unavailable'
            break
        grid = [row if isinstance(row, str) else ''.join(row) for row in grid]
        height = len(grid)
        width = max((len(row) for row in grid), default=0)
        pos = parse_coord(state.get('player_position')) or parse_coord(map_data.get('player'))
        if pos is None:
            stopped_reason = 'Player coordinates unavailable'
            break
        if pos == target:
            success = True
            stopped_reason = 'Target reached'
            break
        tx, ty = target
        if not (0 <= tx < width and 0 <= ty < height):
            stopped_reason = 'Target outside live map bounds'
            break
        queue = [pos]
        parent = {pos: None}
        head = 0
        while head < len(queue) and target not in parent:
            cx, cy = queue[head]
            head += 1
            for (dx, dy), button in directions:
                nx, ny = cx + dx, cy + dy
                if not (0 <= nx < width and 0 <= ny < height):
                    continue
                if nx >= len(grid[ny]) or grid[ny][nx] in blocked:
                    continue
                nxt = (nx, ny)
                if nxt not in parent:
                    parent[nxt] = ((cx, cy), button)
                    queue.append(nxt)
        if target not in parent:
            stopped_reason = 'No path found on current grid; choose a reachable waypoint or inspect map encoding'
            break
        step = target
        while parent[step] is not None and parent[step][0] != pos:
            step = parent[step][0]
        button = parent[step][1]
        old_pos = pos
        tools['press_buttons'](buttons=[button], reasoning='Navigate one BFS step, then verify live position and replan.')
        steps += 1
        after = tools['get_game_state']()
        after_text = str(after.get('state_text', '')).lower()
        if any(token in after_text for token in ('battle', 'wild appeared', 'trainer wants to fight')):
            stopped_reason = 'Battle interrupted navigation'
            break
        after_location = after.get('location')
        if initial_location is not None and after_location != initial_location:
            stopped_reason = 'Location changed; inspect the new map before continuing'
            break
        after_pos = parse_coord(after.get('player_position'))
        if after_pos is None or after_pos == old_pos:
            stopped_reason = 'Movement did not reach a new verified position; inspect state before retrying'
            break
    if steps > max_steps:
        stopped_reason = 'Maximum step limit reached'
    final_state = tools['get_game_state']()
    final_pos = parse_coord(final_state.get('player_position'))
    result = {'success': success, 'start': parse_coord(initial_state.get('player_position')), 'target': list(target), 'position': list(final_pos) if final_pos else None, 'steps_completed': steps, 'stopped_reason': stopped_reason}
