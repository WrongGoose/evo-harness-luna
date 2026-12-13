"""Mt. Moon Live-Map BFS Step Navigator

Use live-map BFS for Mt. Moon corridors, but verify position and floor after each movement. A no-path or partial result is evidence only about the current grid representation and connected component; avoid inferring the dungeon route or objective completion without checking warps and the refreshed map.

effectiveness: medium
"""
md = tools['get_map_data']()
state = tools['get_game_state']()
grid = md.get('grid') or []
if not grid or not all(isinstance(row, str) for row in grid):
    result = {'success': False, 'reason': 'Live map grid unavailable'}
else:
    def xy(value):
        if isinstance(value, dict):
            return value.get('x'), value.get('y')
        if isinstance(value, (list, tuple)) and len(value) >= 2:
            return value[0], value[1]
        return None, None
    x, y = xy(md.get('player'))
    if x is None or y is None:
        x, y = xy(state.get('player_position'))
    tx, ty = args.get('x'), args.get('y')
    if tx is None or ty is None or x is None or y is None:
        result = {'success': False, 'reason': 'Missing target or live player coordinates', 'player': [x, y], 'target': [tx, ty]}
    else:
        target = (int(tx), int(ty))
        blocked = set('#█▓X~^v<> ')
        def open_tile(px, py):
            return 0 <= py < len(grid) and 0 <= px < len(grid[py]) and grid[py][px] not in blocked
        directions = [(0, -1, 'UP'), (1, 0, 'RIGHT'), (0, 1, 'DOWN'), (-1, 0, 'LEFT')]
        max_steps = max(1, int(args.get('max_steps', 12)))
        start_location = state.get('location')
        moved = 0
        stop_reason = None
        while (x, y) != target and moved < max_steps:
            current = tools['get_game_state']()
            text = str(current.get('state_text', '')).lower()
            if any(token in text for token in ('wild ', 'battle', 'fight', 'bag', 'pokémon appear')):
                stop_reason = 'Battle or battle text detected'
                break
            live_loc = current.get('location')
            if live_loc != start_location:
                stop_reason = 'Location changed; replan from the new map'
                break
            live_pos = current.get('player_position')
            lx, ly = xy(live_pos)
            if lx is not None and ly is not None:
                x, y = int(lx), int(ly)
            if (x, y) == target:
                break
            from collections import deque
            queue = deque([(x, y)])
            previous = {(x, y): None}
            while queue and target not in previous:
                cx, cy = queue.popleft()
                for dx, dy, button in directions:
                    nx, ny = cx + dx, cy + dy
                    if (nx, ny) not in previous and open_tile(nx, ny):
                        previous[(nx, ny)] = ((cx, cy), button)
                        queue.append((nx, ny))
            if target not in previous:
                stop_reason = 'No path on the current grid; target may require a warp or ledge route'
                break
            node = target
            while previous[node][0] != (x, y):
                node = previous[node][0]
            button = previous[node][1]
            before = (x, y)
            tools['press_buttons'](buttons=[button], reasoning='Take one live-grid BFS step toward the waypoint, then verify position and replan.')
            moved += 1
            after = tools['get_game_state']()
            if after.get('location') != start_location:
                stop_reason = 'Location changed; stop and replan on the new map'
                break
            ax, ay = xy(after.get('player_position'))
            if ax is None or ay is None:
                stop_reason = 'Could not verify the new player position'
                break
            x, y = int(ax), int(ay)
            if (x, y) == before:
                stop_reason = 'Movement blocked or position unchanged'
                break
            text = str(after.get('state_text', '')).lower()
            if any(token in text for token in ('wild ', 'battle', 'fight', 'pokémon appear')):
                stop_reason = 'Encounter or battle detected; stop navigation'
                break
        result = {'success': (x, y) == target, 'start': [int(x) if x is not None else None, int(y) if y is not None else None], 'target': list(target), 'position': [x, y], 'steps_completed': moved, 'stopped_reason': stop_reason}
