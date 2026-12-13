"""Mt Moon fresh BFS navigator

Navigate on Mt Moon's current live map grid to a walkable waypoint using BFS, recomputing after each tile and stopping on missing map data, battle, or no route.

effectiveness: medium
"""
tx, ty = args.get('x', 0), args.get('y', 0)
max_moves = args.get('max_moves', 60)
walk = set('.~DI')
moves = 0
reason = 'max_moves'
for _ in range(max_moves):
    d = tools['get_map_data']()
    p = d.get('player', {})
    start = (p.get('x'), p.get('y'))
    grid = d.get('grid', [])
    h, w = len(grid), len(grid[0]) if grid else 0
    if start == (tx, ty):
        reason = 'target reached'
        break
    if not grid or start[0] is None or not (0 <= tx < w and 0 <= ty < h):
        reason = 'missing grid or invalid target'
        break
    q = [start]
    prev = {start: None}
    for cur in q:
        if cur == (tx, ty): break
        x, y = cur
        for dx, dy, b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nx, ny = x+dx, y+dy
            if 0 <= nx < w and 0 <= ny < h and (nx,ny) not in prev and grid[ny][nx] in walk:
                prev[(nx,ny)] = (cur,b)
                q.append((nx,ny))
    if (tx,ty) not in prev:
        reason = 'no path'
        break
    cur = (tx,ty)
    path = []
    while cur != start:
        par,b = prev[cur]
        path.append(b)
        cur = par
    if not path:
        reason = 'empty path'
        break
    btn = path[-1]
    tools['press_buttons'](buttons=[btn], reasoning=f'ANALYZE: Mt Moon current position {start}; live-grid BFS route to ({tx},{ty}) is {len(path)} tiles. PLAN: Move one tile {btn}, then recompute from fresh map data.')
    moves += 1
else:
    reason = 'max_moves reached'
final = tools['get_map_data']()
fp = final.get('player', {})
result = {'target': (tx,ty), 'moves': moves, 'final_position': (fp.get('x'),fp.get('y')), 'reached': (fp.get('x'),fp.get('y')) == (tx,ty), 'stop_reason': reason}
