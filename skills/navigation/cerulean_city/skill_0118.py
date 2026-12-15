"""Cerulean Live-Grid BFS Navigator

Executable obstacle-aware navigator using fresh map data each step. Supply target x/y; walk around blocked tiles and stop on no progress, map change, or arrival.

effectiveness: medium
"""
target=(args.get('x'),args.get('y'))
max_steps=args.get('max_steps',40)
walkable=set(args.get('walkable_chars',['.','~','D','I']))
blocked=set(args.get('blocked_chars',['#','N','W','t','!','?','O','G']))
steps=0
failure=None
for _ in range(max_steps):
    data=tools['get_map_data']()
    p=data.get('player',{})
    px,py=p.get('x'),p.get('y')
    loc=data.get('location')
    if (px,py)==target:
        break
    grid=data.get('grid',[])
    h=len(grid); w=len(grid[0]) if h else 0
    from collections import deque
    q=deque([(px,py)])
    prev={(px,py):None}
    dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q and target not in prev:
        x,y=q.popleft()
        for dx,dy,b in dirs:
            nx,ny=x+dx,y+dy
            if not (0<=ny<h and 0<=nx<len(grid[ny])): continue
            ch=grid[ny][nx]
            if ch not in walkable or (nx,ny) in prev: continue
            prev[(nx,ny)]=(x,y,b); q.append((nx,ny))
    if target not in prev:
        failure='no path in live grid'; break
    node=target
    while prev[node] and prev[node][:2]!=(px,py): node=prev[node][:2]
    first=prev[node]
    btn=first[2]
    old=(px,py)
    tools['press_buttons'](buttons=[btn],reasoning=f'ANALYZE: Cerulean City live-grid route from {old} to {target}. PLAN: Move one BFS step {btn}; verify position.')
    steps+=1
    nd=tools['get_map_data']()
    np=nd.get('player',{})
    if nd.get('location')!=loc:
        if (np.get('x'),np.get('y'))==target: break
        failure='map changed'; break
    if (np.get('x'),np.get('y'))==old:
        failure=f'move {btn} blocked'; break
result={'target':target,'final_position':(np.get('x'),np.get('y')) if 'np' in locals() else None,'steps':steps,'arrived':(np.get('x'),np.get('y'))==target if 'np' in locals() else False,'failure':failure}
