"""Route3 live BFS waypoint navigator

Fresh-grid BFS navigator for Route3; navigate to a reachable coordinate while dynamically replanning each tile and stop if blocked, mode changes, or map transition occurs.

effectiveness: medium
"""
from collections import deque
x_goal,y_goal=int(args.get('x',0)),int(args.get('y',0)); limit=int(args.get('max_moves',120)); moves=0
for _ in range(limit):
 d=tools['get_map_data'](); p=d['player']; loc=d['location']; grid=d['grid']; start=(p['x'],p['y'])
 if start==(x_goal,y_goal): break
 if not (0<=y_goal<len(grid) and 0<=x_goal<len(grid[y_goal])): break
 q=deque([start]); prev={start:None}; dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
 while q and (x_goal,y_goal) not in prev:
  x,y=q.popleft()
  for dx,dy,b in dirs:
   nx,ny=x+dx,y+dy
   if 0<=ny<len(grid) and 0<=nx<len(grid[ny]) and (nx,ny) not in prev and grid[ny][nx] in '.~DI': prev[(nx,ny)]=((x,y),b); q.append((nx,ny))
 if (x_goal,y_goal) not in prev: break
 cur=(x_goal,y_goal)
 while prev[cur][0] != start: cur=prev[cur][0]
 btn=prev[cur][1]
 tools['press_buttons'](buttons=[btn],reasoning=f'Fresh Route3 BFS toward {(x_goal,y_goal)}')
 moves+=1
 nd=tools['get_map_data'](); np=(nd['player']['x'],nd['player']['y'])
 if nd.get('location')!=loc or np==start: break
result={'target':(x_goal,y_goal),'moves':moves,'final':tools['get_game_state']().get('player_position'),'location':tools['get_map_data']().get('location')}
