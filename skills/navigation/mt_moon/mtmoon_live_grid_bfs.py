"""Mt Moon live-grid BFS

Navigate on current Mt. Moon map to a same-map walkable waypoint using live get_map_data BFS, moving one tile at a time and stopping if battle interrupts or progress stalls.

effectiveness: medium
"""
data = tools['get_map_data']()
grid = data.get('grid', [])
pos = data.get('player', {})
px, py = pos.get('x'), pos.get('y')
tx, ty = args.get('x'), args.get('y')
walk = set('.~DI')
if px is None or py is None or not grid or ty is None or tx is None:
    result = {'success': False, 'reason': 'missing live map/player/target'}
else:
    h, w = len(grid), max(len(r) for r in grid)
    def ok(x,y): return 0 <= y < h and 0 <= x < len(grid[y]) and grid[y][x] in walk
    from collections import deque
    q=deque([(px,py)]); prev={(px,py): None}; dirs=[(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]
    while q and (tx,ty) not in prev:
        x,y=q.popleft()
        for dx,dy,b in dirs:
            nx,ny=x+dx,y+dy
            if (nx,ny) not in prev and ok(nx,ny):
                prev[(nx,ny)]=((x,y),b); q.append((nx,ny))
    if (tx,ty) not in prev:
        result={'success':False,'reason':'no path','start':(px,py),'target':(tx,ty)}
    else:
        path=[]; cur=(tx,ty)
        while cur!=(px,py):
            parent,b=prev[cur]; path.append((cur,b)); cur=parent
        path.reverse(); done=0; stopped=None
        for expected,btn in path:
            s=tools['get_game_state'](); st=s.get('state_text','')
            if 'Game State: overworld' not in st:
                stopped='battle/dialogue interrupted'; break
            tools['press_buttons'](buttons=[btn], reasoning=f'ANALYZE: Overworld; BFS step toward {tuple(expected)} on live Mt. Moon grid. PLAN: move {btn} one tile along computed route; verify progress.')
            done+=1
            ns=tools['get_game_state'](); npos=ns.get('player_position',{})
            if npos.get('x') != expected[0] or npos.get('y') != expected[1]:
                stopped='movement did not reach expected tile'; break
        final=tools['get_game_state']().get('player_position',{})
        result={'success': final.get('x')==tx and final.get('y')==ty,'start':(px,py),'target':(tx,ty),'final':(final.get('x'),final.get('y')),'steps':done,'stopped':stopped}
