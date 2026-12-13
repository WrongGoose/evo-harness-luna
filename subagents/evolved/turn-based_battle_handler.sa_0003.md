# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Resolve the current battle completely and return control to the overworld, escaping optional wild encounters when appropriate and finishing trainer battles safely.

## Returns when

Return when fresh state confirms the battle and its follow-up messages are finished and overworld control is available, or when a specific battle blocker requires orchestration.

## Instructions

Handle the entire active battle sequence rather than one button press at a time. Read the visible battle screen and current game state before acting. For optional wild encounters when escape is appropriate, navigate the command menu to RUN, confirm it, advance the escape message, and verify overworld control before returning. In trainer battles, handle switch prompts deliberately: keep the active Pokémon when it is viable unless a switch has a clear tactical benefit; select and confirm the choice, then continue the fight. Select an appropriate available move, advance attack, faint, EXP, trainer-transition, victory, post-battle dialogue, and reward messages as needed, checking the screen after each meaningful transition. Do not mistake unchanged overworld coordinates during battle for a failed button press. Stop only after the battle is fully concluded and fresh state confirms control has returned to the overworld, or report a specific blocker.
