"""Live-map BFS Navigator

Runnable navigator: use current get_map_data grid and BFS through ordinary walkable symbols to a local target coordinate; replan after every single move and stop if movement fails or map changes. Use for 3+ tile overworld navigation; not for crossing special ledges unless those tiles are verified passable.

effectiveness: medium
"""
target_x, target_y = args.get('x', 0), args.get('y', 0)
max_steps = args.get('max_steps', 30)
walkable = set('.~DI')
steps = 0
trace = []
for _ in range(max_steps):
    data = tools['get_map_data']()
    p = data.get('player', {})
    sx, sy = p.get('x'), p.get('y')
    if sx is None or sy is None: break
    loc = data.get('location')
    if (sx, sy) == (target_x, target_y): break
    grid = data.get('grid', [])
    h, w = len(grid), max((len(r) for r in grid), default=0)
    def ok(x,y):
        return 0 <= y < h and 0 <= x < len(grid[y]) and (grid[y][x] in walkable or (x,y)==(sx,sy))
    q=[(sx,sy)]; prev={(sx,sy):None}; dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    for x,y in q:
        if (x,y)==(target_x,target_y): break
        for dx,dy,b in dirs:
            n=(x+dx,y+dy)
            if n not in prev and ok(*n): prev[n]=((x,y),b); q.append(n)
    if (target_x,target_y) not in prev: break
    cur=(target_x,target_y); path=[]
    while cur!=(sx,sy):
        parent,b=prev[cur]; path.append((b,cur)); cur=parent
    b,nextpos=path[-1]
    tools['press_buttons'](buttons=[b], reasoning=f'Live BFS from ({sx},{sy}) toward ({target_x},{target_y}); next tile {nextpos}.')
    steps+=1
    new=tools['get_game_state']()
    np=new.get('player_position',{})
    observed=(np.get('x'),np.get('y'))
    trace.append((b,observed))
    if new.get('location') != loc: break
    if observed != nextpos: break
result={'target':(target_x,target_y),'arrived': observed==(target_x,target_y) if steps else (sx,sy)==(target_x,target_y),'steps':steps,'observed_position':observed if steps else (sx,sy),'trace':trace}
