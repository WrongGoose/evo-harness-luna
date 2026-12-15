"""Mt. Moon Live-Map BFS Step Navigator

A one-step live-grid BFS navigator. It successfully moved through several Cerulean City tiles when given a target coordinate, but this trajectory did not verify arrival at Route 24. Use only with a confirmed reachable target; check the actual position after every step and stop or replan if progress stalls, reverses, or the map changes.

effectiveness: medium
"""
m = tools['get_map_data']()
grid = m.get('grid', [])
p = m.get('player', {})
if not isinstance(p, dict) or 'x' not in p or 'y' not in p:
    s = tools['get_game_state']()
    p = s.get('player_position', {})
    if isinstance(p, (list, tuple)) and len(p) >= 2:
        p = {'x': p[0], 'y': p[1]}
if not isinstance(p, dict) or 'x' not in p or 'y' not in p:
    result = {'success': False, 'reason': 'Could not determine player coordinates'}
else:
    start = (int(p['x']), int(p['y']))
    if 'x' not in args or 'y' not in args:
        result = {'success': False, 'start': [start[0], start[1]], 'reason': 'Supply explicit target coordinates as args x and y'}
    else:
        target = (int(args['x']), int(args['y']))
        walkable = set('.~DI')
        def is_open(x, y):
            return 0 <= y < len(grid) and 0 <= x < len(grid[y]) and (grid[y][x] in walkable or (x, y) == target)
        q = collections.deque([start])
        previous = {start: None}
        directions = [((0, -1), 'UP'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT'), ((1, 0), 'RIGHT')]
        while q and target not in previous:
            x, y = q.popleft()
            for (dx, dy), button in directions:
                nxt = (x + dx, y + dy)
                if nxt not in previous and is_open(nxt[0], nxt[1]):
                    previous[nxt] = ((x, y), button)
                    q.append(nxt)
        if target not in previous:
            result = {'success': False, 'start': [start[0], start[1]], 'target': [target[0], target[1]], 'reason': 'Target is not reachable on the current walkable grid'}
        elif start == target:
            result = {'success': True, 'start': [start[0], start[1]], 'target': [target[0], target[1]], 'reason': 'Already at target; no movement issued'}
        else:
            node = target
            first_button = None
            first_tile = None
            while previous[node] is not None:
                parent, button = previous[node]
                first_button = button
                first_tile = node
                node = parent
            action = tools['press_buttons'](buttons=[first_button], reasoning='Follow the first step of a fresh local BFS path; verify position before continuing.')
            after = tools['get_game_state']()
            observed = after.get('player_position')
            if isinstance(observed, (list, tuple)) and len(observed) >= 2:
                observed = [observed[0], observed[1]]
            elif isinstance(observed, dict):
                observed = [observed.get('x'), observed.get('y')]
            result = {'success': True, 'button': first_button, 'start': [start[0], start[1]], 'planned_step': [first_tile[0], first_tile[1]], 'target': [target[0], target[1]], 'observed_position': observed, 'location': after.get('location'), 'action_result': action, 'reason': 'One step attempted; inspect fresh state and map before continuing'}
