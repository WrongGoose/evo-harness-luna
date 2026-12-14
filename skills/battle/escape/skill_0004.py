"""Escape Wild Battle and Resume Route

Escape an optional wild battle by advancing the encounter text, navigating the battle menu to RUN, confirming the escape, and dismissing the success message before resuming overworld navigation. The sequence was successful against both Ekans and Rattata.

effectiveness: high
"""
sequence = [
    (['A'], 'Acknowledge the wild encounter and open the battle command menu.'),
    (['DOWN'], 'Move the command cursor from FIGHT to ITEM.'),
    (['RIGHT'], 'Move the command cursor from ITEM to RUN.'),
    (['A'], 'Select RUN and attempt to escape the wild battle.'),
    (['A'], 'Dismiss the escape result message and return to the overworld.'),
]
observations = []
for buttons, reasoning in sequence:
    action_result = tools['press_buttons'](buttons=buttons, reasoning=reasoning)
    state = tools['get_game_state']()
    observations.append({
        'buttons': buttons,
        'action_result': action_result,
        'location': state.get('location'),
        'player_position': state.get('player_position'),
        'state_text': state.get('state_text'),
    })
result = {'sequence': observations}
