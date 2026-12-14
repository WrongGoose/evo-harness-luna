"""Strict Live Grid One-Step Navigator

Computes a BFS path on the current map using only visibly walkable tiles and treating NPCs as blocked; takes target x,y and performs exactly one movement. Use for fresh local map navigation, then verify position.

effectiveness: medium
"""
m=tools['get_map_data']()
grid=m.get('grid',[])
p=m.get('player')
target=(int(args['x']),int(args['y']))
if isinstance(p,dict): start=(int(p['x']),int(p['y']))
else: start=(int(p[0]),int(p[1]))
h=len(grid); w=max((len(r) for r in grid),default=0)
if not grid or not (0<=target[1]<h and 0<=target[0]<len(grid[target[1]])):
 result={'success':False,'reason':'missing grid or target outside grid','target':target}
else:
 from collections import deque
 q=deque([start]); prev={start:None}; dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
 while q:
  x,y=q.popleft()
  if (x,y)==target: break
  for dx,dy,b in dirs:
   nx,ny=x+dx,y+dy
   if not(0<=ny<h and 0<=nx<len(grid[ny])): continue
   if grid[ny][nx] not in '.~DI': continue
   if (nx,ny) not in prev: prev[(nx,ny)]=((x,y),b);q.append((nx,ny))
 if target not in prev:
  result={'success':False,'reason':'no path through visible walkable tiles','start':start,'target':target}
 elif target==start:
  result={'success':True,'arrived':True,'position':start,'target':target}
 else:
  cur=target
  while prev[cur][0] != start: cur=prev[cur][0]
  button=prev[cur][1]
  tools['press_buttons'](buttons=[button],reasoning=f'ANALYZE: Overworld at {start}; objective-relevant target {target} remains fixed. Strict live-grid BFS found a path through walkable tiles, with NPCs excluded. PLAN: Take one step {button} toward the target; verify actual position and map afterward.')
  s=tools['get_game_state']()
  result={'success':True,'button':button,'start':start,'target':target,'position':s.get('player_position'),'location':s.get('location'),'reason':'one BFS step performed; verify fresh state'}
