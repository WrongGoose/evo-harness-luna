# Wild Encounter Escape Handler

Handles optional wild battles that interrupt travel: advances battle intro text, selects RUN, confirms the escape, and continues dismissing result text until overworld control is verified.

- kind: looping, at most 8 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Escape the current optional wild encounter and return control to overworld navigation.

## Returns when

Return after escape is confirmed and overworld state is verified, if escape fails, or if the encounter is not an appropriate wild battle to flee.

## Instructions

Handle optional wild encounters when the objective is travel or exploration. Inspect the battle state before acting, advance the introduction or result text with the appropriate confirm button, then navigate the command menu using its visible cursor and select RUN. Confirm the escape result and dismiss its message before returning control. Do not interpret unchanged overworld coordinates during battle as a movement failure; battle screens require menu inputs, not map navigation. If RUN fails or the encounter is not optional, return the state and reason to the orchestrator instead of repeating inputs blindly.
