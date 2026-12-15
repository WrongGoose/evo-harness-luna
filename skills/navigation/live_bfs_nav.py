"""Live-grid BFS navigation

Executable obstacle-aware navigation to coordinate on current map; recomputes route and checks each move.

effectiveness: high
"""
from collections import deque
tx,ty=args.get('x'),args.get('y')
limit=args.get('max_steps',60)
moves=0; status='limit'
for i in range(limit):
 d=tools['get_map_data'](); p=d.get('player',{}); x,y=p.get('x'),p.get('y'); loc=d.get('location')
 if (x,y)==(tx,ty): status='arrived'; break
 grid=d.get('grid',[]); h=len(grid); w=len(grid[0]) if h else 0
 if not (isinstance(x,int) and isinstance(y,int) and 0<=y<h and 0<=x<w): status='bad_map'; break
 q=deque([(x,y)]); prev={(x,y):None}
 while q:
  c=q.popleft()
  if c==(tx,ty): break
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   n=(c[0]+dx,c[1]+dy)
   if 0<=n[1]<h and 0<=n[0]<w and n not in prev and grid[n[1]][n[0]] in '.~DI': prev[n]=(c,b);q.append(n)
 if (tx,ty) not in prev: status='unreachable'; break
 node=(tx,ty)
 while prev[node][0]!=(x,y): node=prev[node][0]
 b=prev[node][1]
 tools['press_buttons'](buttons=[b],reasoning=f'Live-grid BFS step toward ({tx},{ty}); verify move.')
 moves+=1
 nd=tools['get_map_data'](); np=nd.get('player',{})
 if nd.get('location')!=loc: status='transition'; break
 if (np.get('x'),np.get('y'))==(x,y): status='blocked'; break
else: status='limit'
d=tools['get_map_data'](); p=d.get('player',{})
result={'status':status,'moves':moves,'position':(p.get('x'),p.get('y')),'location':d.get('location'),'target':(tx,ty)}
