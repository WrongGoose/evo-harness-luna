"""Mt. Moon Live-Map BFS Step Navigator

Live-grid BFS navigator that takes and verifies one step toward an explicit local coordinate target. A no-path result means the target is unreachable in the current grid component; do not retry that target without new evidence or a changed location. Does not issue wait actions.

effectiveness: medium
"""
state = tools['get_game_state']()
map_data = tools['get_map_data']()
pos = state.get('player_position', map_data.get('player'))
if isinstance(pos, dict):
    sx, sy = pos.get('x'), pos.get('y')
elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
    sx, sy = pos[0], pos[1]
else:
    sx = sy = None

target = args.get('target')
if isinstance(target, (list, tuple)) and len(target) >= 2:
    tx, ty = int(target[0]), int(target[1])
else:
    tx, ty = args.get('x'), args.get('y')
    if tx is None or ty is None:
        text = str(args.get('reasoning', ''))
        match = re.search(r'(?:target|goal|destination)[^\n]{0,100}?\((\d+)\s*,\s*(\d+)\)', text, re.IGNORECASE)
        if match:
            tx, ty = int(match.group(1)), int(match.group(2))
        else:
            tx = ty = None

grid = map_data.get('grid', [])
rows = []
for row in grid:
    if isinstance(row, str):
        rows.append(list(row))
    elif isinstance(row, (list, tuple)):
        rows.append(list(row))
if sx is None or sy is None or tx is None or ty is None or not rows:
    result = {'success': False, 'reason': 'missing player position, target coordinates, or live grid', 'position': pos, 'target': [tx, ty] if tx is not None and ty is not None else None}
elif (sx, sy) == (tx, ty):
    result = {'success': True, 'reason': 'already at target', 'position': [sx, sy], 'target': [tx, ty]}
else:
    height = len(rows)
    def walkable(x, y):
        if y < 0 or y >= height or x < 0 or x >= len(rows[y]):
            return False
        tile = str(rows[y][x])
        return tile not in {'#', 'X', '█', '▓', '▒'}
    queue = collections.deque([(sx, sy)])
    parent = {(sx, sy): None}
    direction = {(0, -1): 'UP', (0, 1): 'DOWN', (-1, 0): 'LEFT', (1, 0): 'RIGHT'}
    while queue and (tx, ty) not in parent:
        x, y = queue.popleft()
        for dx, dy in direction:
            nx, ny = x + dx, y + dy
            if (nx, ny) not in parent and walkable(nx, ny):
                parent[(nx, ny)] = (x, y)
                queue.append((nx, ny))
    if (tx, ty) not in parent:
        result = {'success': False, 'reason': 'no path on current grid; replan from a reachable target or after a location change', 'start': [sx, sy], 'target': [tx, ty], 'location': state.get('location')}
    else:
        node = (tx, ty)
        while parent[node] != (sx, sy):
            node = parent[node]
        dx, dy = node[0] - sx, node[1] - sy
        button = direction[(dx, dy)]
        tools['press_buttons'](buttons=[button], reasoning='Take one live-grid BFS step toward the explicit target, then verify the resulting game state.')
        after = tools['get_game_state']()
        apos = after.get('player_position')
        result = {'success': True, 'button': button, 'start': [sx, sy], 'planned_step': list(node), 'position': apos, 'target': [tx, ty], 'location': after.get('location'), 'reason': 'one step attempted; inspect the verified position before continuing'}
