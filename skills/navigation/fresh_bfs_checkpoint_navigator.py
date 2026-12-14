"""Fresh-map BFS checkpoint navigator

Executes up to a small number of shortest-path local moves using the current live map and recalculates after each move. Use only for a concrete same-map waypoint; stops on transition, battle/dialog, no path, or stuck state.

effectiveness: medium
"""
data=tools['get_map_data'](); tx,ty=args.get('x'),args.get('y'); max_moves=args.get('max_moves',6); startloc=data.get('location'); moves=0; result={'start':data.get('player'),'target':(tx,ty),'location':startloc,'status':'running'}
from collections import deque
for _ in range(max_moves):
    d=tools['get_map_data'](); p=d.get('player',{}); px,py=p.get('x'),p.get('y'); loc=d.get('location'); result.update({'final':(px,py),'location':loc,'moves':moves})
    if loc!=startloc: result['status']='transition'; break
    if (px,py)==(tx,ty): result['status']='arrived'; break
    grid=d.get('grid',[]); h=len(grid); w=len(grid[0]) if h else 0
    q=deque([(px,py)]); prev={(px,py):None}; dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q:
        x,y=q.popleft()
        if (x,y)==(tx,ty): break
        for dx,dy,b in dirs:
            nx,ny=x+dx,y+dy
            if (nx,ny) in prev or ny<0 or ny>=h or nx<0 or nx>=len(grid[ny]): continue
            if grid[ny][nx] not in '.~DI': continue
            prev[(nx,ny)]=(x,y,b); q.append((nx,ny))
    if (tx,ty) not in prev: result['status']='no_path'; break
    cur=(tx,ty); path=[]
    while prev[cur] is not None:
        par=prev[cur]; path.append(par[2]); cur=par[:2]
    path.reverse()
    if not path: result['status']='arrived'; break
    b=path[0]
    tools['press_buttons'](buttons=[b],reasoning=f'BFS checkpoint toward local target ({tx},{ty}); move {moves+1}/{max_moves} via {b}.')
    moves+=1
    s=tools['get_game_state'](); text=s.get('state_text','')
    if 'Game State: overworld' not in text:
        result['status']='interrupt'; result['interrupt']=text[-500:]; break
result.update({'moves':moves,'final':tools['get_game_state']().get('player_position')}); result.setdefault('status','checkpoint')
