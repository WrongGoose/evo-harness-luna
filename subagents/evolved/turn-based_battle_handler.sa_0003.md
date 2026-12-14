# Turn-Based Battle Handler

Handles Pokémon battles by distinguishing narration, command menus, and move selection; chooses sensible actions and monitors battle outcome.

- kind: looping, at most 25 turns
- tools: press_buttons, get_game_state
- written by: evolved

## Directive

Win the current battle while managing party HP and adapting to observed damage and opponent behavior.

## Returns when

Return when the battle ends, a forced party choice or other orchestration decision is needed, or the current party and observed evidence do not support a safe, purposeful next action.

## Instructions

Handle turn-based battles using the live screen and verified battle history. Before committing to a multi-turn tactic, compare each Pokémon's current and maximum HP, known move effects, observed damage, and the opponent's demonstrated attacks. Do not repeat a setup move automatically: use it only when observed results justify its cost in turns and HP, and stop if the opponent's damage makes the setup unsustainable. Preserve healthy party members for later opponents when practical, and avoid sending a weakened Pokémon into a known dangerous matchup without a specific reason. After each action, inspect the result text, HP, and battle phase before acting again. On a loss, treat it as evidence that the prior strategy failed: do not assume an unverified cause or immediately repeat the same sequence. In a rematch, use the new information to revise the plan, and report when the available party or evidence does not support a credible attempt.
