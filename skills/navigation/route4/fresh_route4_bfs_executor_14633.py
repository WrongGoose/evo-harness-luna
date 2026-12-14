"""Fresh Route4 BFS Executor to Local Warp

Live-grid BFS navigation on Route4 to a specified local coordinate, recomputes after each step and stops on blocked movement or map transition. Use only for ordinary walkable tiles and confirm resulting state.

effectiveness: medium
"""
target=(args.get('x',0),args.get('y',0)); max_steps=args.get('max_steps',100); moved=0; log=[]
walk=set('.~DI')
for _ in range(max_steps):
 d=tools['get_map_data'](); p=d.get('player',{}); loc=d.get('location'); x,y=p.get('x'),p.get('y')
 if (x,y)==target: break
 g=d.get('grid',[]); h=len(g); w=len(g[0]) if h else 0
 from collections import deque
 q=deque([(x,y)]); prev={(x,y):None};
 while q:
  u=q.popleft()
  if u==target: break
  for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
   v=(u[0]+dx,u[1]+dy)
   if v in prev or v[0]<0 or v[1]<0 or v[0]>=w or v[1]>=h: continue
   if g[v[1]][v[0]] in walk: prev[v]= (u,b); q.append(v)
 if target not in prev: log.append({'at':(x,y),'error':'no path'}); break
 cur=target; rev=[]
 while cur!=(x,y):
  item=prev[cur]; rev.append((item[1],cur)); cur=item[0]
 btn,dest=rev[-1]
 tools['press_buttons'](buttons=[btn],reasoning=f'ANALYZE: Route4 live-grid BFS from {(x,y)} toward {target}; PLAN: one verified shortest-path step {btn} to {dest}, then recompute.')
 nd=tools['get_map_data'](); np=nd.get('player',{}); now=(np.get('x'),np.get('y'))
 log.append({'from':(x,y),'button':btn,'to':now,'location':nd.get('location')}); moved+=1
 if nd.get('location')!=loc: break
 if now==(x,y): log.append({'error':'blocked, stop'}); break
result={'target':target,'steps':moved,'final':(now if moved else (x,y)),'location':(nd.get('location') if moved else loc),'log':log}
