"""Mt Moon live-map BFS navigator

Navigate Mt Moon with current map grid BFS, taking first step of the computed path and recomputing fresh state each step. Target x,y; stops if unreachable, stuck, or target reached.

effectiveness: medium
"""
tx, ty = args.get('x', 0), args.get('y', 0)
max_moves = args.get('max_moves', 80)
walk = set('.~DI')
last = None
stuck = 0
moves = 0
for i in range(max_moves):
    d = tools['get_map_data']()
    p = d.get('player', {})
    start = (p.get('x'), p.get('y'))
    if start == (tx, ty): break
    if last == start: stuck += 1
    else: stuck = 0
    if stuck >= 2: break
    last = start
    grid = d.get('grid', [])
    h, w = len(grid), len(grid[0]) if grid else 0
    if not grid or not (0 <= tx < w and 0 <= ty < h): break
    q = [start]; prev = {start: None}
    for cur in q:
        if cur == (tx,ty): break
        x,y = cur
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nx,ny=x+dx,y+dy
            if 0 <= nx < w and 0 <= ny < h and (nx,ny) not in prev and grid[ny][nx] in walk:
                prev[(nx,ny)] = (cur,b); q.append((nx,ny))
    if (tx,ty) not in prev: break
    cur=(tx,ty); path=[]
    while cur != start:
        par,b=prev[cur]; path.append(b); cur=par
    path.reverse()
    if not path: break
    btn=path[0]
    tools['press_buttons'](buttons=[btn], reasoning=f'ANALYZE: MtMoon1f at {start}; BFS route to ({tx},{ty}) has {len(path)} steps. PLAN: Take first step {btn}, then recheck map.')
    moves += 1
result={'target':(tx,ty),'moves':moves,'final_position':start,'reached':start==(tx,ty),'stuck':stuck}
