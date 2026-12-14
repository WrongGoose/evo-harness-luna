"""Live BFS Checkpoint Navigator

Executable local-map BFS navigator: recomputes shortest route to same-map coordinate each step, executes at most 3 tiles, and stops if no path, no displacement, dialogue/battle, or map change.

effectiveness: medium
"""
from collections import deque

tx, ty = args.get('x', 0), args.get('y', 0)
cap = min(max(int(args.get('max_moves', 3)), 0), 3)
moves = []
for _ in range(cap):
    s = tools['get_game_state']()
    txt = s.get('state_text', '')
    if 'Game State: overworld' not in txt:
        break
    d = tools['get_map_data']()
    loc = d.get('location')
    p = d.get('player', {})
    start = (p.get('x'), p.get('y'))
    if start == (tx, ty):
        break
    g = d.get('grid', [])
    if not g:
        break
    h, w = len(g), len(g[0])
    walk = set('.~DI')
    q = deque([start])
    prev = {start: None}
    while q:
        x, y = q.popleft()
        if (x, y) == (tx, ty):
            break
        for dx, dy, btn in [(0,-1,'UP'), (0,1,'DOWN'), (-1,0,'LEFT'), (1,0,'RIGHT')]:
            n = (x+dx, y+dy)
            if 0 <= n[0] < w and 0 <= n[1] < h and g[n[1]][n[0]] in walk and n not in prev:
                prev[n] = (x, y, btn)
                q.append(n)
    if (tx, ty) not in prev:
        break
    cur = (tx, ty)
    while prev[cur] is not None and prev[cur][0:2] != start:
        cur = prev[cur][0:2]
    if prev[cur] is None:
        break
    btn = prev[cur][2]
    tools['press_buttons'](buttons=[btn], reasoning=f'ANALYZE: Current overworld on {loc} at {start}; live BFS has a path to ({tx},{ty}). PLAN: Move {btn} one tile along the computed path, then recheck state.')
    after = tools['get_game_state']()
    apos = after.get('player_position', {})
    actual = (apos.get('x'), apos.get('y'))
    moves.append({'from': start, 'button': btn, 'reported': actual, 'location': after.get('location')})
    if after.get('location') != loc or 'Game State: overworld' not in after.get('state_text', '') or actual == start:
        break
result = {'target': (tx,ty), 'moves': moves, 'count': len(moves)}
