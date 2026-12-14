"""Cerulean Live BFS Navigator

Navigate to a local coordinate using fresh live map grid, treating . ~ D I as walkable; stop at target or after 30 moves and return progress. Use for objective-relevant Cerulean paths.

effectiveness: medium
"""
target=(args.get('x'),args.get('y'))
max_moves=args.get('max_moves',30)
walk={'.','~','D','I'}
log=[]
for _ in range(max_moves):
    d=tools['get_map_data'](); p=d['player']; grid=d['grid']; x,y=p['x'],p['y']
    if (x,y)==target: break
    h=len(grid); w=max(map(len,grid))
    from collections import deque
    q=deque([(x,y)]); prev={(x,y):None}; step={}
    dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q and target not in prev:
        cx,cy=q.popleft()
        for dx,dy,b in dirs:
            nx,ny=cx+dx,cy+dy
            if 0<=ny<h and 0<=nx<len(grid[ny]) and grid[ny][nx] in walk and (nx,ny) not in prev:
                prev[(nx,ny)]=(cx,cy); step[(nx,ny)]=b; q.append((nx,ny))
    if target not in prev: break
    node=target
    while prev[node]!=(x,y): node=prev[node]
    btn=step[node]
    tools['press_buttons'](buttons=[btn],reasoning=f'Live BFS toward Cerulean target {target}; next local step {btn}.')
    nd=tools['get_map_data'](); np=nd['player']; log.append((btn,(np['x'],np['y'])))
    if (np['x'],np['y'])==(x,y): break
result={'target':target,'final':(np['x'],np['y']),'steps':log,'arrived':(np['x'],np['y'])==target}
