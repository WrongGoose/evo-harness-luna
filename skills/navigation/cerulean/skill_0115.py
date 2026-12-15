"""Cerulean live-grid BFS to waypoint

Executable navigation from current position to target coordinate on Cerulean City. Recomputes BFS from fresh map data after each single move; stops on blocked movement, map transition, or target.

effectiveness: medium
"""
target=(args.get('x'),args.get('y'))
max_steps=args.get('max_steps',40)
walk=set('.~DI')
startloc=None
moves=0
status='stopped'
reason='limit'
for _ in range(max_steps):
    d=tools['get_map_data']()
    p=d.get('player',{})
    x,y=p.get('x'),p.get('y')
    startloc=d.get('location')
    if (x,y)==target:
        status='arrived'; reason='target reached'; break
    grid=d.get('grid',[])
    h=len(grid); w=len(grid[0]) if h else 0
    if not (isinstance(x,int) and isinstance(y,int) and h and 0<=y<h and 0<=x<w):
        reason='invalid map/player data'; break
    from collections import deque
    q=deque([(x,y)])
    prev={(x,y):None}
    while q:
        cx,cy=q.popleft()
        if (cx,cy)==target: break
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nx,ny=cx+dx,cy+dy
            if 0<=ny<h and 0<=nx<w and (nx,ny) not in prev and grid[ny][nx] in walk:
                prev[(nx,ny)]=((cx,cy),b); q.append((nx,ny))
    if target not in prev:
        reason='target unreachable on live grid'; break
    node=target
    while prev[node][0]!=(x,y): node=prev[node][0]
    btn=prev[node][1]
    tools['press_buttons'](buttons=[btn],reasoning=f'Live-grid BFS step toward {target}; rechecking position next.')
    moves+=1
    nd=tools['get_map_data']()
    np=nd.get('player',{})
    if nd.get('location')!=startloc:
        status='transition'; reason='map changed'; break
    if (np.get('x'),np.get('y'))==(x,y):
        reason='movement did not change position'; break
else:
    reason='max step limit'
result={'status':status,'reason':reason,'moves':moves,'target':target,'final':tools['get_game_state']().get('player_position'),'location':tools['get_game_state']().get('location')}
