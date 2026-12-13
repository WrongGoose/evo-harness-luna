"""BFS navigation

Navigate to a reachable waypoint on the current live map. A no-path result means the target is not connected from the current position; choose a nearby reachable waypoint or inspect the map rather than retrying the same target. A map transition or unavailable live grid can produce a reported failure after movement, so always fetch fresh state and replan after the call.

effectiveness: medium
"""
def read_pos(s, m):
    for p in (s.get('player_position'), m.get('player')):
        if isinstance(p, dict):
            x, y = p.get('x'), p.get('y')
            if x is not None and y is not None:
                return [int(x), int(y)]
        if isinstance(p, (list, tuple)) and len(p) >= 2:
            return [int(p[0]), int(p[1])]
    text = str(s.get('state_text', ''))
    match = re.search(r'Coords:\s*\[\s*(-?\d+)\s*,\s*(-?\d+)\s*\]', text)
    return [int(match.group(1)), int(match.group(2))] if match else None

def rows_of(grid):
    return [row if isinstance(row, str) else ''.join(str(c) for c in row) for row in grid]

raw_target = args.get('target')
if isinstance(raw_target, (list, tuple)) and len(raw_target) >= 2:
    target = [int(raw_target[0]), int(raw_target[1])]
else:
    tx = args.get('x', args.get('target_x'))
    ty = args.get('y', args.get('target_y'))
    target = [int(tx), int(ty)] if tx is not None and ty is not None else None

state = tools['get_game_state']()
map_data = tools['get_map_data']()
start = read_pos(state, map_data)
location = state.get('location')
blocked_edges = set()
steps = 0
max_steps = int(args.get('max_steps', 120))
reason = ''

if target is None or start is None:
    result = {'success': False, 'start': start, 'target': target, 'steps_completed': 0, 'stopped_reason': 'Missing target or live player coordinates'}
else:
    directions = [((0, -1), 'UP'), ((1, 0), 'RIGHT'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT')]
    while steps < max_steps:
        state = tools['get_game_state']()
        map_data = tools['get_map_data']()
        current = read_pos(state, map_data)
        if state.get('location') != location:
            reason = 'Map transition; replan on the new map'
            break
        if current is None:
            reason = 'Could not read fresh player position'
            break
        if current == target:
            reason = 'Target reached'
            break
        grid = rows_of(map_data.get('grid', []))
        if not grid:
            reason = 'Live map grid unavailable'
            break
        height, width = len(grid), max((len(r) for r in grid), default=0)
        def walkable(x, y):
            if y < 0 or y >= height or x < 0 or x >= len(grid[y]):
                return False
            ch = grid[y][x]
            return ch not in ('#', 'X', 'x', '█', '■', ' ', '?')
        queue = collections.deque([tuple(current)])
        parent = {tuple(current): None}
        while queue and tuple(target) not in parent:
            node = queue.popleft()
            for (dx, dy), button in directions:
                nxt = (node[0] + dx, node[1] + dy)
                edge = (node, nxt)
                if nxt in parent or edge in blocked_edges or not walkable(nxt[0], nxt[1]):
                    continue
                parent[nxt] = (node, button)
                queue.append(nxt)
        if tuple(target) not in parent:
            reason = 'No path found on current grid; choose a nearby reachable waypoint or inspect map encoding'
            break
        node = tuple(target)
        path = []
        while parent[node] is not None:
            prev, button = parent[node]
            path.append((prev, node, button))
            node = prev
        path.reverse()
        if not path:
            reason = 'Target reached'
            break
        prev, nxt, button = path[0]
        tools['press_buttons'](buttons=[button], reasoning='Take one BFS step, then verify fresh coordinates and replan if movement was blocked.')
        steps += 1
        after = tools['get_game_state']()
        after_map = tools['get_map_data']()
        after_pos = read_pos(after, after_map)
        if after.get('location') != location:
            reason = 'Map transition; replan on the new map'
            break
        if after_pos == list(nxt):
            continue
        if after_pos == list(prev):
            blocked_edges.add((prev, nxt))
            continue
        if after_pos is None:
            reason = 'Could not verify position after movement'
            break
        # The game may have moved despite a stale interruption report; trust fresh coordinates.
        if after_pos == target:
            reason = 'Target reached'
            break
    if not reason:
        reason = 'Step limit reached; replan from the live position'
    final_state = tools['get_game_state']()
    final_map = tools['get_map_data']()
    final_pos = read_pos(final_state, final_map)
    result = {'success': final_pos == target, 'start': start, 'target': target, 'position': final_pos, 'steps_completed': steps, 'stopped_reason': reason}
