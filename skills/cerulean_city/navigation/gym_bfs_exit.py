"""Cerulean Gym Live BFS Exit Navigator

Obstacle-aware live-grid BFS recomputed each step to navigate to a coordinate in CeruleanGym; treats NPCs/water/walls as blocked and stops on map change or failure.

effectiveness: medium
"""
target_x, target_y = int(args.get('x', 5)), int(args.get('y', 13))
max_steps = int(args.get('max_steps', 40))
walkable = set('.~DI')
results=[]
for step in range(max_steps):
    data=tools['get_map_data']()
    loc=data.get('location')
    p=data.get('player', {})
    px,py=p.get('x'),p.get('y')
    if px is None or py is None:
        break
    if loc != 'CeruleanGym':
        break
    if (px,py)==(target_x,target_y):
        break
    grid=data.get('grid', [])
    h=len(grid); w=max((len(r) for r in grid), default=0)
    from collections import deque
    q=deque([(px,py)])
    prev={(px,py):None}
    dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q and (target_x,target_y) not in prev:
        x,y=q.popleft()
        for dx,dy,b in dirs:
            nx,ny=x+dx,y+dy
            if 0<=ny<h and 0<=nx<len(grid[ny]) and (nx,ny) not in prev and grid[ny][nx] in walkable:
                prev[(nx,ny)]=((x,y),b); q.append((nx,ny))
    if (target_x,target_y) not in prev:
        break
    node=(target_x,target_y)
    while prev[node] and prev[node][0]!=(px,py):
        node=prev[node][0]
    if not prev[node]:
        break
    btn=prev[node][1]
    tools['press_buttons'](buttons=[btn],reasoning=f'ANALYZE: In CeruleanGym at ({px},{py}), targeting exit approach ({target_x},{target_y}) using fresh BFS. PLAN: Take first path step {btn}; verify movement or stop if blocked.')
    after=tools['get_map_data']()
    ap=after.get('player',{})
    if after.get('location')!=loc or ap.get('x')==px and ap.get('y')==py:
        results.append({'step':step,'moved':False,'location':after.get('location'),'position':ap})
        break
    results.append({'step':step,'button':btn,'position':(ap.get('x'),ap.get('y'))})
result={'target':(target_x,target_y),'steps':results,'final':tools['get_game_state().get('player_position',{}) if False else None}
