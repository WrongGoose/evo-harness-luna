"""Fresh live-grid BFS movement

Calculate a BFS path using current get_map_data() walkability and move toward target on the current map, checking state after each step. Use for Mt. Moon coordinates and other maps.

effectiveness: medium
"""
target=(args.get('x',0),args.get('y',0))
max_steps=args.get('max_steps',25)
walk={'.','~','D','I'}
steps=0
reason='limit'
for _ in range(max_steps):
    d=tools['get_map_data']()
    p=d.get('player',{})
    start=(p.get('x'),p.get('y'))
    if start==target:
        reason='arrived'; break
    grid=d.get('grid',[])
    if not grid or start[1]>=len(grid) or target[1]>=len(grid):
        reason='invalid map/target'; break
    h=len(grid); w=min(len(r) for r in grid)
    from collections import deque
    q=deque([start]); prev={start:None}
    while q:
        x,y=q.popleft()
        if (x,y)==target: break
        for dx,dy in ((0,-1),(1,0),(0,1),(-1,0)):
            nx,ny=x+dx,y+dy
            if 0<=ny<h and 0<=nx<len(grid[ny]) and (nx,ny) not in prev and grid[ny][nx] in walk:
                prev[(nx,ny)]=(x,y); q.append((nx,ny))
    if target not in prev:
        reason='no path'; break
    node=target
    while prev[node]!=start:
        node=prev[node]
        if node is None: break
    if node is None:
        reason='path error'; break
    dx=node[0]-start[0]; dy=node[1]-start[1]
    btn={(0,-1):'UP',(1,0):'RIGHT',(0,1):'DOWN',(-1,0):'LEFT'}[(dx,dy)]
    tools['press_buttons'](buttons=[btn],reasoning=f'Fresh BFS step from {start} toward {target}')
    steps+=1
    s=tools['get_game_state']()
    if s.get('location')!=d.get('location'):
        reason='map changed'; break
    if s.get('state_text','').lower().find('battle')>=0 and 'Game State: overworld' not in s.get('state_text',''):
        reason='possible battle'; break
result={'target':target,'steps':steps,'reason':reason,'final':tools['get_map_data']().get('player')}
