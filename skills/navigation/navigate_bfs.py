"""BFS navigation

Useful only when the target is reachable on the current live map. In this trajectory, several attempts stopped immediately because targets were marked blocked or no path was found, and a multi-step attempt drifted from its planned route. Prefer nearby verified waypoints and confirm position after execution; do not retry an unreachable target without new map evidence.

effectiveness: low
"""
data = tools['get_map_data']()
state = tools['get_game_state']()
grid = data.get('grid')
if not isinstance(grid, list) or not grid:
    result = {'success': False, 'stopped': 'Map grid unavailable; no movement attempted.'}
else:
    target = args.get('target')
    if target is not None and isinstance(target, (list, tuple)) and len(target) >= 2:
        tx, ty = int(target[0]), int(target[1])
    else:
        tx, ty = int(args.get('x', -1)), int(args.get('y', -1))

    player = data.get('player')
    if isinstance(player, dict):
        start = (int(player.get('x', -1)), int(player.get('y', -1)))
    elif isinstance(player, (list, tuple)) and len(player) >= 2:
        start = (int(player[0]), int(player[1]))
    else:
        player = state.get('player_position')
        if isinstance(player, dict):
            start = (int(player.get('x', -1)), int(player.get('y', -1)))
        elif isinstance(player, (list, tuple)) and len(player) >= 2:
            start = (int(player[0]), int(player[1]))
        else:
            start = (-1, -1)

    rows = [list(row) if isinstance(row, str) else list(row) for row in grid]
    h = len(rows)
    w = max((len(row) for row in rows), default=0)
    def inside(p):
        x, y = p
        return 0 <= y < h and 0 <= x < len(rows[y])
    def blocked(p):
        if not inside(p):
            return True
        cell = str(rows[p[1]][p[0]]).strip().lower()
        return cell in {'#', 'x', '█', '▓', '~', '|'} or any(word in cell for word in ('wall', 'tree', 'water', 'blocked', 'void'))

    if not inside(start) or not inside((tx, ty)):
        result = {'success': False, 'stopped': 'Start or target is outside the current grid; no movement attempted.', 'position': list(start), 'target': [tx, ty]}
    elif start == (tx, ty):
        result = {'success': True, 'position': list(start), 'target': [tx, ty], 'steps': 0}
    elif blocked((tx, ty)):
        result = {'success': False, 'stopped': 'Target is marked blocked on the current grid; no movement attempted.', 'position': list(start), 'target': [tx, ty], 'steps': 0}
    else:
        from collections import deque
        q = deque([start])
        prev = {start: None}
        dirs = [((0, -1), 'UP'), ((1, 0), 'RIGHT'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT')]
        while q and (tx, ty) not in prev:
            x, y = q.popleft()
            for (dx, dy), button in dirs:
                nxt = (x + dx, y + dy)
                if nxt not in prev and not blocked(nxt):
                    prev[nxt] = ((x, y), button)
                    q.append(nxt)
        goal = (tx, ty)
        if goal not in prev:
            result = {'success': False, 'stopped': 'No path found on the current grid; no movement attempted.', 'position': list(start), 'target': [tx, ty], 'steps': 0}
        else:
            path = []
            cur = goal
            while cur != start:
                parent, button = prev[cur]
                path.append((cur, button))
                cur = parent
            path.reverse()
            current = start
            moved = 0
            stopped = None
            for expected, button in path:
                tools['press_buttons'](buttons=[button], reasoning='Follow the precomputed BFS route one verified tile at a time; stop if the live position differs from the planned step.')
                fresh = tools['get_game_state']()
                actual = fresh.get('player_position')
                if isinstance(actual, dict):
                    actual = (int(actual.get('x', -1)), int(actual.get('y', -1)))
                elif isinstance(actual, (list, tuple)) and len(actual) >= 2:
                    actual = (int(actual[0]), int(actual[1]))
                else:
                    actual = None
                if actual != expected:
                    stopped = 'Movement did not match the planned step; stopped to prevent route drift.'
                    if actual is not None:
                        current = actual
                    break
                current = expected
                moved += 1
            result = {'success': stopped is None and current == goal, 'position': list(current), 'target': [tx, ty], 'steps': moved}
            if stopped:
                result['stopped'] = stopped
