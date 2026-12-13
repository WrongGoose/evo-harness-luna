"""BFS navigation

Navigate to a walkable coordinate on the current map using BFS and live map data; use for movement of 3+ tiles.

effectiveness: medium
"""
target=(args.get('x'),args.get('y'))
max_moves=args.get('max_moves',40)
walk=set('.~DI')
for i in range(max_moves):
    d=tools['get_map_data'](); p=d['player']; grid=d['grid']; start=(p['x'],p['y'])
    if start==target: break
    h=len(grid); w=len(grid[0]) if h else 0
    q=[start]; prev={start:None}; step={}
    for cur in q:
        if cur==target: break
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nxt=(cur[0]+dx,cur[1]+dy)
            if 0<=nxt[0]<w and 0<=nxt[1]<h and grid[nxt[1]][nxt[0]] in walk and nxt not in prev:
                prev[nxt]=cur; step[nxt]=b; q.append(nxt)
    if target not in prev: break
    cur=target
    while prev[cur]!=start: cur=prev[cur]
    b=step[cur]
    tools['press_buttons'](buttons=[b],reasoning=f'BFS navigate from {start} toward {target}')
    now=tools['get_game_state']().get('player_position',{})
    if (now.get('x'),now.get('y'))==start: break
final=tools['get_game_state']().get('player_position',{})
result={'target':target,'final':final,'arrived':(final.get('x'),final.get('y'))==target}
