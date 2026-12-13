"""Route 3 edge BFS

Navigate using current map BFS through walkable terrain toward target coordinate, one move at a time; stops on transition, battle, or stuck.

effectiveness: medium
"""
from collections import deque

tx,ty=int(args.get('x',0)),int(args.get('y',0)); limit=int(args.get('max_moves',100)); moves=0
for _ in range(limit):
 d=tools['get_map_data'](); px,py=d['player']['x'],d['player']['y']; loc=d.get('location'); g=d['grid']; h=len(g); w=len(g[0])
 if (px,py)==(tx,ty): break
 q=deque([(px,py)]); prev={(px,py):None}; dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
 while q and (tx,ty) not in prev:
  x,y=q.popleft()
  for dx,dy,b in dirs:
   nx,ny=x+dx,y+dy
   if 0<=nx<w and 0<=ny<h and (nx,ny) not in prev and g[ny][nx] in '.~DI': prev[(nx,ny)]=(x,y,b); q.append((nx,ny))
 if (tx,ty) not in prev: break
 cur=(tx,ty)
 while prev[cur] and prev[cur][:2]!=(px,py): cur=prev[cur][:2]
 btn=prev[cur][2]; tools['press_buttons'](buttons=[btn],reasoning=f'BFS waypoint ({tx},{ty}) on {loc}')
 moves+=1; nd=tools['get_map_data']()
 if nd.get('location')!=loc or nd['player']['x']==px and nd['player']['y']==py: break
result={'moves':moves,'target':(tx,ty),'final':(nd['player']['x'],nd['player']['y']),'location':nd.get('location')}
