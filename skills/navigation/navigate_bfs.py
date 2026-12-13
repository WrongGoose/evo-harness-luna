"""BFS navigation

Bounded, step-verified BFS navigation. Replans from the live position after each move, stops on blocked movement, battle, or location change, and limits each run so callers can use nearby waypoints instead of committing to long uncertain routes.

effectiveness: low
"""
state = tools['get_game_state']()
pos = state.get('player_position')
if isinstance(pos, dict):
    current = (int(pos.get('x', 0)), int(pos.get('y', 0)))
elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
    current = (int(pos[0]), int(pos[1]))
else:
    result = {'success': False, 'reason': 'Current player position unavailable'}
    current = None

if current is not None:
    target = (int(args.get('x', 0)), int(args.get('y', 0)))
    start_location = state.get('location')
    limit = max(1, min(int(args.get('max_moves', 12)), 16))
    completed = 0
    directions = [('UP', 0, -1), ('LEFT', -1, 0), ('DOWN', 0, 1), ('RIGHT', 1, 0)]
    blocked_chars = set('#█XxTt')
    stopped = None

    while current != target and completed < limit:
        state = tools['get_game_state']()
        text = str(state.get('state_text', '')).lower()
        if 'battle' in text or 'wild ' in text:
            stopped = 'Battle detected; navigation stopped'
            break
        pos = state.get('player_position')
        if isinstance(pos, dict):
            current = (int(pos.get('x', 0)), int(pos.get('y', 0)))
        elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
            current = (int(pos[0]), int(pos[1]))
        if current == target:
            break

        map_data = tools['get_map_data']()
        raw_grid = map_data.get('grid', [])
        grid = [''.join(row) if isinstance(row, (list, tuple)) else str(row) for row in raw_grid]
        if not grid:
            stopped = 'Map grid unavailable'
            break
        height = len(grid)
        width = max((len(row) for row in grid), default=0)
        if not (0 <= current[0] < width and 0 <= current[1] < height and 0 <= target[0] < width and 0 <= target[1] < height):
            stopped = 'Current position or target is outside the map grid'
            break

        queue = collections.deque([current])
        parent = {current: None}
        first_direction = {}
        while queue and target not in parent:
            x, y = queue.popleft()
            for name, dx, dy in directions:
                nxt = (x + dx, y + dy)
                if nxt in parent or not (0 <= nxt[0] < width and 0 <= nxt[1] < height):
                    continue
                row = grid[nxt[1]]
                if nxt[0] >= len(row) or row[nxt[0]] in blocked_chars:
                    continue
                parent[nxt] = (x, y)
                first_direction[nxt] = name if (x, y) == current else first_direction[(x, y)]
                queue.append(nxt)

        if target not in parent:
            stopped = 'No path found in current map grid'
            break
        move = first_direction[target]
        before = current
        tools['press_buttons'](buttons=[move], reasoning='Bounded BFS: execute one planned step, then verify the live position and replan.')
        next_state = tools['get_game_state']()
        next_pos = next_state.get('player_position')
        if isinstance(next_pos, dict):
            after = (int(next_pos.get('x', 0)), int(next_pos.get('y', 0)))
        elif isinstance(next_pos, (list, tuple)) and len(next_pos) >= 2:
            after = (int(next_pos[0]), int(next_pos[1]))
        else:
            stopped = 'Position could not be verified after movement'
            break
        if next_state.get('location') != start_location:
            stopped = 'Location changed; stopping after transition'
            current = after
            break
        if after == before:
            stopped = 'Movement blocked or position unchanged'
            break
        current = after
        completed += 1

    result = {'success': current == target, 'start': list(state.get('player_position', current)) if isinstance(state.get('player_position'), (list, tuple)) else None, 'target': list(target), 'position': list(current), 'steps_completed': completed, 'stopped_reason': stopped}
