"""Fresh-grid BFS to Route4 waypoint

Executable local BFS navigator using live map data; pass x,y target, moves at most 40 single steps and replans after every step. Use only to reach walkable Route4 tile waypoints, not cross a warp automatically.

effectiveness: medium
"""
tx,ty=args.get('x'),args.get('y')
max_moves=args.get('max_moves',40)
walk=set('.~DI')
moves=[]
for i in range(max_moves):
    m=tools['get_map_data'](); p=m['player']; g=m['grid']; start=(p['x'],p['y'])
    if start==(tx,ty): break
    from collections import deque
    q=deque([start]); prev={start:None}; dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q and (tx,ty) not in prev:
        x,y=q.popleft()
        for dx,dy,b in dirs:
            n=(x+dx,y+dy)
            if n not in prev and 0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]]) and g[n[1]][n[0]] in walk:
                prev[n]=((x,y),b); q.append(n)
    if (tx,ty) not in prev: break
    cur=(tx,ty); route=[]
    while cur!=start:
        par,b=prev[cur]; route.append((cur,b)); cur=par
    dest,btn=route[-1]
    tools['press_buttons'](buttons=[btn],reasoning=f'Fresh BFS route4 step toward ({tx},{ty}); expected next {dest}')
    st=tools['get_game_state'](); pos=st.get('player_position',{})
    actual=(pos.get('x'),pos.get('y'))
    moves.append({'button':btn,'expected':dest,'actual':actual,'location':st.get('location')})
    if actual!=dest: break
m=tools['get_map_data'](); p=m['player']
result={'target':(tx,ty),'final':(p['x'],p['y']),'arrived':(p['x'],p['y'])==(tx,ty),'moves':moves}
