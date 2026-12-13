"""BFS navigation

BFS navigation can reach verified waypoints, but many recent failures came from targeting disconnected regions or assuming visible openings were traversable. After any failed search, inspect the reported endpoint and fresh map, replan from the actual position, and do not repeat the same unreachable target without new route evidence.

effectiveness: low
"""
target = args.get('target')
if target is None:
    target = [args.get('x'), args.get('y')]
tx, ty = int(target[0]), int(target[1])

def_pos = lambda p: (int(p.get('x', p.get('col', 0))), int(p.get('y', p.get('row', 0)))) if isinstance(p, dict) else (int(p[0]), int(p[1]))

dirs = [('UP', 0, -1, '^'), ('DOWN', 0, 1, 'v'), ('LEFT', -1, 0, '<'), ('RIGHT', 1, 0, '>')]
arrow_map = {'↑': '^', '↓': 'v', '←': '<', '→': '>'}
blocked_glyphs = set(['#', '~', '|', '█', '▓'])
blocked_edges = set()
start_state = tools['get_game_state']()
start_loc = start_state.get('location')
steps = 0
max_steps = int(args.get('max_steps', 200))

while steps < max_steps:
    st = tools['get_game_state']()
    loc = st.get('location')
    if start_loc is not None and loc is not None and loc != start_loc:
        result = {'success': False, 'stopped': 'Map transition detected; inspect the new map before continuing.', 'location': loc, 'steps': steps}
        break
    context = str(st.get('context', '')).lower()
    text = str(st.get('state_text', '')).lower()
    if context in ('battle', 'dialogue') or 'context: battle' in text or 'context: dialogue' in text:
        result = {'success': False, 'stopped': 'Battle or dialogue interrupted navigation; inspect the screen and replan.', 'position': st.get('player_position'), 'steps': steps}
        break
    md = tools['get_map_data']()
    p = st.get('player_position', md.get('player'))
    if p is None:
        result = {'success': False, 'stopped': 'Could not read the current player position.'}
        break
    x, y = def_pos(p)
    if (x, y) == (tx, ty):
        result = {'success': True, 'target': [tx, ty], 'position': [x, y], 'steps': steps}
        break
    raw_grid = md.get('grid', [])
    grid = [list(row) if isinstance(row, str) else list(row) for row in raw_grid]
    h = len(grid)
    w = max((len(row) for row in grid), default=0)
    if not grid or x < 0 or y < 0 or x >= w or y >= h or tx < 0 or ty < 0 or tx >= w or ty >= h:
        result = {'success': False, 'stopped': 'Map grid or coordinates are unavailable/out of bounds.', 'position': [x, y], 'target': [tx, ty]}
        break
    def_tile = lambda xx, yy: arrow_map.get(str(grid[yy][xx]), str(grid[yy][xx])) if 0 <= yy < h and 0 <= xx < len(grid[yy]) else '#'
    q = [(x, y)]
    parent = {(x, y): None}
    head = 0
    while head < len(q) and (tx, ty) not in parent:
        cx, cy = q[head]
        head += 1
        cur_tile = def_tile(cx, cy)
        for button, dx, dy, arrow in dirs:
            nx, ny = cx + dx, cy + dy
            if nx < 0 or ny < 0 or nx >= w or ny >= h or nx >= len(grid[ny]):
                continue
            if (cx, cy, nx, ny) in blocked_edges or (nx, ny) in parent:
                continue
            dest_tile = def_tile(nx, ny)
            if dest_tile in blocked_glyphs:
                continue
            if cur_tile in ('^', 'v', '<', '>') and cur_tile != arrow:
                continue
            if dest_tile in ('^', 'v', '<', '>') and dest_tile != arrow:
                continue
            parent[(nx, ny)] = ((cx, cy), button)
            q.append((nx, ny))
    if (tx, ty) not in parent:
        result = {'success': False, 'stopped': 'No path found on the current grid after accounting for blocked steps.', 'position': [x, y], 'target': [tx, ty], 'steps': steps}
        break
    node = (tx, ty)
    while parent[node][0] != (x, y):
        node = parent[node][0]
    next_pos = node
    button = parent[node][1]
    before_loc = loc
    tools['press_buttons'](buttons=[button], reasoning='Navigate one verified BFS step toward the requested tile; verify the live position before planning the next step.')
    steps += 1
    after = tools['get_game_state']()
    after_loc = after.get('location')
    if before_loc is not None and after_loc is not None and after_loc != before_loc:
        result = {'success': False, 'stopped': 'Map transition detected; inspect the new map before continuing.', 'location': after_loc, 'steps': steps}
        break
    ap = after.get('player_position')
    if ap is None:
        result = {'success': False, 'stopped': 'Could not verify the result of the movement.', 'steps': steps}
        break
    ax, ay = def_pos(ap)
    if (ax, ay) == (x, y):
        blocked_edges.add((x, y, next_pos[0], next_pos[1]))
    elif (ax, ay) != next_pos:
        blocked_edges.add((x, y, next_pos[0], next_pos[1]))
    if steps == max_steps:
        result = {'success': False, 'stopped': 'Step limit reached; replan from the verified position.', 'position': [ax, ay], 'target': [tx, ty], 'steps': steps}
