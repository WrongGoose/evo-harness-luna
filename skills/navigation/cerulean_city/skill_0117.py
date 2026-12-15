"""Cerulean live-grid BFS navigator

Runnable obstacle-aware BFS using fresh get_map_data and step validation; navigate current map to coordinate args x,y. Recomputes route after every move and stops on failure/transition.

effectiveness: high
"""
from collections import deque
tx,ty=args.get('x'),args.get('y')
limit=args.get('max_steps',80)
moves=0; status='limit'
for _ in range(limit):
 d=tools['get_map_data'](); p=d.get('player',{}); x,y=p.get('x'),p.get('y'); loc=d.get('location')
 if (x,y)==(tx,ty): status='arrived'; break
 grid=d.get('grid',[]); h=len(grid); w=len(grid[0]) if h else 0
 q=deque([(x,y)]); prev={(x,y):None}
 while q:
  cx,cy=q.popleft()
  if (cx,cy)==(tx,ty): break
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   nx,ny=cx+dx,cy+dy
   if 0<=ny<h and 0<=nx<w and (nx,ny) not in prev and grid[ny][nx] in '.~DI':
    prev[(nx,ny)]=((cx,cy),b); q.append((nx,ny))
 if (tx,ty) not in prev: status='unreachable'; break
 node=(tx,ty)
 while prev[node][0]!=(x,y): node=prev[node][0]
 btn=prev[node][1]
 tools['press_buttons'](buttons=[btn],reasoning=f'BFS navigation move toward ({tx},{ty}) with live route check.')
 moves+=1
 nd=tools['get_map_data'](); np=nd.get('player',{})
 if nd.get('location')!=loc: status='transition'; break
 if (np.get('x'),np.get('y'))==(x,y): status='blocked'; break
else: status='limit'
d=tools['get_map_data'](); p=d.get('player',{})
result={'status':status,'moves':moves,'position':(p.get('x'),p.get('y')),'location':d.get('location'),'target':(tx,ty)}
