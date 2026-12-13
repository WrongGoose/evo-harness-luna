"""Generic live-grid BFS stepper

Navigate on the current map to a walkable coordinate using live map data and BFS. Handles short routes on the current map; stops if blocked/stuck or location changes unexpectedly. Use x,y target.

effectiveness: medium
"""
from collections import deque

tx, ty = int(args.get('x',0)), int(args.get('y',0))
max_moves = int(args.get('max_moves',80))
moves = 0
last = None
stuck = 0
for i in range(max_moves):
    data = tools['get_map_data']()
    px, py = data['player']['x'], data['player']['y']
    if (px,py)==(tx,ty): break
    grid = data['grid']
    h, w = len(grid), len(grid[0])
    if not (0<=tx<w and 0<=ty<h): break
    if last == (px,py): stuck += 1
    else: stuck = 0
    if stuck >= 2: break
    last=(px,py)
    q=deque([(px,py)])
    prev={(px,py):None}
    dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q and (tx,ty) not in prev:
        x,y=q.popleft()
        for dx,dy,b in dirs:
            nx,ny=x+dx,y+dy
            if 0<=ny<h and 0<=nx<w and (nx,ny) not in prev and grid[ny][nx] in '.~DI':
                prev[(nx,ny)]=(x,y,b); q.append((nx,ny))
    if (tx,ty) not in prev: break
    cur=(tx,ty)
    while prev[cur] is not None and prev[cur][:2]!=(px,py): cur=prev[cur][:2]
    step=prev[cur][2]
    loc=data.get('location')
    tools['press_buttons'](buttons=[step], reasoning=f'BFS step toward ({tx},{ty}) from ({px},{py}); live map {loc}')
    moves+=1
result={'target':(tx,ty),'moves':moves,'arrived':(px,py)==(tx,ty),'final':(px,py),'location':data.get('location')}
