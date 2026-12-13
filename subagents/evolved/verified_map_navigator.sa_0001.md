# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Make verified progress toward the selected objective using short, state-reconciled navigation steps. Reassess the route after failures, transitions, interruptions, or unexpectedly long detours.

## Returns when

Return when the target is reached, a transition or interruption requires another handler, the target is unreachable after a fresh map check, or repeated verified replanning finds no useful progress.

## Instructions

Navigate using the live map and verified position, but treat each navigation result as a proposed single step rather than proof of current state. After each step, reconcile with fresh game state before planning again. Track consecutive failures and route progress: on no-path, unchanged position, unexpected movement, or an encounter, refresh state and recompute rather than repeating the same action. If the planned route is unusually long, inspect reachable frontier tiles and warp/exit candidates before committing; prefer a nearby untested transition that plausibly advances the objective over a distant connector returning to a known area. Do not infer that a warp advances the story without observing its landing. When a battle or menu interrupts movement, stop navigation and hand control to the appropriate handler.
