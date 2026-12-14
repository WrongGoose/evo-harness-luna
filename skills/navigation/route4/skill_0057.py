"""Route 4 Western Gap to Mt. Moon 1F Entrance

Replanned Route 4 navigation toward the Mt. Moon entrance at (18,5). Each invocation uses the live map to find a path and makes only one move, so rerun it after verifying the resulting position. If map encoding or coordinates are not compatible with the live grid, stop rather than guessing.

effectiveness: low
"""
m = tools['get_map_data']()
s = tools['get_game_state']()
grid = m.get('grid') or []
if not grid:
    result = {'success': False, 'reason': 'No live grid available; no movement made.'}
else:
    # Accept either a list of strings or a list of character rows.
    rows = [list(r) if isinstance(r, str) else list(r) for r in grid]
    h = len(rows)
    w = max((len(r) for r in rows), default=0)
    p = s.get('player_position')
    if p is None:
        p = m.get('player')
    if isinstance(p, dict):
        x, y = p.get('x'), p.get('y')
    elif isinstance(p, (list, tuple)) and len(p) >= 2:
        x, y = p[0], p[1]
    else:
        x = y = None
    tx = int(args.get('x', 18))
    ty = int(args.get('y', 5))
    if x is None or y is None or not (0 <= int(y) < h and 0 <= int(x) < len(rows[int(y)])):
        result = {'success': False, 'reason': 'Player coordinates do not align with the live grid; no movement made.', 'player': p}
    else:
        x, y = int(x), int(y)
        if (x, y) == (tx, ty):
            result = {'success': True, 'arrived': True, 'position': [x, y]}
        elif not (0 <= ty < h and 0 <= tx < len(rows[ty])):
            result = {'success': False, 'reason': 'Target is outside the live grid; no movement made.', 'target': [tx, ty]}
        else:
            # Treat common wall and water glyphs as blocked; the player tile and
            # other symbols remain traversable. Replanning limits the impact of
            # imperfect map glyph assumptions to a single verified step.
            blocked = set('#Xx~≈░█')
            def open_tile(px, py):
                return 0 <= py < h and 0 <= px < len(rows[py]) and rows[py][px] not in blocked
            from collections import deque
            q = deque([(x, y)])
            prev = {(x, y): None}
            dirs = [(-1, 0, 'LEFT'), (1, 0, 'RIGHT'), (0, -1, 'UP'), (0, 1, 'DOWN')]
            while q and (tx, ty) not in prev:
                cx, cy = q.popleft()
                for dx, dy, button in dirs:
                    nx, ny = cx + dx, cy + dy
                    if (nx, ny) not in prev and open_tile(nx, ny):
                        prev[(nx, ny)] = ((cx, cy), button)
                        q.append((nx, ny))
            if (tx, ty) not in prev:
                result = {'success': False, 'reason': 'No path found in the current live-grid interpretation; no movement made.', 'position': [x, y], 'target': [tx, ty]}
            else:
                node = (tx, ty)
                while prev[node][0] != (x, y):
                    node = prev[node][0]
                button = prev[node][1]
                tools['press_buttons'](buttons=[button], reasoning='Take one live-grid BFS step toward the Route 4 Mt. Moon entrance; verify the new position before replanning.')
                after = tools['get_game_state']()
                result = {'success': True, 'button': button, 'target': [tx, ty], 'after': after}
