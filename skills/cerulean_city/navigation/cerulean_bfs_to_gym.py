"""Cerulean City Live BFS to Gym Warp

Runnable live-map BFS navigator to local Cerulean Gym entrance at (30,19). Reads the current map each step, avoids blocked/NPC tiles, verifies each attempted move, stops on transition or obstruction.

effectiveness: medium
"""
target_x, target_y = args.get('x', 30), args.get('y', 19)
max_moves = args.get('max_moves', 60)
moves = 0
stopped = None
for _ in range(max_moves):
    data = tools['get_map_data']()
    pos = data.get('player', {})
    px, py = pos.get('x'), pos.get('y')
    if px == target_x and py == target_y:
        stopped = 'arrived'
        break
    grid = data.get('grid', [])
    h = len(grid)
    w = len(grid[0]) if h else 0
    walkable = set('.~DI')
    q = [(px, py)]
    prev = {(px, py): None}
    dirs = [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    found = False
    for cx, cy in q:
        if (cx, cy) == (target_x, target_y):
            found = True
            break
        for dx,dy,btn in dirs:
            nx,ny=cx+dx,cy+dy
            if 0 <= ny < h and 0 <= nx < w and (nx,ny) not in prev and grid[ny][nx] in walkable:
                prev[(nx,ny)] = ((cx,cy),btn)
                q.append((nx,ny))
    if not found:
        stopped = 'no_path'
        break
    cur=(target_x,target_y)
    while prev[cur][0] != (px,py):
        cur=prev[cur][0]
    btn=prev[cur][1]
    tools['press_buttons'](buttons=[btn], reasoning=f'BFS step toward Cerulean Gym warp ({target_x},{target_y}); current ({px},{py}), next {cur}')
    moves += 1
    fresh=tools['get_map_data']()
    newpos=fresh.get('player',{})
    if fresh.get('location') != data.get('location'):
        stopped='map_transition'
        break
    if (newpos.get('x'),newpos.get('y')) == (px,py):
        stopped='blocked'
        break
    if (newpos.get('x'),newpos.get('y')) == (target_x,target_y):
        stopped='arrived'
        break
result={'status':stopped or 'move_limit', 'moves':moves, 'observed_position':(newpos.get('x'),newpos.get('y')) if 'newpos' in locals() else (px,py), 'target':(target_x,target_y)}
