"""Route 3 safe live-grid BFS step

Navigate a short waypoint on the current live map using BFS through ordinary open floor, avoiding NPCs and ledge tiles. Replans from fresh position each move and stops on failure.

effectiveness: medium
"""
import collections

tx, ty = args.get('x',0), args.get('y',0)
max_moves = args.get('max_moves',30)
walk = set('.~DI')
made=0
for _ in range(max_moves):
    d=tools['get_map_data']()
    p=d.get('player',{})
    sx,sy=p.get('x'),p.get('y')
    grid=d.get('grid',[])
    if sx is None or sy is None: break
    if (sx,sy)==(tx,ty): break
    q=collections.deque([((sx,sy),[])])
    seen={(sx,sy)}; path=None
    while q:
        (x,y),steps=q.popleft()
        if (x,y)==(tx,ty): path=steps; break
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nx,ny=x+dx,y+dy
            if (nx,ny) in seen or ny<0 or ny>=len(grid) or nx<0 or nx>=len(grid[ny]): continue
            if grid[ny][nx] not in walk: continue
            seen.add((nx,ny)); q.append(((nx,ny),steps+[b]))
    if not path: break
    btn=path[0]
    before=(sx,sy)
    tools['press_buttons'](buttons=[btn],reasoning=f'Route3 BFS toward ({tx},{ty}) via live walkable map')
    made+=1
    nd=tools['get_map_data'](); np=nd.get('player',{})
    if (np.get('x'),np.get('y'))==before: break
result={'target':(tx,ty),'moves':made,'final':tools['get_map_data']().get('player',{})}
