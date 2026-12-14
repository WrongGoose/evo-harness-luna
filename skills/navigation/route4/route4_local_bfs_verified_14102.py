"""Route 4 local BFS to cave warp

Live-grid BFS navigation on current map to a coordinate; refresh grid and position after every single tile press, stop on battle/map change/stuck. Use to recover from eastern Route 4 pocket toward a specified local warp.

effectiveness: medium
"""
target_x, target_y = args.get('x', 24), args.get('y', 5)
limit = args.get('max_moves', 50)
moves = 0
last = None
stuck = 0
while moves < limit:
    state = tools['get_game_state']()
    data = tools['get_map_data']()
    pos = data.get('player', {})
    px, py = pos.get('x'), pos.get('y')
    if data.get('location') != 'Route4':
        break
    if (px, py) == (target_x, target_y):
        break
    if last == (px, py):
        stuck += 1
        if stuck >= 1:
            break
    else:
        stuck = 0
    last = (px, py)
    grid = data.get('grid', [])
    h, w = len(grid), (len(grid[0]) if grid else 0)
    walk = set('.~ID') | set('↓←→')
    start = (px, py)
    q = [start]
    prev = {start: None}
    for cx, cy in q:
        if (cx, cy) == (target_x, target_y):
            break
        for dx, dy, btn in [(0,-1,'UP'),(1,0,'RIGHT'),(0,1,'DOWN'),(-1,0,'LEFT')]:
            nx, ny = cx+dx, cy+dy
            if (nx,ny) in prev or ny<0 or ny>=h or nx<0 or nx>=w:
                continue
            if grid[ny][nx] in walk:
                prev[(nx,ny)] = ((cx,cy), btn)
                q.append((nx,ny))
    goal=(target_x,target_y)
    if goal not in prev:
        break
    cur=goal
    while prev[cur] is not None and prev[cur][0] != start:
        cur=prev[cur][0]
    if prev[cur] is None:
        break
    btn=prev[cur][1]
    before=(px,py)
    tools['press_buttons'](buttons=[btn], reasoning=f'BFS Route4 step from {before} toward local target {goal}')
    moves += 1
    fresh=tools['get_game_state']()
    if fresh.get('location') != 'Route4' or fresh.get('player_position',{}).get('x') == before[0] and fresh.get('player_position',{}).get('y') == before[1]:
        break
result={'moves':moves,'final':tools['get_game_state'].get('player_position') if False else tools['get_game_state']()['player_position'],'location':tools['get_game_state']()['location'],'target':(target_x,target_y)}
