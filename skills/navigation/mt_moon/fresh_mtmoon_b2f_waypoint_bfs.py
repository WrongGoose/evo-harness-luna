"""Fresh Mt Moon B2F waypoint BFS

For navigating MtMoonB2f to an exact reachable local coordinate such as a listed B1F connector. Recompute shortest route from live grid each action, avoid NPCs, step one tile at a time, and stop on mode/map change or no route.

effectiveness: medium
"""
target=(args.get('x',0),args.get('y',0)); max_moves=args.get('max_moves',100); moved=0; status='limit'; last=None
for _ in range(max_moves):
 s=tools['get_game_state'](); text=s.get('state_text',''); loc=s.get('location','')
 if 'Game State: overworld' not in text:
  status='non_overworld'; break
 if loc and loc.lower()!='mtmoonb2f':
  status='map_changed'; break
 d=tools['get_map_data'](); p=d.get('player',{}); start=(p.get('x'),p.get('y'))
 if start==target:
  status='arrived'; break
 g=d.get('grid',[]); objs=d.get('objects',[]); blocked={(o.get('x'),o.get('y')) for o in objs if o.get('sprite_name','').startswith('SPRITE_') and o.get('sprite_name') not in ('SPRITE_POKE_BALL',)}
 walk=set('.~DI'); from collections import deque
 q=deque([start]); prev={start:None}
 while q:
  xy=q.popleft()
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   z=(xy[0]+dx,xy[1]+dy)
   if z in prev or z in blocked or z[1]<0 or z[1]>=len(g) or z[0]<0 or z[0]>=len(g[z[1]]) or g[z[1]][z[0]] not in walk: continue
   prev[z]=(xy,b); q.append(z)
 if target not in prev:
  status='no_path'; break
 z=target; route=[]
 while prev[z] is not None:
  par,b=prev[z]; route.append((b,z)); z=par
 route.reverse()
 btn=route[0][0]
 tools['press_buttons'](buttons=[btn],reasoning=f'Fresh B2F BFS from {start} toward {target}; next tile {route[0][1]}')
 moved+=1
 # loop observes action result via fresh next iteration; stop if no displacement
 ns=tools['get_game_state'](); np=ns.get('player_position',{}); now=(np.get('x'),np.get('y'))
 if now==start:
  status='no_displacement'; break
 last=now
result={'status':status,'moves':moved,'position':last,'target':target}
