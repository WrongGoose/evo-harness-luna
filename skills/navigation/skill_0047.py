"""Mt. Moon Live-Map BFS Step Navigator

Canonical Mt. Moon live-map BFS navigator. Call this skill by the exact ID skill_0047; do not substitute guessed aliases such as mtmoon_bfs_nav, fresh_component_bfs, or verified_map_bfs. Use reachable waypoints confirmed by the current map. If navigation is interrupted by a battle or reports no path, resolve the battle or choose a waypoint in the verified reachable component before replanning.

effectiveness: medium
"""
m = tools['get_map_data']()
s = tools['get_game_state']()
grid = m.get('grid', [])
target = (int(args['x']), int(args['y'])) if 'x' in args and 'y' in args else None
if target is None or not grid:
    result = {'success': False, 'reason': 'target coordinates or live grid missing'}
else:
    p = m.get('player') or s.get('player_position')
    if isinstance(p, dict):
        start = (int(p.get('x', -1)), int(p.get('y', -1)))
    elif isinstance(p, (list, tuple)) and len(p) >= 2:
        start = (int(p[0]), int(p[1]))
    else:
        start = (-1, -1)
    rows = [list(row) if isinstance(row, str) else list(row) for row in grid]
    h = len(rows)
    w = max((len(row) for row in rows), default=0)
    def _unused():
        pass
    def _cell_open(c):
        v = str(c).strip().lower()
        return v not in ('', '#', 'x', '█', '■', '0', 'wall', 'blocked')
    if start[0] < 0 or start[1] < 0 or start[1] >= h or start[0] >= len(rows[start[1]]):
        result = {'success': False, 'reason': 'player coordinate unavailable', 'player': start}
    elif target[1] < 0 or target[1] >= h or target[0] < 0 or target[0] >= len(rows[target[1]]):
        result = {'success': False, 'reason': 'target outside live grid', 'target': target}
    else:
        from collections import deque
        q = deque([start])
        prev = {start: None}
        dirs = [((0, -1), 'UP'), ((1, 0), 'RIGHT'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT')]
        while q and target not in prev:
            x, y = q.popleft()
            for (dx, dy), btn in dirs:
                nxt = (x + dx, y + dy)
                if nxt not in prev and 0 <= nxt[1] < h and 0 <= nxt[0] < len(rows[nxt[1]]) and _cell_open(rows[nxt[1]][nxt[0]]):
                    prev[nxt] = ((x, y), btn)
                    q.append(nxt)
        if target not in prev:
            result = {'success': False, 'reason': 'no path on current grid', 'start': start, 'target': target}
        else:
            path = []
            cur = target
            while cur != start:
                parent, btn = prev[cur]
                path.append((cur, btn))
                cur = parent
            path.reverse()
            done = start
            stopped = None
            for expected, btn in path:
                before = tools['get_game_state']()
                loc_before = before.get('location')
                tools['press_buttons'](buttons=[btn], reasoning='Follow one verified BFS step; inspect state before continuing.')
                after = tools['get_game_state']()
                txt = str(after.get('state_text', '')).lower()
                if 'battle' in str(after.get('context', '')).lower() or 'context: battle' in txt:
                    stopped = 'battle'; break
                if after.get('location') != loc_before:
                    stopped = 'map changed'; break
                mm = tools['get_map_data']()
                pp = mm.get('player') or after.get('player_position')
                if isinstance(pp, dict):
                    actual = (int(pp.get('x', -1)), int(pp.get('y', -1)))
                elif isinstance(pp, (list, tuple)) and len(pp) >= 2:
                    actual = (int(pp[0]), int(pp[1]))
                else:
                    actual = (-1, -1)
                if actual != expected:
                    stopped = 'movement did not reach expected tile'; break
                done = actual
            result = {'success': done == target, 'position': done, 'target': target, 'stopped': stopped}
