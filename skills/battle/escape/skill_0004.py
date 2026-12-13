"""Escape Wild Battle and Resume Route

Escape an optional wild battle by advancing to and inspecting the command menu, selecting RUN from the visible menu, and dismissing the confirmed escape message. Do not assume a fixed button sequence succeeded; verify the result before resuming overworld navigation.

effectiveness: medium
"""
state = tools['get_game_state']()
text = str(state.get('state_text', '')).lower()
actions = []

# Advance an encounter intro or a battle result message only until the
# command menu is visible. Stop rather than blindly issuing menu inputs.
for _ in range(4):
    if 'got away safely' in text:
        tools['press_buttons'](buttons=['A'], reasoning='Dismiss the verified wild-battle escape message.')
        actions.append('dismiss_escape_message')
        text = str(tools['get_game_state']().get('state_text', '')).lower()
        result = {'success': True, 'escaped': True, 'actions': actions, 'final_state': text}
        break
    if 'fight' in text and 'run' in text:
        tools['press_buttons'](buttons=['DOWN'], reasoning='Move from FIGHT to ITEM on the visible wild-battle command menu.')
        actions.append('down_to_item')
        text = str(tools['get_game_state']().get('state_text', '')).lower()
        tools['press_buttons'](buttons=['RIGHT'], reasoning='Move from ITEM to RUN on the visible wild-battle command menu.')
        actions.append('right_to_run')
        text = str(tools['get_game_state']().get('state_text', '')).lower()
        tools['press_buttons'](buttons=['A'], reasoning='Confirm RUN to escape the optional wild encounter.')
        actions.append('confirm_run')
        text = str(tools['get_game_state']().get('state_text', '')).lower()
        if 'got away safely' in text:
            tools['press_buttons'](buttons=['A'], reasoning='Dismiss the verified wild-battle escape message.')
            actions.append('dismiss_escape_message')
            text = str(tools['get_game_state']().get('state_text', '')).lower()
            result = {'success': True, 'escaped': True, 'actions': actions, 'final_state': text}
        else:
            result = {'success': False, 'escaped': False, 'actions': actions, 'final_state': text, 'reason': 'RUN was confirmed but the success message was not observed; inspect the battle state before continuing.'}
        break
    # No command menu or confirmed escape is visible; advance one intro/result message and inspect again.
    tools['press_buttons'](buttons=['A'], reasoning='Advance the current wild-battle intro or result message, then inspect the screen before selecting an action.')
    actions.append('advance_message')
    text = str(tools['get_game_state']().get('state_text', '')).lower()
else:
    result = {'success': False, 'escaped': False, 'actions': actions, 'final_state': text, 'reason': 'Command menu or confirmed escape was not observed; do not continue with an assumed fixed sequence.'}

if 'result' not in globals():
    result = {'success': False, 'escaped': False, 'actions': actions, 'final_state': text, 'reason': 'Battle state did not reach a verified escape outcome.'}
