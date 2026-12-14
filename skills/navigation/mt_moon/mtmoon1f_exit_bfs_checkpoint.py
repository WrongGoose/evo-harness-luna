"""MtMoon1F Live BFS to Route4 Exit

Recompute shortest path over the live walkable grid to the southern MtMoon1F return warp, execute at most 8 steps, and stop on transition or obstruction. Use only from MtMoon1f when leaving for Route4 is needed to resume the Cerulean route.

effectiveness: medium
"""
data=tools['get_map_data']()
state=tools['get_game_state']()
loc=data.get('location') or state.get('location')
targets={(14,35),(15,35)}
walk={'.','~','D','I'}
moves=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
steps=0; logs=[]; status=''
for _ in range(8):
    data=tools['get_map_data'](); state=tools['get_game_state']()
    loc=data.get('location') or state.get('location')
    if loc!='MtMoon1f': status='transitioned:'+str(loc); break
    p=data.get('player', state.get('player_position',{})); start=(p.get('x'),p.get('y'))
    grid=data.get('grid',[])
    if start in targets:
        tools['press_buttons'](buttons=['DOWN'],reasoning='At southern Route4 return warp; step DOWN once to trigger the known transition.')
        steps+=1; status='triggered_exit'; break
    q=[start]; prev={start:None}; via={}
    found=None
    for u in q:
        if u in targets: found=u; break
        for dx,dy,b in moves:
            v=(u[0]+dx,u[1]+dy)
            if v in prev or v[1]<0 or v[1]>=len(grid) or v[0]<0 or v[0]>=len(grid[v[1]]): continue
            if grid[v[1]][v[0]] not in walk: continue
            prev[v]=u; via[v]=b; q.append(v)
    if found is None: status='no_path_from:'+str(start); break
    v=found
    while prev[v]!=start: v=prev[v]
    btn=via[v]
    before=start
    tools['press_buttons'](buttons=[btn],reasoning=f'Live BFS MtMoon1f to south exit; from {before}, one shortest-path step {btn} toward {found}.')
    steps+=1
    after=tools['get_game_state'](); apos=after.get('player_position',{})
    actual=(apos.get('x'),apos.get('y'))
    logs.append((before,btn,actual,after.get('location')))
    if actual==before:
        status='no_displacement'; break
    if after.get('location')!='MtMoon1f': status='transitioned:'+str(after.get('location')); break
result={'steps':steps,'log':logs,'status':status or 'checkpoint','final':tools['get_game_state']().get('player_position')}
