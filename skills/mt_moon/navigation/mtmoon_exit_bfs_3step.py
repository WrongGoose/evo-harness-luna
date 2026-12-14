"""Mt. Moon South Exit BFS (3-step verified)

On MtMoon1f, compute a live-grid BFS path to the south exit at (14,35) or (15,35), then execute at most three verified tile moves. Stops on battle, map transition, blocked/stuck movement, or three moves. Supply x/y target; inspect results and reassess before continuing.

effectiveness: medium
"""
import collections

tx,ty=args.get('x',14),args.get('y',35)
max_steps=min(args.get('max_steps',3),3)
moves=[]
reason='limit'
for _ in range(max_steps):
    state=tools['get_game_state']()
    md=tools['get_map_data']()
    if state.get('location')!='MtMoon1f' or md.get('location')!='MtMoon1f':
        reason='unexpected location'; break
    pos=md.get('player',{})
    start=(pos.get('x'),pos.get('y'))
    grid=md.get('grid',[])
    if not isinstance(start[0],int) or not isinstance(start[1],int):
        reason='position unavailable'; break
    text=state.get('state_text','')
    if 'Game State: overworld' not in text:
        reason='not overworld'; break
    def walk(x,y):
        return 0<=y<len(grid) and 0<=x<len(grid[y]) and grid[y][x] in '.~DI'
    goals=[(tx,ty)]
    q=collections.deque([start]); prev={start:None}
    while q:
        p=q.popleft()
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            n=(p[0]+dx,p[1]+dy)
            if n not in prev and walk(*n): prev[n]=p; q.append(n)
    reachable=[g for g in goals if g in prev]
    if not reachable:
        reason='target unreachable'; break
    path=[]; cur=reachable[0]
    while cur is not None:
        path.append(cur); cur=prev[cur]
    path.reverse()
    if len(path)<2:
        reason='arrived'; break
    nxt=path[1]; delta=(nxt[0]-start[0],nxt[1]-start[1])
    btn={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}[delta]
    tools['press_buttons'](buttons=[btn],reasoning=f'BFS south exit step from {start} toward {(tx,ty)}; expected {nxt}.')
    fresh=tools['get_map_data']()
    observed=fresh.get('player',{})
    end=(observed.get('x'),observed.get('y'))
    moves.append({'start':start,'button':btn,'expected':nxt,'observed':end,'location':fresh.get('location')})
    if fresh.get('location')!='MtMoon1f':
        reason='map transition'; break
    if end==start:
        reason='no displacement'; break
    if end!=nxt:
        reason='unexpected displacement'; break
    st=tools['get_game_state']()
    if 'Game State: overworld' not in st.get('state_text',''):
        reason='interruption/non-overworld'; break
result={'target':(tx,ty),'moves':moves,'stop_reason':reason,'position':moves[-1]['observed'] if moves else start}
