"""Live-Grid BFS Navigator

Executable navigation skill: recomputes a shortest path through current grid and performs one checked step at a time toward target x,y. Stops upon arrival, map change, or failed movement.

effectiveness: high
"""
target=(int(args.get('x',0)),int(args.get('y',0)))
max_steps=int(args.get('max_steps',40))
blocked=set(args.get('blocked_chars','#WN Gt'))
startloc=None
moves=0
for _ in range(max_steps):
    st=tools['get_game_state'](); md=tools['get_map_data']()
    loc=md.get('location')
    if startloc is None: startloc=loc
    if loc != startloc: break
    p=md.get('player',{})
    pos=(p.get('x'),p.get('y'))
    if pos==target: break
    grid=md.get('grid',[])
    h=len(grid); w=len(grid[0]) if h else 0
    q=[pos]; prev={pos:None}; dirs=[(0,-1,'UP'),(1,0,'RIGHT'),(0,1,'DOWN'),(-1,0,'LEFT')]
    for cur in q:
        if cur==target: break
        for dx,dy,b in dirs:
            nx,ny=cur[0]+dx,cur[1]+dy
            if 0<=ny<h and 0<=nx<w and (nx,ny) not in prev and grid[ny][nx] not in blocked:
                prev[(nx,ny)]=(cur,b); q.append((nx,ny))
    if target not in prev: break
    node=target
    while prev[node][0] != pos: node=prev[node][0]
    btn=prev[node][1]
    tools['press_buttons'](buttons=[btn],reasoning=f'BFS checked step toward {target} from {pos}')
    moves+=1
    after=tools['get_map_data']()
    ap=after.get('player',{})
    if (ap.get('x'),ap.get('y')) == pos: break
final=tools['get_game_state']()
result={'target':target,'location':final.get('location'),'position':final.get('player_position'),'moves':moves,'arrived':final.get('player_position',{}).get('x')==target[0] and final.get('player_position',{}).get('y')==target[1]}
