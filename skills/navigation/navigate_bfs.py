"""BFS navigation

Navigate to a walkable coordinate on the current map using BFS and live map data. Use short, map-supported waypoints in maze-like areas; after a failed or interrupted run, inspect the fresh position and map before choosing another target. Do not repeat a no-path target without new evidence, and do not assume a planned route completed merely because movement began.

effectiveness: medium
"""
state = tools['get_game_state']()
map_data = tools['get_map_data']()
grid = map_data.get('grid') or []
if grid and isinstance(grid[0], str):
    rows = grid
else:
    rows = [''.join(map(str, row)) for row in grid]

def coord(value):
    if isinstance(value, dict):
        return value.get('x'), value.get('y')
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        return value[0], value[1]
    return None, None

sx, sy = coord(state.get('player_position'))
if sx is None or sy is None:
    sx, sy = coord(map_data.get('player'))
target = args.get('target')
tx, ty = coord(target)
if tx is None:
    tx, ty = args.get('x'), args.get('y')
if tx is None or ty is None:
    result = {'success': False, 'reason': 'Target coordinates required as target=[x,y] or x and y', 'start': [sx, sy]}
elif sx is None or sy is None or not rows:
    result = {'success': False, 'reason': 'Could not read player coordinates or map grid'}
else:
    sx, sy, tx, ty = int(sx), int(sy), int(tx), int(ty)
    height = len(rows)
    width = max((len(row) for row in rows), default=0)
    blocked = {'#', '█', 'X', 'x', ' '}
    def walkable(x, y):
        return 0 <= y < height and 0 <= x < len(rows[y]) and rows[y][x] not in blocked
    if not (0 <= ty < height and 0 <= tx < len(rows[ty])):
        result = {'success': False, 'reason': 'Target is outside the current map grid; choose a reachable local waypoint', 'start': [sx, sy], 'target': [tx, ty]}
    elif (sx, sy) == (tx, ty):
        result = {'success': True, 'start': [sx, sy], 'target': [tx, ty], 'state': state}
    else:
        from collections import deque
        queue = deque([(sx, sy)])
        previous = {(sx, sy): None}
        directions = [(0, -1, 'UP'), (0, 1, 'DOWN'), (-1, 0, 'LEFT'), (1, 0, 'RIGHT')]
        while queue and (tx, ty) not in previous:
            x, y = queue.popleft()
            for dx, dy, button in directions:
                nx, ny = x + dx, y + dy
                if (nx, ny) not in previous and walkable(nx, ny):
                    previous[(nx, ny)] = ((x, y), button)
                    queue.append((nx, ny))
        if (tx, ty) not in previous:
            result = {'success': False, 'reason': 'No path found on the current grid; do not repeat this target without new map evidence', 'start': [sx, sy], 'target': [tx, ty]}
        else:
            path = []
            cursor = (tx, ty)
            while cursor != (sx, sy):
                prior, button = previous[cursor]
                path.append((cursor, button))
                cursor = prior
            path.reverse()
            completed = 0
            failure = None
            for expected, button in path:
                before = tools['get_game_state']()
                bx, by = coord(before.get('player_position'))
                if bx is None or by is None:
                    failure = 'Could not verify position before movement'
                    break
                tools['press_buttons'](buttons=[button], reasoning='Follow one BFS step and verify the resulting position before continuing.')
                after = tools['get_game_state']()
                ax, ay = coord(after.get('player_position'))
                if after.get('location') != before.get('location'):
                    state = after
                    completed += 1
                    break
                if ax is None or ay is None or (int(ax), int(ay)) != expected:
                    failure = 'Movement did not reach the expected BFS tile; stopping to avoid a loop'
                    state = after
                    break
                completed += 1
                state = after
            result = {'success': failure is None and completed == len(path), 'start': [sx, sy], 'target': [tx, ty], 'steps_completed': completed, 'steps_planned': len(path), 'state': state}
            if failure:
                result['reason'] = failure
