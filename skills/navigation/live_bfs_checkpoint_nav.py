"""Live BFS Checkpoint Navigator

Recompute obstacle-aware BFS from current live map and execute up to three confirmed steps toward a local coordinate target. Stops on map transition, battle/mode interruption, blocked movement, or no path; use only for current-map waypoints.

effectiveness: medium
"""
target=(args.get('x'),args.get('y')); max_steps=min(int(args.get('max_steps',3)),3); walk={'.','~','D','I'}; moves=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]; log=[]; status='checkpoint'
for i in range(max_steps):
 d=tools['get_map_data'](); s=tools['get_game_state'](); loc=d.get('location'); p=d.get('player',s.get('player_position',{})); start=(p.get('x'),p.get('y')); grid=d.get('grid',[])
 if start==target: status='arrived'; break
 st=s.get('state_text','')
 if 'Game State: overworld' not in st: status='interrupted_non_overworld'; break
 q=[start]; prev={start:None}; via={}; found=False
 for u in q:
  if u==target: found=True; break
  for dx,dy,b in moves:
   v=(u[0]+dx,u[1]+dy)
   if v in prev or v[1]<0 or v[1]>=len(grid) or v[0]<0 or v[0]>=len(grid[v[1]]): continue
   if grid[v[1]][v[0]] not in walk: continue
   prev[v]=u; via[v]=b; q.append(v)
 if not found: status='no_path'; break
 v=target
 while prev[v]!=start: v=prev[v]
 btn=via[v]
 tools['press_buttons'](buttons=[btn],reasoning=f'Live BFS checkpoint {i+1}: {start} toward local target {target}; step {btn} to {v}, then verify fresh position.')
 nd=tools['get_map_data'](); ns=tools['get_game_state'](); np=nd.get('player',ns.get('player_position',{})); now=(np.get('x'),np.get('y'))
 log.append({'before':start,'button':btn,'after':now,'location':nd.get('location')})
 if nd.get('location')!=loc: status='transition'; break
 if now==start: status='blocked'; break
 if 'Game State: overworld' not in ns.get('state_text',''): status='interrupted_non_overworld'; break
result={'status':status,'target':target,'log':log}
