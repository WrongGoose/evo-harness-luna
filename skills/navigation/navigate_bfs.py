"""BFS navigation

Use live map data for a bounded, ragged-grid-safe BFS waypoint route. Stops without moving when the target is unreachable and verifies every movement; Mt. Moon's split floor components may legitimately have no path between them.

effectiveness: low
"""
md = tools['get_map_data']()
gs = tools['get_game_state']()
raw = md.get('grid', [])
grid = [list(row) if isinstance(row, str) else list(row) for row in raw] if isinstance(raw, list) else []
pos_of = lambda v: (int(v.get('x')), int(v.get('y'))) if isinstance(v, dict) and 'x' in v and 'y' in v else (int(v[0]), int(v[1])) if isinstance(v, (list, tuple)) and len(v) >= 2 else None
start = pos_of(gs.get('player_position')) or pos_of(md.get('player'))
target = (int(args['x']), int(args['y'])) if 'x' in args and 'y' in args else (int(args['target'][0]), int(args['target'][1])) if isinstance(args.get('target'), (list, tuple)) and len(args['target']) >= 2 else None
blocked = {'#', 'X', 'x', 'W', 'w', '█', '0', ''}
definitely_no_def = None
if not grid or start is None or target is None:
    result = {'success': False, 'start': start, 'target': target, 'stopped_reason': 'Missing or invalid live grid, player position, or target'}
else:
    def in_grid(p):
        x, y = p
        return 0 <= y < len(grid) and 0 <= x < len(grid[y])
    def open_tile(p):
        if not in_grid(p): return False
        return str(grid[p[1]][p[0]]) not in blocked
    if not in_grid(start) or not in_grid(target):
        result = {'success': False, 'start': start, 'target': target, 'stopped_reason': 'Start or target is outside the live grid'}
    else:
        from collections import deque
        q = deque([start])
        parent = {start: None}
        moves = [((0, -1), 'UP'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT'), ((1, 0), 'RIGHT')]
        while q and target not in parent:
            x, y = q.popleft()
            for (dx, dy), button in moves:
                nxt = (x + dx, y + dy)
                if nxt not in parent and open_tile(nxt):
                    parent[nxt] = ((x, y), button)
                    q.append(nxt)
        if target not in parent:
            result = {'success': False, 'start': start, 'target': target, 'position': start, 'steps_completed': 0, 'stopped_reason': 'No path to target on current live grid'}
        else:
            path = []
            cur = target
            while cur != start:
                prev, button = parent[cur]
                path.append((cur, button))
                cur = prev
            path.reverse()
            current = start
            completed = 0
            reason = 'target reached'
            for expected, button in path:
                state_before = tools['get_game_state']()
                actual_before = pos_of(state_before.get('player_position'))
                if actual_before != current:
                    reason = 'player position changed unexpectedly'; break
                if 'battle' in str(state_before.get('state_text', '')).lower():
                    reason = 'battle interrupted navigation'; break
                tools['press_buttons'](buttons=[button], reasoning='Follow one verified live-grid BFS step and confirm the resulting position before continuing.')
                state_after = tools['get_game_state']()
                actual_after = pos_of(state_after.get('player_position'))
                if actual_after != expected:
                    reason = 'movement did not reach the expected adjacent tile'; break
                current = actual_after
                completed += 1
            result = {'success': current == target, 'start': start, 'target': target, 'position': current, 'steps_completed': completed, 'stopped_reason': reason}
