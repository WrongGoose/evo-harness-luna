"""Advance scripted dialogue

Advance the currently active scripted dialogue one page at a time. Reassess the visible text after each press; stop once the dialogue closes or the relevant evidence is obtained, and avoid repeating completed unrelated conversations.

effectiveness: medium
"""
state = tools['get_game_state']()
state_text = str(state.get('state_text', '') or '')
max_pages = int(args.get('max_pages', 20))
pages_advanced = 0

def dialogue_active(text):
    return bool(re.search(r'(?:context|mode)\s*["\']?\s*[:=]\s*["\']?\s*dialogue\b', text, re.IGNORECASE))

while pages_advanced < max_pages and dialogue_active(state_text):
    tools['press_buttons'](buttons=['A'], reasoning='Advance exactly one page of the active scripted dialogue, then inspect the game state before continuing.')
    pages_advanced += 1
    state = tools['get_game_state']()
    state_text = str(state.get('state_text', '') or '')
result = {'pages_advanced': pages_advanced, 'state': state, 'stopped_because': 'dialogue ended or state did not identify dialogue' if not dialogue_active(state_text) else 'page limit reached'}
