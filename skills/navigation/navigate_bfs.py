"""BFS navigation

Navigate to a reachable coordinate on the current map using live-grid BFS. Recheck state and replan after each step; stop for an explicitly detected battle, map transition, or blocked movement. Do not infer battle mode from stale diagnostics.

effectiveness: medium
"""
import collections

# Read fresh state and map. Only stop for a battle when the live state explicitly says one is active.
gs = tools['get_game_state']()
md = tools['get_map_data']()
state_text = str(gs.get('state_text', '')).lower()
context = str(gs.get('context', '')).lower()
if context == 'battle' or 'wild ' in state_text and ' appeared' in state_text or 'trainer wants to fight' in state_text:
    result = {'success': False, 'stopped_reason': 'Battle explicitly detected; resolve or escape before navigating'}
else:
    def pos_xy(value):
        if isinstance(value, dict):
            x = value.get('x', value.get('X'))
            y = value.get('y', value.get('Y'))
            if x is not None and y is not None:
                return (int(x), int(y))
        if isinstance(value, (list, tuple)) and len(value) >= 2:
            return (int(value[0]), int(value[1]))
        return None

    start = pos_xy(gs.get('player_position')) or pos_xy(md.get('player'))
    target = (int(args['x']), int(args['y']))
    grid = md.get('grid', [])
    rows = [list(row) if isinstance(row, str) else list(row) for row in grid]
    height = len(rows)
    width = max((len(row) for row in rows), default=0)
    walls = set('#Xx█▓ ')

    def walkable(x, y):
        if y < 0 or y >= height or x < 0 or x >= len(rows[y]):
            return False
        cell = rows[y][x]
        if isinstance(cell, (int, float)):
            return cell == 0
        text = str(cell)
        return text not in walls and text.lower() not in ('wall', 'blocked', 'void')

    max_moves = int(args.get('max_moves', 200))
    completed = 0
    stopped = None
    while start is not None and start != target and completed < max_moves:
        md = tools['get_map_data']()
        gs = tools['get_game_state']()
        live_context = str(gs.get('context', '')).lower()
        live_text = str(gs.get('state_text', '')).lower()
        if live_context == 'battle' or 'wild ' in live_text and ' appeared' in live_text or 'trainer wants to fight' in live_text:
            stopped = 'Battle explicitly detected; resolve or escape before navigating'
            break
        live_pos = pos_xy(gs.get('player_position')) or pos_xy(md.get('player'))
        if live_pos is not None:
            start = live_pos
        if str(gs.get('location', '')) != str(md.get('location', gs.get('location', ''))):
            stopped = 'Map transition detected'
            break
        grid = md.get('grid', [])
        rows = [list(row) if isinstance(row, str) else list(row) for row in grid]
        queue = collections.deque([start])
        previous = {start: None}
        while queue and target not in previous:
            x, y = queue.popleft()
            for nxt in ((x, y - 1), (x + 1, y), (x, y + 1), (x - 1, y)):
                if nxt not in previous and walkable(nxt[0], nxt[1]):
                    previous[nxt] = (x, y)
                    queue.append(nxt)
        if target not in previous:
            stopped = 'No path to target on current live grid'
            break
        step = target
        while previous[step] != start:
            step = previous[step]
        dx, dy = step[0] - start[0], step[1] - start[1]
        button = 'UP' if dy < 0 else 'DOWN' if dy > 0 else 'LEFT' if dx < 0 else 'RIGHT'
        old_location = gs.get('location')
        tools['press_buttons'](buttons=[button], reasoning='BFS next adjacent step toward requested waypoint; recheck live state after movement.')
        completed += 1
        gs_after = tools['get_game_state']()
        md_after = tools['get_map_data']()
        after = pos_xy(gs_after.get('player_position')) or pos_xy(md_after.get('player'))
        if gs_after.get('location') != old_location:
            stopped = 'Map transition detected'
            break
        if after == start:
            stopped = 'Movement did not change position; stopping to avoid a loop'
            break
        if after is not None:
            start = after

    result = {'success': start == target, 'start': pos_xy(gs.get('player_position')) or pos_xy(md.get('player')), 'target': target, 'position': start, 'steps_completed': completed, 'stopped_reason': stopped or ('Target reached' if start == target else 'Maximum moves reached')}
