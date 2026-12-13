"""Viridian Forest BFS navigator

Navigate current Viridian Forest map by recomputing a four-way BFS over map_data grid walkable cells to a reachable target coordinate. Stops on battle/map transition, failure to move, or maximum actions. Args: x, y, max_moves.

effectiveness: medium
"""
import collections

tx, ty = args.get('x', 1), args.get('y', 0)
max_moves = args.get('max_moves', 40)
moves = 0
history=[]
for _ in range(max_moves):
    state=tools['get_game_state']()
    pos=state.get('player_position',{})
    px,py=pos.get('x'),pos.get('y')
    if px==tx and py==ty:
        break
    text=state.get('state_text','')
    if 'Game State: overworld' not in text:
        break
    data=tools['get_map_data']()
    grid=data.get('grid',[])
    h=len(grid); w=max((len(r) for r in grid),default=0)
    if not (0<=py<h and 0<=px<len(grid[py])): break
    q=collections.deque([(px,py)])
    prev={(px,py):None}
    dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    found=False
    while q:
        x,y=q.popleft()
        if (x,y)==(tx,ty): found=True; break
        for dx,dy,b in dirs:
            nx,ny=x+dx,y+dy
            if not(0<=ny<h and 0<=nx<len(grid[ny])) or (nx,ny) in prev: continue
            ch=grid[ny][nx]
            if ch not in '.~DI': continue
            prev[(nx,ny)]=((x,y),b); q.append((nx,ny))
    if not found: break
    cur=(tx,ty)
    while prev[cur][0] != (px,py): cur=prev[cur][0]
    btn=prev[cur][1]
    before=(px,py)
    tools['press_buttons'](buttons=[btn],reasoning=f'ANALYZE: Viridian Forest BFS route from {before} to ({tx},{ty}) is computed from current grid. PLAN: Step {btn} to follow the connected corridor toward the selected exit; expected position changes by one tile unless interrupted.')
    moves+=1
    fresh=tools['get_game_state']()
    p2=fresh.get('player_position',{})
    after=(p2.get('x'),p2.get('y'))
    history.append((btn,before,after))
    if after==before: break
result={'moves':moves,'history':history,'target':(tx,ty),'final':(tools['get_game_state']().get('player_position',{}))}
