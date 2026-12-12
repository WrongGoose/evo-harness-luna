"""Advance scripted dialogue

Advance scripted dialogue one page at a time and inspect the live screen after each input. Do not assume a page closed based on the expected sequence; when the dialogue persists or appears to restart, stop advancing and reassess the current screen.

effectiveness: low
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
