"""Mt Moon B1F lower warp navigator

Fresh-grid BFS navigation to a coordinate in MtMoonB1f; accepts x,y and moves along one-tile steps, stopping on map change or interruption.

effectiveness: medium
"""
import collections
x, y = args.get('x', 13), args.get('y', 26)
max_steps = args.get('max_steps', 40)
start_state = tools['get_game_state']()
start_loc = start_state.get('location')
steps = 0
status = 'target not reached'
for _ in range(max_steps):
    state = tools['get_game_state']()
    if state.get('location') != start_loc:
        status = 'map changed'; break
    pos = state.get('player_position', {})
    px, py = pos.get('x'), pos.get('y')
    if (px, py) == (x, y):
        status = 'arrived'; break
    data = tools['get_map_data']()
    grid = data.get('grid', [])
    h = len(grid); w = len(grid[0]) if h else 0
    if px is None or py is None or not (0 <= py < h and 0 <= px < w):
        status = 'position/grid unavailable'; break
    q = collections.deque([(px, py)])
    prev = {(px, py): None}
    dirs = [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q and (x,y) not in prev:
        cx,cy=q.popleft()
        for dx,dy,b in dirs:
            nx,ny=cx+dx,cy+dy
            if 0 <= ny < h and 0 <= nx < w and (nx,ny) not in prev and grid[ny][nx] in '.~DI':
                prev[(nx,ny)]=(cx,cy,b); q.append((nx,ny))
    if (x,y) not in prev:
        status='no path found'; break
    cur=(x,y); path=[]
    while cur != (px,py):
        pr=prev[cur]; path.append(pr[2]); cur=pr[0],pr[1]
    btn=path[-1]
    tools['press_buttons'](buttons=[btn], reasoning=f'Fresh-grid BFS toward ({x},{y}) from ({px},{py}); next {btn}.')
    steps += 1
    after=tools['get_game_state']()
    if after.get('location') != start_loc:
        status='map changed'; break
    txt=after.get('state_text','').lower()
    if 'battle' in txt or 'wild ' in txt or 'appeared!' in txt:
        status='battle/dialog interruption'; break
result={'status':status,'steps':steps,'location':tools['get_game_state']().get('location'),'position':tools['get_game_state']().get('player_position')}
