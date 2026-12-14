"""Mt. Moon B2F Lower Corridor Return to B1F

Executable, progress-checked BFS from the current Mt. Moon B2F position toward the lower B1F connector (default coordinate 15,27). Override target_x and target_y when using a different verified connector. Replans after each move and stops on a blocked step or floor transition.

effectiveness: medium
"""
target = (int(args.get('target_x', 15)), int(args.get('target_y', 27)))
def xy(v):
    if isinstance(v, dict):
        if 'x' in v and 'y' in v:
            return (int(v['x']), int(v['y']))
        for k in ('coords', 'position', 'player_position'):
            if k in v:
                p = v[k]
                if isinstance(p, (list, tuple)) and len(p) >= 2:
                    return (int(p[0]), int(p[1]))
    if isinstance(v, (list, tuple)) and len(v) >= 2:
        return (int(v[0]), int(v[1]))
    return None
blocked = set()
start_location = None
moves = 0
for _ in range(int(args.get('max_steps', 40))):
    s = tools['get_game_state']()
    if start_location is None:
        start_location = s.get('location')
    if s.get('location') != start_location:
        result = {'success': True, 'reason': 'floor/location transition verified', 'location': s.get('location'), 'moves': moves}
        break
    m = tools['get_map_data']()
    p = xy(s.get('player_position')) or xy(m.get('player'))
    grid = m.get('grid') or []
    if p is None or not grid or p == target:
        result = {'success': p == target, 'position': p, 'target': target, 'moves': moves}
        break
    h, w = len(grid), max((len(row) for row in grid), default=0)
    q = [p]
    prev = {p: None}
    for u in q:
        if u == target:
            break
        x, y = u
        for dx, dy, button in ((0,-1,'UP'), (1,0,'RIGHT'), (0,1,'DOWN'), (-1,0,'LEFT')):
            v = (x+dx, y+dy)
            if v in prev or v in blocked or not (0 <= v[1] < h and 0 <= v[0] < len(grid[v[1]])):
                continue
            cell = str(grid[v[1]][v[0]])
            if cell in ('#', 'X', '█') and v != target:
                continue
            prev[v] = (u, button)
            q.append(v)
    if target not in prev:
        result = {'success': False, 'reason': 'target unreachable on current grid', 'position': p, 'target': target, 'moves': moves}
        break
    v = target
    while prev[v] is not None and prev[v][0] != p:
        v = prev[v][0]
    button = prev[v][1]
    tools['press_buttons'](buttons=[button], reasoning='Follow one BFS step toward the specified B2F return connector; verify movement and replan to avoid repeating blocked edges.')
    after = tools['get_game_state']()
    newp = xy(after.get('player_position'))
    if after.get('location') != start_location:
        result = {'success': True, 'reason': 'floor/location transition verified', 'location': after.get('location'), 'moves': moves + 1}
        break
    if newp == p or newp is None:
        dxdy = {'UP': (0,-1), 'RIGHT': (1,0), 'DOWN': (0,1), 'LEFT': (-1,0)}[button]
        blocked.add((p[0]+dxdy[0], p[1]+dxdy[1]))
    else:
        moves += 1
else:
    result = {'success': False, 'reason': 'step limit reached', 'moves': moves}
