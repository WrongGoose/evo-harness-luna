"""BFS navigation

Obstacle-aware BFS on the current map. Reads the live map and player position, plans to an in-map coordinate, executes one tile at a time, and stops if movement cannot be verified. Use this skill instead of the unavailable `live_map_bfs` name.

effectiveness: medium
"""
map_data = tools['get_map_data']()
state = tools['get_game_state']()
grid = map_data.get('grid', [])
rows = [list(row) if isinstance(row, str) else list(row) for row in grid]
if not rows:
    result = {'success': False, 'stopped': 'Current map grid is unavailable.'}
else:
    p = state.get('player_position', map_data.get('player'))
    if isinstance(p, dict):
        start = [p.get('x'), p.get('y')]
    elif isinstance(p, (list, tuple)) and len(p) >= 2:
        start = [p[0], p[1]]
    else:
        start = [None, None]
    raw_target = args.get('target')
    if isinstance(raw_target, (list, tuple)) and len(raw_target) >= 2:
        target = [int(raw_target[0]), int(raw_target[1])]
    elif args.get('x') is not None and args.get('y') is not None:
        target = [int(args['x']), int(args['y'])]
    else:
        target = [None, None]
    try:
        start = [int(start[0]), int(start[1])]
    except (TypeError, ValueError):
        start = [None, None]
    height = len(rows)
    width = max((len(row) for row in rows), default=0)
    blocked = set('#Xx█▓■')
    def _walkable(x, y):
        return 0 <= y < height and 0 <= x < len(rows[y]) and str(rows[y][x]) not in blocked
    if None in start or None in target:
        result = {'success': False, 'stopped': 'Player position or target coordinate is unavailable.', 'position': start}
    elif not _walkable(*start):
        result = {'success': False, 'stopped': 'Player position is not walkable on the supplied grid.', 'position': start}
    elif not _walkable(*target):
        result = {'success': False, 'stopped': 'Target is blocked or outside the current map grid.', 'position': start, 'target': target}
    else:
        from collections import deque
        directions = [('UP', 0, -1), ('DOWN', 0, 1), ('LEFT', -1, 0), ('RIGHT', 1, 0)]
        queue = deque([tuple(start)])
        previous = {tuple(start): None}
        while queue and tuple(target) not in previous:
            x, y = queue.popleft()
            for button, dx, dy in directions:
                nxt = (x + dx, y + dy)
                if nxt not in previous and _walkable(*nxt):
                    previous[nxt] = ((x, y), button)
                    queue.append(nxt)
        if tuple(target) not in previous:
            result = {'success': False, 'stopped': 'No path to target on the current map grid.', 'position': start, 'target': target}
        else:
            path = []
            node = tuple(target)
            while node != tuple(start):
                parent, button = previous[node]
                path.append((button, list(parent), list(node)))
                node = parent
            path.reverse()
            completed = []
            current = list(start)
            stopped = None
            for button, expected_from, expected_to in path:
                if current != expected_from:
                    stopped = 'Live position diverged from planned path.'
                    break
                tools['press_buttons'](buttons=[button], reasoning='Follow one verified step of the current-map BFS route.')
                fresh = tools['get_game_state']()
                observed = fresh.get('player_position')
                if isinstance(observed, dict):
                    observed = [observed.get('x'), observed.get('y')]
                if isinstance(observed, (list, tuple)) and len(observed) >= 2:
                    try:
                        observed = [int(observed[0]), int(observed[1])]
                    except (TypeError, ValueError):
                        observed = None
                else:
                    observed = None
                if observed != expected_to:
                    stopped = 'Movement did not produce the expected verifiable position change.'
                    current = observed if observed is not None else current
                    break
                completed.append({'button': button, 'from': expected_from, 'to': expected_to})
                current = observed
            result = {'success': current == target, 'target': target, 'position': current, 'steps': completed}
            if stopped:
                result['stopped'] = stopped
