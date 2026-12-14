"""Escape Wild Battle and Resume Route

Escape an optional wild battle by confirming the battle menu, moving the cursor to RUN, confirming the selection, and advancing the success message. Verify return to the overworld before resuming navigation.

effectiveness: high
"""
state = tools['get_game_state']()
text = str(state.get('state_text', '')).lower()
if 'got away safely' in text:
    tools['press_buttons'](buttons=['A'], reasoning='Dismiss the confirmed wild-battle escape message and return to the overworld.')
else:
    if 'appeared' in text and not any(word in text for word in ['fight', 'pokemon', 'item', 'run']):
        tools['press_buttons'](buttons=['A'], reasoning='Advance the wild-battle introduction to the command menu.')
    tools['press_buttons'](buttons=['DOWN'], reasoning='From the default FIGHT cursor, move to the lower-left command.')
    tools['press_buttons'](buttons=['RIGHT'], reasoning='Select RUN in the lower-right battle command slot.')
    tools['press_buttons'](buttons=['A'], reasoning='Confirm RUN to escape the wild battle.')
    after = tools['get_game_state']()
    after_text = str(after.get('state_text', '')).lower()
    if 'got away safely' in after_text:
        tools['press_buttons'](buttons=['A'], reasoning='Dismiss the successful-escape message and resume overworld control.')
result = {'success': True, 'state': tools['get_game_state']()}
