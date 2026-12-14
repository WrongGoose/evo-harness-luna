"""Mt Moon B1F local BFS, three-step verified

On MtMoonB1f, compute fresh local-grid BFS to explicit x,y and execute at most three confirmed tile moves, stopping on encounter, transition, blocked movement, or mismatch. Use for short navigation such as returning to known 1F warp (25,15).

effectiveness: medium
"""
import collections

tx,ty=int(args.get('x',-1)),int(args.get('y',-1))
limit=max(1,min(3,int(args.get('max_steps',3))))
moves=[]; reason='limit'
for _ in range(limit):
    st=tools['get_game_state'](); md=tools['get_map_data']()
    loc=md.get('location') or st.get('location')
    if loc!='MtMoonB1f': reason='unexpected location'; break
    txt=st.get('state_text','')
    if 'Game State: overworld' not in txt: reason='not overworld'; break
    p=md.get('player',{})
    start=(p.get('x'),p.get('y'))
    grid=md.get('grid',[])
    if not isinstance(start[0],int) or not isinstance(start[1],int): reason='position unavailable'; break
    def walk(x,y):
        return 0<=y<len(grid) and 0<=x<len(grid[y]) and grid[y][x] in '.~DI'
    q=collections.deque([start]); prev={start:None}; via={}
    while q:
        x,y=q.popleft()
        for b,(dx,dy) in [('UP',(0,-1)),('DOWN',(0,1)),('LEFT',(-1,0)),('RIGHT',(1,0))]:
            n=(x+dx,y+dy)
            if n not in prev and walk(*n): prev[n]=(x,y); via[n]=b; q.append(n)
    goal=(tx,ty)
    if goal not in prev: reason='target unreachable'; break
    if goal==start: reason='arrived'; break
    path=[]; cur=goal
    while cur!=start: path.append(cur); cur=prev[cur]
    path.reverse(); nxt=path[0]; btn=via[nxt]
    tools['press_buttons'](buttons=[btn],reasoning=f'BFS move {start} toward {goal}; expected {nxt}.')
    fresh=tools['get_map_data'](); fp=fresh.get('player',{})
    end=(fp.get('x'),fp.get('y'))
    moves.append({'start':start,'button':btn,'expected':nxt,'observed':end,'location':fresh.get('location')})
    if fresh.get('location')!='MtMoonB1f': reason='map transition'; break
    if end!=nxt: reason='no displacement or mismatch'; break
    fs=tools['get_game_state']()
    if 'Game State: overworld' not in fs.get('state_text',''): reason='interruption/non-overworld'; break
result={'target':(tx,ty),'moves':moves,'stop_reason':reason,'final':moves[-1]['observed'] if moves else start}
