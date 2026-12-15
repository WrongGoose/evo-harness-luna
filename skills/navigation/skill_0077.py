"""Live-Grid BFS Waypoint Navigator with Replanning

Generic live-grid waypoint navigator. It errored during a Cerulean City invocation, so do not rely on it for this route until its code and required arguments are verified. Prefer the working one-step navigator and confirm position after each action.

effectiveness: low
"""
target_x = args.get('x')
target_y = args.get('y')
if target_x is None or target_y is None:
    result = {'success': False, 'reason': 'Supply integer waypoint arguments x and y; no movement made.'}
else:
    target_x, target_y = int(target_x), int(target_y)
    max_steps = int(args.get('max_steps', 40))
    directions = [(0, -1, 'UP'), (1, 0, 'RIGHT'), (0, 1, 'DOWN'), (-1, 0, 'LEFT')]
    moves = 0
    stopped = None
    while moves < max_steps:
        state = tools['get_game_state']()
        pos = state.get('player_position')
        if pos is None:
            stopped = 'Fresh state has no player_position.'
            break
        px, py = int(pos[0]), int(pos[1])
        if (px, py) == (target_x, target_y):
            break
        data = tools['get_map_data']()
        grid = data.get('grid')
        if not isinstance(grid, list) or not grid or not all(isinstance(row, str) for row in grid):
            stopped = 'Unsupported grid format; no speculative movement made.'
            break
        h, w = len(grid), min(len(row) for row in grid)
        blocked = set('#Xx~|─━▓█╬╪░')
        def passable(x, y):
            return 0 <= x < w and 0 <= y < h and grid[y][x] not in blocked
        if not (0 <= target_x < w and 0 <= target_y < h and passable(target_x, target_y)):
            stopped = 'Waypoint is outside the grid or marked blocked.'
            break
        from collections import deque
        queue = deque([(px, py)])
        prev = {(px, py): None}
        while queue:
            cx, cy = queue.popleft()
            if (cx, cy) == (target_x, target_y):
                break
            for dx, dy, button in directions:
                nx, ny = cx + dx, cy + dy
                if (nx, ny) not in prev and passable(nx, ny):
                    prev[(nx, ny)] = ((cx, cy), button)
                    queue.append((nx, ny))
        if (target_x, target_y) not in prev:
            stopped = 'No route found in the current grid.'
            break
        node = (target_x, target_y)
        while prev[node][0] != (px, py):
            node = prev[node][0]
        button = prev[node][1]
        expected = (px + next(dx for dx, dy, b in directions if b == button), py + next(dy for dx, dy, b in directions if b == button))
        tools['press_buttons'](buttons=[button], reasoning='Take one BFS-planned tile toward the waypoint; verify position and re-plan from fresh data.')
        after = tools['get_game_state']()
        newpos = after.get('player_position')
        moves += 1
        if newpos is None or (int(newpos[0]), int(newpos[1])) != expected:
            stopped = 'Move did not reach the expected tile; stopped to avoid repeating a blocked move.'
            break
    final_state = tools['get_game_state']()
    final_pos = final_state.get('player_position')
    reached = final_pos is not None and (int(final_pos[0]), int(final_pos[1])) == (target_x, target_y)
    result = {'success': reached, 'moves': moves, 'position': final_pos, 'target': [target_x, target_y], 'reason': stopped}
