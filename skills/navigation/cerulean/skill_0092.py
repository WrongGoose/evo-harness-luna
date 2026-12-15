"""Cerulean live-grid BFS navigator

Executable obstacle-aware BFS on the current live map. Recomputes route after each single-tile move, stops at the target/map change or blocked movement.

effectiveness: high
"""
target=(args.get('x'),args.get('y'))
max_steps=args.get('max_steps',50)
walk=set('.~DI')
startloc=None
moves=0
reason='limit'
status='stopped'
for _ in range(max_steps):
 d=tools['get_map_data'](); p=d.get('player',{}); x,y=p.get('x'),p.get('y'); loc=d.get('location')
 if startloc is None: startloc=loc
 if (x,y)==target: status='arrived'; reason='target reached'; break
 grid=d.get('grid',[]); h=len(grid); w=len(grid[0]) if h else 0
 if not (isinstance(x,int) and isinstance(y,int) and 0<=y<h and 0<=x<w): reason='invalid map/player data'; break
 from collections import deque
 q=deque([(x,y)]); prev={(x,y):None}
 while q:
  cx,cy=q.popleft()
  if (cx,cy)==target: break
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   nx,ny=cx+dx,cy+dy
   if 0<=ny<h and 0<=nx<w and (nx,ny) not in prev and grid[ny][nx] in walk:
    prev[(nx,ny)]=((cx,cy),b); q.append((nx,ny))
 if target not in prev: reason='target unreachable on live grid'; break
 node=target
 while prev[node][0]!=(x,y): node=prev[node][0]
 btn=prev[node][1]
 tools['press_buttons'](buttons=[btn],reasoning=f'Live-grid BFS toward {target}; check movement next.')
 moves+=1
 nd=tools['get_map_data'](); np=nd.get('player',{})
 if nd.get('location')!=loc: status='transition'; reason='map changed'; break
 if (np.get('x'),np.get('y'))==(x,y): reason='movement did not change position'; break
else: reason='max step limit'
final=tools['get_game_state']()
result={'status':status,'reason':reason,'moves':moves,'target':target,'location':final.get('location'),'position':final.get('player_position')}
