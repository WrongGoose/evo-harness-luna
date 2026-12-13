"""Mt Moon B1F waypoint navigator v2

Fresh map-data BFS navigation for Mt Moon B1F; target a walkable coordinate, recomputes route each tile and stops on battle/stuck.

effectiveness: medium
"""
tx, ty = args.get('x', 0), args.get('y', 0)
max_moves = args.get('max_moves', 50)
walk = set('.~DI')
moves = 0
last = None
stuck = 0
for _ in range(max_moves):
    d = tools['get_map_data']()
    p = d.get('player', {})
    start = (p.get('x'), p.get('y'))
    if start == (tx, ty): break
    if start == last: stuck += 1
    else: stuck = 0
    if stuck >= 2: break
    last = start
    grid = d.get('grid', [])
    h = len(grid); w = len(grid[0]) if h else 0
    if not (0 <= tx < w and 0 <= ty < h) or grid[ty][tx] not in walk: break
    q = [start]; prev = {start: None}
    for cur in q:
        if cur == (tx, ty): break
        x,y = cur
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            n=(x+dx,y+dy)
            if 0<=n[0]<w and 0<=n[1]<h and n not in prev and grid[n[1]][n[0]] in walk:
                prev[n]=(cur,b); q.append(n)
    if (tx,ty) not in prev: break
    cur=(tx,ty); path=[]
    while cur != start:
        par,b=prev[cur]; path.append(b); cur=par
    path.reverse()
    if not path: break
    tools['press_buttons'](buttons=[path[0]], reasoning=f'ANALYZE: Fresh Mt Moon map position {start}, target walkable waypoint ({tx},{ty}); BFS found {len(path)} steps. PLAN: Take one step {path[0]}, recompute next action from updated live map; stop/inspect if battle or transition interrupts.')
    moves += 1
    s=tools['get_game_state']()
    if 'Game State: battle' in s.get('state_text','').lower(): break
result={'target':(tx,ty),'moves':moves,'final':tools['get_game_state']().get('player_position',{})}
