"""Mt. Moon Live-Map BFS Step Navigator

Mt. Moon live-map, one-step BFS navigator. Replans from the current position and attempts only the next verified tile toward the target. A no-path result means no movement was attempted; select a reachable local waypoint or audit warp connectivity instead of retrying the same target. Verify the observed position before each subsequent step.

effectiveness: medium
"""
state = tools['get_game_state']()
map_data = tools['get_map_data']()

def xy(value):
    if isinstance(value, dict):
        if 'x' in value and 'y' in value:
            return (int(value['x']), int(value['y']))
        if 'position' in value:
            return xy(value['position'])
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        return (int(value[0]), int(value[1]))
    return None

start = xy(state.get('player_position')) or xy(map_data.get('player'))
target = (int(args['x']), int(args['y']))
grid = map_data.get('grid') or []
if not start or not grid:
    result = {'success': False, 'error': 'Missing player position or live grid; no movement attempted.'}
else:
    rows = [row if isinstance(row, str) else ''.join(row) for row in grid]
    height = len(rows)
    width = max((len(row) for row in rows), default=0)
    # These are the known floor, door/warp, and player markers. Unknown symbols
    # are deliberately not assumed traversable.
    passable = set('.DIW@P')
    occupied = set()
    for obj in map_data.get('objects', []) or []:
        p = xy(obj)
        if p is None and isinstance(obj, dict):
            p = xy(obj.get('coords')) or xy(obj.get('position'))
        if p is not None and p != start and p != target:
            occupied.add(p)

    def walkable(p):
        x, y = p
        if x < 0 or y < 0 or y >= height or x >= len(rows[y]) or p in occupied:
            return False
        return rows[y][x] in passable or p == start or p == target

    from collections import deque
    queue = deque([start])
    previous = {start: None}
    directions = [((0, -1), 'UP'), ((1, 0), 'RIGHT'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT')]
    while queue and target not in previous:
        x, y = queue.popleft()
        for (dx, dy), button in directions:
            nxt = (x + dx, y + dy)
            if nxt not in previous and walkable(nxt):
                previous[nxt] = ((x, y), button)
                queue.append(nxt)

    if target not in previous:
        result = {'success': False, 'error': 'No path found on the conservative live grid; no movement attempted.', 'start': list(start), 'target': list(target)}
    elif target == start:
        result = {'success': True, 'start': list(start), 'target': list(target), 'reason': 'Already at target; no movement attempted.'}
    else:
        node = target
        while previous[node][0] != start:
            node = previous[node][0]
        button = previous[node][1]
        tools['press_buttons'](buttons=[button], reasoning='Take one BFS step on the live map; occupied object tiles are blocked. Inspect state before continuing.')
        after = tools['get_game_state']()
        result = {'success': True, 'button': button, 'start': list(start), 'planned_step': list(node), 'target': list(target), 'observed_position': after.get('player_position'), 'location': after.get('location'), 'reason': 'One step attempted; verify observed position and live map before continuing.'}
