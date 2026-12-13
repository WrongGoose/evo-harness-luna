"""BFS navigation

Navigate to a same-map coordinate using a fresh live-grid BFS and the documented tools API. Replans after each tile and stops on blocked movement, battle, map transition, or move limit.

effectiveness: low
"""
md = tools['get_map_data']()
gs = tools['get_game_state']()
grid = md.get('grid') or []
rows = [list(r) if isinstance(r, str) else list(r) for r in grid]
target = (int(args['x']), int(args['y']))
max_moves = int(args.get('max_moves', 200))
blocked = set('#X█N')

def _xy(value):
    if isinstance(value, dict):
        if 'x' in value and 'y' in value:
            return (int(value['x']), int(value['y']))
        for key in ('coords', 'position', 'player_position'):
            if key in value:
                found = _xy(value[key])
                if found is not None:
                    return found
    elif isinstance(value, (list, tuple)) and len(value) >= 2:
        try:
            return (int(value[0]), int(value[1]))
        except (TypeError, ValueError):
            return None
    return None

pos = _xy(gs.get('player_position')) or _xy(md.get('player'))
location = gs.get('location')
if pos is None or not rows:
    result = {'success': False, 'reason': 'Missing player position or live grid', 'position': pos}
else:
    moves = 0
    reason = 'Move limit reached'
    success = pos == target
    while not success and moves < max_moves:
        height = len(rows)
        width = max((len(r) for r in rows), default=0)
        start = pos
        queue = collections.deque([start])
        parent = {start: None}
        while queue and target not in parent:
            x, y = queue.popleft()
            for nx, ny, button in ((x, y - 1, 'UP'), (x + 1, y, 'RIGHT'), (x, y + 1, 'DOWN'), (x - 1, y, 'LEFT')):
                if (nx, ny) in parent or ny < 0 or ny >= height or nx < 0 or nx >= len(rows[ny]):
                    continue
                if str(rows[ny][nx]) in blocked:
                    continue
                parent[(nx, ny)] = ((x, y), button)
                queue.append((nx, ny))
        if target not in parent:
            reason = 'Target unreachable on current live grid'
            break
        node = target
        while parent[node][0] != start:
            node = parent[node][0]
        next_pos = node
        button = parent[next_pos][1]
        tools['press_buttons'](buttons=[button], reasoning='Live-grid BFS: take one verified step toward the requested same-map target.')
        moves += 1
        new_gs = tools['get_game_state']()
        new_md = tools['get_map_data']()
        new_pos = _xy(new_gs.get('player_position')) or _xy(new_md.get('player'))
        new_location = new_gs.get('location')
        state_text = str(new_gs.get('state_text', '')).lower()
        if 'battle' in state_text or 'wild ' in state_text or 'trainer' in state_text:
            reason = 'Stopped on battle state'
            break
        if new_location != location:
            success = next_pos == target
            reason = 'Map transition'
            pos = new_pos or next_pos
            break
        if new_pos is None or new_pos == pos:
            reason = 'Movement blocked or position unavailable'
            break
        pos = new_pos
        if pos != next_pos:
            reason = 'Unexpected movement; stopped to avoid compounding error'
            break
        success = pos == target
        if success:
            reason = 'Target reached'
    result = {'success': success, 'position': pos, 'target': target, 'moves': moves, 'reason': reason}
