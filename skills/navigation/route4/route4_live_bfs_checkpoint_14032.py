"""Route 4 Live BFS Checkpoint Navigator

Uses the live map to BFS to a same-map waypoint and executes up to 8 single-tile moves, replanning each step. Use for a verified Route 4 corridor waypoint, not across map transitions.

effectiveness: medium
"""
target=(args.get('x',0),args.get('y',0))
max_moves=args.get('max_moves',8)
moved=0
last=None
for _ in range(max_moves):
    d=tools['get_map_data'](); p=d.get('player',{})
    start=(p.get('x'),p.get('y'))
    if start==target: break
    grid=d.get('grid',[]); h=len(grid); w=len(grid[0]) if h else 0
    q=[start]; prev={start:None}
    for cur in q:
        if cur==target: break
        x,y=cur
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nx,ny=x+dx,y+dy
            if 0<=ny<h and 0<=nx<w and (nx,ny) not in prev and grid[ny][nx] in '.~DI':
                prev[(nx,ny)]=cur; q.append((nx,ny))
    if target not in prev: break
    cur=target
    while prev[cur]!=start: cur=prev[cur]
    dx,dy=cur[0]-start[0],cur[1]-start[1]
    btn={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}[(dx,dy)]
    tools['press_buttons'](buttons=[btn],reasoning=f'Live BFS checkpoint step toward {target}; execute one planned adjacent move.')
    moved+=1
    s=tools['get_game_state'](); pos=s.get('player_position',{})
    now=(pos.get('x'),pos.get('y'))
    if now==last: break
    last=now
    if s.get('location')!=d.get('location'): break
result={'target':target,'moves':moved,'final':last}
