"""BFS navigation

Use BFS to reach a verified walkable target tile, then check the live position. It succeeded on the Pallet Town lower corridor and several Oak’s Lab routes, but can fail at NPC obstructions or when no safe route exists; treat a failed or mismatched result as a cue to re-check the map and choose a reachable adjacent tile.

effectiveness: medium
"""
map_data = tools['get_map_data']()
state = tools['get_game_state']()

grid = map_data.get('grid', [])
if not grid:
    result = {'success': False, 'reason': 'Map grid unavailable'}
else:
    if isinstance(grid[0], str):
        height = len(grid)
        width = max((len(row) for row in grid), default=0)
        cell_at = lambda x, y: grid[y][x] if 0 <= y < height and 0 <= x < len(grid[y]) else '#'
    else:
        height = len(grid)
        width = max((len(row) for row in grid), default=0)
        cell_at = lambda x, y: grid[y][x] if 0 <= y < height and 0 <= x < len(grid[y]) else '#'

    start = state.get('player_position', map_data.get('player'))
    if isinstance(start, dict):
        start = [start.get('x'), start.get('y')]
    target = args.get('target')
    if target is None and 'x' in args and 'y' in args:
        target = [args['x'], args['y']]
    if isinstance(target, dict):
        target = [target.get('x'), target.get('y')]

    if not (isinstance(start, (list, tuple)) and len(start) >= 2 and isinstance(target, (list, tuple)) and len(target) >= 2):
        result = {'success': False, 'reason': 'Missing or invalid start/target coordinates'}
    else:
        start = (int(start[0]), int(start[1]))
        target = (int(target[0]), int(target[1]))
        warp_tiles = set()
        warps = map_data.get('warps', [])
        if isinstance(warps, dict):
            warps = list(warps.values())
        for warp in warps if isinstance(warps, list) else []:
            if isinstance(warp, dict):
                pos = warp.get('position', warp.get('coords', warp.get('tile')))
                if pos is None and 'x' in warp and 'y' in warp:
                    pos = [warp['x'], warp['y']]
                if isinstance(pos, dict):
                    pos = [pos.get('x'), pos.get('y')]
                if isinstance(pos, (list, tuple)) and len(pos) >= 2 and pos[0] is not None and pos[1] is not None:
                    warp_tiles.add((int(pos[0]), int(pos[1])))
            elif isinstance(warp, (list, tuple)) and len(warp) >= 2:
                warp_tiles.add((int(warp[0]), int(warp[1])))

        allow_warp = bool(args.get('allow_warp', False))
        blocked_chars = {'#', '█', '▓', '~'}
        def walkable(pos):
            x, y = pos
            if not (0 <= x < width and 0 <= y < height):
                return False
            cell = cell_at(x, y)
            if isinstance(cell, str) and cell in blocked_chars:
                return False
            if not allow_warp and pos in warp_tiles:
                return False
            return True

        goals = [target]
        avoided_warp_target = not allow_warp and target in warp_tiles
        if avoided_warp_target:
            goals = [(target[0] + dx, target[1] + dy) for dx, dy in [(0, -1), (1, 0), (0, 1), (-1, 0)]]
            goals = [p for p in goals if walkable(p)]

        queue = [start]
        parent = {start: None}
        found = start if start in goals else None
        index = 0
        while index < len(queue) and found is None:
            current = queue[index]
            index += 1
            for dx, dy in [(0, -1), (1, 0), (0, 1), (-1, 0)]:
                nxt = (current[0] + dx, current[1] + dy)
                if nxt not in parent and walkable(nxt):
                    parent[nxt] = current
                    if nxt in goals:
                        found = nxt
                        break
                    queue.append(nxt)

        if found is None:
            result = {'success': False, 'reason': 'No safe route found', 'position': list(start)}
        else:
            path = []
            cur = found
            while parent[cur] is not None:
                path.append(cur)
                cur = parent[cur]
            path.reverse()
            buttons = {(0, -1): 'UP', (1, 0): 'RIGHT', (0, 1): 'DOWN', (-1, 0): 'LEFT'}
            expected = start
            move_error = None
            for step in path:
                dx = step[0] - expected[0]
                dy = step[1] - expected[1]
                tools['press_buttons'](buttons=[buttons[(dx, dy)]], reasoning='Follow one verified BFS step; stop if the live position or map differs from the planned route.')
                live = tools['get_game_state']()
                live_pos = live.get('player_position')
                if isinstance(live_pos, dict):
                    live_pos = [live_pos.get('x'), live_pos.get('y')]
                if live.get('location') != state.get('location'):
                    move_error = 'Map transition occurred; stopping to avoid continuing on a stale route'
                    state = live
                    break
                if not (isinstance(live_pos, (list, tuple)) and len(live_pos) >= 2):
                    move_error = 'Could not verify live player position'
                    state = live
                    break
                actual = (int(live_pos[0]), int(live_pos[1]))
                if actual != step:
                    move_error = 'Movement did not reach the expected tile'
                    state = live
                    break
                expected = actual
                state = live
            final_pos = state.get('player_position', start)
            if isinstance(final_pos, dict):
                final_pos = [final_pos.get('x'), final_pos.get('y')]
            success = move_error is None and (tuple(final_pos[:2]) == found if isinstance(final_pos, (list, tuple)) else False)
            if success:
                result = {'success': True, 'position': list(found), 'target': list(target), 'reason': 'Reached target-adjacent tile; warp avoided' if avoided_warp_target else 'Reached target'}
            else:
                result = {'success': False, 'position': final_pos, 'target': list(target), 'reason': move_error or 'Did not reach planned destination'}
