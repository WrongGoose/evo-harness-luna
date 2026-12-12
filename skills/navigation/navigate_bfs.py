"""BFS navigation

BFS navigation successfully reached multiple reachable lab tiles and the lab exit. A no-route result can be correct for blocked or occupied destinations; target a reachable adjacent tile when the desired tile is occupied, and do not retry an unchanged failed route without new map evidence.

effectiveness: high
"""
m = tools['get_map_data']()
s = tools['get_game_state']()
grid = m.get('grid') or []
p = m.get('player')
if p is None:
    p = s.get('player_position')
if isinstance(p, dict):
    sx, sy = p.get('x'), p.get('y')
else:
    sx, sy = p[0], p[1]
tx, ty = int(args['x']), int(args['y'])
if not grid or sx is None or sy is None:
    result = {'success': False, 'reason': 'Missing grid or player coordinates'}
elif not (0 <= ty < len(grid) and 0 <= tx < len(grid[ty])):
    result = {'success': False, 'reason': 'Target is outside the map grid'}
else:
    blocked = set('#X~^TtWw|I')
    objects = m.get('objects') or []
    object_tiles = set()
    for obj in objects:
        if isinstance(obj, dict):
            pos = obj.get('position') or obj.get('coordinates')
            if pos is None and 'x' in obj and 'y' in obj:
                pos = [obj['x'], obj['y']]
            if isinstance(pos, dict):
                ox, oy = pos.get('x'), pos.get('y')
                if ox is not None and oy is not None:
                    object_tiles.add((int(ox), int(oy)))
            elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
                object_tiles.add((int(pos[0]), int(pos[1])))
    def_walkable = None
    start = (int(sx), int(sy))
    target = (tx, ty)
    queue = collections.deque([start])
    parent = {start: None}
    while queue and target not in parent:
        x, y = queue.popleft()
        for nx, ny, button in [(x,y-1,'UP'),(x+1,y,'RIGHT'),(x,y+1,'DOWN'),(x-1,y,'LEFT')]:
            if (nx,ny) in parent or ny < 0 or ny >= len(grid) or nx < 0 or nx >= len(grid[ny]):
                continue
            cell = grid[ny][nx]
            if cell in blocked or (nx,ny) in object_tiles:
                continue
            parent[(nx,ny)] = ((x,y), button)
            queue.append((nx,ny))
    if target not in parent:
        result = {'success': False, 'reason': 'No route found', 'position': [sx,sy]}
    else:
        steps = []
        cur = target
        while cur != start:
            prev, button = parent[cur]
            steps.append((cur, button))
            cur = prev
        steps.reverse()
        failed = None
        for (nx,ny), button in steps:
            tools['press_buttons'](buttons=[button], reasoning='Follow the computed route one tile at a time and verify movement.')
            s = tools['get_game_state']()
            p = s.get('player_position')
            if isinstance(p, dict):
                cx, cy = p.get('x'), p.get('y')
            else:
                cx, cy = p[0], p[1]
            if (int(cx),int(cy)) != (nx,ny):
                failed = 'Movement did not reach the expected tile'
                break
        result = {'success': failed is None, 'position': [int(cx),int(cy)] if steps else [sx,sy], 'reason': failed or 'Reached target', 'target': [tx,ty]}
