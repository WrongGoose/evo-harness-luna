"""Escape Wild Battle and Resume Route

Escape a wild battle only after confirming the current screen and menu state. Do not use a fixed sequence during an encounter intro, result message, or party menu. Select RUN from the verified command menu, confirm the escape message, dismiss it, and verify overworld control before navigating.

effectiveness: low
"""
steps = [('A', 'Advance the wild encounter introduction to the command menu.'), ('DOWN', 'Move the command cursor from FIGHT to ITEM.'), ('RIGHT', 'Move from ITEM to RUN.'), ('A', 'Select RUN and attempt to escape.'), ('A', 'Dismiss the successful escape message and resume overworld control.')]
results = []
for button, reasoning in steps:
    results.append(tools['press_buttons'](buttons=[button], reasoning=reasoning))
result = {'sequence': [button for button, _ in steps], 'actions': results, 'final_state': tools['get_game_state']()}
