"""Route4 Lower Lane to Western Ledge Gap

Live-grid BFS navigator restricted to ordinary walkable tiles; use to move from Route4 lower row-14 east section toward the ordinary row-13 gap around x43,14. Replans each step and stops after at most 3 moves; does not cross map connectors.

effectiveness: medium
"""
target_x,target_y=args.get('x',43),args.get('y',14)
max_moves=min(args.get('max_moves',3),3)
moves=0
for _ in range(max_moves):
    d=tools['get_map_data'](); p=d['player']; sx,sy=p['x'],p['y']
    if (sx,sy)==(target_x,target_y): break
    grid=d['grid']; h=len(grid); w=len(grid[0]) if h else 0
    q=[(sx,sy)]; prev={(sx,sy):None}; via={}
    for x,y in q:
        if (x,y)==(target_x,target_y): break
        for dx,dy,b in [(0,-1,'UP'),(0,1,'DOWN'),(-1,0,'LEFT'),(1,0,'RIGHT')]:
            nx,ny=x+dx,y+dy
            if 0<=ny<h and 0<=nx<w and (nx,ny) not in prev and grid[ny][nx] in '.~DI':
                prev[(nx,ny)]=(x,y); via[(nx,ny)]=b; q.append((nx,ny))
    if (target_x,target_y) not in prev: break
    cur=(target_x,target_y); path=[]
    while prev[cur] is not None:
        path.append(via[cur]); cur=prev[cur]
    btn=path[-1]
    tools['press_buttons'](buttons=[btn],reasoning=f'Route4 lower lane BFS step toward ({target_x},{target_y}); current ({sx},{sy}), next {btn}')
    moves+=1
result={'moves':moves,'target':(target_x,target_y),'final':tools['get_map_data']()['player']}
