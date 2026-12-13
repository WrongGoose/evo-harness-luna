"""Live BFS waypoint runner

Uses current map grid to BFS to target coordinates and executes route with fresh state checks; suitable for city navigation to entrances.

effectiveness: medium
"""
import collections
x,y=args.get('x',0),args.get('y',0)
max_moves=args.get('max_moves',100)
def walkable(c): return c not in '#NWtG'
moves=0
for _ in range(max_moves):
 d=tools['get_map_data'](); p=d.get('player',{}); px,py=p.get('x'),p.get('y')
 if px==x and py==y: break
 grid=d.get('grid',[])
 if not grid: break
 h=len(grid); w=max(map(len,grid))
 q=collections.deque([(px,py)]); prev={(px,py):None};
 while q and (x,y) not in prev:
  cx,cy=q.popleft()
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   nx,ny=cx+dx,cy+dy
   if 0<=ny<h and 0<=nx<len(grid[ny]) and walkable(grid[ny][nx]) and (nx,ny) not in prev:
    prev[(nx,ny)]=((cx,cy),b); q.append((nx,ny))
 if (x,y) not in prev: break
 cur=(x,y); path=[]
 while cur!=(px,py):
  parent,b=prev[cur]; path.append(b); cur=parent
 btn=path[-1]
 oldloc=d.get('location')
 tools['press_buttons'](buttons=[btn],reasoning=f'ANALYZE: Live BFS route from ({px},{py}) to ({x},{y}) via map grid. PLAN: Move {btn} one tile along shortest path and verify progress.')
 moves+=1
 nd=tools['get_map_data']()
 if nd.get('location')!=oldloc: break
result={'moves':moves,'target':(x,y),'final':tools['get_game_state>().get('player_position') if False else None}
