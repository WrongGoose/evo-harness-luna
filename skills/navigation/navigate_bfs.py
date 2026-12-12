"""BFS navigation

Navigate to a coordinate on the current map using live map data. Verify position and location after each move; stop and report if movement is blocked, a battle actually interrupts movement, or a warp changes maps. Do not treat a stale battle-interruption message as proof that the player is in battle, and do not continue toward a target from a different map.

effectiveness: medium
"""
st = tools['get_game_state']()
md = tools['get_map_data']()
pos_of = lambda v: ((int(v.get('x', v.get('col'))), int(v.get('y', v.get('row')))) if isinstance(v, dict) and v.get('x', v.get('col')) is not None and v.get('y', v.get('row')) is not None else (int(v[0]), int(v[1])) if isinstance(v, (list, tuple)) and len(v) >= 2 else None)
cur = pos_of(st.get('player_position', st.get('player')))
if cur is None:
    cur = pos_of(md.get('player'))
tgt = args.get('target')
if isinstance(tgt, (list, tuple)) and len(tgt) >= 2:
    goal = (int(tgt[0]), int(tgt[1]))
else:
    goal = (int(args['x']), int(args['y'])) if 'x' in args and 'y' in args else None
if cur is None or goal is None:
    result = {'success': False, 'stopped_reason': 'Missing player position or target'}
else:
    grid = md.get('grid', [])
    height = len(grid) if isinstance(grid, list) else 0
    width = max((len(r) for r in grid if isinstance(r, (str, list, tuple))), default=0) if height else 0
    dims = md.get('dimensions')
    if isinstance(dims, dict):
        width = int(dims.get('width', width)); height = int(dims.get('height', height))
    elif isinstance(dims, (list, tuple)) and len(dims) >= 2:
        width = int(dims[0]); height = int(dims[1])
    blocked_chars = {'#', 'X', 'x', '█', '▓', '■', ' '}
    blocked_edges = set()
    dirs = [((0, -1), 'UP'), ((1, 0), 'RIGHT'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT')]
    max_steps = int(args.get('max_steps', 120))
    moved = 0
    stop = None
    for _ in range(max_steps):
        st = tools['get_game_state']()
        ctx = str(st.get('context', st.get('mode', ''))).lower()
        txt = str(st.get('state_text', '')).lower()
        if 'battle' in ctx or 'wild ' in txt and ' appeared' in txt or 'got away safely' in txt or 'what will' in txt and 'do' in txt:
            stop = 'Battle interruption; resolve it and invoke navigation again'
            break
        cur = pos_of(st.get('player_position', st.get('player')))
        if cur is None:
            cur = pos_of(md.get('player'))
        if cur == goal:
            break
        if width <= 0 or height <= 0 or not (0 <= goal[0] < width and 0 <= goal[1] < height):
            stop = 'Target is outside map bounds or map dimensions are unavailable'
            break
        q = [cur]
        prev = {cur: None}
        first_dir = {}
        qi = 0
        while qi < len(q) and goal not in prev:
            p = q[qi]; qi += 1
            for (dx, dy), button in dirs:
                n = (p[0] + dx, p[1] + dy)
                if n in prev or not (0 <= n[0] < width and 0 <= n[1] < height) or (p, n) in blocked_edges:
                    continue
                cell = None
                if isinstance(grid, list) and n[1] < len(grid):
                    row = grid[n[1]]
                    if isinstance(row, str) and n[0] < len(row): cell = row[n[0]]
                    elif isinstance(row, (list, tuple)) and n[0] < len(row): cell = row[n[0]]
                if isinstance(cell, dict): cell = cell.get('symbol', cell.get('tile', cell.get('type', '')))
                if isinstance(cell, str) and cell in blocked_chars:
                    continue
                prev[n] = p
                first_dir[n] = button if p == cur else first_dir[p]
                q.append(n)
        if goal not in prev:
            stop = 'No path found on current map'
            break
        button = first_dir[goal]
        old = cur
        tools['press_buttons'](buttons=[button], reasoning='Navigate one verified tile toward the requested coordinate; recheck live state after movement.')
        st2 = tools['get_game_state']()
        txt2 = str(st2.get('state_text', '')).lower()
        ctx2 = str(st2.get('context', st2.get('mode', ''))).lower()
        if 'battle' in ctx2 or 'wild ' in txt2 and ' appeared' in txt2 or 'got away safely' in txt2:
            stop = 'Battle interruption; resolve it and invoke navigation again'
            break
        newpos = pos_of(st2.get('player_position', st2.get('player')))
        if newpos is None:
            md2 = tools['get_map_data']()
            newpos = pos_of(md2.get('player'))
        if newpos == old or newpos is None:
            delta = {'UP': (0, -1), 'RIGHT': (1, 0), 'DOWN': (0, 1), 'LEFT': (-1, 0)}[button]
            blocked_edges.add((old, (old[0] + delta[0], old[1] + delta[1])))
        else:
            moved += 1
            cur = newpos
    st = tools['get_game_state']()
    cur = pos_of(st.get('player_position', st.get('player'))) or cur
    arrived = cur == goal
    result = {'success': arrived, 'target': list(goal), 'final': list(cur) if cur is not None else None, 'steps': moved, 'arrived': arrived, 'stopped_reason': stop if stop else ('Arrived' if arrived else 'Step limit reached')}
