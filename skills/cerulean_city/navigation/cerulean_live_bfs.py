"""Cerulean City Live BFS to Local Waypoint

Executable live-map BFS navigator for a reachable local coordinate. Recomputes a shortest path around walls/NPCs, moves one tile at a time, and stops on arrival, map change, blocked movement, battle, or max steps.

effectiveness: medium
"""
target=(args.get('x',0),args.get('y',0))
max_steps=args.get('max_steps',30)
walkable=set('.~DI')
moves=0
reason='max_steps'
start_loc=None
for _ in range(max_steps):
    state=tools['get_game_state']()
    data=tools['get_map_data']()
    loc=data.get('location')
    if start_loc is None: start_loc=loc
    if loc != start_loc:
        reason='map_changed'; break
    p=data.get('player',{})
    start=(p.get('x'),p.get('y'))
    if start==target:
        reason='arrived'; break
    grid=data.get('grid',[])
    h=len(grid); w=max((len(r) for r in grid),default=0)
    q=[start]; prev={start:None}; via={}
    for cur in q:
        if cur==target: break
        x,y=cur
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nx,ny=x+dx,y+dy
            if not (0<=ny<h and 0<=nx<len(grid[ny])): continue
            nxt=(nx,ny)
            if nxt in prev: continue
            if grid[ny][nx] not in walkable: continue
            prev[nxt]=cur; via[nxt]=b; q.append(nxt)
    if target not in prev:
        reason='no_grid_path'; break
    cur=target
    while prev[cur] != start: cur=prev[cur]
    btn=via[cur]
    before=start
    tools['press_buttons'](buttons=[btn],reasoning=f'Live BFS step toward {target}: from {before} via {btn}')
    moves+=1
    fresh=tools['get_game_state']()
    newloc=fresh.get('location')
    newpos=fresh.get('player_position',{})
    if newloc != start_loc:
        reason='map_changed'; break
    if (newpos.get('x'),newpos.get('y'))==before:
        reason='movement_not_confirmed'; break
else:
    reason='max_steps'
final=tools['get_game_state']()
pos=final.get('player_position',{})
result={'target':target,'arrived':(pos.get('x'),pos.get('y'))==target,'observed_position':(pos.get('x'),pos.get('y')),'location':final.get('location'),'moves':moves,'reason':reason}
