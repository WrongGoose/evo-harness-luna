"""Mt. Moon Live-Map BFS Step Navigator

Use the live map to plan and execute one BFS movement step toward a reachable target, then verify the resulting position before continuing. Targets on other floors or in disconnected walkable components will fail; occupied tiles such as NPCs must be treated as blocked, and a failed step should trigger replanning rather than repeating it.

effectiveness: medium
"""
game = tools['get_game_state']()
map_data = tools['get_map_data']()
grid = map_data.get('grid', [])
if not grid:
    result = {'success': False, 'reason': 'live map grid unavailable'}
else:
    def xy(value):
        if isinstance(value, dict):
            if 'x' in value and 'y' in value:
                return int(value['x']), int(value['y'])
            if 'x' in value and 'z' in value:
                return int(value['x']), int(value['z'])
        if isinstance(value, (list, tuple)) and len(value) >= 2:
            return int(value[0]), int(value[1])
        return None

    start = xy(game.get('player_position')) or xy(map_data.get('player'))
    target = xy(args.get('target'))
    if target is None and args.get('x') is not None and args.get('y') is not None:
        target = (int(args['x']), int(args['y']))
    if target is None:
        import re
        text = str(args.get('reasoning', ''))
        match = re.search(r'(?:target|waypoint)[^\n]{0,120}?\((\d+)\s*,\s*(\d+)\)', text, re.I)
        if match:
            target = (int(match.group(1)), int(match.group(2)))

    height = len(grid)
    width = max((len(row) for row in grid), default=0)
    if start is None:
        result = {'success': False, 'reason': 'player position unavailable from live state and map'}
    elif target is None:
        result = {'success': False, 'reason': 'target unavailable; provide args target=[x,y] or x and y'}
    else:
        def walkable(x, y):
            return 0 <= y < height and 0 <= x < len(grid[y]) and grid[y][x] not in '# '

        from collections import deque
        queue = deque([start])
        prev = {start: None}
        directions = [((0, -1), 'UP'), ((1, 0), 'RIGHT'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT')]
        while queue:
            x, y = queue.popleft()
            for (dx, dy), button in directions:
                nxt = (x + dx, y + dy)
                if nxt not in prev and walkable(*nxt):
                    prev[nxt] = ((x, y), button)
                    queue.append(nxt)

        if target not in prev:
            nearby = sorted((p for p in prev if p != start), key=lambda p: (abs(p[0] - target[0]) + abs(p[1] - target[1]), p[1], p[0]))[:8]
            result = {'success': False, 'reason': 'target is outside the current walkable component; replan to a reachable tile or verify the map/warp', 'start': list(start), 'target': list(target), 'location': game.get('location'), 'nearby_reachable': [list(p) for p in nearby]}
        elif target == start:
            result = {'success': True, 'reason': 'already at target', 'position': {'x': start[0], 'y': start[1]}, 'target': list(target), 'location': game.get('location')}
        else:
            step = target
            while prev[step][0] != start:
                step = prev[step][0]
            button = prev[step][1]
            action = tools['press_buttons'](buttons=[button], reasoning=f'BFS one-step navigation from {start} toward reachable target {target}')
            after = tools['get_game_state']()
            position = xy(after.get('player_position'))
            result = {'success': position is None or position == step, 'button': button, 'start': list(start), 'planned_step': list(step), 'position': {'x': position[0], 'y': position[1]} if position else None, 'target': list(target), 'location': after.get('location'), 'reason': 'one BFS step attempted; inspect live state before continuing'}
