"""Live-Grid Waypoint Navigation with Replanning

Use live-grid navigation for one verified step toward a reachable waypoint, then replan from the fresh position. A no-path result means the target is outside the current connected component: choose a reachable connector or audit the component rather than retrying it. Keep a fixed waypoint until reached or disproven, and avoid alternating between previously tested connectors.

effectiveness: medium
"""
state = tools['get_game_state']()
map_data = tools['get_map_data']()
grid = map_data.get('grid') or []
rows = [list(row) if isinstance(row, str) else row for row in grid]

def coord(value):
    if isinstance(value, dict):
        return [int(value.get('x', value.get('col', -1))), int(value.get('y', value.get('row', -1)))]
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        return [int(value[0]), int(value[1])]
    return [-1, -1]

start = coord(state.get('player_position') or map_data.get('player'))
target = args.get('target')
if isinstance(target, (list, tuple)) and len(target) >= 2:
    tx, ty = int(target[0]), int(target[1])
else:
    tx, ty = int(args.get('x', -1)), int(args.get('y', -1))
blocked = {'#', 'X', 'x', '0', ' ', '\t', '█', '▓', '▒'}
def walkable(x, y):
    if y < 0 or y >= len(rows) or x < 0 or x >= len(rows[y]):
        return False
    cell = rows[y][x]
    if isinstance(cell, dict):
        return bool(cell.get('walkable', cell.get('passable', False)))
    return str(cell) not in blocked

pos = start[:]
steps = 0
limit = int(args.get('max_steps', 100))
reason = 'step limit reached'
while pos != [tx, ty] and steps < limit:
    state = tools['get_game_state']()
    text = str(state.get('state_text', '')).lower()
    if any(word in text for word in ('wild ', 'trainer', 'fight', 'battle', 'got away safely')):
        reason = 'battle or battle text detected; resolve it before resuming navigation'
        break
    map_data = tools['get_map_data']()
    grid = map_data.get('grid') or []
    rows = [list(row) if isinstance(row, str) else row for row in grid]
    pos = coord(state.get('player_position') or map_data.get('player'))
    queue = collections.deque([tuple(pos)])
    parent = {tuple(pos): None}
    while queue and (tx, ty) not in parent:
        x, y = queue.popleft()
        for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
            nxt = (x + dx, y + dy)
            if nxt not in parent and walkable(nxt[0], nxt[1]):
                parent[nxt] = (x, y)
                queue.append(nxt)
    if (tx, ty) not in parent:
        reason = 'no path found in current live grid'
        break
    node = (tx, ty)
    while parent[node] != tuple(pos):
        node = parent[node]
        if node is None:
            break
    if node is None:
        reason = 'unable to reconstruct route'
        break
    dx, dy = node[0] - pos[0], node[1] - pos[1]
    button = {(0, -1): 'UP', (1, 0): 'RIGHT', (0, 1): 'DOWN', (-1, 0): 'LEFT'}[(dx, dy)]
    old_location = state.get('location')
    tools['press_buttons'](buttons=[button], reasoning='Take one live-grid BFS step and recheck position, map, and battle state.')
    steps += 1
    new_state = tools['get_game_state']()
    new_pos = coord(new_state.get('player_position'))
    if new_state.get('location') != old_location:
        reason = 'map transition detected'
        pos = new_pos
        break
    if new_pos == pos:
        text = str(new_state.get('state_text', '')).lower()
        reason = 'movement stalled or encounter started' if not any(word in text for word in ('wild ', 'trainer', 'fight', 'battle')) else 'battle started; resolve it before resuming navigation'
        break
    pos = new_pos
    reason = 'target reached' if pos == [tx, ty] else 'navigation stopped'
result = {'success': pos == [tx, ty], 'start': start, 'target': [tx, ty], 'position': pos, 'steps_completed': steps, 'stopped_reason': reason}
