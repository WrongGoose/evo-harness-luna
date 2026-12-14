"""Live-Grid BFS Route Executor (3-step checkpoints)

Executable local-map BFS navigator. Computes a route from fresh get_map_data to explicit x,y, then performs at most three confirmed tile moves before stopping for reassessment. Stops on battle, transition, blocked move, or position mismatch. Use for 3+ tile local travel; pass x,y and optionally max_steps (<=3).

effectiveness: medium
"""
import collections

tx, ty = int(args.get('x', -1)), int(args.get('y', -1))
limit = min(3, max(1, int(args.get('max_steps', 3))))

def coord(obj):
    if isinstance(obj, dict): return int(obj.get('x', -1)), int(obj.get('y', -1))
    return (-1, -1)

def mode_overworld(state):
    text = str(state.get('state_text', '')).lower()
    return 'game state: overworld' in text or ('movement preview:' in text)

md = tools['get_map_data']()
state = tools['get_game_state']()
start = coord(state.get('player_position') or md.get('player'))
loc = md.get('location')
grid = md.get('grid') or []
rows = [list(r) if isinstance(r, str) else r for r in grid]
h, w = len(rows), max((len(r) for r in rows), default=0)
blocked = set('#Xx0 \t█▓▒WN Gt')
def walk(x,y):
    if x<0 or y<0 or y>=h or x>=len(rows[y]): return False
    c=rows[y][x]
    if isinstance(c,dict): return bool(c.get('walkable', c.get('passable', False)))
    return str(c) not in blocked

q=collections.deque([start]); prev={start:None}; via={}
while q:
    p=q.popleft()
    if p==(tx,ty): break
    x,y=p
    for d,(dx,dy) in [('UP',(0,-1)),('DOWN',(0,1)),('LEFT',(-1,0)),('RIGHT',(1,0))]:
        n=(x+dx,y+dy)
        if n not in prev and walk(*n): prev[n]=p; via[n]=d; q.append(n)
if (tx,ty) not in prev:
    result={'success':False,'start':start,'target':(tx,ty),'location':loc,'reason':'no path found'}
else:
    route=[]; p=(tx,ty)
    while p!=start: route.append((via[p],p)); p=prev[p]
    route.reverse()
    done=[]; reason='checkpoint limit reached'; current=start
    for btn, expected in route[:limit]:
        fresh=tools['get_game_state']()
        if not mode_overworld(fresh): reason='not overworld/interruption'; break
        if fresh.get('location') != loc: reason='location changed'; break
        pos=coord(fresh.get('player_position'))
        if pos != current: current=pos; reason='position changed before action'; break
        tools['press_buttons'](buttons=[btn], reasoning=f'BFS step toward ({tx},{ty}); expect {expected}')
        after=tools['get_game_state']()
        apos=coord(after.get('player_position'))
        if apos != expected:
            reason='movement not confirmed or interrupted'; current=apos; break
        done.append({'button':btn,'position':apos}); current=apos
    result={'success':True,'start':start,'target':(tx,ty),'location':loc,'steps_completed':len(done),'observed_position':current,'steps':done,'stopped_reason':reason}
