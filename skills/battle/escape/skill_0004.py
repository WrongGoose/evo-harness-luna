"""Escape Wild Battle and Resume Route

Escape an optional wild battle by selecting RUN from the visible battle menu, confirm the escape, and dismiss the success message before resuming overworld navigation. The sequence succeeded against wild Zubat twice in this trajectory.

effectiveness: high
"""
steps = [('A', 'Advance the wild encounter introduction to the command menu.'), ('DOWN', 'Move the command cursor from FIGHT to ITEM.'), ('RIGHT', 'Move from ITEM to RUN.'), ('A', 'Select RUN and attempt to escape.'), ('A', 'Dismiss the successful escape message and resume overworld control.')]
results = []
for button, reasoning in steps:
    results.append(tools['press_buttons'](buttons=[button], reasoning=reasoning))
result = {'sequence': [button for button, _ in steps], 'actions': results, 'final_state': tools['get_game_state']()}
