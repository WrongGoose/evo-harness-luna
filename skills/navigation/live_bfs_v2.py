"""Live-map BFS navigation v2

Navigate to an ordinary walkable tile on the current map with repeated fresh-grid BFS and one-tile actions; stops if map changes, movement fails, or target unreachable. Args x,y,max_moves.

effectiveness: medium
"""
tx,ty=args.get('x',0),args.get('y',0)
limit=args.get('max_moves',100)
moves=0
lastloc=None
result={'success':False}
for _ in range(limit):
 d=tools['get_map_data'](); p=d.get('player',{}); loc=d.get('location')
 start=(p.get('x'),p.get('y'))
 if lastloc is not None and loc!=lastloc:
  result={'success':False,'reason':'map changed','location':loc,'position':start,'moves':moves}; break
 lastloc=loc
 if start==(tx,ty):
  result={'success':True,'location':loc,'position':start,'target':(tx,ty),'moves':moves}; break
 g=d.get('grid',[]); h=len(g); w=len(g[0]) if h else 0
 if not(0<=tx<w and 0<=ty<h):
  result={'success':False,'reason':'target outside map','position':start,'location':loc}; break
 q=[start]; prev={start:None}; step={}
 for cur in q:
  if cur==(tx,ty): break
  x,y=cur
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   n=(x+dx,y+dy)
   if 0<=n[0]<w and 0<=n[1]<h and n not in prev and g[n[1]][n[0]] in '.~DI':
    prev[n]=cur; step[n]=b; q.append(n)
 if (tx,ty) not in prev:
  result={'success':False,'reason':'no path on fresh grid','position':start,'location':loc,'target':(tx,ty)}; break
 cur=(tx,ty)
 while prev[cur]!=start: cur=prev[cur]
 b=step[cur]
 tools['press_buttons'](buttons=[b],reasoning=f'Live BFS on {loc}: step toward ({tx},{ty}) from {start}')
 moves+=1
 after=tools['get_map_data'](); ap=after.get('player',{}); apos=(ap.get('x'),ap.get('y'))
 if after.get('location')!=loc:
  result={'success':False,'reason':'map changed','location':after.get('location'),'position':apos,'moves':moves}; break
 if apos==start:
  result={'success':False,'reason':'movement did not advance','position':apos,'location':loc,'moves':moves}; break
else:
 d=tools['get_map_data'](); p=d.get('player',{}); pos=(p.get('x'),p.get('y'))
 result={'success':pos==(tx,ty),'location':d.get('location'),'position':pos,'target':(tx,ty),'moves':moves,'reason':'move limit reached' if pos!=(tx,ty) else None}
