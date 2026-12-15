"""Live-grid BFS navigator

Generic executable obstacle-aware navigation from current player position to a target on current map; recomputes after each move and stops on transition/stuck.

effectiveness: high
"""
target=(args.get('x'),args.get('y'))
limit=args.get('max_steps',40)
walk=set('.~DI')
for step in range(limit):
 d=tools['get_map_data'](); p=d.get('player',{}); x,y=p.get('x'),p.get('y'); loc=d.get('location')
 if (x,y)==target:
  result={'status':'arrived','location':loc,'position':(x,y),'moves':step}; break
 grid=d.get('grid',[]); h=len(grid); w=len(grid[0]) if h else 0
 from collections import deque
 q=deque([(x,y)]); prev={(x,y):None}
 while q:
  c=q.popleft()
  if c==target: break
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   n=(c[0]+dx,c[1]+dy)
   if 0<=n[1]<h and 0<=n[0]<w and n not in prev and grid[n[1]][n[0]] in walk:
    prev[n]=(c,b);q.append(n)
 if target not in prev:
  result={'status':'unreachable','location':loc,'position':(x,y),'moves':step};break
 node=target
 while prev[node][0]!=(x,y): node=prev[node][0]
 b=prev[node][1]
 tools['press_buttons'](buttons=[b],reasoning=f'Live-grid BFS step toward {target}; verify fresh position.')
 nd=tools['get_map_data'](); np=nd.get('player',{})
 if nd.get('location')!=loc:
  result={'status':'transition','location':nd.get('location'),'position':(np.get('x'),np.get('y')),'moves':step+1};break
 if (np.get('x'),np.get('y'))==(x,y):
  result={'status':'blocked','location':loc,'position':(x,y),'moves':step+1,'button':b};break
else:
 d=tools['get_map_data']();p=d.get('player',{});result={'status':'limit','location':d.get('location'),'position':(p.get('x'),p.get('y')),'moves':limit}
