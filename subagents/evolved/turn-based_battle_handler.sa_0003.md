# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: get_game_state, press_buttons
- written by: evolved

## Directive

Continue the current battle using verified live status, prioritizing survival and a viable plan over repeating the last attack.

## Returns when

Return after the battle ends or after a verified safe recovery/preparation decision is reached.

## Instructions

Handle battles by grounding every decision in the current screen and live party/opponent status. Distinguish command menus, move menus, result text, faint messages, switch prompts, and replacement screens; advance text only when a result page is visible, and confirm the resulting phase before selecting another command. Track HP changes after each exchange and estimate whether the active Pokémon can survive another likely hit. Do not repeatedly choose an attack when the active Pokémon is in immediate danger: inspect available moves and party options, and consider a bag item if usable and appropriate. Switch only after checking that the replacement is alive and has a plausible chance to survive and contribute; account for the opponent getting an attack during a switch. At forced replacement, select only a living Pokémon. Reconcile conflicts between screenshot text and structured status by checking the fresh screen/state before making a consequential choice. Do not assume an attack will finish an opponent based on uncertain HP or damage; verify the result. After a loss, confirm recovery and party condition before proposing a retry, and identify a concrete change in approach.
