"""BFS navigation

BFS navigation works for reachable in-map targets and successfully reached map edges. It may stop when a tile is blocked or when a wild encounter interrupts movement; handle battles first, then re-check the current map and position before replanning.

effectiveness: medium
"""
map_data = tools['get_map_data']()
state = tools['get_game_state']()
grid = map_data.get('grid', [])
rows = [list(row) if isinstance(row, str) else list(row) for row in grid]


def coord(value):
    if isinstance(value, dict):
        if 'x' in value and 'y' in value:
            return (int(value['x']), int(value['y']))
        if 'position' in value:
            return coord(value['position'])
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        try:
            return (int(value[0]), int(value[1]))
        except (TypeError, ValueError):
            return None
    return None

start = coord(map_data.get('player')) or coord(state.get('player_position'))
target = (args.get('x'), args.get('y'))
try:
    target = (int(target[0]), int(target[1]))
except (TypeError, ValueError):
    result = {'success': False, 'error': 'Target x and y must be integers'}
else:
    height = len(rows)
    width = max((len(row) for row in rows), default=0)
    if start is None:
        result = {'success': False, 'error': 'Could not determine player position'}
    elif not rows or not (0 <= target[0] < width and 0 <= target[1] < height):
        result = {'success': False, 'error': 'Target is outside the map grid', 'target': list(target), 'start': list(start)}
    else:
        blocked_chars = {'#', 'P', '█', '▓', 'X'}
        objects = map_data.get('objects', [])
        object_tiles = set()
        if isinstance(objects, list):
            for obj in objects:
                p = coord(obj)
                if p is not None:
                    object_tiles.add(p)
        warps = map_data.get('warps', [])
        warp_tiles = set()
        if isinstance(warps, list):
            for warp in warps:
                p = coord(warp)
                if p is not None:
                    warp_tiles.add(p)

        def walkable(x, y):
            if not (0 <= y < height and 0 <= x < len(rows[y])):
                return False
            if (x, y) in object_tiles and (x, y) != target:
                return False
            tile = str(rows[y][x])
            if tile in blocked_chars and (x, y) not in warp_tiles:
                return False
            return True

        from collections import deque
        queue = deque([start])
        previous = {start: None}
        directions = [((0, -1), 'UP'), ((0, 1), 'DOWN'), ((-1, 0), 'LEFT'), ((1, 0), 'RIGHT')]
        while queue and target not in previous:
            x, y = queue.popleft()
            for (dx, dy), button in directions:
                nxt = (x + dx, y + dy)
                if nxt not in previous and (nxt == target or walkable(nxt[0], nxt[1])):
                    previous[nxt] = ((x, y), button)
                    queue.append(nxt)

        if target not in previous:
            result = {'success': False, 'target': list(target), 'start': list(start), 'arrived': False, 'error': 'No walkable path found'}
        else:
            path = []
            node = target
            while node != start:
                parent, button = previous[node]
                path.append((node, button))
                node = parent
            path.reverse()
            current = start
            initial_location = state.get('location')
            stopped = None
            for expected, button in path:
                tools['press_buttons'](buttons=[button], reasoning='Follow the next verified BFS step toward the requested map coordinate.')
                new_state = tools['get_game_state']()
                new_pos = coord(new_state.get('player_position'))
                new_location = new_state.get('location')
                if initial_location is not None and new_location is not None and new_location != initial_location:
                    stopped = 'Map transition occurred'
                    current = new_pos or expected
                    break
                if new_pos is None:
                    stopped = 'Could not verify player position after movement'
                    break
                if new_pos == current:
                    stopped = 'Movement did not change position; likely blocked'
                    break
                current = new_pos
                if current != expected:
                    stopped = 'Observed position differs from planned step'
                    break
            result = {'success': current == target, 'target': list(target), 'final': list(current), 'arrived': current == target, 'steps_planned': len(path)}
            if stopped:
                result['stopped_reason'] = stopped
