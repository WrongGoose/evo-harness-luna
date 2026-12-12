"""BFS navigation

Navigate toward an on-map coordinate using live grid data. Validates inputs, avoids known blocked tiles and map objects, replans after each verified step, and stops rather than looping if the state or movement is unclear.

effectiveness: low
"""
state = tools['get_game_state']()
map_data = tools['get_map_data']()
rows = map_data.get('grid') or []
target_x, target_y = args.get('x'), args.get('y')
pos = map_data.get('player') or state.get('player_position')
if isinstance(pos, dict):
    start = (pos.get('x'), pos.get('y'))
elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
    start = (pos[0], pos[1])
else:
    start = None
if not rows or start is None or target_x is None or target_y is None:
    result = {'success': False, 'reason': 'Missing grid, player position, or target coordinates'}
else:
    grid = [list(row) if isinstance(row, str) else list(row) for row in rows]
    height = len(grid)
    width = min((len(row) for row in grid), default=0)
    blocked_tokens = {'', ' ', '#', 'X', 'x', '█', 'W', 'WALL', 'BLOCKED', '~', '^', 'v', '<', '>', 'LEDGE'}
    objects = map_data.get('objects') or []
    occupied = set()
    for obj in objects:
        if isinstance(obj, dict):
            q = obj.get('position') or obj
            if isinstance(q, dict) and q.get('x') is not None and q.get('y') is not None:
                occupied.add((q['x'], q['y']))
            elif isinstance(q, (list, tuple)) and len(q) >= 2:
                occupied.add((q[0], q[1]))
    def _tile_open(cx, cy):
        if not (0 <= cy < height and 0 <= cx < len(grid[cy])):
            return False
        if (cx, cy) in occupied and (cx, cy) != start:
            return False
        v = grid[cy][cx]
        if isinstance(v, str):
            token = v.strip()
            if token.upper() in blocked_tokens or any(k in token.lower() for k in ('wall', 'blocked', 'ledge')):
                return False
        return True
    route = None
    sx, sy = start
    if (sx, sy) == (target_x, target_y):
        route = []
    elif 0 <= sy < height and 0 <= sx < len(grid[sy]) and 0 <= target_y < height and 0 <= target_x < len(grid[target_y]):
        from collections import deque
        queue = deque([(sx, sy)])
        previous = {(sx, sy): None}
        moves = [(0, -1, 'UP'), (1, 0, 'RIGHT'), (0, 1, 'DOWN'), (-1, 0, 'LEFT')]
        while queue and (target_x, target_y) not in previous:
            cx, cy = queue.popleft()
            for dx, dy, button in moves:
                nxt = (cx + dx, cy + dy)
                if nxt not in previous and _tile_open(*nxt):
                    previous[nxt] = ((cx, cy), button)
                    queue.append(nxt)
        if (target_x, target_y) in previous:
            route = []
            cur = (target_x, target_y)
            while previous[cur] is not None:
                parent, button = previous[cur]
                route.append(button)
                cur = parent
            route.reverse()
    if route is None:
        result = {'success': False, 'reason': 'No route found in validated grid', 'start': start, 'target': (target_x, target_y)}
    else:
        completed = []
        stopped = None
        for button in route[:args.get('max_steps', 40)]:
            before = tools['get_game_state']()
            tools['press_buttons'](buttons=[button], reasoning='Follow one BFS step and verify the live state before continuing.')
            after = tools['get_game_state']()
            bp, ap = before.get('player_position'), after.get('player_position')
            if isinstance(bp, dict): bp = (bp.get('x'), bp.get('y'))
            elif isinstance(bp, (list, tuple)): bp = tuple(bp[:2])
            if isinstance(ap, dict): ap = (ap.get('x'), ap.get('y'))
            elif isinstance(ap, (list, tuple)): ap = tuple(ap[:2])
            if bp == ap:
                stopped = 'Position unchanged; possible obstruction, encounter, or transition'
                break
            completed.append(button)
            if after.get('location') != before.get('location'):
                stopped = 'Map transition detected'
                break
        final_state = tools['get_game_state']()
        result = {'success': stopped is None and len(completed) == len(route), 'completed_steps': len(completed), 'planned_steps': len(route), 'stopped': stopped, 'final_state': final_state}
