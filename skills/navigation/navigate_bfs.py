"""BFS navigation

Make one live-grid, obstacle-aware step toward a target and replan from the resulting position. Treat “No path found” as a terminal result for that target from the current connected component: do not retry the same target without new map evidence or a component transition. Verify the live position after each step because reported planned positions and displayed state can lag.

effectiveness: medium
"""
state = tools['get_game_state']()
map_data = tools['get_map_data']()
grid = map_data.get('grid', [])
if not grid:
    result = {'success': False, 'reason': 'No live grid available'}
else:
    grid = [list(row) if isinstance(row, str) else list(row) for row in grid]
    height = len(grid)
    width = max((len(row) for row in grid), default=0)
    pos = state.get('player_position', map_data.get('player'))
    if isinstance(pos, dict):
        pos = [pos.get('x'), pos.get('y')]
    if not (isinstance(pos, (list, tuple)) and len(pos) >= 2):
        result = {'success': False, 'reason': 'Could not determine player position', 'state': state}
    else:
        start = (int(pos[0]), int(pos[1]))
        target = args.get('target')
        if isinstance(target, dict):
            target = [target.get('x'), target.get('y')]
        if not (isinstance(target, (list, tuple)) and len(target) >= 2):
            if args.get('x') is not None and args.get('y') is not None:
                target = [args.get('x'), args.get('y')]
            else:
                match = re.search(r'target\s*[:=]?\s*\(?\s*(\d+)\s*,\s*(\d+)\s*\)?', str(args.get('reasoning', '')), re.I)
                target = [int(match.group(1)), int(match.group(2))] if match else None
        if target is None:
            result = {'success': False, 'reason': 'Provide target=[x,y], x/y, or a target coordinate in reasoning'}
        else:
            goal = (int(target[0]), int(target[1]))
            blocked = set(['#', 'X', 'x', '█', '▓', '~', ' '])
            def walkable(x, y):
                return 0 <= y < height and 0 <= x < len(grid[y]) and str(grid[y][x]) not in blocked
            if not walkable(goal[0], goal[1]):
                result = {'success': False, 'reason': 'Target is blocked or outside the current grid', 'position': list(start), 'target': list(goal)}
            else:
                from collections import deque
                queue = deque([start])
                parent = {start: None}
                direction = {(0, -1): 'UP', (0, 1): 'DOWN', (-1, 0): 'LEFT', (1, 0): 'RIGHT'}
                while queue and goal not in parent:
                    x, y = queue.popleft()
                    for dx, dy in [(0, -1), (0, 1), (-1, 0), (1, 0)]:
                        nxt = (x + dx, y + dy)
                        if nxt not in parent and walkable(nxt[0], nxt[1]):
                            parent[nxt] = ((x, y), direction[(dx, dy)])
                            queue.append(nxt)
                if goal not in parent:
                    result = {'success': False, 'reason': 'No path found on current grid', 'position': list(start), 'target': list(goal)}
                elif start == goal:
                    result = {'success': True, 'reason': 'Already at target', 'position': list(start), 'target': list(goal)}
                else:
                    node = goal
                    while parent[node][0] != start:
                        node = parent[node][0]
                    button = parent[node][1]
                    old_location = state.get('location')
                    tools['press_buttons'](buttons=[button], reasoning='Take one BFS-planned step on the current live grid; replan after checking the resulting state.')
                    fresh = tools['get_game_state']()
                    new_pos = fresh.get('player_position')
                    if isinstance(new_pos, dict):
                        new_pos = [new_pos.get('x'), new_pos.get('y')]
                    moved = fresh.get('location') != old_location or new_pos != list(start)
                    result = {'success': bool(moved), 'reason': 'One verified step completed; call again to replan' if moved else 'Position unchanged after planned step', 'planned_step': list(node), 'button': button, 'position': new_pos, 'location': fresh.get('location'), 'target': list(goal)}
