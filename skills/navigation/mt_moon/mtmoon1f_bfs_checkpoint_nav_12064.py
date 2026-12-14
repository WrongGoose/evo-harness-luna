"""MtMoon1F BFS Checkpoint Navigator

Executable live-grid BFS for MtMoon1f; moves at most three confirmed tiles toward explicit local x,y target, recalculating after each move and stopping on interruption, map change, failed movement or arrival.

effectiveness: medium
"""
import collections

tx, ty = int(args.get('x', -1)), int(args.get('y', -1))
limit = max(1, min(3, int(args.get('max_steps', 3))))
moves=[]; reason='limit'
for _ in range(limit):
    st=tools['get_game_state'](); md=tools['get_map_data']()
    loc=md.get('location') or st.get('location')
    if loc != 'MtMoon1f': reason='unexpected location'; break
    if 'Game State: overworld' not in st.get('state_text',''): reason='not overworld'; break
    p=md.get('player',{}); start=(p.get('x'),p.get('y'))
    grid=md.get('grid',[])
    if not all(isinstance(v,int) for v in start): reason='position unavailable'; break
    def walk(q):
        x,y=q
        return 0 <= y < len(grid) and 0 <= x < len(grid[y]) and grid[y][x] in '.~DI'
    q=collections.deque([start]); prev={start:None}; via={}
    forcur=None
    while q:
        x,y=q.popleft()
        for b,(dx,dy) in [('UP',(0,-1)),('DOWN',(0,1)),('LEFT',(-1,0)),('RIGHT',(1,0))]:
            n=(x+dx,y+dy)
            if n not in prev and walk(n): prev[n]=(x,y); via[n]=b; q.append(n)
    goal=(tx,ty)
    if goal not in prev: reason='target unreachable'; break
    if start==goal: reason='arrived'; break
    path=[]; cur=goal
    while cur != start: path.append(cur); cur=prev[cur]
    path.reverse(); nxt=path[0]; btn=via[nxt]
    tools['press_buttons'](buttons=[btn], reasoning=f'Live BFS from {start} toward {goal}; expected {nxt}.')
    fresh=tools['get_map_data'](); fs=tools['get_game_state']()
    fp=fresh.get('player',{}); actual=(fp.get('x'),fp.get('y'))
    if (fresh.get('location') or fs.get('location')) != 'MtMoon1f': reason='transition'; break
    if actual != nxt: reason='movement mismatch'; break
    moves.append({'from':start,'button':btn,'to':actual})
result={'target':(tx,ty),'moves':moves,'reason':reason,'final':actual if 'actual' in locals() else start}
