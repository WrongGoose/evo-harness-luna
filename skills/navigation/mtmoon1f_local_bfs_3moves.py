"""MtMoon1F Local BFS Three-Move Navigator

On MtMoon1f overworld, use fresh live-grid BFS toward supplied x/y and execute at most three verified single-tile moves; stop on battle, map transition, blocked move, or target. Reassess after each call.

effectiveness: medium
"""
import collections

tx, ty = args.get('x', 14), args.get('y', 35)
limit = min(int(args.get('max_steps', 3)), 3)
moves=[]
stop='limit'
for _ in range(limit):
    s=tools['get_game_state'](); md=tools['get_map_data']()
    loc=md.get('location')
    pos=md.get('player', {})
    start=(pos.get('x'),pos.get('y'))
    if loc!='MtMoon1f' or s.get('location')!='MtMoon1f': stop='unexpected location'; break
    if 'Game State: overworld' not in s.get('state_text',''): stop='not overworld'; break
    grid=md.get('grid', [])
    def walk(p):
        x,y=p
        return 0<=y<len(grid) and 0<=x<len(grid[y]) and grid[y][x] in '.~DI'
    q=collections.deque([start]); prev={start:None}
    while q:
        p=q.popleft()
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            n=(p[0]+dx,p[1]+dy)
            if n not in prev and walk(n): prev[n]=p; q.append(n)
    target=(tx,ty)
    if target not in prev: stop='target unreachable'; break
    if start==target: stop='arrived'; break
    path=[]; cur=target
    while cur is not None: path.append(cur); cur=prev[cur]
    path.reverse(); nxt=path[1]
    delta=(nxt[0]-start[0],nxt[1]-start[1])
    btn={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}[delta]
    tools['press_buttons'](buttons=[btn],reasoning=f'Live-grid BFS toward MtMoon1f target {target}; one verified step {start}->{nxt}.')
    ns=tools['get_game_state'](); np=ns.get('player_position',{})
    observed=(np.get('x'),np.get('y'))
    moves.append({'from':start,'planned':nxt,'observed':observed,'button':btn,'location':ns.get('location')})
    if ns.get('location')!='MtMoon1f': stop='map transition'; break
    if observed!=(nxt[0],nxt[1]): stop='stuck or interruption'; break
    if 'Game State: overworld' not in ns.get('state_text',''): stop='battle/dialog interruption'; break
result={'moves':moves,'stop':stop,'target':(tx,ty)}
