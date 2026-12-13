"""Escape Wild Battle and Resume Route

Escape an optional wild battle by advancing the encounter text, selecting RUN from the command menu (FIGHT → ITEM → RUN), confirming it, then dismissing the escape message. Verify overworld control before resuming navigation.

effectiveness: high
"""
state = tools['get_game_state']()
t = str(state.get('state_text', '')).lower()
if 'got away safely' in t:
    tools['press_buttons'](buttons=['A'], reasoning='Dismiss the successful wild-battle escape message.')
else:
    # The observed wild-battle menu defaults to FIGHT; opening narration must first be advanced.
    if not ('fight' in t and 'run' in t):
        tools['press_buttons'](buttons=['A'], reasoning='Advance wild encounter narration to the battle command menu.')
    tools['press_buttons'](buttons=['DOWN'], reasoning='Move from the default FIGHT cursor to ITEM.')
    tools['press_buttons'](buttons=['RIGHT'], reasoning='Move from ITEM to RUN.')
    tools['press_buttons'](buttons=['A'], reasoning='Select RUN to flee the wild encounter.')
    after = tools['get_game_state']()
    after_text = str(after.get('state_text', '')).lower()
    if 'got away safely' in after_text:
        tools['press_buttons'](buttons=['A'], reasoning='Dismiss the successful escape message and resume overworld travel.')
result = tools['get_game_state']()
