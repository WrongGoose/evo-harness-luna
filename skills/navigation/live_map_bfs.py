"""Live-map BFS navigation

Compute an obstacle-aware route on the current map grid and walk toward a target coordinate, rechecking state after each step. Use for reachable multi-tile navigation; exits may require stepping beyond edge separately.

effectiveness: medium
"""
target_x, target_y = args.get('x', 0), args.get('y', 0)
max_moves = args.get('max_moves', 30)
moves = 0
last_location = None
for _ in range(max_moves):
    data = tools['get_map_data']()
    loc = data.get('location')
    p = data.get('player', {})
    start = (p.get('x'), p.get('y'))
    if start == (target_x, target_y):
        break
    grid = data.get('grid', [])
    h, w = len(grid), (len(grid[0]) if grid else 0)
    if not grid or not (0 <= target_y < h and 0 <= target_x < w):
        break
    walk = set('.~DI')
    q = [start]
    prev = {start: None}
    for cur in q:
        if cur == (target_x, target_y): break
        x,y = cur
        for dx,dy,btn in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nx,ny=x+dx,y+dy
            if 0 <= ny < h and 0 <= nx < w and (nx,ny) not in prev and grid[ny][nx] in walk:
                prev[(nx,ny)] = (cur,btn)
                q.append((nx,ny))
    goal=(target_x,target_y)
    if goal not in prev:
        break
    path=[]
    cur=goal
    while cur != start:
        parent,btn=prev[cur]
        path.append(btn)
        cur=parent
    path.reverse()
    if not path: break
    # take one tile only, then recompute against fresh state (safe around events)
    btn=path[0]
    tools['press_buttons'](buttons=[btn], reasoning=f'Live BFS step toward ({target_x},{target_y}) from {start}; computed route length {len(path)} on current map.')
    moves += 1
    state=tools['get_game_state']()
    if state.get('location') != loc:
        break
    if 'Battle' in state.get('state_text','') or 'battle' in state.get('state_text','').lower():
        break
    newp=state.get('player_position',{})
    if (newp.get('x'),newp.get('y')) == start:
        break
result={'moves':moves,'location':loc,'target':(target_x,target_y),'final':tools['get_game_state']().get('player_position')}
