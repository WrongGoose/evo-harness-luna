"""MtMoon1F South Exit BFS (doors excluded)

Computes a fresh local BFS route to the southern Route 4 exit while treating doors/warps as blocked, then executes at most three verified moves. Use only on MtMoon1f with x,y for exit target and inspect result after every checkpoint.

effectiveness: medium
"""
from collections import deque

tx,ty=int(args.get('x',14)),int(args.get('y',35))
limit=min(3,max(1,int(args.get('max_steps',3))))
def coord(v):
    if isinstance(v,dict): return int(v.get('x',-1)),int(v.get('y',-1))
    if isinstance(v,(list,tuple)) and len(v)>=2: return int(v[0]),int(v[1])
    return (-1,-1)
def snapshot():
    md=tools['get_map_data'](); st=tools['get_game_state']()
    return md,st,coord(st.get('player_position') or md.get('player'))
md,st,start=snapshot()
loc=str(md.get('location',''))
if 'moon1f' not in loc.lower():
    result={'success':False,'reason':'wrong map','location':loc,'position':list(start)}
else:
    grid=md.get('grid') or []; rows=[list(r) if isinstance(r,str) else list(r) for r in grid]
    def open_tile(x,y):
        return 0<=y<len(rows) and 0<=x<len(rows[y]) and rows[y][x] in ('.','~','I')
    steps_done=[]; stopped=None
    for _ in range(limit):
        md,st,pos=snapshot()
        if pos in ((tx,ty),(tx+1,ty)):
            stopped='at_exit_tile'; break
        q=deque([pos]); prev={pos:None}; via={}
        dirs=[('UP',0,-1),('DOWN',0,1),('LEFT',-1,0),('RIGHT',1,0)]
        while q:
            x,y=q.popleft()
            if (x,y)==(tx,ty) or (x,y)==(tx+1,ty): break
            for b,dx,dy in dirs:
                n=(x+dx,y+dy)
                if n not in prev and open_tile(*n): prev[n]=(x,y); via[n]=b; q.append(n)
        goals=[p for p in ((tx,ty),(tx+1,ty)) if p in prev]
        if not goals:
            stopped='no door-free path'; break
        goal=min(goals,key=lambda p: abs(p[0]-pos[0])+abs(p[1]-pos[1]))
        if goal==pos: stopped='at_exit_tile'; break
        cur=goal
        while prev[cur] is not None and prev[cur]!=pos: cur=prev[cur]
        btn=via[cur]
        before=pos
        tools['press_buttons'](buttons=[btn],reasoning=f'ANALYZE: MtMoon1f current position {before}; fresh door-excluding BFS selected {btn} as the next step toward southern exit {(tx,ty)}. PLAN: Move one tile and verify displacement. EXPECT: position advances along the calculated local route.')
        md2,st2,after=snapshot()
        if str(md2.get('location',''))!=loc:
            steps_done.append({'button':btn,'before':list(before),'after':list(after),'transition':md2.get('location')}); stopped='map transition'; break
        steps_done.append({'button':btn,'before':list(before),'after':list(after)})
        if after==before:
            stopped='no displacement'; break
        txt=str(st2.get('state_text','')).lower()
        if 'battle' in txt and 'overworld' not in txt:
            stopped='battle interrupt'; break
    md,st,pos=snapshot()
    result={'success':True,'location':md.get('location'),'final_position':list(pos),'steps':steps_done,'stopped':stopped,'target':[tx,ty]}
