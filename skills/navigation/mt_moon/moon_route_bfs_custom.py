"""Mt Moon live-grid BFS navigator

Navigate current Mt. Moon map to a reachable walkable waypoint using live-map BFS, making one step at a time and returning actual state.

effectiveness: high
"""
target=(args.get('x'),args.get('y')); max_steps=args.get('max_moves',60); dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]; moved=0
for _ in range(max_steps):
 d=tools['get_map_data'](); p=d['player']; g=d['grid']; start=(p['x'],p['y'])
 if start==target: break
 q=[start]; prev={start:None}; via={}
 for cur in q:
  if cur==target: break
  for dx,dy,b in dirs:
   n=(cur[0]+dx,cur[1]+dy)
   if n not in prev and 0<=n[1]<len(g) and 0<=n[0]<len(g[n[1]]) and g[n[1]][n[0]] in '.~DI': prev[n]=cur; via[n]=b; q.append(n)
 if target not in prev: break
 cur=target
 while prev[cur]!=start: cur=prev[cur]
 btn=via[cur]; tools['press_buttons'](buttons=[btn],reasoning=f'BFS route to {target}; next {btn} to {cur}'); moved+=1
 state=tools['get_game_state']()
 if state.get('location') not in ('MtMoon1f','MtMoonB1f'): break
result={'target':target,'moves':moved,'final':tools['get_game_state']().get('player_position'),'location':tools['get_game_state']().get('location')}
