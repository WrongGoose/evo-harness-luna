"""BFS navigation

One-step live-grid BFS navigator. Use explicit target coordinates when available; treats common wall and water glyphs as blocked, takes only the first path step, and verifies the resulting position. If blocked or the map cannot be interpreted, stop and replan rather than repeating the move.

effectiveness: medium
"""
reasoning = str(args.get('reasoning', ''))
target = args.get('target') or args.get('goal')
if target is None and 'x' in args and 'y' in args:
    target = [args['x'], args['y']]
if target is None:
    import re
    pairs = re.findall(r'\[\s*(-?\d+)\s*,\s*(-?\d+)\s*\]|\(\s*(-?\d+)\s*,\s*(-?\d+)\s*\)', reasoning)
    if pairs:
        p = pairs[-1]
        target = [int(p[0] or p[2]), int(p[1] or p[3])]
if not isinstance(target, (list, tuple)) or len(target) < 2:
    result = {'success': False, 'reason': 'Provide target=[x,y] or x and y'}
else:
    goal = (int(target[0]), int(target[1]))
    gs = tools['get_game_state']()
    pos = gs.get('player_position')
    md = tools['get_map_data']()
    grid = md.get('grid')
    if not isinstance(pos, (list, tuple)) or len(pos) < 2 or not isinstance(grid, list) or not grid or not all(isinstance(row, str) for row in grid):
        result = {'success': False, 'reason': 'Live position or character grid unavailable; replan from fresh map data', 'position': pos, 'location': gs.get('location')}
    else:
        start = (int(pos[0]), int(pos[1]))
        h = len(grid)
        w = min(len(row) for row in grid)
        blocked = set('#Xx~≈█▓░') | {'w'}
        def walkable(x, y):
            if y < 0 or y >= h or x < 0 or x >= len(grid[y]):
                return False
            return grid[y][x] not in blocked
        if start == goal:
            result = {'success': True, 'reason': 'Already at target', 'position': list(start), 'location': gs.get('location')}
        elif not (0 <= start[1] < h and 0 <= start[0] < len(grid[start[1]]) and 0 <= goal[1] < h and 0 <= goal[0] < len(grid[goal[1]])):
            result = {'success': False, 'reason': 'Coordinates do not align with the live grid; stop rather than guessing', 'position': list(start), 'target': list(goal), 'grid_dimensions': [w, h]}
        else:
            from collections import deque
            q = deque([start])
            prev = {start: None}
            while q and goal not in prev:
                x, y = q.popleft()
                for nx, ny in ((x, y-1), (x+1, y), (x, y+1), (x-1, y)):
                    nxt = (nx, ny)
                    if nxt not in prev and (nxt == goal or walkable(nx, ny)):
                        prev[nxt] = (x, y)
                        q.append(nxt)
            if goal not in prev:
                result = {'success': False, 'reason': 'No route found on the current grid; inspect map and replan', 'position': list(start), 'target': list(goal), 'location': gs.get('location')}
            else:
                cur = goal
                while prev[cur] != start:
                    cur = prev[cur]
                dx, dy = cur[0] - start[0], cur[1] - start[1]
                button = 'UP' if dy == -1 else 'RIGHT' if dx == 1 else 'DOWN' if dy == 1 else 'LEFT'
                tools['press_buttons'](buttons=[button], reasoning='Take one live-grid BFS step and verify the actual position before replanning.')
                after = tools['get_game_state']()
                newpos = after.get('player_position')
                expected = list(cur)
                if after.get('location') != gs.get('location') or not isinstance(newpos, (list, tuple)) or tuple(map(int, newpos[:2])) != cur:
                    result = {'success': False, 'reason': 'Planned step did not reach its expected tile; re-read the map and replan', 'planned_step': expected, 'position': newpos, 'location': after.get('location'), 'target': list(goal)}
                else:
                    result = {'success': True, 'reason': 'One verified step completed; call again to replan', 'planned_step': expected, 'button': button, 'position': newpos, 'location': after.get('location'), 'target': list(goal)}
