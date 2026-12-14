"""Escape Wild Battle and Resume Route

Escape an optional wild encounter, advance through the battle introduction and command menu to RUN, dismiss the success message, and verify overworld control before resuming the route.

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
