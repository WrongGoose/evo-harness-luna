"""Fresh-map BFS waypoint navigator

Computes an obstacle-aware path on the current map from live map data and executes up to three first steps toward a local coordinate, stopping if movement fails or a map changes. Use only with reachable same-map waypoints.

effectiveness: medium
"""
target=(args.get('x'),args.get('y'))
max_steps=min(args.get('max_steps',3),3)
walk={'.','~','D','I'}
log=[]
for _ in range(max_steps):
    data=tools['get_map_data']()
    start=data.get('player',{})
    grid=data.get('grid',[])
    loc=data.get('location')
    if start.get('x')==target[0] and start.get('y')==target[1]: break
    h=len(grid); w=max((len(r) for r in grid),default=0)
    from collections import deque
    q=deque([(start.get('x'),start.get('y'))]); prev={(start.get('x'),start.get('y')):None}
    dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q:
        p=q.popleft()
        if p==target: break
        for dx,dy,b in dirs:
            n=(p[0]+dx,p[1]+dy)
            if n in prev or n[1]<0 or n[1]>=h or n[0]<0 or n[0]>=len(grid[n[1]]): continue
            if grid[n[1]][n[0]] in walk:
                prev[n]= (p,b); q.append(n)
    if target not in prev:
        log.append({'status':'no_path','start':(start.get('x'),start.get('y')),'target':target,'location':loc}); break
    path=[]; cur=target
    while prev[cur] is not None:
        parent,b=prev[cur]; path.append(b); cur=parent
    path.reverse()
    if not path:
        log.append({'status':'arrived','target':target}); break
    b=path[0]
    before=(start.get('x'),start.get('y'))
    tools['press_buttons'](buttons=[b],reasoning=f'BFS waypoint: step toward local target {target} from {before}; computed path length {len(path)} on {loc}.')
    after=tools['get_game_state']()
    p=after.get('player_position',{})
    landed=(p.get('x'),p.get('y'))
    log.append({'button':b,'before':before,'after':landed,'path_remaining':len(path)-1})
    if after.get('location')!=loc or landed==before: break
result={'target':target,'steps':log}
