"""Live-grid BFS navigator

Navigate on current map to an explicit reachable tile using live map data and BFS. Stops on battle, map change, or no path; verify result.

effectiveness: medium
"""
import collections
x,y=args.get('x'),args.get('y')
if x is None or y is None: result={'error':'target x,y required'}
else:
    moves=0; seen=set(); status='limit'
    for _ in range(args.get('max_steps',80)):
        s=tools['get_game_state'](); m=tools['get_map_data']()
        p=m.get('player',{})
        px,py=p.get('x'),p.get('y')
        if px==x and py==y: status='arrived'; break
        if s.get('location')!=m.get('location'): status='map_changed'; break
        grid=m.get('grid',[])
        if not (0<=y<len(grid) and 0<=x<len(grid[y])): status='target_out_of_bounds'; break
        if grid[y][x] not in '.~ID': status='target_blocked'; break
        q=collections.deque([(px,py)]); prev={(px,py):None};
        forpos=None
        while q:
            cx,cy=q.popleft()
            if (cx,cy)==(x,y): break
            for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
                nx,ny=cx+dx,cy+dy
                if 0<=ny<len(grid) and 0<=nx<len(grid[ny]) and (nx,ny) not in prev and grid[ny][nx] in '.~ID':
                    prev[(nx,ny)]=((cx,cy),b); q.append((nx,ny))
        if (x,y) not in prev: status='no_path'; break
        cur=(x,y); path=[]
        while prev[cur] is not None:
            parent,b=prev[cur]; path.append(b); cur=parent
        if not path: status='arrived'; break
        b=path[-1]
        key=(px,py,b)
        if key in seen: status='repeated_step'; break
        seen.add(key)
        tools['press_buttons'](buttons=[b],reasoning=f'BFS step toward ({x},{y})')
        moves+=1
        s2=tools['get_game_state']()
        if s2.get('state_text','').lower().find('battle')>=0 and 'overworld' not in s2.get('state_text','').lower():
            status='battle_interrupted'; break
    s=tools['get_game_state'](); p=s.get('player_position',{})
    result={'status':status,'moves':moves,'final':p,'location':s.get('location')}
