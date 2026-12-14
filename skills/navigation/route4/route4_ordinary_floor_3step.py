"""Route4 Ordinary-Floor Three-Step Navigator

For short Route 4 trips through ordinary floor only, recompute BFS on the live grid using '.', '~', 'D', and 'I' as traversable; execute at most three confirmed steps, stop on no path, movement mismatch, or location change, and report the actual state. Does not plan across directional ledges.

effectiveness: medium
"""
from collections import deque
max_moves = min(int(args.get('max_moves', 3)), 3)
target = (int(args['x']), int(args['y']))
moves = 0
reason = 'target reached'
start_loc = None
start = None
for _ in range(max_moves):
    state = tools['get_game_state']()
    m = tools['get_map_data']()
    loc = m.get('location')
    p = m.get('player') or state.get('player_position') or {}
    pos = (int(p.get('x', -1)), int(p.get('y', -1)))
    if start is None:
        start, start_loc = pos, loc
    if pos == target:
        reason = 'target reached'
        break
    if loc != start_loc:
        reason = 'map transition detected'
        break
    g = m.get('grid', [])
    h = len(g); w = max((len(r) for r in g), default=0)
    def ok(x,y):
        return 0 <= y < h and 0 <= x < len(g[y]) and g[y][x] in '.~DI'
    q = deque([pos]); prev = {pos: None}
    while q and target not in prev:
        x,y = q.popleft()
        for dx,dy in ((0,-1),(1,0),(0,1),(-1,0)):
            n=(x+dx,y+dy)
            if n not in prev and ok(*n):
                prev[n]=(x,y); q.append(n)
    if target not in prev:
        reason='no ordinary-floor path in live grid'; break
    node=target
    while prev[node] != pos:
        node=prev[node]
    dx,dy=node[0]-pos[0],node[1]-pos[1]
    btn={(0,-1):'UP',(1,0):'RIGHT',(0,1):'DOWN',(-1,0):'LEFT'}[(dx,dy)]
    tools['press_buttons'](buttons=[btn],reasoning=f'Route4 ordinary-floor BFS: one verified step toward {target}.')
    new=tools['get_game_state'](); qpos=new.get('player_position',{})
    npos=(int(qpos.get('x',-1)),int(qpos.get('y',-1)))
    if new.get('location') != start_loc:
        moves+=1; reason='map transition detected'; break
    if npos == pos:
        reason='movement stalled or interrupted'; break
    moves+=1
    if npos != node:
        reason='movement differed from planned adjacent tile'; break
    if npos == target:
        reason='target reached'; break
result={'start':start,'target':target,'location':start_loc,'final_position':npos if moves else pos,'moves':moves,'reason':reason}
