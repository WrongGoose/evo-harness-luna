"""Fresh local BFS navigation, three-step checkpoint

Executable local-map BFS navigator. Recomputes a route from live map data and moves at most three tiles, stopping for transitions or deviation. Pass x,y.

effectiveness: medium
"""
import collections

tx, ty = int(args.get('x', -1)), int(args.get('y', -1))
limit = min(3, max(1, int(args.get('max_steps', 3))))
def pos(state, md):
    p = state.get('player_position') or md.get('player') or {}
    return int(p.get('x', -1)), int(p.get('y', -1))

moves = {'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
made=[]
for i in range(limit):
    md=tools['get_map_data'](); st=tools['get_game_state']()
    start=pos(st,md); loc=md.get('location')
    if start==(tx,ty): break
    grid=md.get('grid') or []
    def walk(x,y):
        if y<0 or y>=len(grid) or x<0 or x>=len(grid[y]): return False
        c=grid[y][x]
        if isinstance(c,dict): return bool(c.get('walkable',c.get('passable',False)))
        return str(c) in '.~DI'
    q=collections.deque([start]); prev={start:None}; via={}
    while q and (tx,ty) not in prev:
        x,y=q.popleft()
        for b,(dx,dy) in moves.items():
            n=(x+dx,y+dy)
            if n not in prev and walk(*n): prev[n]=(x,y); via[n]=b; q.append(n)
    if (tx,ty) not in prev:
        break
    cur=(tx,ty)
    while prev[cur] != start: cur=prev[cur]
    btn=via[cur]
    tools['press_buttons'](buttons=[btn],reasoning=f'BFS checkpoint {i+1}: toward ({tx},{ty})')
    st2=tools['get_game_state'](); md2=tools['get_map_data'](); after=pos(st2,md2)
    if after==start: break
    made.append({'from':start,'to':after,'button':btn,'location':md2.get('location')})
    if md2.get('location') != loc: break
result={'target':(tx,ty),'moves':made,'final':pos(tools['get_game_state'](),tools['get_map_data']()),'reached':pos(tools['get_game_state'](),tools['get_map_data']())==(tx,ty)}
