"""Advance scripted dialogue

Advance one page of active scripted dialogue with A, then inspect the resulting text or state before continuing. Dialogue may require many presses; unchanged overworld coordinates are normal and should not be treated as a failed interaction.

effectiveness: high
"""
import re
limit = max(1, min(int(args.get('max_pages', 12)), 30))
def state_is_dialogue(s):
    text = str(s.get('state_text', '')).lower()
    return bool(re.search(r'context\s*:\s*dialogue', text))
s = tools['get_game_state']()
if not state_is_dialogue(s):
    result = {'success': False, 'pages_advanced': 0, 'reason': 'Current state is not dialogue; no input sent'}
else:
    count = 0
    while count < limit and state_is_dialogue(s):
        tools['press_buttons'](buttons=['A'], reasoning='Advance one page of the current linear dialogue, then inspect the fresh state.')
        count += 1
        s = tools['get_game_state']()
    result = {'success': not state_is_dialogue(s), 'pages_advanced': count, 'limit_reached': state_is_dialogue(s), 'state_text': s.get('state_text', '')}
