"""BFS navigation

Use BFS only for a reachable waypoint on the current map. Validate the target against the map grid, stop if no path exists, and verify actual position after each move. Do not assume a path crosses map boundaries; navigate to an open edge and use a separate verified edge crossing.

effectiveness: medium
"""
map_data = tools['get_map_data']()
state = tools['get_game_state']()
grid = map_data.get('grid', [])
start = state.get('player_position') or map_data.get('player')
target = args.get('target')
if target is None and 'x' in args and 'y' in args:
    target = [args['x'], args['y']]
if not grid or not start or not target:
    result = {'success': False, 'reason': 'Missing map grid, player position, or target'}
else:
    sx, sy = int(start[0]), int(start[1])
    tx, ty = int(target[0]), int(target[1])
    h = len(grid)
    w = max((len(row) for row in grid), default=0)
    blocked = set('#█▓▒Xx─━│┃┌┐└┘╔╗╚╝')
    def walkable(x, y):
        if y < 0 or y >= h or x < 0 or x >= len(grid[y]):
            return False
        return grid[y][x] not in blocked
    if not walkable(tx, ty):
        result = {'success': False, 'reason': 'Target is outside the map or blocked', 'target': [tx, ty]}
    elif not walkable(sx, sy):
        result = {'success': False, 'reason': 'Player position is not walkable in the supplied grid', 'position': [sx, sy]}
    else:
        from collections import deque
        q = deque([(sx, sy)])
        prev = {(sx, sy): None}
        move_for = {}
        dirs = [(0, -1, 'UP'), (1, 0, 'RIGHT'), (0, 1, 'DOWN'), (-1, 0, 'LEFT')]
        while q and (tx, ty) not in prev:
            x, y = q.popleft()
            for dx, dy, button in dirs:
                nxt = (x + dx, y + dy)
                if nxt not in prev and walkable(*nxt):
                    prev[nxt] = (x, y)
                    move_for[nxt] = button
                    q.append(nxt)
        if (tx, ty) not in prev:
            result = {'success': False, 'reason': 'No path found on current map; choose a reachable waypoint or map edge', 'target': [tx, ty], 'position': [sx, sy]}
        else:
            path = []
            cur = (tx, ty)
            while cur != (sx, sy):
                path.append(move_for[cur])
                cur = prev[cur]
            path.reverse()
            expected = [sx, sy]
            stopped = None
            for button in path:
                before = tools['get_game_state']()
                if before.get('location') != state.get('location'):
                    stopped = 'Location changed during navigation'
                    break
                tools['press_buttons'](buttons=[button], reasoning='Follow one verified BFS step toward the reachable waypoint, then check the live position.')
                after = tools['get_game_state']()
                p = after.get('player_position')
                if after.get('location') != state.get('location'):
                    stopped = 'Map transition detected; stopping for reassessment'
                    break
                if p is None or list(p) == expected:
                    stopped = 'Movement did not change position; stopping rather than repeating a blocked step'
                    break
                expected = [int(p[0]), int(p[1])]
                if 'battle' in str(after.get('state_text', '')).lower() or 'dialogue' in str(after.get('state_text', '')).lower():
                    stopped = 'Encounter or dialogue detected; stopping for reassessment'
                    break
            result = {'success': expected == [tx, ty], 'target': [tx, ty], 'final': expected, 'steps_planned': len(path), 'stopped_reason': stopped or ('Arrived' if expected == [tx, ty] else 'Stopped before target')}
