"""Fresh live-grid BFS navigator

Navigate to a target coordinate using current map_data and replanning one tile each step. Args x,y,max_moves.

effectiveness: medium
"""
from collections import deque

tx,ty=args.get('x',0),args.get('y',0); limit=args.get('max_moves',40); trace=[]
for _ in range(limit):
 d=tools['get_map_data'](); p=d.get('player',{}); start=(p.get('x'),p.get('y')); grid=d.get('grid',[])
 if start==(tx,ty): break
 if not grid or ty<0 or ty>=len(grid) or tx<0 or tx>=len(grid[ty]):
  break
 q=deque([start]); prev={start:None}; first={}; walk=set('.~DI')
 while q and (tx,ty) not in prev:
  x,y=q.popleft()
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   n=(x+dx,y+dy)
   if 0<=n[1]<len(grid) and 0<=n[0]<len(grid[n[1]]) and n not in prev and grid[n[1]][n[0]] in walk:
    prev[n]=((x,y),b); q.append(n)
 if (tx,ty) not in prev: break
 cur=(tx,ty)
 while prev[cur][0]!=start: cur=prev[cur][0]
 b=prev[cur][1]
 tools['press_buttons'](buttons=[b],reasoning=f'Fresh BFS from {start} toward ({tx},{ty}), next {b}.')
 nd=tools['get_map_data'](); np=nd.get('player',{}); after=(np.get('x'),np.get('y'))
 trace.append((start,b,after,nd.get('location')))
 if after==start or nd.get('location')!=d.get('location'): break
final=tools['get_map_data'](); p=final.get('player',{})
result={'target':(tx,ty),'position':(p.get('x'),p.get('y')),'location':final.get('location'),'trace':trace,'arrived':(p.get('x'),p.get('y'))==(tx,ty)}
