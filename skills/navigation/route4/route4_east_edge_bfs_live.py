"""Route4 live BFS to eastern map edge

Experimental executable local BFS navigator from current Route4 position to a target coordinate on the same map, for testing the explicit east-edge continuation toward Cerulean. It computes a fresh local route using ordinary walkable tiles, moves one step at a time, and stops on divergence, transition, or non-overworld mode. Verify every result; this skill is not yet verified.

effectiveness: low
"""
target_x, target_y = args.get('x', 89), args.get('y', 4)
max_steps = args.get('max_steps', 80)
start_loc = tools['get_map_data']().get('location')
steps = 0
status = 'limit'
for _ in range(max_steps):
    data = tools['get_map_data']()
    state = tools['get_game_state']()
    pos = data.get('player', {})
    px, py = pos.get('x'), pos.get('y')
    if data.get('location') != start_loc:
        status = 'map_transition'; break
    if px == target_x and py == target_y:
        status = 'arrived'; break
    grid = data.get('grid', [])
    h, w = len(grid), (len(grid[0]) if grid else 0)
    q = [(px,py)]
    prev = {(px,py): None}
    dirs = [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    end = (target_x,target_y)
    for cx,cy in q:
        if (cx,cy)==end: break
        for dx,dy,b in dirs:
            nx,ny=cx+dx,cy+dy
            if 0<=ny<h and 0<=nx<w and (nx,ny) not in prev and grid[ny][nx] in '.~ID':
                prev[(nx,ny)]=(cx,cy,b); q.append((nx,ny))
    if end not in prev:
        status='no_path'; break
    node=end
    while prev[node] is not None and prev[node][:2] != (px,py):
        node=prev[node][:2]
    if prev[node] is None:
        status='no_progress'; break
    btn=prev[node][2]
    before=(px,py)
    tools['press_buttons'](buttons=[btn], reasoning=f'Route4 east-edge BFS step toward {end}; testing the explicit east-bound continuation toward Cerulean.')
    steps += 1
    fresh=tools['get_map_data']()
    p2=fresh.get('player',{})
    if fresh.get('location') != start_loc:
        status='map_transition'; break
    if (p2.get('x'),p2.get('y')) == before:
        status='blocked'; break
result={'status':status,'steps':steps,'location':tools['get_map_data']().get('location'),'position':tools['get_map_data']().get('player'),'target':(target_x,target_y)}
