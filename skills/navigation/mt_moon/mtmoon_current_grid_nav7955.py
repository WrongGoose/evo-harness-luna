"""Mt Moon current-grid BFS navigator

Use live map BFS to navigate current overworld to a reachable coordinate; exits upon target, no path, or transition.

effectiveness: medium
"""
target=(args.get('x'),args.get('y'))
max_moves=args.get('max_moves',40)
walk=set('.~DI')
steps=0
reason='limit'
for i in range(max_moves):
 d=tools['get_map_data'](); p=d.get('player',{}); grid=d.get('grid',[])
 if not grid or not p: reason='grid unavailable'; break
 start=(p['x'],p['y'])
 if start==target: reason='arrived'; break
 h=len(grid); w=len(grid[0]) if h else 0
 q=[start]; prev={start:None}; step={}
 for cur in q:
  if cur==target: break
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   nxt=(cur[0]+dx,cur[1]+dy)
   if 0<=nxt[0]<w and 0<=nxt[1]<h and grid[nxt[1]][nxt[0]] in walk and nxt not in prev:
    prev[nxt]=cur; step[nxt]=b; q.append(nxt)
 if target not in prev: reason='no path'; break
 cur=target
 while prev[cur]!=start: cur=prev[cur]
 b=step[cur]
 tools['press_buttons'](buttons=[b],reasoning=f'Mt Moon BFS step toward {target}')
 steps+=1
 state=tools['get_game_state'](); pos=state.get('player_position',{})
 if state.get('location')!=d.get('location'):
  reason='map transition'; break
 if (pos.get('x'),pos.get('y'))==start: reason='stuck'; break
final=tools['get_game_state']()
pos=final.get('player_position',{})
result={'target':target,'final':pos,'location':final.get('location'),'steps':steps,'reason':reason,'arrived':(pos.get('x'),pos.get('y'))==target}
