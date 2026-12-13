"""Mt Moon local BFS navigator

Obstacle-aware same-map navigation using live map data; use to reach a walkable waypoint on Mt Moon, then test warps separately.

effectiveness: medium
"""
tx, ty = args.get('x',0), args.get('y',0)
limit = args.get('max_moves',80)
steps=0
stop='limit'
for _ in range(limit):
    d=tools['get_map_data'](); p=d.get('player',{}); start=(p.get('x'),p.get('y'))
    grid=d.get('grid',[]); h=len(grid); w=len(grid[0]) if h else 0
    if start==(tx,ty): stop='arrived'; break
    if not grid or not (0<=ty<h and 0<=tx<w): stop='invalid target'; break
    q=[start]; prev={start:None};
    for cur in q:
        if cur==(tx,ty): break
        x,y=cur
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nx,ny=x+dx,y+dy
            if 0<=ny<h and 0<=nx<w and (nx,ny) not in prev and grid[ny][nx] in '.~DI':
                prev[(nx,ny)]=(cur,b); q.append((nx,ny))
    if (tx,ty) not in prev: stop='no path'; break
    cur=(tx,ty); path=[]
    while cur!=start:
        par,b=prev[cur]; path.append(b); cur=par
    path.reverse()
    if not path: stop='no progress'; break
    tools['press_buttons'](buttons=[path[0]],reasoning=f'Mt Moon BFS: one verified-grid step toward ({tx},{ty}) from {start}.')
    steps+=1
    ns=tools['get_game_state']()
    if ns.get('location') != d.get('location'): stop='map transition'; break
    if 'battle' in str(ns.get('state_text','')).lower(): stop='possible battle'; break
result={'steps':steps,'stop':stop,'target':(tx,ty),'final':tools['get_game_state'].get('player_position') if False else None}
