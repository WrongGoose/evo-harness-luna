"""Mt. Moon B2F East Corridor Verified Advance

From the Mt. Moon B2F lower corridor at y=27, advance east to x=27, then go north to (27,24) in the eastern chamber. Verifies each tile and stops safely if an encounter or unexpected movement occurs.

effectiveness: medium
"""
state = tools['get_game_state']()
def coord(value):
    if isinstance(value, dict):
        return [int(value.get('x', value.get('col', -1))), int(value.get('y', value.get('row', -1)))]
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        return [int(value[0]), int(value[1])]
    return [-1, -1]
pos = coord(state.get('player_position'))
location = state.get('location')
steps = 0
reason = 'route complete'
while pos != [27, 24] and steps < 30:
    state = tools['get_game_state']()
    text = str(state.get('state_text', '')).lower()
    if any(word in text for word in ('wild ', 'trainer', 'fight', 'battle')):
        reason = 'battle detected; escape or resolve it, then rerun from the verified position'
        break
    pos = coord(state.get('player_position'))
    if state.get('location') != location:
        reason = 'unexpected map transition'
        break
    if pos[1] == 27 and pos[0] < 27:
        button = 'RIGHT'
    elif pos == [27, 27] or (pos[0] == 27 and 24 < pos[1] <= 27):
        button = 'UP'
    else:
        reason = 'not on the expected B2F lower-corridor route; reposition before rerunning'
        break
    old_pos = pos[:]
    tools['press_buttons'](buttons=[button], reasoning='Advance one verified Mt. Moon B2F corridor tile, then inspect state before continuing.')
    steps += 1
    state = tools['get_game_state']()
    pos = coord(state.get('player_position'))
    if state.get('location') != location:
        reason = 'map transition detected'
        break
    if pos == old_pos:
        reason = 'movement stalled or encounter started; inspect state before continuing'
        break
result = {'success': pos == [27, 24], 'position': pos, 'steps_completed': steps, 'stopped_reason': reason}
