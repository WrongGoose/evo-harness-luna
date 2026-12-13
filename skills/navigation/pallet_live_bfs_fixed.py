"""Pallet Town live-grid BFS

Navigate to a walkable coordinate using live map data and BFS; replan after each step. Arguments x,y,max_moves.

effectiveness: high
"""
tx,ty=args.get('x',0),args.get('y',0)
limit=args.get('max_moves',50)
moves=0
for _ in range(limit):
 d=tools['get_map_data'](); p=d.get('player',{}); start=(p.get('x'),p.get('y'))
 if start==(tx,ty): break
 grid=d.get('grid',[]); h=len(grid); w=len(grid[0]) if h else 0
 if not (0<=tx<w and 0<=ty<h):
  result={'success':False,'reason':'target outside map','position':start}; break
 q=[start]; prev={start:None}; step={}
 for cur in q:
  if cur==(tx,ty): break
  x,y=cur
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   n=(x+dx,y+dy)
   if 0<=n[0]<w and 0<=n[1]<h and n not in prev and grid[n[1]][n[0]] in '.~DI':
    prev[n]=cur; step[n]=b; q.append(n)
 if (tx,ty) not in prev:
  result={'success':False,'reason':'no path','position':start,'target':(tx,ty)}; break
 cur=(tx,ty)
 while prev[cur]!=start: cur=prev[cur]
 btn=step[cur]
 tools['press_buttons'](buttons=[btn],reasoning=f'Live BFS step toward ({tx},{ty}) from {start}')
 moves+=1
 after=tools['get_map_data']().get('player',{}); now=(after.get('x'),after.get('y'))
 if now==start:
  result={'success':False,'reason':'movement did not advance','position':now,'target':(tx,ty),'moves':moves}; break
else:
 p=tools['get_map_data']().get('player',{}); now=(p.get('x'),p.get('y'))
 result={'success':now==(tx,ty),'position':now,'target':(tx,ty),'moves':moves}
if 'result' not in locals():
 p=tools['get_map_data']().get('player',{}); now=(p.get('x'),p.get('y'))
 result={'success':now==(tx,ty),'position':now,'target':(tx,ty),'moves':moves}
