"""Live-map BFS navigator to waypoint

Navigate on the current map to a reachable coordinate using get_map_data and BFS, walking one step at a time and replanning from fresh state. Use x,y args; stops on destination coordinate, map transition, or lack of progress.

effectiveness: medium
"""
target=(int(args.get('x',0)),int(args.get('y',0)))
max_moves=int(args.get('max_moves',40))
walkable=set('.~DI')
moves=0
last=None
stuck=0
for _ in range(max_moves):
    state=tools['get_game_state']()
    data=tools['get_map_data']()
    pos=data.get('player',{})
    p=(pos.get('x'),pos.get('y'))
    if p==target:
        break
    grid=data.get('grid',[])
    if not grid or p[0] is None:
        break
    h=len(grid); w=len(grid[0]) if h else 0
    q=[p]; prev={p:None}; via={}
    for cur in q:
        if cur==target: break
        x,y=cur
        for dx,dy,btn in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            n=(x+dx,y+dy)
            if n in prev or not (0<=n[0]<w and 0<=n[1]<h): continue
            if grid[n[1]][n[0]] not in walkable: continue
            prev[n]=cur; via[n]=btn; q.append(n)
    if target not in prev: break
    step=target
    while prev[step]!=p: step=prev[step]
    btn=via[step]
    oldloc=state.get('location')
    tools['press_buttons'](buttons=[btn],reasoning=f'Live BFS from {p} toward {target}; next verified walkable step {step}.')
    moves+=1
    ns=tools['get_game_state']()
    ndata=tools['get_map_data']()
    np=ndata.get('player',{})
    newp=(np.get('x'),np.get('y'))
    if ns.get('location')!=oldloc: break
    if newp==p:
        stuck+=1
        if stuck>=2: break
    else: stuck=0
result={'target':target,'moves':moves,'position':newp if 'newp' in locals() else p,'location':ns.get('location') if 'ns' in locals() else state.get('location'),'reached':newp==target if 'newp' in locals() else p==target}
