"""BFS navigation

Finds and follows a shortest path on the current map grid to a walkable waypoint using the documented tools API. Accepts target coordinates as args['x'] and args['y']; stops if a step fails or the map transition changes location.

effectiveness: medium
"""
m = tools['get_map_data']()
s = tools['get_game_state']()
grid = m.get('grid', [])
p = m.get('player', s.get('player_position'))
if isinstance(p, dict):
    sx, sy = p.get('x'), p.get('y')
elif isinstance(p, (list, tuple)) and len(p) >= 2:
    sx, sy = p[0], p[1]
else:
    sx, sy = None, None
tx, ty = args.get('x'), args.get('y')
if not grid or sx is None or sy is None or tx is None or ty is None:
    result = {'success': False, 'reason': 'Map grid, player position, or target coordinates unavailable'}
else:
    h = len(grid)
    w = max((len(row) for row in grid), default=0)
    blocked = set(['#', 'X', '█', '▓', '■', '1', ' '])
    def passable(x, y):
        if x < 0 or y < 0 or y >= h or x >= len(grid[y]):
            return False
        return grid[y][x] not in blocked
    start = (int(sx), int(sy))
    target = (int(tx), int(ty))
    queue = collections.deque([start])
    parent = {start: None}
    step_for = {}
    moves = [(-1, 0, 'LEFT'), (1, 0, 'RIGHT'), (0, -1, 'UP'), (0, 1, 'DOWN')]
    while queue:
        x, y = queue.popleft()
        if (x, y) == target:
            break
        for dx, dy, button in moves:
            nxt = (x + dx, y + dy)
            if nxt not in parent and passable(nxt[0], nxt[1]):
                parent[nxt] = (x, y)
                step_for[nxt] = button
                queue.append(nxt)
    if target not in parent:
        result = {'success': False, 'reason': 'No path found to target on the current grid', 'start': start, 'target': target}
    else:
        path = []
        node = target
        while node != start:
            path.append(step_for[node])
            node = parent[node]
        path.reverse()
        stopped = False
        for button in path:
            before = tools['get_game_state']()
            tools['press_buttons'](buttons=[button], reasoning='Follow one step of the current-map BFS path and verify movement before continuing.')
            after = tools['get_game_state']()
            if after.get('location') != before.get('location'):
                stopped = True
                break
            q = after.get('player_position')
            if isinstance(q, dict):
                ax, ay = q.get('x'), q.get('y')
            elif isinstance(q, (list, tuple)) and len(q) >= 2:
                ax, ay = q[0], q[1]
            else:
                ax, ay = None, None
            if ax is None or ay is None:
                stopped = True
                break
            expected = {'LEFT': (-1, 0), 'RIGHT': (1, 0), 'UP': (0, -1), 'DOWN': (0, 1)}[button]
            bp = before.get('player_position')
            if isinstance(bp, dict):
                bx, by = bp.get('x'), bp.get('y')
            elif isinstance(bp, (list, tuple)) and len(bp) >= 2:
                bx, by = bp[0], bp[1]
            else:
                bx, by = None, None
            if bx is None or by is None or (ax, ay) != (bx + expected[0], by + expected[1]):
                stopped = True
                break
        final = tools['get_game_state']()
        fp = final.get('player_position')
        result = {'success': not stopped and final.get('location') == s.get('location'), 'target': target, 'state': final}
