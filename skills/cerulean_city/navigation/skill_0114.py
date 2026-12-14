"""Cerulean live BFS gym waypoint

Runnable live-map BFS movement toward local Cerulean Gym warp at (30,19), replanning and confirming actual position after every tile. Supply x,y; stop at map transition or blockage.

effectiveness: medium
"""
target_x, target_y = args.get('x', 30), args.get('y', 19)
max_moves = args.get('max_moves', 60)
moves = 0
status = 'move_limit'
observed = None
for _ in range(max_moves):
    data = tools['get_map_data']()
    pos = data.get('player', {})
    px, py = pos.get('x'), pos.get('y')
    observed = (px, py)
    if (px, py) == (target_x, target_y):
        status = 'arrived'; break
    grid = data.get('grid', [])
    h, w = len(grid), len(grid[0]) if grid else 0
    dirs = [(0,-1,'UP'), (0,1,'DOWN'), (-1,0,'LEFT'), (1,0,'RIGHT')]
    q = [(px, py)]; prev = {(px, py): None}
    found = False
    for cx, cy in q:
        if (cx, cy) == (target_x, target_y):
            found = True; break
        for dx,dy,btn in dirs:
            nx,ny = cx+dx, cy+dy
            if 0 <= ny < h and 0 <= nx < w and (nx,ny) not in prev and grid[ny][nx] in '.~DI':
                prev[(nx,ny)] = ((cx,cy),btn); q.append((nx,ny))
    if not found:
        status = 'no_path'; break
    cur = (target_x,target_y)
    while prev[cur][0] != (px,py): cur = prev[cur][0]
    nxt, btn = cur, prev[cur][1]
    tools['press_buttons'](buttons=[btn], reasoning=f'Live BFS toward Cerulean gym warp; from {(px,py)} step to {nxt}')
    moves += 1
    fresh = tools['get_map_data']()
    fp = fresh.get('player', {})
    observed = (fp.get('x'), fp.get('y'))
    if fresh.get('location') != data.get('location'):
        status = 'map_transition'; break
    if observed == (px,py):
        status = 'blocked'; break
    if observed == (target_x,target_y):
        status = 'arrived'; break
result = {'status':status, 'moves':moves, 'observed_position':observed, 'target':(target_x,target_y)}
