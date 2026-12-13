"""Fresh map BFS waypoint navigator

Uses current live map grid and BFS to navigate to a reachable coordinate; stops on battle, unexpected mode, or no path. Use for longer same-map routes.

effectiveness: medium
"""
target=(args.get('x'),args.get('y')); max_steps=args.get('max_moves',100); walk=set('.~DI'); moves=0; last=None
for _ in range(max_steps):
 s=tools['get_game_state'](); d=tools['get_map_data'](); p=d['player']; loc=d['location']; grid=d['grid']; start=(p['x'],p['y'])
 if start==target: break
 if s.get('state_text','').find('Game State: overworld')<0: break
 q=[start]; prev={start:None}; i=0
 while i<len(q) and target not in prev:
  x,y=q[i]; i+=1
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   n=(x+dx,y+dy)
   if n not in prev and 0<=n[1]<len(grid) and 0<=n[0]<len(grid[n[1]]) and grid[n[1]][n[0]] in walk:
    prev[n]=((x,y),b); q.append(n)
 if target not in prev: break
 cur=target; path=[]
 while prev[cur] is not None:
  parent,b=prev[cur]; path.append(b); cur=parent
 btn=path[-1]
 tools['press_buttons'](buttons=[btn],reasoning=f'Live BFS step toward {target} on {loc}')
 moves+=1
result={'target':target,'moves':moves,'final_position':tools['get_map_data']().get('player'),'arrived':tools['get_map_data']().get('player')=={'x':target[0],'y':target[1]}}
