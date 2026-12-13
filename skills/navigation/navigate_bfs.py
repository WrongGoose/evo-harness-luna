"""BFS navigation

Useful for short routes over ordinary walkable tiles, with position verification and replanning. It does not reliably model directional ledges, cliffs, or NPC-blocked tiles; treat no-path or unchanged-position results as a cue to inspect the live preview and use a verified adjacent move, not to retry the same BFS route.

effectiveness: medium
"""
state = tools['get_game_state']()
map_data = tools['get_map_data']()
grid = map_data.get('grid') or []
if not grid:
    result = {'success': False, 'stopped_reason': 'No map grid available'}
else:
    target = args.get('target')
    if target is None and args.get('x') is not None and args.get('y') is not None:
        target = [args['x'], args['y']]
    if target is None:
        result = {'success': False, 'stopped_reason': 'Target coordinate required'}
    else:
        target = (int(target[0]), int(target[1]))
        def coord(value):
            if isinstance(value, dict):
                if value.get('x') is not None and value.get('y') is not None:
                    return (int(value['x']), int(value['y']))
                return None
            if isinstance(value, (list, tuple)) and len(value) >= 2:
                return (int(value[0]), int(value[1]))
            return None
        start = coord(state.get('player_position')) or coord(map_data.get('player'))
        if start is None:
            result = {'success': False, 'target': list(target), 'stopped_reason': 'Player position unavailable'}
        else:
            pos = start
            steps = 0
            stopped = None
            directions = [((0, -1), 'UP'), ((1, 0), 'RIGHT'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT')]
            while pos != target and steps < int(args.get('max_steps', 80)):
                current_map = tools['get_map_data']()
                current_grid = current_map.get('grid') or grid
                height = len(current_grid)
                width = max((len(row) for row in current_grid), default=0)
                sx, sy = pos
                tx, ty = target
                if not (0 <= tx < width and 0 <= ty < height):
                    stopped = 'Target outside map bounds'
                    break
                def open_tile(x, y):
                    if not (0 <= y < len(current_grid)):
                        return False
                    row = current_grid[y]
                    if x < 0 or x >= len(row):
                        return False
                    tile = row[x]
                    if isinstance(tile, str) and len(tile) > 1:
                        tile = tile[0]
                    return tile not in ('#', 'X', 'x', '█', '▓')
                queue = collections.deque([pos])
                parent = {pos: None}
                while queue and target not in parent:
                    cx, cy = queue.popleft()
                    for (dx, dy), button in directions:
                        nxt = (cx + dx, cy + dy)
                        if nxt not in parent and open_tile(nxt[0], nxt[1]):
                            parent[nxt] = ((cx, cy), button)
                            queue.append(nxt)
                if target not in parent:
                    stopped = 'No path found on current grid'
                    break
                node = target
                while parent[node] is not None and parent[node][0] != pos:
                    node = parent[node][0]
                if parent[node] is None:
                    stopped = 'No next step available'
                    break
                button = parent[node][1]
                tools['press_buttons'](buttons=[button], reasoning='BFS: take one path step, then re-read position and map before continuing.')
                steps += 1
                new_state = tools['get_game_state']()
                new_map = tools['get_map_data']()
                new_pos = coord(new_state.get('player_position')) or coord(new_map.get('player'))
                text = str(new_state.get('state_text', '')).lower()
                if any(marker in text for marker in ('wild pokemon appeared', 'what will', 'fight  pkmn', 'fight pkmn')):
                    stopped = 'Battle or battle menu detected; navigation stopped'
                    break
                if new_pos is None or new_pos == pos:
                    stopped = 'Movement blocked or position unchanged'
                    break
                pos = new_pos
                current_map = new_map
                current_grid = new_map.get('grid') or current_grid
            if pos != target and stopped is None:
                stopped = 'Step limit reached'
            result = {'success': pos == target, 'start': list(start), 'target': list(target), 'position': list(pos), 'steps_completed': steps, 'stopped_reason': stopped}
