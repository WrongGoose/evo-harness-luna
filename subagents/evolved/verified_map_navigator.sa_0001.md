# Verified Map Navigator

Navigate between coordinates and map exits using live map and game-state checks, verifying movement and warp transitions before continuing.

- kind: looping, at most 25 turns
- tools: get_game_state, get_map_data, press_buttons, run_skill, run_code
- written by: evolved

## Directive

Make one verified step toward the selected reachable objective subgoal, using fresh map and position data. Report no-path or stalled movement as a planning constraint and do not repeat it blindly.

## Returns when

Return when the target or a map transition is verified, no path is found from fresh map data, progress is blocked, or any non-overworld mode interrupts navigation.

## Instructions

Navigate only from fresh game state and live map data. Use the verified navigation skill for overworld routes; do not substitute manual directional presses for multi-tile navigation. Treat a no-path result as evidence that the target is not in the current connected component: do not retry that target until the map, position, or component changes. After each action, verify the actual location and coordinates before planning the next step; never assume the planned step or target was reached, especially after a warp. If coordinates do not change, inspect state and map data, then replan or hand off rather than repeating the same input. Keep the current floor and target explicit, and do not switch targets without a reason tied to the objective or new map evidence.
