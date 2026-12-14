"""Cerulean City Lower Lane to Gym Entrance

Navigate toward a supplied Cerulean City coordinate by recomputing a BFS route from the live map after each tile. Verify each move and stop immediately if it fails to make progress; do not repeat known dead-end moves.

effectiveness: low
"""
state = tools['get_game_state']()
map_data = tools['get_map_data']()
target = (int(args.get('x', 30)), int(args.get('y', 19)))
max_steps = int(args.get('max_steps', 80))

for step in range(max_steps):
    state = tools['get_game_state']()
    map_data = tools['get_map_data']()
    pos = state.get('player_position') or map_data.get('player')
    if isinstance(pos, dict):
        start = (int(pos.get('x', -1)), int(pos.get('y', -1)))
    elif isinstance(pos, (list, tuple)) and len(pos) >= 2:
        start = (int(pos[0]), int(pos[1]))
    else:
        result = {'success': False, 'reason': 'Could not read player coordinates', 'state': state}
        break

    if start == target:
        result = {'success': True, 'position': start, 'steps': step}
        break

    grid = map_data.get('grid') or []
    if not grid or start[1] < 0 or start[1] >= len(grid) or start[0] < 0 or start[0] >= len(grid[start[1]]):
        result = {'success': False, 'reason': 'Live grid does not cover player coordinates', 'position': start, 'dimensions': map_data.get('dimensions')}
        break

    height = len(grid)
    width = min(len(row) for row in grid)
    blocked = set('#Xx█▓▒|─━ ')
    directions = [((0, -1), 'UP'), ((1, 0), 'RIGHT'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT')]
    queue = [start]
    parent = {start: None}
    first_button = {}
    head = 0
    while head < len(queue) and target not in parent:
        here = queue[head]
        head += 1
        for (dx, dy), button in directions:
            nxt = (here[0] + dx, here[1] + dy)
            x, y = nxt
            if nxt in parent or x < 0 or y < 0 or y >= height or x >= len(grid[y]):
                continue
            cell = grid[y][x]
            if nxt != target and cell in blocked:
                continue
            parent[nxt] = here
            first_button[nxt] = button if here == start else first_button[here]
            queue.append(nxt)

    if target not in parent:
        result = {'success': False, 'reason': 'No route found in current live grid', 'position': start, 'target': target, 'dimensions': map_data.get('dimensions')}
        break

    button = first_button[target]
    tools['press_buttons'](buttons=[button], reasoning='Follow one live-grid BFS step toward the target; re-read position and map before planning another step.')
    after = tools['get_game_state']()
    after_pos = after.get('player_position')
    if isinstance(after_pos, dict):
        arrived = (int(after_pos.get('x', -1)), int(after_pos.get('y', -1)))
    elif isinstance(after_pos, (list, tuple)) and len(after_pos) >= 2:
        arrived = (int(after_pos[0]), int(after_pos[1]))
    else:
        after_map = tools['get_map_data']()
        after_pos = after_map.get('player')
        if isinstance(after_pos, dict):
            arrived = (int(after_pos.get('x', -1)), int(after_pos.get('y', -1)))
        elif isinstance(after_pos, (list, tuple)) and len(after_pos) >= 2:
            arrived = (int(after_pos[0]), int(after_pos[1]))
        else:
            result = {'success': False, 'reason': 'Could not verify movement', 'attempted': button, 'state': after}
            break
    expected_delta = {'UP': (0, -1), 'RIGHT': (1, 0), 'DOWN': (0, 1), 'LEFT': (-1, 0)}[button]
    expected = (start[0] + expected_delta[0], start[1] + expected_delta[1])
    if arrived != expected:
        result = {'success': False, 'reason': 'Move did not reach the expected adjacent tile; stopped to prevent loops', 'position': arrived, 'expected': expected, 'button': button, 'state': after}
        break
else:
    result = {'success': False, 'reason': 'Step limit reached', 'position': start, 'target': target}
