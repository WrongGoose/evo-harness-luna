"""Mt Moon live-map BFS waypoint

Navigate on current Mt. Moon floor to a reachable tile using live get_map_data grid BFS; stops on battle/map change/stuck and reports partial progress.

effectiveness: medium
"""
target=(args.get('x',0),args.get('y',0)); max_moves=args.get('max_moves',40)
walk={'.','~','D','I'}
moves=0; last=None; stuck=0; reason='max_moves'
for _ in range(max_moves):
 d=tools['get_map_data'](); p=d.get('player',{}); pos=(p.get('x'),p.get('y'))
 if pos==target: reason='arrived'; break
 grid=d.get('grid',[]); h=len(grid); w=len(grid[0]) if h else 0
 if not (0<=target[1]<h and 0<=target[0]<w): reason='target_out_of_bounds'; break
 q=[pos]; prev={pos:None}; dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
 for cur in q:
  if cur==target: break
  for dx,dy,b in dirs:
   n=(cur[0]+dx,cur[1]+dy)
   if n not in prev and 0<=n[1]<h and 0<=n[0]<w and grid[n[1]][n[0]] in walk:
    prev[n]= (cur,b); q.append(n)
 if target not in prev: reason='no_path'; break
 cur=target
 while prev[cur][0] != pos: cur=prev[cur][0]
 btn=prev[cur][1]
 tools['press_buttons'](buttons=[btn],reasoning=f'ANALYZE: Mt Moon live-map BFS from {pos} toward {target}; overworld navigation. PLAN: Move {btn} one tile along computed path; expected progress or encounter.')
 moves+=1
 s=tools['get_game_state']()
 if s.get('location') != d.get('location'): reason='map_changed'; break
 txt=s.get('state_text','')
 if 'Game State: overworld' not in txt:
  reason='interrupted_non_overworld'; break
 p2=s.get('player_position',{}); now=(p2.get('x'),p2.get('y'))
 if now==pos: stuck+=1
 else: stuck=0
 if stuck>=2: reason='stuck'; break
result={'target':target,'moves':moves,'reason':reason,'final_position':now if 'now' in locals() else pos}
