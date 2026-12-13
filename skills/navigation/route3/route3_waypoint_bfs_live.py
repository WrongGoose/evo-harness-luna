"""Route 3 live-grid waypoint BFS

Use fresh map data and BFS over ordinary walkable tiles to reach a nearby Route 3 waypoint; avoids NPCs/walls and stops when unreachable or stuck.

effectiveness: medium
"""
from collections import deque

tx,ty=int(args.get('x',0)),int(args.get('y',0))
max_moves=int(args.get('max_moves',50)); moves=0
last=None; stuck=0
for _ in range(max_moves):
    d=tools['get_map_data'](); px,py=d['player']['x'],d['player']['y']; grid=d['grid']
    if (px,py)==(tx,ty): break
    h=len(grid); w=len(grid[0])
    if not(0<=tx<w and 0<=ty<h): break
    q=deque([(px,py)]); prev={(px,py):None}; dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q and (tx,ty) not in prev:
        x,y=q.popleft()
        for dx,dy,b in dirs:
            nx,ny=x+dx,y+dy
            if 0<=nx<w and 0<=ny<h and (nx,ny) not in prev and grid[ny][nx] in '.~DI':
                prev[(nx,ny)]=(x,y,b); q.append((nx,ny))
    if (tx,ty) not in prev: break
    cur=(tx,ty)
    while prev[cur] and prev[cur][:2]!=(px,py): cur=prev[cur][:2]
    btn=prev[cur][2]
    tools['press_buttons'](buttons=[btn],reasoning=f'Route 3 BFS one step toward waypoint {(tx,ty)}')
    nd=tools['get_map_data'](); np=(nd['player']['x'],nd['player']['y'])
    moves+=1
    if np==(px,py):
        stuck+=1
        if stuck>=2: break
    else: stuck=0
    if nd.get('location') != d.get('location'): break
    if nd.get('state_text','').find('BATTLE')>=0: break
    if last==np: break
    last=np
nd=tools['get_map_data'](); result={'moves':moves,'target':(tx,ty),'final':(nd['player']['x'],nd['player']['y']),'location':nd.get('location')}
