"""Pewter live-grid BFS waypoint

Navigate on current map using fresh get_map_data BFS; args x,y,max_moves. Replans after each tile, reports actual final position and stops on no movement or location transition.

effectiveness: medium
"""
tx,ty=args.get('x',0),args.get('y',0); limit=args.get('max_moves',80); moves=0; result={}
for _ in range(limit):
 d=tools['get_map_data'](); p=d.get('player',{}); start=(p.get('x'),p.get('y')); loc=d.get('location')
 if start==(tx,ty): result={'arrived':True,'position':start,'location':loc,'moves':moves}; break
 g=d.get('grid',[]); h=len(g); w=len(g[0]) if h else 0
 if not g or not (0<=tx<w and 0<=ty<h): result={'arrived':False,'reason':'target outside grid','position':start,'location':loc,'moves':moves}; break
 q=[start]; prev={start:None}; step={}
 for cur in q:
  if cur==(tx,ty): break
  x,y=cur
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   nx,ny=x+dx,y+dy
   if 0<=nx<w and 0<=ny<h and (nx,ny) not in prev and g[ny][nx] in '.~DI': prev[(nx,ny)]=cur; step[(nx,ny)]=b; q.append((nx,ny))
 if (tx,ty) not in prev: result={'arrived':False,'reason':'no path on current grid','position':start,'target_tile':g[ty][tx],'location':loc,'moves':moves}; break
 cur=(tx,ty)
 while prev[cur]!=start: cur=prev[cur]
 b=step[cur]; tools['press_buttons'](buttons=[b],reasoning=f'Pewter BFS toward ({tx},{ty}) from {start}: {b}'); moves+=1
 a=tools['get_map_data'](); ap=a.get('player',{}); pos=(ap.get('x'),ap.get('y'))
 if a.get('location')!=loc or pos==start: result={'arrived':False,'reason':'transition or no movement','position':pos,'location':a.get('location'),'moves':moves}; break
else:
 a=tools['get_map_data'](); p=a.get('player',{}); pos=(p.get('x'),p.get('y')); result={'arrived':pos==(tx,ty),'position':pos,'location':a.get('location'),'moves':moves}
