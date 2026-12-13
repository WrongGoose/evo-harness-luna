"""Live grid BFS waypoint navigator

Uses current get_map_data grid to BFS to a target coordinate, taking/recomputing one step at a time, including entering doors and warps. Args x,y,max_moves.

effectiveness: high
"""
tx, ty = args.get('x', 0), args.get('y', 0)
max_moves = args.get('max_moves', 80)
walk = set('.~DI')
moves = 0
stuck = 0
last = None
for i in range(max_moves):
    d = tools['get_map_data']()
    p = d.get('player', {})
    start = (p.get('x'), p.get('y'))
    if start == (tx, ty): break
    if start == last: stuck += 1
    else: stuck = 0
    if stuck >= 2: break
    last = start
    grid = d.get('grid', [])
    h, w = len(grid), len(grid[0]) if grid else 0
    if not grid or not (0 <= tx < w and 0 <= ty < h): break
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
    if (tx,ty) not in prev: break
    cur = (tx,ty)
    path = []
    while cur != start:
        par,b = prev[cur]
        path.append(b)
        cur = par
    path.reverse()
    if not path: break
    tools['press_buttons'](buttons=[path[0]], reasoning=f'ANALYZE: Mt. Moon overworld at {start}; live-grid BFS route to waypoint ({tx},{ty}) has {len(path)} steps. PLAN: Take first step {path[0]} and recompute from fresh state; expected progress toward the candidate floor warp, not story completion.')
    moves += 1
result = {'target':(tx,ty), 'moves':moves, 'position':start, 'reached':start==(tx,ty), 'stuck':stuck}
