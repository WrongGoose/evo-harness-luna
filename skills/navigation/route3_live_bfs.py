"""Route 3 live-grid waypoint BFS

Navigate to a verified walkable coordinate on current map using fresh map data and BFS; safe bounded steps.

effectiveness: medium
"""
from collections import deque

tx,ty=int(args.get('x',0)),int(args.get('y',0))
max_moves=int(args.get('max_moves',80))
moves=0
for i in range(max_moves):
    d=tools['get_map_data'](); px,py=d['player']['x'],d['player']['y']; grid=d['grid']; h=len(grid); w=len(grid[0])
    if (px,py)==(tx,ty): break
    if not (0<=tx<w and 0<=ty<h): break
    q=deque([(px,py)]); prev={(px,py):None}; dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q and (tx,ty) not in prev:
        x,y=q.popleft()
        for dx,dy,b in dirs:
            nx,ny=x+dx,y+dy
            if 0<=nx<w and 0<=ny<h and (nx,ny) not in prev and grid[ny][nx] in '.~DI': prev[(nx,ny)]=(x,y,b); q.append((nx,ny))
    if (tx,ty) not in prev: break
    cur=(tx,ty)
    while prev[cur] and prev[cur][:2]!=(px,py): cur=prev[cur][:2]
    b=prev[cur][2]
    tools['press_buttons'](buttons=[b],reasoning=f'Route3 BFS step from {(px,py)} toward {(tx,ty)}')
    moves+=1
result={'moves':moves,'target':(tx,ty),'final':(px,py),'location':d.get('location')}
