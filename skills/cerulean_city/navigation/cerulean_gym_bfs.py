"""Cerulean Gym live-grid BFS to Misty

Executable live-map BFS navigation inside Cerulean Gym to an adjacent approach tile by Misty; treats NPCs/water as blocked, checks every move, stops on transition or failure.

effectiveness: high
"""
target=(args.get('x',5),args.get('y',2))
limit=args.get('max_steps',30)
walk=set('.~DI')
startloc=None
moves=0
status='limit'; reason='step limit'
for step in range(limit):
 d=tools['get_map_data'](); p=d.get('player',{}); x,y=p.get('x'),p.get('y'); loc=d.get('location')
 if startloc is None: startloc=loc
 if (x,y)==target:
  status='arrived';reason='target reached';break
 grid=d.get('grid',[]); h=len(grid); w=len(grid[0]) if h else 0
 if not (isinstance(x,int) and isinstance(y,int) and 0<=y<h and 0<=x<w):
  status='error';reason='invalid live player/map data';break
 from collections import deque
 q=deque([(x,y)]); prev={(x,y):None}
 while q:
  cur=q.popleft()
  if cur==target: break
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   n=(cur[0]+dx,cur[1]+dy)
   if 0<=n[1]<h and 0<=n[0]<w and n not in prev and grid[n[1]][n[0]] in walk:
    prev[n]=(cur,b);q.append(n)
 if target not in prev:
  status='unreachable';reason='target not reachable on current grid';break
 node=target
 while prev[node][0]!=(x,y): node=prev[node][0]
 btn=prev[node][1]
 tools['press_buttons'](buttons=[btn],reasoning=f'Gym live-grid BFS toward {target}; checking each move.')
 moves+=1
 nd=tools['get_map_data'](); np=nd.get('player',{})
 if nd.get('location')!=loc:
  status='transition';reason='map changed';break
 if (np.get('x'),np.get('y'))==(x,y):
  status='blocked';reason=f'{btn} did not move';break
else:
 d=tools['get_map_data']();p=d.get('player',{});x,y=p.get('x'),p.get('y')
result={'status':status,'reason':reason,'moves':moves,'target':target,'location':tools['get_game_state']().get('location'),'position':(x,y)}
