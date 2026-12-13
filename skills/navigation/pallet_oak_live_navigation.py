"""Pallet live-grid BFS navigation

Navigate current Pallet Town grid to a reachable floor waypoint using fresh BFS replanning. Args x,y.

effectiveness: medium
"""
tx,ty=args.get('x',0),args.get('y',0)
for i in range(args.get('max_moves',60)):
 d=tools['get_map_data'](); p=d.get('player',{}); start=(p.get('x'),p.get('y'))
 if start==(tx,ty): result={'success':True,'position':start,'moves':i}; break
 g=d.get('grid',[]); h=len(g); w=len(g[0]) if h else 0
 if not (0<=tx<w and 0<=ty<h): result={'success':False,'reason':'target outside map','position':start}; break
 q=[start]; prev={start:None}; step={}
 for cur in q:
  if cur==(tx,ty): break
  x,y=cur
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   nxt=(x+dx,y+dy)
   if 0<=nxt[0]<w and 0<=nxt[1]<h and nxt not in prev and g[nxt[1]][nxt[0]] in '.~DI': prev[nxt]=cur; step[nxt]=b; q.append(nxt)
 if (tx,ty) not in prev: result={'success':False,'reason':'no path','position':start,'target':(tx,ty)}; break
 cur=(tx,ty)
 while prev[cur]!=start: cur=prev[cur]
 b=step[cur]; tools['press_buttons'](buttons=[b],reasoning=f'Navigate live Pallet map toward ({tx},{ty}) from {start}')
 after=tools['get_map_data'](); ap=after.get('player',{}); pos=(ap.get('x'),ap.get('y'))
 if pos==start: result={'success':False,'reason':'movement did not advance','position':pos,'target':(tx,ty),'moves':i+1}; break
else:
 d=tools['get_map_data'](); p=d.get('player',{}); result={'success':(p.get('x'),p.get('y'))==(tx,ty),'position':(p.get('x'),p.get('y')),'target':(tx,ty),'moves':args.get('max_moves',60)}
