"""Live map BFS waypoint navigator custom

Use current map grid and BFS to walk one tile at a time toward reachable coordinate; rechecks position each move. Arguments x,y,max_moves.

effectiveness: medium
"""
tx,ty=args.get('x',0),args.get('y',0)
limit=args.get('max_moves',40)
moves=0
for _ in range(limit):
 d=tools['get_map_data'](); p=d.get('player',{}); start=(p.get('x'),p.get('y'))
 if start==(tx,ty):
  result={'success':True,'position':start,'moves':moves}; break
 g=d.get('grid',[]); h=len(g); w=len(g[0]) if h else 0
 if not g or not(0<=tx<w and 0<=ty<h):
  result={'success':False,'reason':'target outside map','position':start}; break
 q=[start]; prev={start:None}; via={}
 for cur in q:
  if cur==(tx,ty): break
  x,y=cur
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   nx,ny=x+dx,y+dy
   if 0<=nx<w and 0<=ny<h and (nx,ny) not in prev and g[ny][nx] in '.~DI':
    prev[(nx,ny)]=cur; via[(nx,ny)]=b; q.append((nx,ny))
 if (tx,ty) not in prev:
  result={'success':False,'reason':'no path','position':start,'target':(tx,ty)}; break
 cur=(tx,ty)
 while prev[cur]!=start: cur=prev[cur]
 b=via[cur]
 tools['press_buttons'](buttons=[b],reasoning=f'BFS step toward gym exit waypoint {tx},{ty} from {start}')
 moves+=1
 after=tools['get_map_data'](); ap=after.get('player',{}); pos=(ap.get('x'),ap.get('y'))
 if pos==start:
  result={'success':False,'reason':'no movement/interrupted','position':pos,'target':(tx,ty),'moves':moves}; break
else:
 d=tools['get_map_data'](); p=d.get('player',{}); pos=(p.get('x'),p.get('y'))
 result={'success':pos==(tx,ty),'position':pos,'target':(tx,ty),'moves':moves}
