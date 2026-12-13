"""Live component BFS navigator

Navigate to a reachable same-map coordinate using fresh grid BFS; stops on map transition, unexpected movement, or unreachable target. Args x, y, max_moves.

effectiveness: medium
"""
import collections
x,y=args.get('x',0),args.get('y',0)
max_moves=args.get('max_moves',100)
moves=0
reason='limit'
for _ in range(max_moves):
    d=tools['get_map_data']()
    loc=d.get('location')
    p=d.get('player',{})
    px,py=p.get('x'),p.get('y')
    if px is None or py is None:
        reason='missing position'; break
    if (px,py)==(x,y):
        reason='arrived'; break
    grid=d.get('grid',[])
    h=len(grid)
    q=collections.deque([(px,py)])
    prev={(px,py):None}
    first={}
    while q and (x,y) not in prev:
        cx,cy=q.popleft()
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nx,ny=cx+dx,cy+dy
            if 0<=ny<h and 0<=nx<len(grid[ny]) and grid[ny][nx] in '.~DI' and (nx,ny) not in prev:
                prev[(nx,ny)]=(cx,cy)
                first[(nx,ny)]=b if (cx,cy)==(px,py) else first[(cx,cy)]
                q.append((nx,ny))
    if (x,y) not in prev:
        reason='no path'; break
    btn=first[(x,y)]
    tools['press_buttons'](buttons=[btn],reasoning=f'ANALYZE: {loc} at ({px},{py}); live BFS toward ({x},{y}). PLAN: Move {btn} one safe step along computed path and verify.')
    moves+=1
    nd=tools['get_map_data']()
    np=nd.get('player',{})
    if nd.get('location')!=loc:
        reason='map changed'; break
    if (np.get('x'),np.get('y'))==(px,py):
        reason='movement blocked or encounter'; break
result={'target':(x,y),'moves':moves,'stop_reason':reason,'location':tools['get_map_data().get('location') if False else None}
