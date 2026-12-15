"""Mt. Moon Live-Map BFS Step Navigator

One-step waypoint navigator using live-grid BFS. Recompute from the current position on every invocation, verify the chosen step, and stop without moving if the target is unreachable or the map/position cannot be interpreted. Do not issue a step that increases shortest-path distance.

effectiveness: low
"""
state = tools['get_game_state']()
map_data = tools['get_map_data']()
pos = state.get('player_position')
if isinstance(pos, dict):
    px, py = pos.get('x'), pos.get('y')
elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
    px, py = pos[0], pos[1]
else:
    player = map_data.get('player')
    if isinstance(player, dict):
        px, py = player.get('x'), player.get('y')
    elif isinstance(player, (list, tuple)) and len(player) >= 2:
        px, py = player[0], player[1]
    else:
        px = py = None

target = args.get('target')
if isinstance(target, dict):
    tx, ty = target.get('x'), target.get('y')
elif isinstance(target, (list, tuple)) and len(target) >= 2:
    tx, ty = target[0], target[1]
else:
    tx, ty = args.get('x'), args.get('y')

raw_grid = map_data.get('grid') or []
grid = [list(row) if isinstance(row, str) else list(row) for row in raw_grid]
if px is None or py is None or tx is None or ty is None or not grid:
    result = {'success': False, 'moved': False, 'reason': 'Missing player/target coordinates or live grid', 'player': [px, py], 'target': [tx, ty]}
else:
    px, py, tx, ty = int(px), int(py), int(tx), int(ty)
    height = len(grid)
    width = max((len(row) for row in grid), default=0)
    blocked = {'#', 'X', 'x', '█', '■', '╳'}
    def walkable(x, y):
        if y < 0 or y >= height or x < 0 or x >= len(grid[y]):
            return False
        if (x, y) == (tx, ty):
            return True
        return str(grid[y][x]) not in blocked
    from collections import deque
    queue = deque([(px, py)])
    parent = {(px, py): None}
    while queue:
        cx, cy = queue.popleft()
        if (cx, cy) == (tx, ty):
            break
        for dx, dy in [(0, -1), (1, 0), (0, 1), (-1, 0)]:
            nx, ny = cx + dx, cy + dy
            if (nx, ny) not in parent and walkable(nx, ny):
                parent[(nx, ny)] = (cx, cy)
                queue.append((nx, ny))
    if (tx, ty) not in parent:
        result = {'success': False, 'moved': False, 'reason': 'No path found on the live grid; stopped rather than taking an unverified step', 'player': [px, py], 'target': [tx, ty]}
    elif (px, py) == (tx, ty):
        result = {'success': True, 'moved': False, 'reached': True, 'position': [px, py]}
    else:
        step = (tx, ty)
        while parent[step] != (px, py):
            step = parent[step]
        dx, dy = step[0] - px, step[1] - py
        button = {(0, -1): 'UP', (1, 0): 'RIGHT', (0, 1): 'DOWN', (-1, 0): 'LEFT'}[(dx, dy)]
        tools['press_buttons'](buttons=[button], reasoning='Take the first verified live-grid BFS step toward the requested waypoint.')
        after = tools['get_game_state']()
        apos = after.get('player_position')
        if isinstance(apos, dict):
            ax, ay = apos.get('x'), apos.get('y')
        elif isinstance(apos, (list, tuple)) and len(apos) >= 2:
            ax, ay = apos[0], apos[1]
        else:
            ax = ay = None
        if after.get('location') != state.get('location'):
            result = {'success': True, 'moved': True, 'button': button, 'transitioned': True, 'location': after.get('location')}
        elif ax is None or ay is None or (int(ax), int(ay)) != step:
            result = {'success': False, 'moved': False, 'button': button, 'expected': list(step), 'observed': [ax, ay], 'reason': 'Position verification failed'}
        else:
            result = {'success': True, 'moved': True, 'button': button, 'start': [px, py], 'planned_step': list(step), 'target': [tx, ty], 'observed_position': [int(ax), int(ay)], 'location': after.get('location')}
