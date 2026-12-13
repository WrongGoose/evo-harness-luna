"""Live grid navigator (custom)

Use current map_data and recompute obstacle-aware BFS each step to a coordinate, stopping on transition or failed movement. Arguments x,y,max_moves.

effectiveness: medium
"""
import collections

tx,ty=args.get('x',0),args.get('y',0)
max_moves=args.get('max_moves',30)
trace=[]
for _ in range(max_moves):
    data=tools['get_map_data']()
    p=data.get('player',{})
    start=(p.get('x'),p.get('y'))
    if start==(tx,ty): break
    grid=data.get('grid',[])
    if not grid or not (0<=ty<len(grid) and 0<=tx<len(grid[ty])): break
    q=collections.deque([start]); prev={start:None}
    dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q and (tx,ty) not in prev:
        x,y=q.popleft()
        for dx,dy,b in dirs:
            nx,ny=x+dx,y+dy
            if 0<=ny<len(grid) and 0<=nx<len(grid[ny]) and (nx,ny) not in prev and grid[ny][nx] in '.~DI':
                prev[(nx,ny)]=((x,y),b);q.append((nx,ny))
    if (tx,ty) not in prev: break
    cur=(tx,ty)
    while prev[cur][0]!=start: cur=prev[cur][0]
    btn=prev[cur][1]
    before=start
    tools['press_buttons'](buttons=[btn],reasoning=f'Live-map BFS from {before} toward ({tx},{ty}); next step {btn}.')
    nd=tools['get_map_data']()
    np=nd.get('player',{})
    after=(np.get('x'),np.get('y'))
    trace.append((before,btn,after,nd.get('location')))
    if after==before or nd.get('location')!=data.get('location'): break
result={'target':(tx,ty),'trace':trace,'endpoint':trace[-1][2] if trace else start,'arrived':(trace[-1][2]==(tx,ty) if trace else start==(tx,ty))}
