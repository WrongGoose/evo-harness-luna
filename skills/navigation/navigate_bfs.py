"""BFS navigation

Use for reachable same-map waypoints, preferably in short segments. A no-path result means the target may be in a disconnected map section; do not retry the same target or assume a partial route succeeded. Verify the live position after execution and choose a reachable waypoint or test a visible map edge. Do not call the nonexistent live_map_bfs skill.

effectiveness: medium
"""
import collections

def xy(value):
    if isinstance(value, dict):
        if 'x' in value and 'y' in value:
            return (int(value['x']), int(value['y']))
        if 'coords' in value:
            value = value['coords']
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        return (int(value[0]), int(value[1]))
    return None

target = xy(args.get('target'))
if target is None and 'x' in args and 'y' in args:
    target = (int(args['x']), int(args['y']))
if target is None:
    result = {'success': False, 'error': 'Provide target=[x,y] or x and y.'}
else:
    moves = {(0, -1): 'UP', (0, 1): 'DOWN', (-1, 0): 'LEFT', (1, 0): 'RIGHT'}
    history = []
    reached = False
    stopped = None
    for _ in range(min(int(args.get('max_steps', 64)), 128)):
        state = tools['get_game_state']()
        map_data = tools['get_map_data']()
        grid = map_data.get('grid') or []
        if not grid:
            stopped = 'Map grid unavailable.'
            break
        rows = [list(row) if isinstance(row, str) else list(row) for row in grid]
        height = len(rows)
        width = max((len(row) for row in rows), default=0)
        pos = xy(state.get('player_position')) or xy(map_data.get('player'))
        if pos is None:
            stopped = 'Player position unavailable.'
            break
        if pos == target:
            reached = True
            break
        if not (0 <= target[0] < width and 0 <= target[1] < height):
            stopped = 'Target is outside the current map grid.'
            break
        start = pos
        queue = collections.deque([start])
        parent = {start: None}
        while queue and target not in parent:
            x, y = queue.popleft()
            for (dx, dy), button in moves.items():
                nxt = (x + dx, y + dy)
                nx, ny = nxt
                if nxt in parent or not (0 <= nx < width and 0 <= ny < height):
                    continue
                if nx >= len(rows[ny]):
                    continue
                tile = rows[ny][nx]
                if isinstance(tile, str) and tile in {'#', '█'}:
                    continue
                parent[nxt] = ((x, y), button)
                queue.append(nxt)
        if target not in parent:
            stopped = 'No path to target on the current map grid.'
            break
        node = target
        while parent[node] is not None and parent[node][0] != start:
            node = parent[node][0]
        if parent[node] is None:
            stopped = 'No next step found.'
            break
        button = parent[node][1]
        old_location = state.get('location')
        text = str(state.get('state_text', '')).lower()
        if any(token in text for token in ('wild ', 'command menu', 'fight  pokemon  item  run', 'got away')):
            stopped = 'Battle or battle-result state detected; stopped before movement.'
            break
        tools['press_buttons'](buttons=[button], reasoning='Follow one BFS step toward the requested coordinate; verify position before continuing.')
        after = tools['get_game_state']()
        new_pos = xy(after.get('player_position'))
        if new_pos is None:
            new_pos = xy((tools['get_map_data']()).get('player'))
        history.append({'button': button, 'from': list(pos), 'to': list(new_pos) if new_pos else None})
        if after.get('location') != old_location:
            stopped = 'Location changed; stopped to avoid continuing on a different map.'
            break
        if new_pos is None or new_pos == pos:
            stopped = 'Movement did not produce a verifiable position change.'
            break
    else:
        stopped = 'Maximum step limit reached.'
    final_state = tools['get_game_state']()
    final_pos = xy(final_state.get('player_position')) or xy((tools['get_map_data']()).get('player'))
    if final_pos == target:
        reached = True
    result = {'success': reached, 'target': list(target), 'position': list(final_pos) if final_pos else None, 'steps': history, 'stopped': stopped}
