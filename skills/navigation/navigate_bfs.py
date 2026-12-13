"""BFS navigation

Live-grid BFS navigation with one-step execution, position verification, and replanning after blocked moves. Stops when the target is unreachable in the current map component or a map transition occurs.

effectiveness: medium
"""
import re
from collections import deque

raw_target = args.get('target')
if isinstance(raw_target, (list, tuple)) and len(raw_target) >= 2:
    tx, ty = int(raw_target[0]), int(raw_target[1])
else:
    tx = args.get('x', args.get('target_x'))
    ty = args.get('y', args.get('target_y'))
    if tx is None or ty is None:
        result = {'success': False, 'reason': 'Target coordinates required (x/y or target).'}
    else:
        tx, ty = int(tx), int(ty)

if 'result' not in globals() or not isinstance(result, dict) or 'reason' not in result:
    max_steps = max(1, min(int(args.get('max_steps', 40)), 100))
    blocked_edges = set()
    directions = [(0, -1, 'UP', '^'), (1, 0, 'RIGHT', '>'), (0, 1, 'DOWN', 'v'), (-1, 0, 'LEFT', '<')]
    initial_state = tools['get_game_state']()
    initial_map = tools['get_map_data']()
    initial_location = initial_state.get('location', initial_map.get('location'))
    rows = initial_map.get('grid', [])
    rows = [''.join(r) if isinstance(r, (list, tuple)) else str(r) for r in rows]
    coord_from = lambda p: (int(p.get('x', p.get('column'))), int(p.get('y', p.get('row')))) if isinstance(p, dict) and p.get('x', p.get('column')) is not None and p.get('y', p.get('row')) is not None else (int(p[0]), int(p[1])) if isinstance(p, (list, tuple)) and len(p) >= 2 else None
    current = coord_from(initial_map.get('player')) or coord_from(initial_state.get('player_position'))
    if current is None:
        match = re.search(r'Coords:\s*\[(-?\d+),\s*(-?\d+)\]', initial_state.get('state_text', ''))
        current = (int(match.group(1)), int(match.group(2))) if match else None

    completed = 0
    stop_reason = None
    if current is None:
        result = {'success': False, 'reason': 'Could not determine live player coordinates.'}
    elif not rows or current[1] < 0 or current[1] >= len(rows) or current[0] < 0 or current[0] >= len(rows[current[1]]):
        result = {'success': False, 'start': list(current), 'target': [tx, ty], 'reason': 'Live grid does not cover the player coordinates; refusing speculative movement.'}
    else:
        while completed < max_steps and current != (tx, ty):
            md = tools['get_map_data']()
            st = tools['get_game_state']()
            loc = st.get('location', md.get('location'))
            if initial_location is not None and loc is not None and loc != initial_location:
                stop_reason = 'Map transition detected; recheck target on the new map.'
                break
            rows = md.get('grid', [])
            rows = [''.join(r) if isinstance(r, (list, tuple)) else str(r) for r in rows]
            live = coord_from(md.get('player')) or coord_from(st.get('player_position'))
            if live is None:
                match = re.search(r'Coords:\s*\[(-?\d+),\s*(-?\d+)\]', st.get('state_text', ''))
                live = (int(match.group(1)), int(match.group(2))) if match else None
            if live is None:
                stop_reason = 'Could not verify live coordinates.'
                break
            current = live
            if current == (tx, ty):
                break
            if current[1] < 0 or current[1] >= len(rows) or current[0] < 0 or current[0] >= len(rows[current[1]]) or ty < 0 or ty >= len(rows) or tx < 0 or tx >= len(rows[ty]):
                stop_reason = 'Target or player is outside the live grid.'
                break

            q = deque([(current, [])])
            seen = {current}
            route = None
            while q:
                (cx, cy), path = q.popleft()
                if (cx, cy) == (tx, ty):
                    route = path
                    break
                source = rows[cy][cx]
                for dx, dy, button, arrow in directions:
                    nx, ny = cx + dx, cy + dy
                    edge = ((cx, cy), (nx, ny))
                    if edge in blocked_edges or (nx, ny) in seen or ny < 0 or ny >= len(rows) or nx < 0 or nx >= len(rows[ny]):
                        continue
                    tile = rows[ny][nx]
                    if tile in '#X█▓▒' or (source in '^v<>' and source != arrow):
                        continue
                    seen.add((nx, ny))
                    q.append(((nx, ny), path + [(button, (nx, ny))]))
            if route is None or not route:
                stop_reason = 'Target is not reachable on the current live grid.'
                break

            button, expected = route[0]
            tools['press_buttons'](buttons=[button], reasoning='Live-grid BFS: take one planned step, then verify coordinates and replan if movement is blocked.')
            completed += 1
            after_state = tools['get_game_state']()
            after_map = tools['get_map_data']()
            after_loc = after_state.get('location', after_map.get('location'))
            if initial_location is not None and after_loc is not None and after_loc != initial_location:
                stop_reason = 'Map transition detected; verify the destination before continuing.'
                break
            actual = coord_from(after_map.get('player')) or coord_from(after_state.get('player_position'))
            if actual is None:
                match = re.search(r'Coords:\s*\[(-?\d+),\s*(-?\d+)\]', after_state.get('state_text', ''))
                actual = (int(match.group(1)), int(match.group(2))) if match else None
            if actual is None:
                stop_reason = 'Movement could not be verified.'
                break
            if actual == current:
                blocked_edges.add((current, expected))
            else:
                current = actual

        if current == (tx, ty):
            result = {'success': True, 'start': list(coord_from(initial_map.get('player')) or current), 'target': [tx, ty], 'position': list(current), 'steps_completed': completed, 'stopped_reason': 'Target reached and verified'}
        else:
            result = {'success': False, 'target': [tx, ty], 'position': list(current), 'steps_completed': completed, 'reason': stop_reason or 'Step limit reached before target.'}
