"""Live map BFS waypoint navigation

Pathfind on current get_map_data grid to reachable walkable waypoint using BFS, moving one tile per fresh replan. Arguments x,y,max_moves. Treat . ~ D I as walkable; return actual result.

effectiveness: medium
"""
tx,ty=args.get('x',0),args.get('y',0)
limit=args.get('max_moves',50)
moves=0
last=None
for _ in range(limit):
 d=tools['get_map_data'](); p=d.get('player',{}); start=(p.get('x'),p.get('y'))
 if start==(tx,ty): break
 g=d.get('grid',[]); h=len(g); w=len(g[0]) if h else 0
 if not (0<=tx<w and 0<=ty<h):
  result={'success':False,'reason':'target outside map','position':start}; break
 q=[start]; prev={start:None}; step={}
 for cur in q:
  if cur==(tx,ty): break
  x,y=cur
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   nx,ny=x+dx,y+dy
   if 0<=nx<w and 0<=ny<h and (nx,ny) not in prev and g[ny][nx] in '.~DI':
    prev[(nx,ny)]=cur; step[(nx,ny)]=b; q.append((nx,ny))
 if (tx,ty) not in prev:
  result={'success':False,'reason':'no path on current grid','position':start,'target':(tx,ty),'target_tile':g[ty][tx]}; break
 cur=(tx,ty)
 while prev[cur]!=start: cur=prev[cur]
 b=step[cur]
 tools['press_buttons'](buttons=[b],reasoning=f'BFS waypoint ({tx},{ty}) from {start}: {b}')
 moves+=1
 after=tools['get_map_data'](); ap=after.get('player',{}); pos=(ap.get('x'),ap.get('y'))
 if pos==start:
  result={'success':False,'reason':'movement did not advance','position':pos,'target':(tx,ty),'moves':moves}; break
else:
 d=tools['get_map_data'](); p=d.get('player',{}); pos=(p.get('x'),p.get('y'))
 result={'success':pos==(tx,ty),'position':pos,'target':(tx,ty),'moves':moves}
if 'result' not in locals():
 d=tools['get_map_data'](); p=d.get('player',{}); pos=(p.get('x'),p.get('y'))
 result={'success':pos==(tx,ty),'position':pos,'target':(tx,ty),'moves':moves}
