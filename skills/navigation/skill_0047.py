"""Mt. Moon Live-Map BFS Step Navigator

Mt. Moon live-grid BFS navigator for a target within the current map. Computes and executes one verified step per call; rejects out-of-bounds targets and reports map transitions separately. Recheck state and replan after every call. Do not use it to route across Route 4 or other maps.

effectiveness: medium
"""
data = tools['get_map_data']()
state = tools['get_game_state']()
grid = data.get('grid', [])
if not grid:
    result = {'success': False, 'reason': 'map grid unavailable'}
else:
    rows = [list(r) if isinstance(r, str) else list(r) for r in grid]
    h = len(rows)
    w = min((len(r) for r in rows), default=0)
    def xy(v):
        if isinstance(v, dict):
            return [int(v.get('x', v.get('X'))), int(v.get('y', v.get('Y')))]
        if isinstance(v, (list, tuple)) and len(v) >= 2:
            return [int(v[0]), int(v[1])]
        return None
    start = xy(data.get('player')) or xy(state.get('player_position'))
    target = xy(args.get('target'))
    if target is None and args.get('x') is not None and args.get('y') is not None:
        target = [int(args['x']), int(args['y'])]
    if start is None or target is None:
        result = {'success': False, 'reason': 'player position or explicit target unavailable', 'player': start, 'target': target}
    elif not (0 <= target[0] < w and 0 <= target[1] < h):
        result = {'success': False, 'reason': 'target is outside the current map; navigate to a local edge and use the map transition', 'player': start, 'target': target, 'dimensions': [w, h]}
    else:
        def blocked(x, y):
            if not (0 <= x < w and 0 <= y < h):
                return True
            return str(rows[y][x]).strip() in {'#', 'X', '█', '▓', '~'}
        if blocked(*start) or blocked(*target):
            result = {'success': False, 'reason': 'player or target is not walkable on the current grid', 'player': start, 'target': target}
        else:
            from collections import deque
            q = deque([tuple(start)])
            prev = {tuple(start): None}
            dirs = [(-1, 0, 'LEFT'), (1, 0, 'RIGHT'), (0, -1, 'UP'), (0, 1, 'DOWN')]
            while q and tuple(target) not in prev:
                x, y = q.popleft()
                for dx, dy, _ in dirs:
                    p = (x + dx, y + dy)
                    if p not in prev and not blocked(*p):
                        prev[p] = (x, y)
                        q.append(p)
            if tuple(target) not in prev:
                result = {'success': False, 'reason': 'no path on current grid', 'start': start, 'target': target}
            elif start == target:
                result = {'success': True, 'reason': 'already at target', 'position': start, 'target': target}
            else:
                path = []
                cur = tuple(target)
                while prev[cur] is not None:
                    path.append(cur)
                    cur = prev[cur]
                path.reverse()
                nx, ny = path[0]
                dx, dy = nx - start[0], ny - start[1]
                button = next(name for sx, sy, name in dirs if (sx, sy) == (dx, dy))
                before_loc = state.get('location')
                tools['press_buttons'](buttons=[button], reasoning='Take one BFS-planned local step, then verify live position and map before replanning.')
                after = tools['get_game_state']()
                after_data = tools['get_map_data']()
                pos = xy(after_data.get('player')) or xy(after.get('player_position'))
                after_loc = after.get('location')
                changed = before_loc is not None and after_loc is not None and before_loc != after_loc
                result = {'success': bool(changed or pos == [nx, ny]), 'button': button, 'start': start, 'planned_step': [nx, ny], 'position': pos, 'target': target, 'location': after_loc, 'map_changed': changed, 'reason': 'map changed; inspect the new map and replan' if changed else ('verified one-step movement' if pos == [nx, ny] else 'movement did not reach expected tile')}
