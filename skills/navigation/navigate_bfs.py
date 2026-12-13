"""BFS navigation

Fresh-state BFS navigator for reachable same-map targets. Plans from the live grid, performs at most one directional press per call, and verifies the resulting state and position. Stops on battle, map transition, blockage, or missing path; call again after resolving interruptions.

effectiveness: low
"""
state = tools['get_game_state']()
text = str(state.get('state_text', '')).lower()
context = str(state.get('context', '')).lower()
if 'battle' in context or 'battle' in text:
    result = {'success': False, 'reason': 'Battle state; resolve it before navigating'}
else:
    map_data = tools['get_map_data']()
    grid = map_data.get('grid', [])
    pos = state.get('player_position') or map_data.get('player')
    if isinstance(pos, dict):
        start = (int(pos.get('x', -1)), int(pos.get('y', -1)))
    elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
        start = (int(pos[0]), int(pos[1]))
    else:
        start = (-1, -1)
    target_arg = args.get('target')
    if isinstance(target_arg, dict):
        goal = (int(target_arg.get('x', args.get('x', -1))), int(target_arg.get('y', args.get('y', -1))))
    elif isinstance(target_arg, (list, tuple)) and len(target_arg) >= 2:
        goal = (int(target_arg[0]), int(target_arg[1]))
    else:
        goal = (int(args.get('x', -1)), int(args.get('y', -1)))
    rows = [list(row) if isinstance(row, str) else list(row) for row in grid]
    height = len(rows)
    width = max((len(row) for row in rows), default=0)
    if start[0] < 0 or start[1] < 0 or goal[0] < 0 or goal[1] < 0 or not rows:
        result = {'success': False, 'reason': 'Missing usable player position, target, or grid', 'position': start, 'target': goal}
    elif start == goal:
        result = {'success': True, 'position': start, 'target': goal, 'moves': 0}
    else:
        blocked = set('#Xx█■┼')
        queue = [start]
        previous = {start: None}
        direction_for = {}
        head = 0
        while head < len(queue) and goal not in previous:
            x, y = queue[head]
            head += 1
            for dx, dy, button in ((0, -1, 'UP'), (1, 0, 'RIGHT'), (0, 1, 'DOWN'), (-1, 0, 'LEFT')):
                nx, ny = x + dx, y + dy
                if nx < 0 or ny < 0 or ny >= height or nx >= len(rows[ny]) or (nx, ny) in previous:
                    continue
                tile = str(rows[ny][nx])
                if tile in blocked:
                    continue
                previous[(nx, ny)] = (x, y)
                direction_for[(nx, ny)] = button
                queue.append((nx, ny))
        if goal not in previous:
            result = {'success': False, 'reason': 'No path found on current grid', 'position': start, 'target': goal}
        else:
            step = goal
            while previous[step] != start:
                step = previous[step]
            button = direction_for[step]
            before_location = state.get('location')
            tools['press_buttons'](buttons=[button], reasoning='Take one BFS-planned step; verify fresh state before continuing.')
            after = tools['get_game_state']()
            after_text = str(after.get('state_text', '')).lower()
            after_context = str(after.get('context', '')).lower()
            after_pos = after.get('player_position')
            if isinstance(after_pos, dict):
                end = (int(after_pos.get('x', -1)), int(after_pos.get('y', -1)))
            elif isinstance(after_pos, (list, tuple)) and len(after_pos) >= 2:
                end = (int(after_pos[0]), int(after_pos[1]))
            else:
                end = None
            if 'battle' in after_context or 'battle' in after_text:
                result = {'success': False, 'reason': 'Battle interruption; resolve it and replan from fresh state', 'planned_step': step, 'position': end}
            elif after.get('location') != before_location:
                result = {'success': False, 'reason': 'Map transition; replan on the new map', 'planned_step': step, 'location': after.get('location'), 'position': end}
            elif end is not None and end == start:
                result = {'success': False, 'reason': 'Movement did not change position; step may be blocked', 'planned_step': step, 'position': end}
            elif end is not None:
                result = {'success': end == goal, 'reason': 'Target reached' if end == goal else 'One verified step completed; call again to replan', 'position': end, 'target': goal, 'moves': 1}
            else:
                result = {'success': False, 'reason': 'Could not verify position after movement; inspect fresh state before continuing', 'planned_step': step}
