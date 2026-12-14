"""B2F navigate to connector (21,17)

Fresh-grid BFS multi-step navigation on MtMoonB2f toward the listed B1F connector at (21,17). Replans each tile, stops on battle/map transition or no path, and reports actual final position. Use only to test that connector's destination/onward route.

effectiveness: medium
"""
target=(args or {}).get('x',21); ty=(args or {}).get('y',17); limit=(args or {}).get('max_moves',8); moved=0; log=[]
from collections import deque
for i in range(limit):
 d=tools['get_map_data'](); p=d.get('player',{}); s=(p.get('x'),p.get('y')); loc=d.get('location')
 if s==(target,ty): break
 g=d.get('grid',[]); h=len(g); w=len(g[0]) if h else 0; walk=set('.~DI'); q=deque([s]); prev={s:None};
 while q:
  x,y=q.popleft()
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   n=(x+dx,y+dy)
   if 0<=n[0]<w and 0<=n[1]<h and g[n[1]][n[0]] in walk and n not in prev:
    prev[n]=(x,y,b); q.append(n)
 t=(target,ty)
 if t not in prev:
  log.append({'at':s,'status':'no_path'}); break
 cur=t; rev=[]
 while cur!=s:
  old=prev[cur]; rev.append((old[2],cur)); cur=old[0],old[1]
 btn,nexttile=rev[-1]
 tools['press_buttons'](buttons=[btn],reasoning=f'ANALYZE: MtMoonB2f at {s}; verified local BFS first step {btn} toward connector {(target,ty)}. PLAN: Move one tile, expecting {nexttile}, and stop/reassess on interruption.')
 moved+=1; log.append((btn,nexttile))
 state=tools['get_game_state'](); txt=state.get('state_text',''); currentloc=state.get('location')
 if currentloc and currentloc!=loc:
  log.append({'status':'map_transition','location':currentloc}); break
 if 'Game State: overworld' not in txt:
  log.append({'status':'interrupted_or_non_overworld'}); break
result={'target':(target,ty),'moves':moved,'log':log,'final':tools['get_game_state']().get('player_position',{})}
