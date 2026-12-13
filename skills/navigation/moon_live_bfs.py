"""Mt Moon live-grid BFS

Navigate current Mt Moon map to a reachable same-map coordinate with live-grid BFS; stops on map transition or unexpected state.

effectiveness: medium
"""
import collections
x,y=args.get('x',0),args.get('y',0)
max_steps=args.get('max_steps',100)
moved=0
reason='limit'
for i in range(max_steps):
    d=tools['get_map_data']()
    p=d.get('player',{})
    px,py=p.get('x'),p.get('y')
    if px==x and py==y:
        reason='arrived'; break
    g=d.get('grid',[])
    h=len(g); w=len(g[0]) if h else 0
    q=collections.deque([(px,py)])
    prev={(px,py):None}
    step={}
    for cx,cy in list(q):
        pass
    while q:
        cx,cy=q.popleft()
        if (cx,cy)==(x,y): break
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nx,ny=cx+dx,cy+dy
            if 0<=ny<h and 0<=nx<len(g[ny]) and g[ny][nx] in '.~DI' and (nx,ny) not in prev:
                prev[(nx,ny)]=(cx,cy); step[(nx,ny)]=b; q.append((nx,ny))
    if (x,y) not in prev:
        reason='no path'; break
    cur=(x,y)
    while prev[cur]!=(px,py):
        cur=prev[cur]
        if cur is None: break
    if cur not in step:
        reason='path error'; break
    btn=step[cur]
    beforeloc=d.get('location')
    tools['press_buttons'](buttons=[btn],reasoning=f'ANALYZE: Overworld, {beforeloc} at ({px},{py}); target ({x},{y}). PLAN: BFS next safe tile {btn}, then recheck live map.')
    moved+=1
    nd=tools['get_map_data']()
    if nd.get('location')!=beforeloc:
        reason='map changed'; break
result={'target':(x,y),'steps':moved,'stop_reason':reason,'final_position':tools['get_game_state']().get('player_position')}
