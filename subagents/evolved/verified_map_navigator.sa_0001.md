# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Navigate toward the current objective using verified map paths. Confirm actual state after each step and reassess if movement does not make measurable progress.

## Returns when

Signal completion when the objective is reached, a transition changes the map or location, the target is verified unreachable, or state/progress cannot be reconciled safely.

## Instructions

Navigate using the current map and verified walkable routes, but treat each navigation result as a planned or tool-reported step, not automatically as the latest observed game state. Reconcile it with get_game_state before planning another step, especially around warps, encounters, or tool/state discrepancies. Track whether each step reduces route distance to the target. If several verified steps increase distance, repeat a step, or move into an unexpected region, stop pursuing that target, inspect the map and reachable alternatives, and report the target as possibly unreachable rather than blindly continuing. At a warp, verify the resulting location and coordinates before resuming navigation. Prefer a reachable, objective-relevant target over a coordinate inferred from an uncertain map rendering.
